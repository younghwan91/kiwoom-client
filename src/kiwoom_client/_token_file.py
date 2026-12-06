"""Opt-in on-disk token cache shared by processes that use the same file.

Backs ``token_cache=`` on :class:`~kiwoom_client.auth.KiwoomAuth`,
:class:`~kiwoom_client.KiwoomAPI` and their async twins, and the
``KIWOOM_TOKEN_CACHE`` variable read by ``from_env()``.

File layout (JSON, mode 0600 on POSIX; on Windows a protected DACL that
grants only the current user, see :func:`_protect`)::

    {"v": 1, "tokens": {"<id>": {"token": "...", "expires_at": 1767225600.0}}}

``<id>`` is a SHA-256 of the server URL and the app key, so one file can hold
tokens for several keys and for the live and mock servers without storing the
app key itself. The app secret never touches the file.

Every failure here (unreadable, corrupt, read-only location) is logged and
swallowed: the cache is a convenience and must never stop a request.
"""

from __future__ import annotations

import contextlib
import hashlib
import json
import logging
import os
import sys
import tempfile
import time
from pathlib import Path
from typing import Any

logger = logging.getLogger("kiwoom_client")

ENV_TOKEN_CACHE = "KIWOOM_TOKEN_CACHE"

_VERSION = 1

_IS_WINDOWS = sys.platform == "win32"

# Win32 constants for _restrict_to_current_user (winnt.h, accctrl.h, aclapi.h).
_TOKEN_QUERY = 0x0008
_TOKEN_USER = 1  # TOKEN_INFORMATION_CLASS.TokenUser
_ACL_REVISION = 2
_FILE_ALL_ACCESS = 0x001F01FF
_OBJECT_INHERIT_ACE = 0x1
_CONTAINER_INHERIT_ACE = 0x2
_SE_FILE_OBJECT = 1
_DACL_SECURITY_INFORMATION = 0x00000004
_PROTECTED_DACL_SECURITY_INFORMATION = 0x80000000


def entry_id(base_url: str, app_key: str) -> str:
    """The cache key for one server and app key, without storing the key itself.

    Args:
        base_url: REST base URL; a trailing ``/`` is ignored.
        app_key: The app key.

    Returns:
        The first 32 hex digits of SHA-256 over ``"<base_url>\\n<app_key>"``.
    """
    return hashlib.sha256(f"{base_url.rstrip('/')}\n{app_key}".encode()).hexdigest()[:32]


def _read(path: Path) -> dict[str, dict[str, Any]]:
    """The live entries in ``path``; anything unusable reads as empty.

    Args:
        path: Cache file path.

    Returns:
        ``{id: {"token": str, "expires_at": float}}`` for entries that are
        well-formed and not yet expired. A missing file, unreadable or corrupt
        JSON (logged as a warning) or a wrong layout gives ``{}``.
    """
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return {}
    except (OSError, ValueError) as exc:
        logger.warning("토큰 캐시를 읽지 못해 무시합니다 (%s): %s", path, exc)
        return {}
    tokens = data.get("tokens") if isinstance(data, dict) else None
    if not isinstance(tokens, dict):
        return {}
    now = time.time()
    live: dict[str, dict[str, Any]] = {}
    for key, entry in tokens.items():
        if not isinstance(entry, dict):
            continue
        token, expires_at = entry.get("token"), entry.get("expires_at")
        if not (isinstance(token, str) and token and isinstance(expires_at, (int, float))):
            continue
        if expires_at > now:
            live[str(key)] = {"token": token, "expires_at": float(expires_at)}
    return live


