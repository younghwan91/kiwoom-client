"""Requests rejected together share one token reissue (#172).

N requests sent with the same stale token that all come back ``return_code 3``
(or HTTP 401) used to call ``refresh_token()`` N times — N trips to
``/oauth2/token``, and with ``token_cache`` each one deleted whatever another
process had just written. The client now remembers the token each request
sent and reissues only if that token is still the current one.

All HTTP is answered by pytest-httpx against the mock server URL. A response
that is not ``is_reusable`` matches once, so an extra ``/oauth2/token`` call
finds no response and fails the test.
"""

from __future__ import annotations

import asyncio
import json
import threading
import time
from concurrent.futures import ThreadPoolExecutor

import pytest

from kiwoom_client import _token_file
from kiwoom_client.auth import AsyncKiwoomAuth, KiwoomAuth, KiwoomAuthError
from kiwoom_client.base import AsyncBaseClient, BaseClient, KiwoomAPIError

BASE = "https://mockapi.kiwoom.com"
TOKEN_URL = f"{BASE}/oauth2/token"
REVOKE_URL = f"{BASE}/oauth2/revoke"
PATH = "/api/dostk/stkinfo"
API_URL = f"{BASE}{PATH}"
REJECTED = {
    "return_code": 3,
    "return_msg": "인증에 실패했습니다[8005:Token이 유효하지 않습니다]",
}
N = 5


def _reply(token: str, seconds: float = 3600) -> dict:
    return {"token": token, "token_type": "Bearer", "expires_in": seconds, "return_code": 0}


def _token_requests(httpx_mock) -> int:
    return sum(1 for r in httpx_mock.get_requests() if r.url.path == "/oauth2/token")


def _bearers(httpx_mock) -> list[str]:
    return [
        r.headers["authorization"] for r in httpx_mock.get_requests() if r.url.path == PATH
    ]


def _stale_then_fresh(httpx_mock) -> None:
    """t1 is issued first, t2 on the one allowed reissue; the API refuses t1."""
    httpx_mock.add_response(url=TOKEN_URL, json=_reply("t1"))
    httpx_mock.add_response(url=TOKEN_URL, json=_reply("t2"))
    httpx_mock.add_response(
        url=API_URL, match_headers={"authorization": "Bearer t1"}, json=REJECTED,
        is_reusable=True,
    )
    httpx_mock.add_response(
        url=API_URL, match_headers={"authorization": "Bearer t2"},
        json={"return_code": 0, "ok": 1}, is_reusable=True,
    )


def _entry(cache) -> tuple[str, float] | None:
    return _token_file.load(cache, _token_file.entry_id(BASE, "key"))


def _seed(cache, token: str, seconds: float = 3600) -> None:
    key = _token_file.entry_id(BASE, "key")
    entry = {"token": token, "expires_at": time.time() + seconds}
    cache.write_text(json.dumps({"v": 1, "tokens": {key: entry}}), encoding="utf-8")


class _GatedAuth(KiwoomAuth):
    """Holds every refresh until all ``n`` rejected requests have arrived,
    so the requests really overlap instead of running one after another."""

    def __init__(self, *args, n: int, **kwargs) -> None:
        super().__init__(*args, **kwargs)
        self.calls: list[str | None] = []
        self._barrier = threading.Barrier(n, timeout=10)

    def refresh_token(self, stale: str | None = None) -> str:
        self.calls.append(stale)
        self._barrier.wait()
        return super().refresh_token(stale)


class _GatedAsyncAuth(AsyncKiwoomAuth):
    """Async counterpart of :class:`_GatedAuth`."""

    def __init__(self, *args, n: int, **kwargs) -> None:
        super().__init__(*args, **kwargs)
        self.calls: list[str | None] = []
        self._n = n
        self._all_in = asyncio.Event()

    async def refresh_token(self, stale: str | None = None) -> str:
        self.calls.append(stale)
        if len(self.calls) >= self._n:
            self._all_in.set()
        await asyncio.wait_for(self._all_in.wait(), timeout=10)
        return await super().refresh_token(stale)


