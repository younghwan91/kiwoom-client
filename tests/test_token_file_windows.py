"""Windows protection of the token cache file (issue #195).

The mocked tests run everywhere and pin the order of operations: the temp
file is restricted before any token byte is written, a directory we create is
restricted too, and a failure only warns. The ``windows_only`` tests read the
real DACL back through ``advapi32`` on the CI Windows runner.
"""

from __future__ import annotations

import json
import logging
import re
import subprocess
import sys
import time
from pathlib import Path

import pytest

from kiwoom_client import _token_file

windows_only = pytest.mark.skipif(sys.platform != "win32", reason="Windows ACLs")


@pytest.fixture
def as_windows(monkeypatch):
    """Take the Windows branch; record each restrict call and the file size then."""
    calls: list[tuple[str, bool, int | None]] = []

    def fake_restrict(path: str, *, is_dir: bool) -> None:
        p = Path(path)
        calls.append((path, is_dir, None if is_dir else p.stat().st_size))

    monkeypatch.setattr(_token_file, "_IS_WINDOWS", True)
    monkeypatch.setattr(_token_file, "_restrict_to_current_user", fake_restrict)
    return calls


class TestWindowsBranchMocked:
    def test_temp_file_is_restricted_while_still_empty(self, tmp_path, as_windows):
        path = tmp_path / "t.json"
        _token_file.save(path, "k", "tok", time.time() + 3600)

        assert len(as_windows) == 1  # tmp_path exists: no directory call
        tmp, is_dir, size_then = as_windows[0]
        assert not is_dir
        assert Path(tmp).parent == tmp_path
        assert Path(tmp).name.startswith(".token-")
        assert size_then == 0  # the token was written only after protection
        assert _token_file.load(path, "k") is not None

    def test_created_directory_is_restricted_first(self, tmp_path, as_windows):
        path = tmp_path / "a" / "b" / "t.json"
        _token_file.save(path, "k", "tok", time.time() + 3600)

        assert as_windows[0][:2] == (str(path.parent), True)
        assert [c[1] for c in as_windows] == [True, False]

    def test_existing_directory_is_left_alone(self, tmp_path, as_windows):
        path = tmp_path / "t.json"
        _token_file.save(path, "k", "tok", time.time() + 3600)
        _token_file.save(path, "k", "tok2", time.time() + 3600)
        assert [c[1] for c in as_windows] == [False, False]

    @pytest.mark.parametrize("exc", [OSError(5, "Access is denied"), AttributeError("WinDLL")])
    def test_failure_warns_and_still_writes(self, tmp_path, monkeypatch, caplog, exc):
        def broken(path: str, *, is_dir: bool) -> None:
            raise exc

        monkeypatch.setattr(_token_file, "_IS_WINDOWS", True)
        monkeypatch.setattr(_token_file, "_restrict_to_current_user", broken)
        path = tmp_path / "new" / "t.json"
        with caplog.at_level(logging.WARNING, logger="kiwoom_client"):
            _token_file.save(path, "k", "tok", time.time() + 3600)  # must not raise

        assert caplog.text.count("토큰 캐시 권한을 현재 사용자로 제한하지 못했습니다") == 2
        assert _token_file.load(path, "k") is not None
        assert [p.name for p in path.parent.iterdir()] == ["t.json"]  # no temp left

    def test_posix_never_calls_the_windows_code(self, tmp_path, monkeypatch):
        def must_not_run(path: str, *, is_dir: bool) -> None:
            raise AssertionError("Windows ACL code ran off Windows")

        monkeypatch.setattr(_token_file, "_IS_WINDOWS", False)
        monkeypatch.setattr(_token_file, "_restrict_to_current_user", must_not_run)
        path = tmp_path / "d" / "t.json"
        _token_file.save(path, "k", "tok", time.time() + 3600)
        assert _token_file.load(path, "k") is not None

    @pytest.mark.skipif(sys.platform == "win32", reason="the real call works there")
    def test_restrict_refuses_off_windows(self, tmp_path):
        with pytest.raises(OSError):
            _token_file._restrict_to_current_user(str(tmp_path), is_dir=True)


def _user_sid() -> str:
    """The current user's SID, from ``whoami`` (CSV output is not localized)."""
    out = subprocess.run(
        ["whoami", "/user", "/fo", "csv", "/nh"],
        capture_output=True,
        text=True,
        check=True,
    ).stdout
    sid = out.strip().rsplit(",", 1)[-1].strip('"')
    assert sid.startswith("S-1-"), out
    return sid


