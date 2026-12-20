"""request_all (#180): empty last pages, the max_pages cut-off, and the public
facade method that goes through validate_params.

Every client is is_mock=True with rate_limit=None; all HTTP is answered by
pytest-httpx, so nothing reaches a Kiwoom server.
"""

from __future__ import annotations

import logging
import warnings

import pytest

from kiwoom_client import AsyncKiwoomAPI, KiwoomAPI
from kiwoom_client.base import AsyncBaseClient, BaseClient
from kiwoom_client.errors import KiwoomError, KiwoomParamError, KiwoomParamWarning

TOKEN_URL = "https://mockapi.kiwoom.com/oauth2/token"
TOKEN = {"token": "t", "token_type": "Bearer", "expires_in": 86400}
CHART_PATH = "/api/dostk/chart"
CHART_URL = "https://mockapi.kiwoom.com" + CHART_PATH
KEY = "stk_dt_pole_chart_qry"
FIELDS = {"stk_cd": "005930", "base_dt": "20260326", "upd_stkpc_tp": "1"}
MORE = {"cont-yn": "Y", "next-key": "k"}
EMPTY_PAGE = {"return_code": 0, "return_msg": "조회된 데이터가 없습니다"}


def _page(*days: str) -> dict:
    return {"return_code": 0, "return_msg": "OK", KEY: [{"dt": d} for d in days]}


def _client() -> BaseClient:
    client = BaseClient("k", "s", is_mock=True, rate_limit=None, retry_backoff=0)
    client.access_token = "t"
    return client


def _warnings(caplog: pytest.LogCaptureFixture) -> list[logging.LogRecord]:
    return [
        r for r in caplog.records
        if r.levelno == logging.WARNING and r.name.startswith("kiwoom_client")
    ]


class TestPageAccumulation:
    def test_empty_last_page_adds_no_row(self, httpx_mock):
        httpx_mock.add_response(url=CHART_URL, headers=MORE, json=_page("20260326", "20260325"))
        httpx_mock.add_response(url=CHART_URL, json=EMPTY_PAGE)
        with _client() as client:
            rows = client.request_all(CHART_PATH, "ka10081", FIELDS, data_key=KEY)
        assert rows == [{"dt": "20260326"}, {"dt": "20260325"}]
        assert all("return_code" not in r for r in rows)

    def test_non_list_value_adds_no_row(self, httpx_mock):
        httpx_mock.add_response(url=CHART_URL, headers=MORE, json=_page("20260326"))
        httpx_mock.add_response(url=CHART_URL, json={"return_code": 0, KEY: None})
        with _client() as client:
            rows = client.request_all(CHART_PATH, "ka10081", FIELDS, data_key=KEY)
        assert rows == [{"dt": "20260326"}]

    def test_without_data_key_each_page_is_one_item(self, httpx_mock):
        # Unchanged: no data_key still means "give me the page dicts".
        httpx_mock.add_response(url=CHART_URL, headers=MORE, json=_page("20260326"))
        httpx_mock.add_response(url=CHART_URL, json=EMPTY_PAGE)
        with _client() as client:
            pages = client.request_all(CHART_PATH, "ka10081", FIELDS)
        assert len(pages) == 2
        assert pages[0][KEY] == [{"dt": "20260326"}]
        assert pages[1]["return_msg"] == EMPTY_PAGE["return_msg"]

    async def test_async_empty_last_page_adds_no_row(self, httpx_mock):
        httpx_mock.add_response(url=CHART_URL, headers=MORE, json=_page("20260326"))
        httpx_mock.add_response(url=CHART_URL, json=EMPTY_PAGE)
        async with AsyncBaseClient("k", "s", is_mock=True, rate_limit=None) as client:
            client.access_token = "t"
            rows = await client.request_all(CHART_PATH, "ka10081", FIELDS, data_key=KEY)
        assert rows == [{"dt": "20260326"}]