def _restrict_to_current_user(path: str, *, is_dir: bool) -> None:
    """Give ``path`` a protected DACL with one ACE: full control for this user.

    Windows only. Uses ``advapi32`` through :mod:`ctypes` (no pywin32, no
    ``icacls`` child process): the current user is taken as a SID from the
    process token, so it does not depend on the account name or the
    language of the system, and inherited ACEs from the parent are cut off
    (``PROTECTED_DACL``). On a directory the ACE is inherited by new files
    and subdirectories.

    Args:
        path: File or directory path.
        is_dir: Whether ``path`` is a directory.

    Raises:
        OSError: A Win32 call failed, or this is not Windows.
    """
    if sys.platform != "win32":
        raise OSError("Windows only")
    import ctypes
    from ctypes import wintypes

    kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
    advapi32 = ctypes.WinDLL("advapi32", use_last_error=True)
    kernel32.GetCurrentProcess.restype = wintypes.HANDLE
    kernel32.GetCurrentProcess.argtypes = []
    kernel32.CloseHandle.restype = wintypes.BOOL
    kernel32.CloseHandle.argtypes = [wintypes.HANDLE]
    advapi32.OpenProcessToken.restype = wintypes.BOOL
    advapi32.OpenProcessToken.argtypes = [
        wintypes.HANDLE,
        wintypes.DWORD,
        ctypes.POINTER(wintypes.HANDLE),
    ]
    advapi32.GetTokenInformation.restype = wintypes.BOOL
    advapi32.GetTokenInformation.argtypes = [
        wintypes.HANDLE,
        ctypes.c_int,
        ctypes.c_void_p,
        wintypes.DWORD,
        ctypes.POINTER(wintypes.DWORD),
    ]
    advapi32.GetLengthSid.restype = wintypes.DWORD
    advapi32.GetLengthSid.argtypes = [ctypes.c_void_p]
    advapi32.InitializeAcl.restype = wintypes.BOOL
    advapi32.InitializeAcl.argtypes = [ctypes.c_void_p, wintypes.DWORD, wintypes.DWORD]
    advapi32.AddAccessAllowedAceEx.restype = wintypes.BOOL
    advapi32.AddAccessAllowedAceEx.argtypes = [
        ctypes.c_void_p,
        wintypes.DWORD,
        wintypes.DWORD,
        wintypes.DWORD,
        ctypes.c_void_p,
    ]
    advapi32.SetNamedSecurityInfoW.restype = wintypes.DWORD
    advapi32.SetNamedSecurityInfoW.argtypes = [
        wintypes.LPCWSTR,
        ctypes.c_int,
        wintypes.DWORD,
        ctypes.c_void_p,
        ctypes.c_void_p,
        ctypes.c_void_p,
        ctypes.c_void_p,
    ]

    def fail() -> OSError:
        return ctypes.WinError(ctypes.get_last_error())

    # The current user's SID: TOKEN_USER starts with SID_AND_ATTRIBUTES, whose
    # first field is the PSID (pointing into the same buffer).
    token = wintypes.HANDLE()
    if not advapi32.OpenProcessToken(
        kernel32.GetCurrentProcess(), _TOKEN_QUERY, ctypes.byref(token)
    ):
        raise fail()
    try:
        size = wintypes.DWORD()
        advapi32.GetTokenInformation(token, _TOKEN_USER, None, 0, ctypes.byref(size))
        if not size.value:
            raise fail()
        token_user = ctypes.create_string_buffer(size.value)
        if not advapi32.GetTokenInformation(
            token, _TOKEN_USER, token_user, size, ctypes.byref(size)
        ):
            raise fail()
    finally:
        kernel32.CloseHandle(token)
    sid = ctypes.cast(token_user, ctypes.POINTER(ctypes.c_void_p))[0]

    # ACL header (8) + ACCESS_ALLOWED_ACE without its SidStart DWORD (12 - 4)
    # + the SID, rounded up to a DWORD.
    acl_size = (8 + 8 + advapi32.GetLengthSid(sid) + 3) & ~3
    acl = ctypes.create_string_buffer(acl_size)
    if not advapi32.InitializeAcl(acl, acl_size, _ACL_REVISION):
        raise fail()
    inherit = (_OBJECT_INHERIT_ACE | _CONTAINER_INHERIT_ACE) if is_dir else 0
    if not advapi32.AddAccessAllowedAceEx(acl, _ACL_REVISION, inherit, _FILE_ALL_ACCESS, sid):
        raise fail()
    err = advapi32.SetNamedSecurityInfoW(
        path,
        _SE_FILE_OBJECT,
        _DACL_SECURITY_INFORMATION | _PROTECTED_DACL_SECURITY_INFORMATION,
        None,
        None,
        acl,
        None,
    )
    if err:
        raise ctypes.WinError(err)