class TestConcurrentRejections:
    async def test_gathered_requests_reissue_once(self, httpx_mock):
        _stale_then_fresh(httpx_mock)
        async with _GatedAsyncAuth("key", "secret", BASE, n=N) as auth:
            assert await auth.get_valid_token() == "t1"
            async with AsyncBaseClient(
                "key", "secret", is_mock=True, rate_limit=None, token_provider=auth
            ) as client:
                results = await asyncio.gather(
                    *(client.request(PATH, "ka10001") for _ in range(N))
                )
            assert auth.token == "t2"
        assert [r["ok"] for r in results] == [1] * N
        assert auth.calls == ["t1"] * N, "every request passes the token it sent"
        assert _token_requests(httpx_mock) == 2  # the first issue + exactly one reissue
        assert sorted(_bearers(httpx_mock)) == ["Bearer t1"] * N + ["Bearer t2"] * N

    def test_threaded_requests_reissue_once(self, httpx_mock):
        _stale_then_fresh(httpx_mock)
        with _GatedAuth("key", "secret", BASE, n=N) as auth:
            assert auth.get_valid_token() == "t1"
            with BaseClient(
                "key", "secret", is_mock=True, rate_limit=None, token_provider=auth
            ) as client, ThreadPoolExecutor(max_workers=N) as pool:
                results = list(pool.map(lambda _: client.request(PATH, "ka10001"), range(N)))
            assert auth.token == "t2"
        assert [r["ok"] for r in results] == [1] * N
        assert auth.calls == ["t1"] * N
        assert _token_requests(httpx_mock) == 2
        assert sorted(_bearers(httpx_mock)) == ["Bearer t1"] * N + ["Bearer t2"] * N

    def test_http_401_also_passes_the_sent_token(self, httpx_mock):
        httpx_mock.add_response(url=TOKEN_URL, json=_reply("t1"))
        httpx_mock.add_response(url=TOKEN_URL, json=_reply("t2"))
        httpx_mock.add_response(url=API_URL, status_code=401, json={})
        httpx_mock.add_response(url=API_URL, json={"return_code": 0})
        with _GatedAuth("key", "secret", BASE, n=1) as auth:
            with BaseClient(
                "key", "secret", is_mock=True, rate_limit=None, token_provider=auth
            ) as client:
                client.request(PATH, "ka10001")
        assert auth.calls == ["t1"]
        assert _bearers(httpx_mock) == ["Bearer t1", "Bearer t2"]


class TestRefreshWithStale:
    def test_already_replaced_token_is_returned_without_a_request(self, httpx_mock):
        httpx_mock.add_response(url=TOKEN_URL, json=_reply("t1"))
        httpx_mock.add_response(url=TOKEN_URL, json=_reply("t2"))
        with KiwoomAuth("key", "secret", BASE) as auth:
            auth.get_valid_token()
            assert auth.refresh_token(stale="t1") == "t2"
            assert auth.refresh_token(stale="t1") == "t2", "t1 is already replaced"
        assert _token_requests(httpx_mock) == 2

    async def test_async_already_replaced_token_is_returned(self, httpx_mock):
        httpx_mock.add_response(url=TOKEN_URL, json=_reply("t1"))
        httpx_mock.add_response(url=TOKEN_URL, json=_reply("t2"))
        async with AsyncKiwoomAuth("key", "secret", BASE) as auth:
            await auth.get_valid_token()
            assert await auth.refresh_token(stale="t1") == "t2"
            assert await auth.refresh_token(stale="t1") == "t2"
        assert _token_requests(httpx_mock) == 2

    def test_no_stale_still_forces_a_reissue(self, httpx_mock):
        httpx_mock.add_response(url=TOKEN_URL, json=_reply("t1"))
        httpx_mock.add_response(url=TOKEN_URL, json=_reply("t2"))
        with KiwoomAuth("key", "secret", BASE) as auth:
            auth.get_valid_token()
            assert auth.refresh_token() == "t2"
        assert _token_requests(httpx_mock) == 2

    def test_expiring_replacement_is_not_trusted(self, httpx_mock):
        httpx_mock.add_response(url=TOKEN_URL, json=_reply("short", seconds=30))
        httpx_mock.add_response(url=TOKEN_URL, json=_reply("long"))
        with KiwoomAuth("key", "secret", BASE, expiry_margin=60) as auth:
            auth.issue_token()
            assert auth.refresh_token(stale="older") == "long"
        assert _token_requests(httpx_mock) == 2


