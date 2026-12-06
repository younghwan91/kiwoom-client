"""Edge cases for the on-disk token cache (kiwoom_client._token_file) and the
auth layer around it, beyond test_token_cache / test_token_refresh.

All HTTP goes through pytest-httpx against the mock server URL; the revoke
endpoint is only ever answered by the mock.
"""

from __future__ import annotations

import json
import logging
import os
import sys
import time
from datetime import datetime, timezone

import httpx
import pytest

from kiwoom_client import _token_file
from kiwoom_client.auth import AsyncKiwoomAuth, KiwoomAuth, KiwoomAuthError

BASE = "https://mockapi.kiwoom.com"
TOKEN_URL = f"{BASE}/oauth2/token"
REVOKE_URL = f"{BASE}/oauth2/revoke"
OTHER_BASE = "https://kiwoom-mock.invalid"

posix_only = pytest.mark.skipif(sys.platform == "win32", reason="POSIX file modes")


def _write_cache(path, tokens) -> None:
    path.write_text(json.dumps({"v": 1, "tokens": tokens}), encoding="utf-8")


def _cached(path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))["tokens"]


def _reply(token: str, seconds: float = 3600) -> dict:
    return {"token": token, "token_type": "Bearer", "expires_in": seconds, "return_code": 0}


class TestEntryId:
    def test_shape_and_determinism(self):
        first = _token_file.entry_id(BASE, "key")
        assert first == _token_file.entry_id(BASE, "key")
        assert len(first) == 32
        int(first, 16)  # hex

    def test_trailing_slashes_are_ignored(self):
        assert _token_file.entry_id(BASE + "//", "key") == _token_file.entry_id(BASE, "key")

    def test_differs_by_key_and_server(self):
        ids = {
            _token_file.entry_id(BASE, "key"),
            _token_file.entry_id(BASE, "other"),
            _token_file.entry_id(OTHER_BASE, "key"),
        }
        assert len(ids) == 3

    def test_app_key_is_not_in_the_id(self):
        assert "secret-app-key" not in _token_file.entry_id(BASE, "secret-app-key")


class TestReadFiltering:
    def test_only_well_formed_live_entries_survive(self, tmp_path):
        path = tmp_path / "t.json"
        future = time.time() + 3600
        _write_cache(
            path,
            {
                "good": {"token": "t", "expires_at": future, "extra": "dropped"},
                "int_exp": {"token": "t2", "expires_at": int(future)},
                "empty_token": {"token": "", "expires_at": future},
                "non_str_token": {"token": 123, "expires_at": future},
                "str_exp": {"token": "t", "expires_at": str(future)},
                "no_exp": {"token": "t"},
                "not_dict": "t",
                "expired": {"token": "t", "expires_at": time.time() - 1},
                "bool_exp": {"token": "t", "expires_at": True},  # == 1.0, long past
            },
        )
        live = _token_file._read(path)
        assert set(live) == {"good", "int_exp"}
        assert live["good"] == {"token": "t", "expires_at": future}
        assert type(live["int_exp"]["expires_at"]) is float

    def test_unknown_version_is_still_read(self, tmp_path):
        path = tmp_path / "t.json"
        future = time.time() + 3600
        path.write_text(
            json.dumps({"v": 99, "tokens": {"k": {"token": "t", "expires_at": future}}}),
            encoding="utf-8",
        )
        assert _token_file.load(path, "k") == ("t", future)

    def test_invalid_utf8_reads_as_empty_with_warning(self, tmp_path, caplog):
        path = tmp_path / "t.json"
        path.write_bytes(b"\xff\xfe\x00garbage")
        with caplog.at_level(logging.WARNING, logger="kiwoom_client"):
            assert _token_file._read(path) == {}
        assert "토큰 캐시를 읽지 못해" in caplog.text

    def test_directory_in_place_of_file_reads_as_empty(self, tmp_path):
        assert _token_file._read(tmp_path) == {}

    def test_missing_file_is_silent(self, tmp_path, caplog):
        with caplog.at_level(logging.WARNING, logger="kiwoom_client"):
            assert _token_file.load(tmp_path / "nope.json", "k") is None
        assert caplog.text == ""

    @posix_only
    def test_unreadable_file_is_ignored_then_replaced_privately(self, tmp_path):
        if hasattr(os, "geteuid") and os.geteuid() == 0:
            pytest.skip("root can read a 000 file")
        path = tmp_path / "t.json"
        _write_cache(path, {"old": {"token": "x", "expires_at": time.time() + 3600}})
        path.chmod(0o000)
        try:
            assert _token_file.load(path, "old") is None
            _token_file.save(path, "new", "tok", time.time() + 3600)
            # Read the mode before the cleanup below resets it to 0600 anyway.
            mode = path.stat().st_mode & 0o777
        finally:
            if path.exists():
                path.chmod(0o600)
        assert mode == 0o600
        assert set(_cached(path)) == {"new"}  # unreadable contents could not be kept


