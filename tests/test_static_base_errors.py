"""Error paths of BaseClient / AsyncBaseClient.request() and request_all()
beyond test_base / test_errors / test_token_refresh: HTTP 5xx, transport
errors and timeouts, odd response bodies, retry backoff, page limits.

Every client is is_mock=True with a manual token and rate_limit=None; all HTTP
is answered by pytest-httpx.
"""

from __future__ import annotations

import json
import types

import httpx
import pytest

from kiwoom_client import base as base_module
from kiwoom_client.base import AsyncBaseClient, BaseClient, KiwoomAPIError
from kiwoom_client.errors import KiwoomError

URL = "https://mockapi.kiwoom.com/api/dostk/stkinfo"
PATH = "/api/dostk/stkinfo"


def _client(**kwargs) -> BaseClient:
    kwargs.setdefault("retry_backoff", 0)
    client = BaseClient("k", "s", is_mock=True, rate_limit=None, **kwargs)
    client.access_token = "t"
    return client


class _Provider:
    def __init__(self) -> None:
        self.refresh_calls = 0

    def get_valid_token(self) -> str:
        return "tok"

    def refresh_token(self) -> str:
        self.refresh_calls += 1
        return "tok"


class TestServerErrors:
    @pytest.mark.parametrize("status", [500, 502, 503, 504])
    def test_5xx_raises_http_status_error_without_retry(self, httpx_mock, status):
        httpx_mock.add_response(url=URL, status_code=status, json={"return_code": 0})
        with _client(max_retries=3) as client:
            with pytest.raises(httpx.HTTPStatusError) as info:
                client.request(PATH, "ka10001")
        assert info.value.response.status_code == status
        assert len(httpx_mock.get_requests()) == 1

    def test_5xx_after_429_is_not_retried_further(self, httpx_mock):
        httpx_mock.add_response(url=URL, status_code=429)
        httpx_mock.add_response(url=URL, status_code=500)
        with _client(max_retries=3) as client:
            with pytest.raises(httpx.HTTPStatusError):
                client.request(PATH, "ka10001")
        assert len(httpx_mock.get_requests()) == 2

    def test_401_with_provider_but_no_retries_left(self, httpx_mock):
        httpx_mock.add_response(url=URL, status_code=401)
        provider = _Provider()
        with BaseClient("k", "s", is_mock=True, rate_limit=None, max_retries=0,
                        token_provider=provider) as client:
            with pytest.raises(httpx.HTTPStatusError):
                client.request(PATH, "ka10001")
        assert provider.refresh_calls == 0


class TestTransportErrors:
    @pytest.mark.parametrize(
        "exc",
        [httpx.ReadTimeout("read timed out"), httpx.ConnectTimeout("connect timed out"),
         httpx.ConnectError("connection refused"), httpx.RemoteProtocolError("eof")],
    )
    def test_propagates_unchanged_and_is_not_retried(self, httpx_mock, exc):
        httpx_mock.add_exception(exc, url=URL)
        with _client(max_retries=3) as client:
            with pytest.raises(type(exc)):
                client.request(PATH, "ka10001")
        assert len(httpx_mock.get_requests()) == 1

    def test_timeout_is_not_a_kiwoom_error(self, httpx_mock):
        httpx_mock.add_exception(httpx.ReadTimeout("slow"), url=URL)
        with _client() as client:
            with pytest.raises(httpx.TimeoutException) as info:
                client.request(PATH, "ka10001")
        assert not isinstance(info.value, KiwoomError)

    def test_timeout_mid_pagination_aborts_request_all(self, httpx_mock):
        httpx_mock.add_response(
            url=URL, headers={"cont-yn": "Y", "next-key": "p2"},
            json={"return_code": 0, "list": [{"n": 1}]},
        )
        httpx_mock.add_exception(httpx.ReadTimeout("slow"), url=URL)
        with _client() as client:
            with pytest.raises(httpx.ReadTimeout):
                client.request_all(PATH, "ka10099", data_key="list")


