"""Order input edge cases (#179): ETF/ETN/ELW prices and non-finite numbers.

- An ETF/ETN/ELW (known from the client's cached ka10099 listing) doesn't use
  the stock tick table, so its price is sent as given instead of being
  snapped down (buy) or refused (modify without side) by that table.
- ``"Infinity"``/``"NaN"``/``"sNaN"`` in a quantity or price is refused as a
  ``ValueError``/``OrderRejected`` — never an ``OverflowError`` or
  ``decimal.InvalidOperation`` — and the refusal is audited.

Only lookups and order endpoints are mocked (pytest-httpx).
"""

from __future__ import annotations

import json
from types import SimpleNamespace

import pytest

from kiwoom_client import AsyncKiwoomAPI
from kiwoom_client.mcp.order_preview import (
    cached_instrument,
    instrument_of,
    preview_modify,
    preview_order,
)
from kiwoom_client.mcp.orders.gate import OrderCall, non_finite_fields, order_facts
from kiwoom_client.mcp.orders.policy import OrderPolicy
from kiwoom_client.mcp.server import build_server
from kiwoom_client.stocks import StockCache
from tests.mcp_order_helpers import (
    BUY_PARAMS,
    STKINFO,
    mock_buyable,
    mock_orders,
    mock_quote,
    mock_token,
    ok,
    refused,
    sent_bodies,
)

ETF = "069500"
STOCK = "005930"
ETF_LISTING = [{"code": ETF, "name": "KODEX 200", "marketCode": "8", "marketName": "ETF"}]
PLACE = {"stock": STOCK, "side": "buy", "qty": 1, "price": 70000}
OPEN_ORDER = {"dmst_stex_tp": "KRX", "orig_ord_no": "1", "stk_cd": STOCK}


def _lines(path) -> list[dict]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]


@pytest.fixture
async def api(httpx_mock):
    mock_token(httpx_mock)
    api = AsyncKiwoomAPI("key", "secret", is_mock=True)
    await api.login()
    yield api
    await api.close()


@pytest.fixture
async def etf_api(httpx_mock, api):
    """``api`` whose ka10099 cache holds the ETF listing (as stock_search leaves it)."""
    httpx_mock.add_response(
        url=STKINFO,
        match_json={"mrkt_tp": "8"},
        json={"return_code": 0, "return_msg": "OK", "list": ETF_LISTING},
    )
    await api.stock_list(("8",))
    return api


def _app(api, **policy):
    app, _ = build_server(api, allow_live_orders=True, order_policy=OrderPolicy(**policy))
    return app


def _etf_lookups(httpx_mock) -> None:
    # A band around an ETF price of ~35,000원 so the preview's checks pass.
    mock_quote(httpx_mock, upper="+45500", lower="-24500", current="35000")
    mock_buyable(httpx_mock)


class TestInstrumentLookup:
    def test_cache_markets_of_uses_listing_and_market_code(self):
        cache = StockCache()
        cache.store("0", [{"code": STOCK, "marketCode": "0"}])
        cache.store("8", [{"code": ETF, "marketCode": "8"}])
        cache.store("10", [{"code": "580001", "marketCode": "60"}])
        assert cache.markets_of(STOCK) == ["0"]
        assert cache.markets_of(ETF) == ["8"]
        assert cache.markets_of("580001") == ["10", "60"]
        assert cache.markets_of("999999") == []

    @pytest.mark.parametrize(
        ("market", "label"),
        [("8", "ETF"), ("60", "ETN"), ("70", "ETN"), ("90", "ETN"), ("3", "ELW")],
    )
    def test_fund_like_markets(self, market, label):
        cache = StockCache()
        cache.store(market, [{"code": "123456"}])
        assert cached_instrument(SimpleNamespace(_stock_cache=cache), "123456") == label

    def test_stock_unknown_and_no_cache_are_none(self):
        cache = StockCache()
        cache.store("0", [{"code": STOCK}])
        api = SimpleNamespace(_stock_cache=cache)
        assert cached_instrument(api, STOCK) is None
        assert cached_instrument(api, ETF) is None  # not cached: stock table, as before
        assert cached_instrument(SimpleNamespace(), ETF) is None
        assert instrument_of(None, {"stk_cd": ETF}) is None

    def test_raw_tr_mode_is_not_classified(self):
        cache = StockCache()
        cache.store("8", [{"code": ETF}])
        api = SimpleNamespace(_stock_cache=cache)
        assert instrument_of(api, {"stk_cd": ETF}) == "ETF"
        assert instrument_of(api, {"stock": f" {ETF} "}) == "ETF"
        assert instrument_of(api, {"tool": "order_buy_order", "params": {"stk_cd": ETF}}) is None


