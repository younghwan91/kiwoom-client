"""api.paginate / api.paginate_rows (#193): lazy continuation over an endpoint method.

Every client is is_mock=True with rate_limit=None; all HTTP is answered by
pytest-httpx, so nothing reaches a Kiwoom server.
"""

from __future__ import annotations

import logging
import re

import pytest

from kiwoom_client import (
    AsyncKiwoomAPI,
    KiwoomAPI,
    _paginate,
    extract_records,
    to_dataframe,
    to_ohlcv,
)
from kiwoom_client.errors import KiwoomError, KiwoomParamError
from kiwoom_client.typed import TypedKiwoomAPI

TOKEN_URL = "https://mockapi.kiwoom.com/oauth2/token"
TOKEN = {"token": "t", "token_type": "Bearer", "expires_in": 86400}
CHART_URL = "https://mockapi.kiwoom.com/api/dostk/chart"
US_CHART_URL = "https://mockapi.kiwoom.com/api/us/chart"
KEY = "stk_dt_pole_chart_qry"
FIELDS = {"stk_cd": "005930", "base_dt": "20260326", "upd_stkpc_tp": "1"}
MORE = {"cont-yn": "Y", "next-key": "k"}
EMPTY_PAGE = {"return_code": 0, "return_msg": "조회된 데이터가 없습니다"}


def _bar(day: str, close: str = "70000") -> dict:
    return {
        "dt": day,
        "open_pric": close,
        "high_pric": close,
        "low_pric": close,
        "cur_prc": close,
        "trde_qty": "100",
    }


def _page(*days: str, key: str = KEY) -> dict:
    return {"return_code": 0, "return_msg": "OK", key: [_bar(d) for d in days]}


def _api() -> KiwoomAPI:
    return KiwoomAPI("k", "s", is_mock=True, rate_limit=None)


def _warnings(caplog: pytest.LogCaptureFixture) -> list[logging.LogRecord]:
    return [
        r
        for r in caplog.records
        if r.levelno == logging.WARNING and r.name.startswith("kiwoom_client")
    ]


class TestPaginate:
    def test_pages_follow_continuation(self, httpx_mock):
        httpx_mock.add_response(url=TOKEN_URL, json=TOKEN)
        httpx_mock.add_response(url=CHART_URL, headers=MORE, json=_page("20260326", "20260325"))
        httpx_mock.add_response(
            url=CHART_URL, headers={"cont-yn": "Y", "next-key": "k2"}, json=_page("20260324")
        )
        httpx_mock.add_response(url=CHART_URL, json=_page("20260323"))
        with _api() as api:
            pages = list(api.paginate(api.chart.stock_daily_chart, **FIELDS))
        assert [len(p[KEY]) for p in pages] == [2, 1, 1]
        reqs = httpx_mock.get_requests(url=CHART_URL)
        assert [r.headers["cont-yn"] for r in reqs] == ["N", "Y", "Y"]
        assert [r.headers["next-key"] for r in reqs] == ["", "k", "k2"]
        assert all(r.headers["api-id"] == "ka10081" for r in reqs)
        assert all(r.read() == reqs[0].read() for r in reqs)  # same fields on every page

    def test_lazy_nothing_sent_until_iterated_and_break_stops(self, httpx_mock):
        httpx_mock.add_response(url=TOKEN_URL, json=TOKEN)
        httpx_mock.add_response(url=CHART_URL, headers=MORE, json=_page("20260326"))
        with _api() as api:
            pages = api.paginate(api.chart.stock_daily_chart, **FIELDS)
            assert httpx_mock.get_requests() == []
            for _page_resp in pages:
                break  # 첫 쪽에서 멈추면 둘째 쪽은 요청하지 않는다
        assert len(httpx_mock.get_requests(url=CHART_URL)) == 1

    def test_max_pages_stops_and_warns(self, httpx_mock, caplog):
        httpx_mock.add_response(url=TOKEN_URL, json=TOKEN)
        httpx_mock.add_response(
            url=CHART_URL, headers=MORE, json=_page("20260326"), is_reusable=True
        )
        with caplog.at_level(logging.WARNING, logger="kiwoom_client"), _api() as api:
            pages = list(api.paginate(api.chart.stock_daily_chart, max_pages=3, **FIELDS))
        assert len(pages) == 3
        assert len(httpx_mock.get_requests(url=CHART_URL)) == 3
        [record] = _warnings(caplog)
        assert "paginate(ka10081)" in record.getMessage()
        assert "max_pages=3" in record.getMessage()

    def test_last_page_at_the_limit_does_not_warn(self, httpx_mock, caplog):
        httpx_mock.add_response(url=TOKEN_URL, json=TOKEN)
        httpx_mock.add_response(url=CHART_URL, headers=MORE, json=_page("20260326"))
        httpx_mock.add_response(url=CHART_URL, json=_page("20260325"))
        with caplog.at_level(logging.WARNING, logger="kiwoom_client"), _api() as api:
            pages = list(api.paginate(api.chart.stock_daily_chart, max_pages=2, **FIELDS))
        assert len(pages) == 2
        assert _warnings(caplog) == []

    def test_strict_raises(self, httpx_mock):
        httpx_mock.add_response(url=TOKEN_URL, json=TOKEN)
        httpx_mock.add_response(
            url=CHART_URL, headers=MORE, json=_page("20260326"), is_reusable=True
        )
        with _api() as api, pytest.raises(KiwoomError, match="max_pages=1"):
            list(api.paginate(api.chart.stock_daily_chart, max_pages=1, strict=True, **FIELDS))

    def test_continuation_fields_are_rejected(self, httpx_mock):
        with _api() as api, pytest.raises(TypeError, match="next_key"):
            api.paginate(api.chart.stock_daily_chart, next_key="x", **FIELDS)
        assert httpx_mock.get_requests() == []

    def test_async_method_on_sync_paginate_is_a_clear_error(self, httpx_mock):
        async_api = AsyncKiwoomAPI("k", "s", is_mock=True, rate_limit=None)
        with _api() as api, pytest.raises(TypeError, match="async for"):
            next(iter(api.paginate(async_api.chart.stock_daily_chart, **FIELDS)))
        assert httpx_mock.get_requests() == []

    def test_validate_params_still_applies(self, httpx_mock):
        with KiwoomAPI("k", "s", is_mock=True, validate_params="error") as api:
            with pytest.raises(KiwoomParamError):
                list(api.paginate(api.chart.stock_daily_chart, stk_code="005930"))
        assert httpx_mock.get_requests() == []