class TestSaveAndDrop:
    def test_save_keeps_other_live_entries_and_prunes_expired(self, tmp_path):
        path = tmp_path / "t.json"
        future = time.time() + 3600
        _write_cache(
            path,
            {
                "other": {"token": "o", "expires_at": future},
                "stale": {"token": "s", "expires_at": time.time() - 5},
            },
        )
        _token_file.save(path, "mine", "m", future)
        assert set(_cached(path)) == {"other", "mine"}

    def test_save_overwrites_same_key(self, tmp_path):
        path = tmp_path / "t.json"
        future = time.time() + 3600
        _token_file.save(path, "k", "one", future)
        _token_file.save(path, "k", "two", future)
        assert _token_file.load(path, "k") == ("two", future)

    def test_drop_on_missing_file_creates_nothing(self, tmp_path):
        path = tmp_path / "t.json"
        _token_file.drop(path, "k")
        assert not path.exists()

    def test_drop_removes_only_that_key(self, tmp_path):
        path = tmp_path / "t.json"
        future = time.time() + 3600
        _token_file.save(path, "a", "ta", future)
        _token_file.save(path, "b", "tb", future)
        _token_file.drop(path, "a")
        assert set(_cached(path)) == {"b"}

    def test_drop_of_absent_key_still_prunes_expired(self, tmp_path):
        path = tmp_path / "t.json"
        _write_cache(path, {"stale": {"token": "s", "expires_at": time.time() - 5}})
        _token_file.drop(path, "absent")
        assert _cached(path) == {}

    def test_failed_replace_is_logged_and_leaves_no_temp_file(
        self, tmp_path, monkeypatch, caplog
    ):
        class OsProxy:
            """The real ``os`` except that ``replace`` fails."""

            def __getattr__(self, name):
                return getattr(os, name)

            @staticmethod
            def replace(src, dst):
                raise OSError("disk full")

        monkeypatch.setattr(_token_file, "os", OsProxy())
        path = tmp_path / "t.json"
        with caplog.at_level(logging.WARNING, logger="kiwoom_client"):
            _token_file.save(path, "k", "tok", time.time() + 3600)  # must not raise
        assert "토큰 캐시를 쓰지 못했습니다" in caplog.text
        assert not path.exists()
        assert list(tmp_path.iterdir()) == []


class TestAuthWithCacheFile:
    def test_trailing_slash_base_url_shares_the_entry(self, httpx_mock, tmp_path):
        cache = tmp_path / "t.json"
        httpx_mock.add_response(url=TOKEN_URL, json=_reply("shared"))
        with KiwoomAuth("key", "secret", BASE, token_cache=cache) as auth:
            auth.get_valid_token()
        with KiwoomAuth("key", "secret", BASE + "/", token_cache=cache) as auth:
            assert auth.get_valid_token() == "shared"
        assert len(httpx_mock.get_requests()) == 1

    def test_seeded_entry_is_used_without_any_request(self, httpx_mock, tmp_path):
        cache = tmp_path / "t.json"
        future = time.time() + 3600
        entry = {"token": "seeded", "expires_at": future}
        _write_cache(cache, {_token_file.entry_id(BASE, "key"): entry})
        with KiwoomAuth("key", "secret", BASE, token_cache=cache) as auth:
            assert auth.get_valid_token() == "seeded"
            assert auth.expires_at == future
        assert httpx_mock.get_requests() == []

    def test_entry_of_another_key_or_server_is_not_used(self, httpx_mock, tmp_path):
        cache = tmp_path / "t.json"
        future = time.time() + 3600
        _write_cache(
            cache,
            {
                _token_file.entry_id(BASE, "other-key"): {"token": "x", "expires_at": future},
                _token_file.entry_id(OTHER_BASE, "key"): {"token": "y", "expires_at": future},
            },
        )
        httpx_mock.add_response(url=TOKEN_URL, json=_reply("fresh"))
        with KiwoomAuth("key", "secret", BASE, token_cache=cache) as auth:
            assert auth.get_valid_token() == "fresh"
        assert len(_cached(cache)) == 3  # the other entries are kept

    def test_zero_margin_reuses_short_lived_cached_token(self, httpx_mock, tmp_path):
        cache = tmp_path / "t.json"
        httpx_mock.add_response(url=TOKEN_URL, json=_reply("short", seconds=30))
        with KiwoomAuth("key", "secret", BASE, expiry_margin=0, token_cache=cache) as auth:
            auth.get_valid_token()
        with KiwoomAuth("key", "secret", BASE, expiry_margin=0, token_cache=cache) as auth:
            assert auth.get_valid_token() == "short"
        assert len(httpx_mock.get_requests()) == 1

    def test_failed_revoke_keeps_the_token(self, httpx_mock, tmp_path):
        cache = tmp_path / "t.json"
        httpx_mock.add_response(url=TOKEN_URL, json=_reply("keep"))
        httpx_mock.add_response(url=REVOKE_URL, status_code=500, text="boom")
        with KiwoomAuth("key", "secret", BASE, token_cache=cache) as auth:
            auth.get_valid_token()
            with pytest.raises(KiwoomAuthError, match="토큰 폐기 요청 실패"):
                auth.revoke_token("keep")
            assert auth.token == "keep"
        assert _token_file.load(cache, _token_file.entry_id(BASE, "key"))[0] == "keep"

    def test_revoking_another_token_keeps_the_current_one(self, httpx_mock, tmp_path):
        cache = tmp_path / "t.json"
        httpx_mock.add_response(url=TOKEN_URL, json=_reply("current"))
        httpx_mock.add_response(url=REVOKE_URL, json={"return_code": 0})
        with KiwoomAuth("key", "secret", BASE, token_cache=cache) as auth:
            auth.get_valid_token()
            auth.revoke_token("some-old-token")
            assert auth.token == "current"
        assert _token_file.load(cache, _token_file.entry_id(BASE, "key"))[0] == "current"

    def test_revoking_the_file_token_drops_it_even_if_never_loaded(self, httpx_mock, tmp_path):
        cache = tmp_path / "t.json"
        key = _token_file.entry_id(BASE, "key")
        _write_cache(cache, {key: {"token": "on-disk", "expires_at": time.time() + 3600}})
        httpx_mock.add_response(url=REVOKE_URL, json={"return_code": 0})
        with KiwoomAuth("key", "secret", BASE, token_cache=cache) as auth:
            auth.revoke_token("on-disk")
        assert key not in _cached(cache)