class TestEtfPricePure:
    def test_buy_is_not_snapped_down(self):
        result = preview_order(
            {"side": "buy", "stk_cd": ETF, "ord_qty": 1, "ord_uv": "35,045"},
            order_tools_enabled=True,
            instrument="ETF",
        )
        assert result["params"]["ord_uv"] == "35045"
        assert result["price"] == {
            "requested": "35045",
            "adjusted": "35045",
            "tick_size": None,
            "changed": False,
        }
        assert any("ETF" in w and "맞추지 않았습니다" in w for w in result["warnings"])

    def test_stock_buy_is_still_snapped(self):
        args = {"side": "buy", "stk_cd": STOCK, "ord_qty": 1, "ord_uv": 35045}
        assert preview_order(args, order_tools_enabled=True)["params"]["ord_uv"] == "35000"

    def test_whole_won_decimal_is_normalised(self):
        args = {"side": "sell", "stk_cd": ETF, "ord_qty": 1, "ord_uv": "35045.0"}
        result = preview_order(args, order_tools_enabled=True, instrument="ETF")
        assert result["params"]["ord_uv"] == "35045"

    @pytest.mark.parametrize("price", ["35045.5", "0.5"])
    def test_fraction_of_a_won_is_refused(self, price):
        args = {"side": "buy", "stk_cd": ETF, "ord_qty": 1, "ord_uv": price}
        with pytest.raises(ValueError, match="원 단위 정수"):
            preview_order(args, order_tools_enabled=True, instrument="ETF")

    def test_modify_without_side_is_not_refused(self):
        args = {"order_no": "1", "stk_cd": ETF, "qty": 1, "price": 35055}
        result = preview_modify(args, order_tools_enabled=True, instrument="ELW")
        assert result["params"]["mdfy_uv"] == "35055"
        assert result["price"]["tick_size"] is None
        assert any("ELW" in w for w in result["warnings"])

    def test_stock_modify_without_side_is_still_refused(self):
        args = {"order_no": "1", "stk_cd": STOCK, "qty": 1, "price": 35055}
        with pytest.raises(ValueError, match="호가단위가 아닙니다"):
            preview_modify(args, order_tools_enabled=True)


class TestEtfThroughTheServer:
    async def test_preview_and_place_order_agree(self, httpx_mock, etf_api):
        _etf_lookups(httpx_mock)
        mock_orders(httpx_mock)
        app = _app(etf_api)
        args = {"stock": ETF, "side": "buy", "qty": 10, "price": 35045}
        preview = await ok(app, "order_preview", args)
        assert preview["params"]["ord_uv"] == "35045"
        assert preview["errors"] == []
        sent = await ok(app, "place_order", {**args, "confirm_token": preview["confirm_token"]})
        assert sent["params"]["ord_uv"] == "35045"
        assert [body["ord_uv"] for body in sent_bodies(httpx_mock)] == ["35045"]

    async def test_modify_without_side(self, httpx_mock, etf_api):
        _etf_lookups(httpx_mock)
        args = {"action": "modify", "order_no": "1", "stock": ETF, "qty": 1, "price": 35055}
        app = _app(etf_api)
        preview = await ok(app, "order_preview", args)
        assert preview["params"]["mdfy_uv"] == "35055"
        assert preview["errors"] == []
        # The same price for a stock (not in the ETF listing) is refused as before.
        text = await refused(app, "order_preview", {**args, "stock": STOCK})
        assert "호가단위가 아닙니다" in text

    async def test_uncached_code_keeps_the_stock_table(self, httpx_mock, api):
        _etf_lookups(httpx_mock)
        args = {"stock": ETF, "side": "buy", "qty": 10, "price": 35045}
        preview = await ok(_app(api), "order_preview", args)
        assert preview["params"]["ord_uv"] == "35000"


NON_FINITE = ["Infinity", "-Infinity", "NaN", "sNaN", "inf"]