class TestPaginateRows:
    def test_rows_from_catalog_key(self, httpx_mock):
        httpx_mock.add_response(url=TOKEN_URL, json=TOKEN)
        httpx_mock.add_response(url=CHART_URL, headers=MORE, json=_page("20260326", "20260325"))
        httpx_mock.add_response(url=CHART_URL, json=_page("20260324"))
        with _api() as api:
            rows = list(api.paginate_rows(api.chart.stock_daily_chart, **FIELDS))
        assert [r["dt"] for r in rows] == ["20260326", "20260325", "20260324"]

    def test_empty_last_page_adds_nothing(self, httpx_mock):
        httpx_mock.add_response(url=TOKEN_URL, json=TOKEN)
        httpx_mock.add_response(url=CHART_URL, headers=MORE, json=_page("20260326"))
        httpx_mock.add_response(url=CHART_URL, json=EMPTY_PAGE)
        with _api() as api:
            rows = list(api.paginate_rows(api.chart.stock_daily_chart, **FIELDS))
        assert [r["dt"] for r in rows] == ["20260326"]

    def test_explicit_data_key_overrides(self, httpx_mock):
        httpx_mock.add_response(url=TOKEN_URL, json=TOKEN)
        httpx_mock.add_response(url=CHART_URL, json=_page("20260326", key="other"))
        with _api() as api:
            rows = list(api.paginate_rows(api.chart.stock_daily_chart, data_key="other", **FIELDS))
        assert [r["dt"] for r in rows] == ["20260326"]

    def test_max_pages_warning_counts_rows(self, httpx_mock, caplog):
        httpx_mock.add_response(url=TOKEN_URL, json=TOKEN)
        httpx_mock.add_response(
            url=CHART_URL, headers=MORE, json=_page("20260326", "20260325"), is_reusable=True
        )
        with caplog.at_level(logging.WARNING, logger="kiwoom_client"), _api() as api:
            rows = list(api.paginate_rows(api.chart.stock_daily_chart, max_pages=2, **FIELDS))
        assert len(rows) == 4
        [record] = _warnings(caplog)
        assert "paginate_rows(ka10081)" in record.getMessage()
        assert "4 rows" in record.getMessage()

    def test_no_list_field_is_an_error_before_sending(self, httpx_mock):
        # ka00001 계좌번호조회 — 응답에 list 필드가 없다.
        with _api() as api, pytest.raises(ValueError, match=r"ka00001.*no list field"):
            api.paginate_rows(api.account.account_number_inquiry)
        assert httpx_mock.get_requests() == []

    def test_several_list_fields_is_an_error_naming_them(self, httpx_mock, monkeypatch):
        # 카탈로그엔 아직 이런 TR 이 없다 — 목록을 바꿔 끼워 갈래를 확인한다.
        monkeypatch.setattr(_paginate, "list_fields", lambda api_id: ["a_list", "b_list"])
        pattern = r"several list fields.*\(a_list, b_list\)"
        with _api() as api, pytest.raises(ValueError, match=pattern):
            api.paginate_rows(api.chart.stock_daily_chart, **FIELDS)
        assert httpx_mock.get_requests() == []

    def test_ambiguous_tr_works_with_data_key(self, httpx_mock, monkeypatch):
        monkeypatch.setattr(_paginate, "list_fields", lambda api_id: ["a_list", "b_list"])
        httpx_mock.add_response(url=TOKEN_URL, json=TOKEN)
        httpx_mock.add_response(url=CHART_URL, json=_page("20260326", key="b_list"))
        with _api() as api:
            rows = list(api.paginate_rows(api.chart.stock_daily_chart, data_key="b_list", **FIELDS))
        assert len(rows) == 1

    def test_non_endpoint_callable_needs_data_key(self):
        with _api() as api, pytest.raises(TypeError, match="data_key"):
            api.paginate_rows(lambda **kw: {})

    def test_catalog_key_inference(self):
        api = _api()
        assert _paginate.list_key(api.chart.stock_daily_chart) == KEY
        assert _paginate.list_key(api.us.chart.daily_chart) == "result_list"
        assert _paginate.list_key(api.account.account_number_inquiry, "x") == "x"
        api.close()