class TestOddBodies:
    def test_non_json_200_raises_value_error(self, httpx_mock):
        httpx_mock.add_response(url=URL, text="<html>busy</html>")
        with _client() as client:
            with pytest.raises(ValueError):  # json.JSONDecodeError
                client.request(PATH, "ka10001")

    def test_empty_200_body_raises_value_error(self, httpx_mock):
        httpx_mock.add_response(url=URL, content=b"")
        with _client() as client:
            with pytest.raises(ValueError):
                client.request(PATH, "ka10001")

    def test_non_object_json_body_is_a_kiwoom_error(self, httpx_mock):
        httpx_mock.add_response(url=URL, json=[{"return_code": 0}])
        with _client() as client:
            with pytest.raises(KiwoomError):
                client.request(PATH, "ka10001")

    def test_missing_return_code_is_success_with_paging_defaults(self, httpx_mock):
        httpx_mock.add_response(url=URL, json={"stk_nm": "삼성전자"})
        with _client() as client:
            data = client.request(PATH, "ka10001")
        assert data == {"stk_nm": "삼성전자", "cont-yn": "N", "next-key": ""}

    def test_body_paging_fields_win_over_headers(self, httpx_mock):
        httpx_mock.add_response(
            url=URL, headers={"cont-yn": "N", "next-key": ""},
            json={"return_code": 0, "cont-yn": "Y", "next-key": "body"},
        )
        with _client() as client:
            data = client.request(PATH, "ka10001")
        assert (data["cont-yn"], data["next-key"]) == ("Y", "body")

    def test_missing_return_msg(self, httpx_mock):
        httpx_mock.add_response(url=URL, json={"return_code": 7})
        with _client() as client:
            with pytest.raises(KiwoomAPIError) as info:
                client.request(PATH, "ka10001")
        assert info.value.message == "Unknown error"
        assert str(info.value) == "[7] Unknown error"

    def test_none_body_is_sent_as_empty_object(self, httpx_mock):
        httpx_mock.add_response(url=URL, json={"return_code": 0})
        with _client() as client:
            client.request(PATH, "ka10001", None)
        assert json.loads(httpx_mock.get_requests()[0].content) == {}


class TestRetryBackoff:
    def test_429_backoff_grows_linearly_then_raises(self, httpx_mock, monkeypatch):
        sleeps: list[float] = []
        monkeypatch.setattr(base_module, "time", types.SimpleNamespace(sleep=sleeps.append))
        for _ in range(3):
            httpx_mock.add_response(url=URL, status_code=429)
        with _client(max_retries=2, retry_backoff=1.5) as client:
            with pytest.raises(httpx.HTTPStatusError):
                client.request(PATH, "ka10001")
        assert sleeps == [1.5, 3.0]
        assert len(httpx_mock.get_requests()) == 3

    def test_zero_retries_means_one_attempt(self, httpx_mock):
        httpx_mock.add_response(url=URL, json={"return_code": 5, "return_msg": "초과"})
        with _client(max_retries=0) as client:
            with pytest.raises(KiwoomAPIError):
                client.request(PATH, "ka10001")
        assert len(httpx_mock.get_requests()) == 1