def _protect(path: Path, *, is_dir: bool = False, what: str = "토큰 캐시") -> None:
    """On Windows, let only the current user open ``path``; elsewhere do nothing.

    ``os.chmod(0o600)`` only toggles the read-only bit on Windows, so the file
    would otherwise keep the ACL inherited from its directory. A failure is
    logged as a warning and swallowed (FAT/exFAT and network shares may not
    support ACLs): the cache stays usable, just not locked down.

    Args:
        path: File or directory path.
        is_dir: Whether ``path`` is a directory (its ACE is then inherited).
        what: What the file is, for the warning (also used by the profiles file).
    """
    if not _IS_WINDOWS:
        return
    try:
        _restrict_to_current_user(str(path), is_dir=is_dir)
    except Exception as exc:  # ctypes/Win32 failure: never stop the cache write
        logger.warning("%s 권한을 현재 사용자로 제한하지 못했습니다 (%s): %s", what, path, exc)


def _write(path: Path, tokens: dict[str, dict[str, Any]]) -> None:
    """Replace ``path`` atomically with a private file.

    Writes to a temporary file in the same directory, then renames it over
    ``path``. The temporary file is made private before any token is written
    to it — mode 0600 on POSIX (from ``mkstemp``), a current-user-only DACL
    on Windows (:func:`_protect`, which a rename keeps); a parent directory
    this call creates is protected the same way on Windows. An ``OSError`` is
    logged as a warning and swallowed; the temporary file is removed on any
    failure.

    Args:
        path: Cache file path; missing parent directories are created.
        tokens: Entries to store under ``"tokens"``.
    """
    try:
        created_parent = not path.parent.exists()
        path.parent.mkdir(parents=True, exist_ok=True)
        if created_parent:
            _protect(path.parent, is_dir=True)
        fd, tmp = tempfile.mkstemp(prefix=".token-", suffix=".tmp", dir=path.parent)
        try:
            _protect(Path(tmp))  # before the token is written, not after
            with os.fdopen(fd, "w", encoding="utf-8") as fh:
                json.dump({"v": _VERSION, "tokens": tokens}, fh)
            os.chmod(tmp, 0o600)  # mkstemp already uses 0600; be explicit
            os.replace(tmp, path)
        except BaseException:
            with contextlib.suppress(OSError):
                os.unlink(tmp)
            raise
    except OSError as exc:
        logger.warning("토큰 캐시를 쓰지 못했습니다 (%s): %s", path, exc)


def load(path: Path, key: str) -> tuple[str, float] | None:
    """Read one unexpired token from the cache.

    Args:
        path: Cache file path.
        key: Entry id from :func:`entry_id`.

    Returns:
        ``(token, expires_at)`` with ``expires_at`` as a Unix timestamp, or
        None if the entry is missing, expired or the file is unusable.
    """
    entry = _read(path).get(key)
    if entry is None:
        return None
    return entry["token"], entry["expires_at"]


def save(path: Path, key: str, token: str, expires_at: float) -> None:
    """Store one token, keeping the other live entries and dropping expired ones.

    Args:
        path: Cache file path.
        key: Entry id from :func:`entry_id`.
        token: The access token.
        expires_at: Expiry as a Unix timestamp.
    """
    tokens = _read(path)
    tokens[key] = {"token": token, "expires_at": expires_at}
    _write(path, tokens)


def drop(path: Path, key: str) -> None:
    """Remove one token from the cache (e.g. after it was revoked or rejected).

    The file is rewritten only if it exists or holds the entry; the rewrite
    also drops expired entries.

    Args:
        path: Cache file path.
        key: Entry id from :func:`entry_id`.
    """
    tokens = _read(path)
    if key in tokens or path.exists():
        tokens.pop(key, None)
        _write(path, tokens)