def _sddl_api():
    import ctypes
    from ctypes import wintypes

    advapi32 = ctypes.WinDLL("advapi32", use_last_error=True)
    kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
    advapi32.ConvertSecurityDescriptorToStringSecurityDescriptorW.restype = wintypes.BOOL
    advapi32.ConvertSecurityDescriptorToStringSecurityDescriptorW.argtypes = [
        ctypes.c_void_p,
        wintypes.DWORD,
        wintypes.DWORD,
        ctypes.POINTER(wintypes.LPWSTR),
        ctypes.c_void_p,
    ]
    advapi32.ConvertStringSecurityDescriptorToSecurityDescriptorW.restype = wintypes.BOOL
    advapi32.ConvertStringSecurityDescriptorToSecurityDescriptorW.argtypes = [
        wintypes.LPCWSTR,
        wintypes.DWORD,
        ctypes.POINTER(ctypes.c_void_p),
        ctypes.c_void_p,
    ]
    kernel32.LocalFree.argtypes = [ctypes.c_void_p]
    return ctypes, wintypes, advapi32, kernel32


def _sd_to_sddl(sd, info: int) -> str:
    ctypes, wintypes, advapi32, kernel32 = _sddl_api()
    text = wintypes.LPWSTR()
    ok = advapi32.ConvertSecurityDescriptorToStringSecurityDescriptorW(
        sd, 1, info, ctypes.byref(text), None
    )
    assert ok, ctypes.get_last_error()
    try:
        return str(text.value)
    finally:
        kernel32.LocalFree(text)


def _sddl_form(sid: str) -> str:
    """``sid`` as SDDL prints it — well-known accounts get aliases (RID 500 → ``LA``)."""
    ctypes, _wintypes, advapi32, kernel32 = _sddl_api()
    sd = ctypes.c_void_p()
    ok = advapi32.ConvertStringSecurityDescriptorToSecurityDescriptorW(
        f"O:{sid}", 1, ctypes.byref(sd), None
    )
    assert ok, ctypes.get_last_error()
    try:
        return _sd_to_sddl(sd, 1).removeprefix("O:")  # OWNER_SECURITY_INFORMATION
    finally:
        kernel32.LocalFree(sd)


def _dacl_sddl(path: Path) -> str:
    """The DACL of ``path`` as SDDL, read independently of the code under test."""
    ctypes, wintypes, advapi32, kernel32 = _sddl_api()
    advapi32.GetNamedSecurityInfoW.restype = wintypes.DWORD
    advapi32.GetNamedSecurityInfoW.argtypes = [
        wintypes.LPCWSTR,
        ctypes.c_int,
        wintypes.DWORD,
        ctypes.c_void_p,
        ctypes.c_void_p,
        ctypes.c_void_p,
        ctypes.c_void_p,
        ctypes.POINTER(ctypes.c_void_p),
    ]
    sd = ctypes.c_void_p()
    err = advapi32.GetNamedSecurityInfoW(str(path), 1, 4, None, None, None, None, ctypes.byref(sd))
    assert err == 0, err
    try:
        return _sd_to_sddl(sd, 4)  # DACL_SECURITY_INFORMATION
    finally:
        kernel32.LocalFree(sd)


def _parse(sddl: str) -> tuple[str, list[tuple[str, str, str, str]]]:
    """``"D:PAI(A;;FA;;;S-1-…)"`` → (``"PAI"``, [(type, flags, rights, sid)])."""
    m = re.fullmatch(r"D:([A-Z]*)((?:\([^)]*\))*)", sddl)
    assert m, sddl
    aces = []
    for ace in re.findall(r"\(([^)]*)\)", m.group(2)):
        kind, flags, rights, _obj, _inh, sid = ace.split(";")[:6]
        aces.append((kind, flags, rights.upper(), sid))
    return m.group(1), aces


FULL = {"FA", "0X1F01FF"}


@windows_only
class TestWindowsAclReal:
    def test_cache_file_and_new_directory_are_current_user_only(self, tmp_path):
        sid = _sddl_form(_user_sid())
        path = tmp_path / "cache" / "t.json"
        _token_file.save(path, "k", "tok", time.time() + 3600)
        assert json.loads(path.read_text(encoding="utf-8"))["tokens"]["k"]["token"] == "tok"

        flags, aces = _parse(_dacl_sddl(path))
        assert "P" in flags  # inheritance from the directory is cut off
        assert len(aces) == 1, aces
        kind, ace_flags, rights, ace_sid = aces[0]
        assert (kind, ace_sid) == ("A", sid)
        assert rights in FULL

        flags, aces = _parse(_dacl_sddl(path.parent))
        assert "P" in flags
        assert len(aces) == 1, aces
        kind, ace_flags, rights, ace_sid = aces[0]
        assert (kind, ace_sid) == ("A", sid)
        assert "OI" in ace_flags and "CI" in ace_flags
        assert rights in FULL

    def test_rewrite_keeps_the_protection(self, tmp_path):
        path = tmp_path / "t.json"
        _token_file.save(path, "a", "ta", time.time() + 3600)
        _token_file.save(path, "b", "tb", time.time() + 3600)
        _token_file.drop(path, "a")
        _flags, aces = _parse(_dacl_sddl(path))
        assert [a[3] for a in aces] == [_sddl_form(_user_sid())]
        assert _token_file.load(path, "b") is not None