class TestRefreshWithTokenCache:
    def test_newer_token_from_another_process_is_adopted(self, httpx_mock, tmp_path):
        cache = tmp_path / "t.json"
        httpx_mock.add_response(url=TOKEN_URL, json=_reply("mine"))
        with KiwoomAuth("key", "secret", BASE, token_cache=cache) as auth:
            auth.get_valid_token()
            _seed(cache, "theirs")  # another process reissued meanwhile
            assert auth.refresh_token(stale="mine") == "theirs"
        assert _token_requests(httpx_mock) == 1
        assert _entry(cache)[0] == "theirs"

    def test_rejected_token_in_the_file_is_replaced(self, httpx_mock, tmp_path):
        cache = tmp_path / "t.json"
        httpx_mock.add_response(url=TOKEN_URL, json=_reply("t1"))
        httpx_mock.add_response(url=TOKEN_URL, json=_reply("t2"))
        with KiwoomAuth("key", "secret", BASE, token_cache=cache) as auth:
            auth.get_valid_token()
            assert auth.refresh_token(stale="t1") == "t2"
        assert _entry(cache)[0] == "t2"

    def test_failed_reissue_keeps_another_process_token(self, httpx_mock, tmp_path):
        cache = tmp_path / "t.json"
        httpx_mock.add_response(url=TOKEN_URL, json=_reply("mine"))
        httpx_mock.add_response(url=TOKEN_URL, status_code=503, text="maintenance")
        with KiwoomAuth("key", "secret", BASE, token_cache=cache) as auth:
            auth.get_valid_token()
            _seed(cache, "theirs")
            with pytest.raises(KiwoomAuthError):
                auth.refresh_token()  # forced: no stale given
        assert _entry(cache)[0] == "theirs", "a token this process never held is not deleted"

    def test_failed_reissue_drops_the_rejected_token(self, httpx_mock, tmp_path):
        cache = tmp_path / "t.json"
        httpx_mock.add_response(url=TOKEN_URL, json=_reply("t1"))
        httpx_mock.add_response(url=TOKEN_URL, status_code=503, text="maintenance")
        with KiwoomAuth("key", "secret", BASE, token_cache=cache) as auth:
            auth.get_valid_token()
            with pytest.raises(KiwoomAuthError):
                auth.refresh_token(stale="t1")
        assert _entry(cache) is None

    def test_expiring_token_adopts_a_fresher_cached_one(self, httpx_mock, tmp_path):
        cache = tmp_path / "t.json"
        httpx_mock.add_response(url=TOKEN_URL, json=_reply("old", seconds=30))
        with KiwoomAuth("key", "secret", BASE, expiry_margin=60, token_cache=cache) as auth:
            assert auth.get_valid_token() == "old"
            _seed(cache, "newer")
            assert auth.get_valid_token() == "newer", "no reissue: another process already did"
        assert _token_requests(httpx_mock) == 1

    async def test_async_newer_token_from_another_process_is_adopted(
        self, httpx_mock, tmp_path
    ):
        cache = tmp_path / "t.json"
        httpx_mock.add_response(url=TOKEN_URL, json=_reply("mine"))
        async with AsyncKiwoomAuth("key", "secret", BASE, token_cache=cache) as auth:
            await auth.get_valid_token()
            _seed(cache, "theirs")
            assert await auth.refresh_token(stale="mine") == "theirs"
        assert _token_requests(httpx_mock) == 1


class _PlainProvider:
    """A custom provider with the original no-argument ``refresh_token``."""

    def __init__(self) -> None:
        self.token = "old"
        self.calls = 0

    def get_valid_token(self) -> str:
        return self.token

    def refresh_token(self) -> str:
        self.calls += 1
        self.token = "new"
        return self.token