class TestIssueTokenFailures:
    @pytest.mark.parametrize(
        "exc", [httpx.ConnectError("connection refused"), httpx.ReadTimeout("timed out")]
    )
    def test_transport_errors_become_auth_errors(self, httpx_mock, exc):
        httpx_mock.add_exception(exc, url=TOKEN_URL)
        with KiwoomAuth("key", "secret", BASE) as auth:
            with pytest.raises(KiwoomAuthError, match="토큰 발급 요청 실패") as info:
                auth.issue_token()
            assert auth.token is None
        assert isinstance(info.value.__cause__, type(exc))
        assert info.value.hint is None

    async def test_async_transport_error(self, httpx_mock):
        httpx_mock.add_exception(httpx.ConnectTimeout("connect timeout"), url=TOKEN_URL)
        async with AsyncKiwoomAuth("key", "secret", BASE) as auth:
            with pytest.raises(KiwoomAuthError, match="토큰 발급 요청 실패"):
                await auth.get_valid_token()

    def test_empty_token_is_rejected(self, httpx_mock):
        httpx_mock.add_response(url=TOKEN_URL, json={"token": "", "expires_in": 3600})
        with KiwoomAuth("key", "secret", BASE) as auth:
            with pytest.raises(KiwoomAuthError, match="응답에 토큰이 없습니다"):
                auth.issue_token()

    def test_failed_issue_does_not_touch_cache_file(self, httpx_mock, tmp_path):
        cache = tmp_path / "t.json"
        httpx_mock.add_response(url=TOKEN_URL, status_code=503, text="maintenance")
        with KiwoomAuth("key", "secret", BASE, token_cache=cache) as auth:
            with pytest.raises(KiwoomAuthError):
                auth.get_valid_token()
        assert not cache.exists()

    @pytest.mark.xfail(
        strict=True,
        reason="a 200 reply with a non-JSON body escapes as json.JSONDecodeError: "
        "issue_token() only wraps httpx.HTTPError (auth.py:288-297)",
    )
    def test_non_json_200_is_an_auth_error(self, httpx_mock):
        httpx_mock.add_response(url=TOKEN_URL, text="<html>maintenance</html>")
        with KiwoomAuth("key", "secret", BASE) as auth:
            with pytest.raises(KiwoomAuthError):
                auth.issue_token()


class TestParseExpiry:
    def test_expires_dt_wins_over_expires_in(self):
        expiry = KiwoomAuth._parse_expiry({"expires_dt": "20260101090000", "expires_in": 5})
        assert expiry == datetime(2026, 1, 1, 0, 0, tzinfo=timezone.utc).timestamp()

    def test_int_expires_dt(self):
        expiry = KiwoomAuth._parse_expiry({"expires_dt": 20260101090000})
        assert expiry == datetime(2026, 1, 1, 0, 0, tzinfo=timezone.utc).timestamp()

    @pytest.mark.parametrize("bad_dt", ["20261332000000", "2026010109", "", None])
    def test_bad_expires_dt_falls_back_to_expires_in(self, bad_dt):
        before = time.time()
        expiry = KiwoomAuth._parse_expiry({"expires_dt": bad_dt, "expires_in": "3600"})
        assert before + 3600 <= expiry <= time.time() + 3600

    @pytest.mark.parametrize("bad_in", ["abc", None, [1], ""])
    def test_bad_expires_in_is_unknown(self, bad_in):
        assert KiwoomAuth._parse_expiry({"expires_in": bad_in}) is None

    def test_zero_expires_in_is_already_expiring(self, httpx_mock):
        httpx_mock.add_response(url=TOKEN_URL, json=_reply("t1", seconds=0))
        httpx_mock.add_response(url=TOKEN_URL, json=_reply("t2"))
        with KiwoomAuth("key", "secret", BASE, expiry_margin=0) as auth:
            assert auth.get_valid_token() == "t1"
            assert auth.get_valid_token() == "t2"