class TestRequestAllLimits:
    def test_max_pages_caps_an_endless_continuation(self, httpx_mock):
        httpx_mock.add_response(
            url=URL, headers={"cont-yn": "Y", "next-key": "k"},
            json={"return_code": 0, "list": [{"n": 1}]}, is_reusable=True,
        )
        with _client() as client:
            items = client.request_all(PATH, "ka10099", data_key="list", max_pages=3)
        reqs = httpx_mock.get_requests()
        assert len(reqs) == 3
        assert len(items) == 3
        assert reqs[0].headers["cont-yn"] == "N"
        assert (reqs[1].headers["cont-yn"], reqs[1].headers["next-key"]) == ("Y", "k")

    def test_zero_max_pages_makes_no_request(self, httpx_mock):
        with _client() as client:
            assert client.request_all(PATH, "ka10099", max_pages=0) == []
        assert httpx_mock.get_requests() == []

    def test_continuation_without_next_key_stops(self, httpx_mock):
        httpx_mock.add_response(
            url=URL, headers={"cont-yn": "Y", "next-key": ""},
            json={"return_code": 0, "list": [{"n": 1}]},
        )
        with _client() as client:
            assert client.request_all(PATH, "ka10099", data_key="list") == [{"n": 1}]

    def test_missing_data_key_adds_nothing(self, httpx_mock):
        # Before #180 the whole page dict was appended as if it were a row.
        httpx_mock.add_response(url=URL, json={"return_code": 0, "other": [1]})
        with _client() as client:
            assert client.request_all(PATH, "ka10099", data_key="list") == []

    def test_non_list_data_key_value_adds_nothing(self, httpx_mock):
        httpx_mock.add_response(url=URL, json={"return_code": 0, "list": {"n": 1}})
        with _client() as client:
            assert client.request_all(PATH, "ka10099", data_key="list") == []

    def test_error_on_second_page_raises(self, httpx_mock):
        httpx_mock.add_response(
            url=URL, headers={"cont-yn": "Y", "next-key": "k"},
            json={"return_code": 0, "list": [{"n": 1}]},
        )
        httpx_mock.add_response(url=URL, json={"return_code": 1, "return_msg": "[1999:x]"})
        with _client() as client:
            with pytest.raises(KiwoomAPIError):
                client.request_all(PATH, "ka10099", data_key="list")


class TestAsyncErrorPaths:
    async def test_5xx(self, httpx_mock):
        httpx_mock.add_response(url=URL, status_code=503)
        async with AsyncBaseClient("k", "s", is_mock=True, rate_limit=None) as client:
            client.access_token = "t"
            with pytest.raises(httpx.HTTPStatusError):
                await client.request(PATH, "ka10001")
        assert len(httpx_mock.get_requests()) == 1

    async def test_timeout_propagates(self, httpx_mock):
        httpx_mock.add_exception(httpx.ReadTimeout("slow"), url=URL)
        async with AsyncBaseClient("k", "s", is_mock=True, rate_limit=None) as client:
            client.access_token = "t"
            with pytest.raises(httpx.ReadTimeout):
                await client.request(PATH, "ka10001")

    async def test_non_json_body(self, httpx_mock):
        httpx_mock.add_response(url=URL, text="not json")
        async with AsyncBaseClient("k", "s", is_mock=True, rate_limit=None) as client:
            client.access_token = "t"
            with pytest.raises(ValueError):
                await client.request(PATH, "ka10001")

    async def test_max_pages_cap(self, httpx_mock):
        httpx_mock.add_response(
            url=URL, headers={"cont-yn": "Y", "next-key": "k"},
            json={"return_code": 0, "list": [{"n": 1}]}, is_reusable=True,
        )
        async with AsyncBaseClient("k", "s", is_mock=True, rate_limit=None) as client:
            client.access_token = "t"
            items = await client.request_all(PATH, "ka10099", data_key="list", max_pages=2)
        assert len(items) == 2
        assert len(httpx_mock.get_requests()) == 2


class _AsyncProvider:
    def __init__(self) -> None:
        self.refresh_calls = 0

    async def get_valid_token(self) -> str:
        return "tok"

    async def refresh_token(self) -> str:
        self.refresh_calls += 1
        return "tok"