class TestUS:
    def test_us_method_rows(self, httpx_mock):
        httpx_mock.add_response(url=TOKEN_URL, json=TOKEN)
        httpx_mock.add_response(
            url=US_CHART_URL, headers=MORE, json=_page("20260326", key="result_list")
        )
        httpx_mock.add_response(url=US_CHART_URL, json=_page("20260325", key="result_list"))
        with _api() as api:
            rows = list(api.paginate_rows(api.us.chart.daily_chart, stk_cd="AAPL"))
        assert [r["dt"] for r in rows] == ["20260326", "20260325"]
        reqs = httpx_mock.get_requests(url=US_CHART_URL)
        assert [r.headers["api-id"] for r in reqs] == ["usa06012", "usa06012"]
        assert reqs[1].headers["cont-yn"] == "Y"


class TestAsync:
    async def test_async_pages_and_rows(self, httpx_mock):
        httpx_mock.add_response(url=TOKEN_URL, json=TOKEN)
        httpx_mock.add_response(url=CHART_URL, headers=MORE, json=_page("20260326"))
        httpx_mock.add_response(url=CHART_URL, json=_page("20260325"))
        httpx_mock.add_response(url=CHART_URL, headers=MORE, json=_page("20260326"))
        httpx_mock.add_response(url=CHART_URL, json=_page("20260325"))
        async with AsyncKiwoomAPI("k", "s", is_mock=True, rate_limit=None) as api:
            pages = [p async for p in api.paginate(api.chart.stock_daily_chart, **FIELDS)]
            rows = [r async for r in api.paginate_rows(api.chart.stock_daily_chart, **FIELDS)]
        assert len(pages) == 2
        assert [r["dt"] for r in rows] == ["20260326", "20260325"]
        reqs = httpx_mock.get_requests(url=CHART_URL)
        assert [r.headers["cont-yn"] for r in reqs] == ["N", "Y", "N", "Y"]

    async def test_async_max_pages_warns(self, httpx_mock, caplog):
        httpx_mock.add_response(url=TOKEN_URL, json=TOKEN)
        httpx_mock.add_response(
            url=US_CHART_URL,
            headers=MORE,
            json=_page("20260326", key="result_list"),
            is_reusable=True,
        )
        with caplog.at_level(logging.WARNING, logger="kiwoom_client"):
            async with AsyncKiwoomAPI("k", "s", is_mock=True, rate_limit=None) as api:
                rows = [
                    r
                    async for r in api.paginate_rows(
                        api.us.chart.daily_chart, max_pages=2, stk_cd="AAPL"
                    )
                ]
        assert len(rows) == 2
        [record] = _warnings(caplog)
        assert "usa06012" in record.getMessage()

    async def test_async_ambiguity_error_is_eager(self, httpx_mock):
        async with AsyncKiwoomAPI("k", "s", is_mock=True, rate_limit=None) as api:
            with pytest.raises(ValueError, match="no list field"):
                api.paginate_rows(api.account.account_number_inquiry)
        assert httpx_mock.get_requests() == []