class TestMaxPages:
    def test_cut_off_logs_a_warning(self, httpx_mock, caplog):
        httpx_mock.add_response(
            url=CHART_URL, headers=MORE, json=_page("20260326"), is_reusable=True
        )
        with caplog.at_level(logging.WARNING, logger="kiwoom_client"):
            with _client() as client:
                rows = client.request_all(CHART_PATH, "ka10081", FIELDS, data_key=KEY, max_pages=2)
        assert len(rows) == 2
        assert len(httpx_mock.get_requests()) == 2
        [record] = _warnings(caplog)
        assert "ka10081" in record.getMessage()
        assert "max_pages=2" in record.getMessage()

    def test_cut_off_message_counts_rows_or_whole_pages(self, httpx_mock, caplog):
        httpx_mock.add_response(
            url=CHART_URL, headers=MORE, json=_page("20260326", "20260325"), is_reusable=True
        )
        with caplog.at_level(logging.WARNING, logger="kiwoom_client"):
            with _client() as client:
                client.request_all(CHART_PATH, "ka10081", FIELDS, data_key=KEY, max_pages=2)
                client.request_all(CHART_PATH, "ka10081", FIELDS, max_pages=3)
        assert [r.getMessage() for r in _warnings(caplog)] == [
            "request_all(ka10081): stopped at max_pages=2 with more pages left "
            "(4 rows so far); raise max_pages to fetch the rest",
            "request_all(ka10081): stopped at max_pages=3 with more pages left "
            "(3 rows so far); raise max_pages to fetch the rest",
        ]

    async def test_async_cut_off_message_is_the_sync_one(self, httpx_mock, caplog):
        httpx_mock.add_response(
            url=CHART_URL, headers=MORE, json=_page("20260326", "20260325"), is_reusable=True
        )
        with caplog.at_level(logging.WARNING, logger="kiwoom_client"):
            async with AsyncBaseClient("k", "s", is_mock=True, rate_limit=None) as client:
                client.access_token = "t"
                pages = await client.request_all(CHART_PATH, "ka10081", FIELDS, max_pages=2)
        assert [page[KEY] for page in pages] == [[{"dt": "20260326"}, {"dt": "20260325"}]] * 2
        assert [r.getMessage() for r in _warnings(caplog)] == [
            "request_all(ka10081): stopped at max_pages=2 with more pages left "
            "(2 rows so far); raise max_pages to fetch the rest",
        ]

    def test_last_page_at_the_limit_does_not_warn(self, httpx_mock, caplog):
        httpx_mock.add_response(url=CHART_URL, headers=MORE, json=_page("20260326"))
        httpx_mock.add_response(url=CHART_URL, json=_page("20260325"))
        with caplog.at_level(logging.WARNING, logger="kiwoom_client"):
            with _client() as client:
                rows = client.request_all(CHART_PATH, "ka10081", FIELDS, data_key=KEY, max_pages=2)
        assert len(rows) == 2
        assert _warnings(caplog) == []

    def test_zero_max_pages_does_not_warn(self, httpx_mock, caplog):
        with caplog.at_level(logging.WARNING, logger="kiwoom_client"):
            with _client() as client:
                assert client.request_all(CHART_PATH, "ka10081", FIELDS, max_pages=0) == []
        assert _warnings(caplog) == []

    def test_strict_raises_instead(self, httpx_mock, caplog):
        httpx_mock.add_response(
            url=CHART_URL, headers=MORE, json=_page("20260326"), is_reusable=True
        )
        with caplog.at_level(logging.WARNING, logger="kiwoom_client"):
            with _client() as client:
                with pytest.raises(KiwoomError, match="max_pages=2"):
                    client.request_all(
                        CHART_PATH, "ka10081", FIELDS, data_key=KEY, max_pages=2, strict=True
                    )
        assert len(httpx_mock.get_requests()) == 2
        assert _warnings(caplog) == []

    async def test_async_cut_off_logs_a_warning(self, httpx_mock, caplog):
        httpx_mock.add_response(
            url=CHART_URL, headers=MORE, json=_page("20260326"), is_reusable=True
        )
        with caplog.at_level(logging.WARNING, logger="kiwoom_client"):
            async with AsyncBaseClient("k", "s", is_mock=True, rate_limit=None) as client:
                client.access_token = "t"
                rows = await client.request_all(
                    CHART_PATH, "ka10081", FIELDS, data_key=KEY, max_pages=3
                )
        assert len(rows) == 3
        [record] = _warnings(caplog)
        assert "max_pages=3" in record.getMessage()

    async def test_async_strict_raises(self, httpx_mock):
        httpx_mock.add_response(
            url=CHART_URL, headers=MORE, json=_page("20260326"), is_reusable=True
        )
        async with AsyncBaseClient("k", "s", is_mock=True, rate_limit=None) as client:
            client.access_token = "t"
            with pytest.raises(KiwoomError, match="max_pages=1"):
                await client.request_all(
                    CHART_PATH, "ka10081", FIELDS, data_key=KEY, max_pages=1, strict=True
                )