class _StaleProvider(_PlainProvider):
    def __init__(self) -> None:
        super().__init__()
        self.stale: list[str | None] = []

    def refresh_token(self, stale: str | None = None) -> str:
        self.stale.append(stale)
        return super().refresh_token()


class _AsyncPlainProvider:
    def __init__(self) -> None:
        self.token = "old"
        self.calls = 0

    async def get_valid_token(self) -> str:
        return self.token

    async def refresh_token(self) -> str:
        self.calls += 1
        self.token = "new"
        return self.token


class TestCustomProviders:
    def _rejected_once(self, httpx_mock) -> None:
        httpx_mock.add_response(url=API_URL, json=REJECTED)
        httpx_mock.add_response(url=API_URL, json={"return_code": 0, "ok": 1})

    def test_provider_without_stale_still_works(self, httpx_mock):
        self._rejected_once(httpx_mock)
        provider = _PlainProvider()
        with BaseClient(
            "key", "secret", is_mock=True, rate_limit=None, token_provider=provider
        ) as client:
            assert client.request(PATH, "ka10001")["ok"] == 1
        assert provider.calls == 1
        assert _bearers(httpx_mock) == ["Bearer old", "Bearer new"]

    def test_provider_with_stale_gets_the_sent_token(self, httpx_mock):
        self._rejected_once(httpx_mock)
        provider = _StaleProvider()
        with BaseClient(
            "key", "secret", is_mock=True, rate_limit=None, token_provider=provider
        ) as client:
            client.request(PATH, "ka10001")
        assert provider.stale == ["old"]

    async def test_async_provider_without_stale_still_works(self, httpx_mock):
        self._rejected_once(httpx_mock)
        provider = _AsyncPlainProvider()
        async with AsyncBaseClient(
            "key", "secret", is_mock=True, rate_limit=None, token_provider=provider
        ) as client:
            assert (await client.request(PATH, "ka10001"))["ok"] == 1
        assert provider.calls == 1


class TestOddReplies:
    """#179: odd bodies become library errors instead of bare Python ones."""

    async def test_async_non_json_token_reply_is_an_auth_error(self, httpx_mock):
        httpx_mock.add_response(url=TOKEN_URL, text="<html>maintenance</html>")
        async with AsyncKiwoomAuth("key", "secret", BASE) as auth:
            with pytest.raises(KiwoomAuthError, match="JSON 이 아닌 응답"):
                await auth.issue_token()
            assert auth.token is None

    def test_non_object_token_reply_is_an_auth_error(self, httpx_mock):
        httpx_mock.add_response(url=TOKEN_URL, json=["token"])
        with KiwoomAuth("key", "secret", BASE) as auth:
            with pytest.raises(KiwoomAuthError, match="JSON 객체가 아닌 응답"):
                auth.issue_token()

    def test_non_json_revoke_reply_is_an_auth_error(self, httpx_mock):
        httpx_mock.add_response(url=REVOKE_URL, text="<html>maintenance</html>")
        with KiwoomAuth("key", "secret", BASE) as auth:
            with pytest.raises(KiwoomAuthError, match="토큰 폐기 실패"):
                auth.revoke_token("t")

    @pytest.mark.parametrize("body", [[{"return_code": 0}], "text", 7])
    async def test_async_non_object_body_is_an_api_error(self, httpx_mock, body):
        httpx_mock.add_response(url=API_URL, json=body)
        async with AsyncBaseClient("key", "secret", is_mock=True, rate_limit=None) as client:
            client.access_token = "t"
            with pytest.raises(KiwoomAPIError, match="JSON 객체가 아닌 응답") as info:
                await client.request(PATH, "ka10001")
        assert info.value.code == -1


def test_a_refused_token_is_not_read_back_from_the_cache_file(httpx_mock, tmp_path):
    """Memory holds another, expired token while the file still has the refused one."""
    httpx_mock.add_response(url=TOKEN_URL, json=_reply("new"))
    with KiwoomAuth("key", "secret", BASE, token_cache=tmp_path / "t.json") as auth:
        auth._store(_reply("refused"))
        auth._token, auth._expires_at = "other", time.time() - 1
        assert auth.refresh_token(stale="refused") == "new"