class TestTyped:
    def test_typed_api_paginates(self, httpx_mock):
        httpx_mock.add_response(url=TOKEN_URL, json=TOKEN)
        httpx_mock.add_response(url=CHART_URL, json=_page("20260326"))
        with TypedKiwoomAPI("k", "s", is_mock=True, rate_limit=None) as api:
            [page] = api.paginate(api.chart.stock_daily_chart, **FIELDS)
        assert page[KEY][0]["dt"] == "20260326"

    def test_mypy_keeps_the_page_type(self, tmp_path):
        mypy_api = pytest.importorskip("mypy.api")
        snippet = tmp_path / "snippet.py"
        snippet.write_text(
            "from kiwoom_client.typed import AsyncTypedKiwoomAPI, TypedKiwoomAPI\n"
            "api = TypedKiwoomAPI('k', 's', is_mock=True)\n"
            "for page in api.paginate(api.chart.stock_daily_chart, stk_cd='005930'):\n"
            "    reveal_type(page)\n"
            "for row in api.paginate_rows(api.us.chart.daily_chart, stk_cd='AAPL'):\n"
            "    reveal_type(row)\n"
            "async def main() -> None:\n"
            "    aapi = AsyncTypedKiwoomAPI('k', 's', is_mock=True)\n"
            "    async for p in aapi.paginate(aapi.chart.stock_daily_chart, stk_cd='005930'):\n"
            "        reveal_type(p)\n",
            encoding="utf-8",
        )
        stdout, _, _ = mypy_api.run([str(snippet), "--no-error-summary", "--hide-error-context"])
        revealed = dict(re.findall(r":(\d+): note: Revealed type is \"(.*)\"", stdout))
        assert "StockDailyChartResponse" in revealed["4"], stdout
        assert revealed["6"] == "dict[str, Any]" or "builtins.dict" in revealed["6"], stdout
        assert "StockDailyChartResponse" in revealed["10"], stdout
        assert ": error:" not in stdout, stdout


class TestParsingTakesCollectedRows:
    def test_to_ohlcv_takes_the_row_iterator(self, httpx_mock):
        pytest.importorskip("pandas")
        httpx_mock.add_response(url=TOKEN_URL, json=TOKEN)
        httpx_mock.add_response(url=CHART_URL, headers=MORE, json=_page("20260326", "20260325"))
        httpx_mock.add_response(url=CHART_URL, json=_page("20260324"))
        with _api() as api:
            df = to_ohlcv(api.paginate_rows(api.chart.stock_daily_chart, **FIELDS))
        assert [d.strftime("%Y%m%d") for d in df.index] == ["20260324", "20260325", "20260326"]
        assert list(df["close"]) == [70000, 70000, 70000]

    def test_to_dataframe_takes_pages(self, httpx_mock):
        pytest.importorskip("pandas")
        httpx_mock.add_response(url=TOKEN_URL, json=TOKEN)
        httpx_mock.add_response(url=CHART_URL, headers=MORE, json=_page("20260326"))
        httpx_mock.add_response(url=CHART_URL, headers=MORE, json=EMPTY_PAGE)
        httpx_mock.add_response(url=CHART_URL, json=_page("20260325"))
        with _api() as api:
            pages = list(api.paginate(api.chart.stock_daily_chart, **FIELDS))
        df = to_dataframe(pages)
        assert list(df["dt"]) == ["20260326", "20260325"]
        assert "return_code" not in df.columns

    def test_extract_records_joins_pages_with_explicit_key(self):
        pages = [_page("1"), EMPTY_PAGE | {"cont-yn": "N"}, _page("2")]
        key, rows = extract_records(pages, KEY)
        assert key == KEY
        assert [r["dt"] for r in rows] == ["1", "2"]

    def test_extract_records_plain_rows_unchanged(self):
        rows = [_bar("1"), _bar("2")]
        assert extract_records(rows) == (None, rows)
        assert extract_records(iter(rows)) == (None, rows)
        assert extract_records("abc") == (None, [])