class TestFacade:
    def test_sync_request_all_follows_pages(self, httpx_mock):
        httpx_mock.add_response(url=TOKEN_URL, json=TOKEN)
        httpx_mock.add_response(url=CHART_URL, headers=MORE, json=_page("20260326", "20260325"))
        httpx_mock.add_response(url=CHART_URL, json=_page("20260324"))
        with KiwoomAPI("k", "s", is_mock=True, rate_limit=None) as api:
            rows = api.request_all(CHART_PATH, "ka10081", FIELDS, data_key=KEY)
        assert [r["dt"] for r in rows] == ["20260326", "20260325", "20260324"]
        reqs = httpx_mock.get_requests(url=CHART_URL)
        assert [r.headers["cont-yn"] for r in reqs] == ["N", "Y"]
        assert reqs[1].headers["next-key"] == "k"
        assert reqs[0].headers["api-id"] == "ka10081"

    async def test_async_request_all_follows_pages(self, httpx_mock):
        httpx_mock.add_response(url=TOKEN_URL, json=TOKEN)
        httpx_mock.add_response(url=CHART_URL, headers=MORE, json=_page("20260326"))
        httpx_mock.add_response(url=CHART_URL, json=_page("20260325"))
        async with AsyncKiwoomAPI("k", "s", is_mock=True, rate_limit=None) as api:
            rows = await api.request_all(CHART_PATH, "ka10081", FIELDS, data_key=KEY)
        assert [r["dt"] for r in rows] == ["20260326", "20260325"]
        assert len(httpx_mock.get_requests(url=CHART_URL)) == 2

    def test_facade_passes_max_pages_and_strict(self, httpx_mock):
        httpx_mock.add_response(url=TOKEN_URL, json=TOKEN)
        httpx_mock.add_response(
            url=CHART_URL, headers=MORE, json=_page("20260326"), is_reusable=True
        )
        with KiwoomAPI("k", "s", is_mock=True, rate_limit=None) as api:
            with pytest.raises(KiwoomError, match="max_pages=1"):
                api.request_all(CHART_PATH, "ka10081", FIELDS, data_key=KEY, max_pages=1,
                                strict=True)
        assert len(httpx_mock.get_requests(url=CHART_URL)) == 1


class TestFacadeValidation:
    def test_error_mode_applies_and_sends_nothing(self, httpx_mock):
        with KiwoomAPI("k", "s", is_mock=True, validate_params="error") as api:
            with pytest.raises(KiwoomParamError) as exc_info:
                api.request_all(CHART_PATH, "ka10081", {"stk_code": "005930"}, data_key=KEY)
        assert exc_info.value.api_id == "ka10081"
        assert httpx_mock.get_requests() == []  # 토큰 발급도, 본 요청도 나가지 않았다

    async def test_async_error_mode_applies_and_sends_nothing(self, httpx_mock):
        async with AsyncKiwoomAPI("k", "s", is_mock=True, validate_params="error") as api:
            with pytest.raises(KiwoomParamError):
                await api.request_all(CHART_PATH, "ka10081", {"stk_code": "005930"}, data_key=KEY)
        assert httpx_mock.get_requests() == []

    def test_valid_body_passes_error_mode(self, httpx_mock):
        httpx_mock.add_response(url=TOKEN_URL, json=TOKEN)
        httpx_mock.add_response(url=CHART_URL, json=_page("20260326"))
        with KiwoomAPI("k", "s", is_mock=True, rate_limit=None, validate_params="error") as api:
            assert api.request_all(CHART_PATH, "ka10081", FIELDS, data_key=KEY) == [
                {"dt": "20260326"}
            ]

    def test_warn_mode_warns_once_and_fetches_every_page(self, httpx_mock):
        httpx_mock.add_response(url=TOKEN_URL, json=TOKEN)
        httpx_mock.add_response(url=CHART_URL, headers=MORE, json=_page("20260326"))
        httpx_mock.add_response(url=CHART_URL, json=_page("20260325"))
        with KiwoomAPI("k", "s", is_mock=True, rate_limit=None, validate_params="warn") as api:
            with warnings.catch_warnings(record=True) as caught:
                warnings.simplefilter("always")
                rows = api.request_all(CHART_PATH, "ka10081", {"stk_cd": "005930"}, data_key=KEY)
        assert len(rows) == 2
        param_warnings = [w for w in caught if issubclass(w.category, KiwoomParamWarning)]
        assert len(param_warnings) == 1
        assert "ka10081" in str(param_warnings[0].message)
        # stacklevel points at the caller of api.request_all, not library code.
        assert param_warnings[0].filename == __file__

    def test_low_level_client_still_skips_validation(self, httpx_mock):
        # api._base_client is the raw client; only the facade/_client path validates.
        httpx_mock.add_response(url=TOKEN_URL, json=TOKEN)
        httpx_mock.add_response(url=CHART_URL, json=_page("20260326"))
        with KiwoomAPI("k", "s", is_mock=True, rate_limit=None, validate_params="error") as api:
            rows = api._base_client.request_all(
                CHART_PATH, "ka10081", {"stk_code": "005930"}, data_key=KEY
            )
        assert rows == [{"dt": "20260326"}]

    def test_module_method_warning_still_points_at_the_caller(self, httpx_mock):
        # _check() moved the warn call one frame deeper; stacklevel moved with it.
        httpx_mock.add_response(url=TOKEN_URL, json=TOKEN)
        httpx_mock.add_response(url="https://mockapi.kiwoom.com/api/dostk/stkinfo",
                                json={"return_code": 0, "return_msg": "OK"})
        with KiwoomAPI("k", "s", is_mock=True, rate_limit=None, validate_params="warn") as api:
            with warnings.catch_warnings(record=True) as caught:
                warnings.simplefilter("always")
                api.stock_info.basic_stock_info(stk_code="005930")
        [w] = [w for w in caught if issubclass(w.category, KiwoomParamWarning)]
        assert w.filename == __file__