class TestRetrySequence:
    """One request through every retry branch — the same trace from both clients."""

    #: 429 -> back off, return_code 5 -> back off, 401 -> reissue, 401 again -> raise.
    TRACE = (
        "ka10001 /api/dostk/stkinfo -> HTTP 429 (attempt 1)",
        "ka10001 rate-limited (HTTP 429), retrying in 1.5s",
        "ka10001 /api/dostk/stkinfo -> HTTP 200 (attempt 2)",
        "ka10001 rate-limited (return_code 5), retrying in 3.0s",
        "ka10001 /api/dostk/stkinfo -> HTTP 401 (attempt 3)",
        "ka10001 token rejected (HTTP 401), reissuing",
        "ka10001 /api/dostk/stkinfo -> HTTP 401 (attempt 4)",
    )

    @staticmethod
    def _replies(httpx_mock) -> None:
        httpx_mock.add_response(url=URL, status_code=429)
        httpx_mock.add_response(url=URL, json={"return_code": 5, "return_msg": "초과"})
        httpx_mock.add_response(url=URL, status_code=401)
        httpx_mock.add_response(url=URL, status_code=401)

    @staticmethod
    def _trace(caplog) -> tuple[str, ...]:
        return tuple(r.getMessage() for r in caplog.records if r.name == "kiwoom_client.base")

    def test_sync(self, httpx_mock, monkeypatch, caplog):
        sleeps: list[float] = []
        monkeypatch.setattr(base_module, "time", types.SimpleNamespace(sleep=sleeps.append))
        self._replies(httpx_mock)
        provider = _Provider()
        with caplog.at_level("DEBUG", logger="kiwoom_client.base"):
            with BaseClient("k", "s", is_mock=True, rate_limit=None, max_retries=5,
                            retry_backoff=1.5, token_provider=provider) as client:
                with pytest.raises(httpx.HTTPStatusError) as info:
                    client.request(PATH, "ka10001")
        assert info.value.response.status_code == 401
        assert sleeps == [1.5, 3.0]
        assert provider.refresh_calls == 1
        assert len(httpx_mock.get_requests()) == 4
        assert self._trace(caplog) == self.TRACE

    async def test_async(self, httpx_mock, monkeypatch, caplog):
        sleeps: list[float] = []

        async def sleep(delay: float) -> None:
            sleeps.append(delay)

        monkeypatch.setattr(base_module, "asyncio", types.SimpleNamespace(sleep=sleep))
        self._replies(httpx_mock)
        provider = _AsyncProvider()
        with caplog.at_level("DEBUG", logger="kiwoom_client.base"):
            async with AsyncBaseClient("k", "s", is_mock=True, rate_limit=None, max_retries=5,
                                       retry_backoff=1.5, token_provider=provider) as client:
                with pytest.raises(httpx.HTTPStatusError) as info:
                    await client.request(PATH, "ka10001")
        assert info.value.response.status_code == 401
        assert sleeps == [1.5, 3.0]
        assert provider.refresh_calls == 1
        assert len(httpx_mock.get_requests()) == 4
        assert self._trace(caplog) == self.TRACE

    async def test_async_return_code_3_reissues_once_then_raises(self, httpx_mock):
        for _ in range(2):
            httpx_mock.add_response(url=URL, json={"return_code": 3, "return_msg": "인증 실패"})
        provider = _AsyncProvider()
        async with AsyncBaseClient("k", "s", is_mock=True, rate_limit=None, retry_backoff=0,
                                   token_provider=provider) as client:
            with pytest.raises(KiwoomAPIError) as info:
                await client.request(PATH, "ka10001")
        assert info.value.code == 3
        assert provider.refresh_calls == 1
        assert len(httpx_mock.get_requests()) == 2

    async def test_async_return_code_5_raises_when_retries_run_out(self, httpx_mock):
        for _ in range(3):
            httpx_mock.add_response(url=URL, json={"return_code": 5, "return_msg": "초과"})
        async with AsyncBaseClient("k", "s", is_mock=True, rate_limit=None, max_retries=2,
                                   retry_backoff=0) as client:
            client.access_token = "t"
            with pytest.raises(KiwoomAPIError) as info:
                await client.request(PATH, "ka10001")
        assert info.value.code == 5
        assert len(httpx_mock.get_requests()) == 3