class TestNonFinitePure:
    @pytest.mark.parametrize("value", NON_FINITE)
    def test_quantity(self, value):
        args = {"side": "buy", "stk_cd": STOCK, "ord_qty": value, "ord_uv": 70000}
        with pytest.raises(ValueError, match="유한한"):
            preview_order(args, order_tools_enabled=True)

    @pytest.mark.parametrize("value", NON_FINITE)
    def test_price(self, value):
        args = {"side": "buy", "stk_cd": STOCK, "ord_qty": 1, "ord_uv": value}
        with pytest.raises(ValueError, match="유한한"):
            preview_order(args, order_tools_enabled=True)

    @pytest.mark.parametrize("value", NON_FINITE)
    def test_modify_price_and_quantity(self, value):
        base = {"order_no": "1", "stk_cd": STOCK, "qty": 1, "price": 70000}
        with pytest.raises(ValueError, match="유한한"):
            preview_modify({**base, "price": value}, order_tools_enabled=True)
        with pytest.raises(ValueError, match="유한한"):
            preview_modify({**base, "qty": value}, order_tools_enabled=True)

    @pytest.mark.parametrize("value", NON_FINITE)
    def test_gate_reads_them_as_unreadable(self, value):
        facts = order_facts(OrderCall("order_buy_order", {**BUY_PARAMS, "ord_qty": value}))
        assert facts.qty is None
        body = {**BUY_PARAMS, "ord_uv": value}
        assert order_facts(OrderCall("order_buy_order", body)).price is None
        assert non_finite_fields(body) == [f"ord_uv={value!r}"]

    def test_stock_code_that_spells_nan_is_not_a_number_field(self):
        assert non_finite_fields({"stk_cd": "NAN123", "ord_qty": "1", "ord_uv": "70000"}) == []


class TestNonFiniteThroughTheServer:
    @pytest.mark.parametrize(
        ("tool", "params"),
        [
            ("order_buy_order", {**BUY_PARAMS, "ord_qty": "Infinity"}),
            ("order_buy_order", {**BUY_PARAMS, "ord_uv": "sNaN"}),
            ("order_sell_order", {**BUY_PARAMS, "ord_uv": "Infinity"}),
            ("order_modify_order", {**OPEN_ORDER, "mdfy_qty": "NaN", "mdfy_uv": "70000"}),
            ("order_cancel_order", {**OPEN_ORDER, "cncl_qty": "Infinity"}),
        ],
    )
    async def test_raw_tr_tool_is_rejected_and_audited(
        self, httpx_mock, api, tmp_path, tool, params
    ):
        mock_orders(httpx_mock)
        log = tmp_path / "audit.jsonl"
        app = _app(api, audit_log=str(log), require_confirm=False)
        text = await refused(app, tool, {"params": params})
        assert "유한한 숫자가 아닙니다" in text
        (event,) = _lines(log)
        assert event["event"] == "rejected" and event["via"] == tool
        assert any("유한한" in reason for reason in event["reasons"])
        assert sent_bodies(httpx_mock) == []

    @pytest.mark.parametrize(("field", "value"), [("qty", "Infinity"), ("price", "sNaN")])
    async def test_place_order_is_refused_and_audited(
        self, httpx_mock, api, tmp_path, field, value
    ):
        mock_orders(httpx_mock)
        log = tmp_path / "audit.jsonl"
        app = _app(api, audit_log=str(log))
        args = {**PLACE, "confirm_token": "1.2.3", field: value}
        text = await refused(app, "place_order", args)
        assert "유한한" in text
        (event,) = _lines(log)
        assert event["event"] == "rejected" and event["via"] == "place_order"
        assert sent_bodies(httpx_mock) == []

    @pytest.mark.parametrize("value", ["Infinity", "sNaN"])
    async def test_preview_is_an_error_not_a_crash(self, httpx_mock, api, value):
        text = await refused(
            _app(api), "order_preview", {"side": "buy", "stk_cd": STOCK, "qty": 1, "price": value}
        )
        assert "유한한" in text

    async def test_raw_tr_preview_reports_an_error_without_token(self, httpx_mock, api):
        preview = await ok(
            _app(api),
            "order_preview",
            {"tool": "order_buy_order", "params": {**BUY_PARAMS, "ord_uv": "Infinity"}},
        )
        assert any("유한한" in error for error in preview["errors"])
        assert "confirm_token" not in preview
