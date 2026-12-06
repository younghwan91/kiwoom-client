"""Order limits and the stock allowlist, enforced in order_preview and again
right before sending. Every refusal must leave the order endpoints untouched."""

from __future__ import annotations

from datetime import date, datetime

import pytest

from kiwoom_client import AsyncKiwoomAPI
from kiwoom_client.mcp.orders.gate import OrderCall, OrderGate, order_facts
from kiwoom_client.mcp.orders.policy import (
    ALLOWED_STOCKS_ENV,
    DAILY_ORDER_LIMIT_ENV,
    MAX_ORDER_AMOUNT_ENV,
    MAX_ORDER_QTY_ENV,
    OrderPolicy,
)
from kiwoom_client.mcp.server import build_server
from tests.mcp_order_helpers import (
    BUY,
    BUY_PARAMS,
    mock_lookups,
    mock_orders,
    mock_token,
    ok,
    order_requests,
    refused,
)

CANCEL_PARAMS = {"dmst_stex_tp": "KRX", "orig_ord_no": "1", "stk_cd": "005930", "cncl_qty": "0"}
#: 금현물 매수 (kt50000): its own 매매구분 codes, 00 = 보통.
GOLD_PARAMS = {"stk_cd": "M04020000", "ord_qty": "1", "ord_uv": "150000", "trde_tp": "00"}


class TestPolicyFromEnv:
    def test_unset_means_no_limit(self):
        policy = OrderPolicy.from_env(is_mock=False, env={})
        assert policy.max_order_amount is None
        assert policy.max_order_qty is None
        assert policy.allowed_stocks is None
        assert policy.daily_order_limit is None

    def test_values(self):
        policy = OrderPolicy.from_env(
            is_mock=False,
            env={
                MAX_ORDER_AMOUNT_ENV: "1,000,000",
                MAX_ORDER_QTY_ENV: "50",
                ALLOWED_STOCKS_ENV: " 005930, 000660 ,,",
                DAILY_ORDER_LIMIT_ENV: "20",
            },
        )
        assert policy.max_order_amount == 1_000_000
        assert policy.max_order_qty == 50
        assert policy.allowed_stocks == {"005930", "000660"}
        assert policy.daily_order_limit == 20

    @pytest.mark.parametrize(
        ("name", "value"),
        [
            (MAX_ORDER_AMOUNT_ENV, "lots"),
            (MAX_ORDER_QTY_ENV, "0"),
            (MAX_ORDER_QTY_ENV, "-5"),
            (DAILY_ORDER_LIMIT_ENV, "1.5"),
            (ALLOWED_STOCKS_ENV, " , "),
        ],
    )
    def test_bad_value_refuses_to_start(self, name, value):
        with pytest.raises(ValueError, match=name):
            OrderPolicy.from_env(is_mock=False, env={name: value})


class TestFacts:
    def test_reads_each_kind(self):
        assert order_facts(OrderCall("order_buy_order", BUY_PARAMS)).qty == 10
        modify = order_facts(
            OrderCall("credit_order_margin_modify_order", {"stk_cd": "005930", "mdfy_qty": "3",
                                                           "mdfy_uv": "1000"})
        )  # fmt: skip
        assert (modify.kind, modify.qty, modify.price) == ("modify", 3, 1000)
        assert order_facts(OrderCall("order_cancel_order", CANCEL_PARAMS)).kind == "cancel"

    @pytest.mark.parametrize("trde_tp", ["3", "6", "7", "13", "16", "23", "26", "61", "81"])
    def test_exchange_priced_types_ignore_ord_uv(self, trde_tp):
        """The exchange ignores ord_uv on these types, so the cap must not trust it."""
        call = OrderCall("order_buy_order", {**BUY_PARAMS, "trde_tp": trde_tp, "ord_uv": "49000"})
        assert order_facts(call).price is None

    @pytest.mark.parametrize("price", ["0", "-1"])
    def test_a_price_that_is_not_positive_is_unreadable(self, price):
        call = OrderCall("order_buy_order", {**BUY_PARAMS, "ord_uv": price})
        assert order_facts(call).price is None

    @pytest.mark.parametrize("trde_tp", ["5", "29", "30", "31", "03", "00", "99", ""])
    def test_types_that_can_fill_above_ord_uv_do_not_trust_it(self, trde_tp):
        """조건부지정가 turns into a market order at the close, 중간가 isn't bound by
        ord_uv, and an unknown spelling is not known to be a limit order."""
        call = OrderCall("order_buy_order", {**BUY_PARAMS, "trde_tp": trde_tp})
        assert order_facts(call).price is None

    @pytest.mark.parametrize("trde_tp", ["0", "10", "20", "28", "62"])
    @pytest.mark.parametrize("tool", ["order_buy_order", "credit_order_margin_sell_order"])
    def test_pure_limit_types_use_ord_uv(self, tool, trde_tp):
        call = OrderCall(tool, {**BUY_PARAMS, "trde_tp": trde_tp})
        assert order_facts(call).price == 70_000

    @pytest.mark.parametrize("trde_tp", ["00", "10", "20"])
    def test_gold_spot_limit_codes_use_ord_uv(self, trde_tp):
        call = OrderCall("order_gold_spot_buy_order", {**GOLD_PARAMS, "trde_tp": trde_tp})
        facts = order_facts(call)
        assert (facts.kind, facts.qty, facts.price) == ("new", 1, 150_000)

    @pytest.mark.parametrize("trde_tp", ["0", "3", "99"])
    def test_gold_spot_other_codes_do_not_trust_ord_uv(self, trde_tp):
        call = OrderCall("order_gold_spot_sell_order", {**GOLD_PARAMS, "trde_tp": trde_tp})
        assert order_facts(call).price is None


@pytest.fixture
async def api(httpx_mock):
    mock_token(httpx_mock)
    mock_orders(httpx_mock)
    mock_lookups(httpx_mock)  # quote: 상한가 91,000 / 하한가 49,000
    api = AsyncKiwoomAPI("key", "secret", is_mock=True)
    await api.login()
    yield api
    await api.close()


def _app(api, **limits):
    # require_confirm=False isolates the limits: nothing but them can refuse.
    policy = OrderPolicy(require_confirm=False, **limits)
    app, _ = build_server(api, allow_live_orders=True, order_policy=policy)
    return app


class TestEnforcedBeforeSending:
    @pytest.mark.parametrize(
        ("limits", "word"),
        [
            ({"max_order_qty": 9}, "KIWOOM_MCP_MAX_ORDER_QTY"),
            ({"max_order_amount": 699_999}, "KIWOOM_MCP_MAX_ORDER_AMOUNT"),
            ({"allowed_stocks": frozenset({"000660"})}, "KIWOOM_MCP_ALLOWED_STOCKS"),
        ],
    )
    async def test_raw_tool_over_limit_sends_nothing(self, httpx_mock, api, limits, word):
        app = _app(api, **limits)
        assert word in await refused(app, "order_buy_order", {"params": BUY_PARAMS})
        assert order_requests(httpx_mock) == []

    async def test_at_the_limit_is_allowed(self, httpx_mock, api):
        app = _app(api, max_order_qty=10, max_order_amount=700_000,
                   allowed_stocks=frozenset({"005930"}))  # fmt: skip
        await ok(app, "order_buy_order", {"params": BUY_PARAMS})
        assert len(order_requests(httpx_mock)) == 1

    async def test_unset_limits_change_nothing(self, httpx_mock, api):
        app = _app(api)
        await ok(app, "order_buy_order", {"params": {**BUY_PARAMS, "ord_qty": "100000"}})
        assert len(order_requests(httpx_mock)) == 1

    async def test_market_order_amount_is_bounded_at_the_upper_limit(self, httpx_mock, api):
        market = {**BUY_PARAMS, "ord_uv": "", "trde_tp": "3"}
        app = _app(api, max_order_amount=10 * 91_000 - 1)
        assert "상한가" in await refused(app, "order_buy_order", {"params": market})
        assert order_requests(httpx_mock) == []
        app = _app(api, max_order_amount=10 * 91_000)
        await ok(app, "order_buy_order", {"params": market})

    @pytest.mark.parametrize("ord_uv", ["0", "49000"])
    async def test_market_order_price_cannot_shrink_the_amount(self, httpx_mock, api, ord_uv):
        """ord_uv:"0" (or the lower limit) on a market order used to make the amount tiny."""
        market = {**BUY_PARAMS, "trde_tp": "3", "ord_uv": ord_uv}
        app = _app(api, max_order_amount=10 * 91_000 - 1)
        assert "상한가" in await refused(app, "order_buy_order", {"params": market})
        assert order_requests(httpx_mock) == []

    @pytest.mark.parametrize("trde_tp", ["5", "29", "03"])
    async def test_types_not_bound_by_ord_uv_are_capped_at_the_upper_limit(
        self, httpx_mock, api, trde_tp
    ):
        """A tiny ord_uv on 조건부지정가, 중간가 or an unknown code used to pass the cap."""
        params = {**BUY_PARAMS, "trde_tp": trde_tp, "ord_uv": "100"}
        app = _app(api, max_order_amount=10 * 91_000 - 1)
        assert "상한가" in await refused(app, "order_buy_order", {"params": params})
        assert order_requests(httpx_mock) == []
        app = _app(api, max_order_amount=10 * 91_000)
        await ok(app, "order_buy_order", {"params": params})
        assert len(order_requests(httpx_mock)) == 1

    async def test_a_pure_limit_order_is_still_valued_at_its_price(self, httpx_mock, api):
        app = _app(api, max_order_amount=10 * 70_000)  # below 10 x 상한가 91,000
        await ok(app, "order_buy_order", {"params": BUY_PARAMS})
        assert len(order_requests(httpx_mock)) == 1

    async def test_gold_spot_amount_still_uses_ord_uv(self):
        # No quote source: a gold order needing the upper limit would be refused.
        gate = OrderGate(OrderPolicy(max_order_amount=150_000))
        fits = OrderCall("order_gold_spot_buy_order", GOLD_PARAMS)
        assert not any("MAX_ORDER_AMOUNT" in p for p in await gate.problems(fits))
        over = OrderCall("order_gold_spot_buy_order", {**GOLD_PARAMS, "ord_qty": "2"})
        assert any("단가 150,000원" in p for p in await gate.problems(over))

    async def test_market_order_without_a_quote_is_refused_when_amount_is_limited(self):
        gate = OrderGate(OrderPolicy(max_order_amount=1))
        market = OrderCall("order_buy_order", {**BUY_PARAMS, "ord_uv": "", "trde_tp": "3"})
        assert any("추정하지 못해" in p for p in await gate.problems(market))

    async def test_discovery_route_is_limited_too(self, httpx_mock, api):
        policy = OrderPolicy(require_confirm=False, max_order_qty=1)
        app, _ = build_server(api, allow_live_orders=True, mode="discovery", order_policy=policy)
        inner = {"name": "order_buy_order", "arguments": {"params": BUY_PARAMS}}
        await refused(app, "call_tool", inner)
        assert order_requests(httpx_mock) == []

    async def test_cancel_ignores_size_limits_but_not_the_allowlist(self, httpx_mock, api):
        app = _app(api, max_order_qty=1, max_order_amount=1)
        await ok(app, "order_cancel_order", {"params": CANCEL_PARAMS})
        app = _app(api, allowed_stocks=frozenset({"000660"}))
        await refused(app, "order_cancel_order", {"params": CANCEL_PARAMS})
        assert len(order_requests(httpx_mock)) == 1


class TestDailyLimit:
    async def test_counts_every_send_and_refuses_after_the_limit(self, httpx_mock, api):
        app = _app(api, daily_order_limit=2)
        await ok(app, "order_buy_order", {"params": BUY_PARAMS})
        await ok(app, "order_cancel_order", {"params": CANCEL_PARAMS})
        text = await refused(app, "order_buy_order", {"params": BUY_PARAMS})
        assert "KIWOOM_MCP_DAILY_ORDER_LIMIT" in text
        assert len(order_requests(httpx_mock)) == 2

    async def test_refusals_do_not_count(self, httpx_mock, api):
        app = _app(api, daily_order_limit=1, max_order_qty=1)
        await refused(app, "order_buy_order", {"params": BUY_PARAMS})
        await ok(app, "order_buy_order", {"params": {**BUY_PARAMS, "ord_qty": "1"}})

    async def test_resets_on_a_new_day(self):
        today = [date(2026, 11, 24)]
        gate = OrderGate(
            OrderPolicy(require_confirm=False, daily_order_limit=1),
            now=lambda: datetime.combine(today[0], datetime.min.time()),
        )
        call = OrderCall("order_buy_order", BUY_PARAMS)

        async def sender():
            return {}

        await gate.send(call, None, require_token=False, sender=sender)
        assert await gate.problems(call)  # limit reached today
        today[0] = date(2026, 11, 25)
        assert await gate.problems(call) == []


class TestPreview:
    async def test_limit_errors_withhold_the_token(self, httpx_mock, api):
        app = _app(api, max_order_qty=5)
        result = await ok(app, "order_preview", BUY)
        assert any("KIWOOM_MCP_MAX_ORDER_QTY" in e for e in result["errors"])
        assert "confirm_token" not in result

    async def test_raw_market_preview_is_bounded_at_the_upper_limit(self, httpx_mock, api):
        """A raw-tool preview of a market order priced at the lower limit got a token
        and showed 10 x 49,000 although the buy can fill up to 10 x 91,000."""
        app = _app(api, max_order_amount=10 * 91_000 - 1)
        market = {**BUY_PARAMS, "trde_tp": "3", "ord_uv": "49000"}
        result = await ok(app, "order_preview", {"tool": "order_buy_order", "params": market})
        assert any("KIWOOM_MCP_MAX_ORDER_AMOUNT" in e for e in result["errors"])
        assert "confirm_token" not in result
        assert result["estimated_amount"] is None
        assert any("단가" in w for w in result["warnings"])

    async def test_conditional_limit_preview_matches_the_gate(self, httpx_mock, api):
        """The preview must not show 10 x 70,000 when the gate checks 10 x 91,000."""
        app = _app(api, max_order_amount=10 * 91_000 - 1)
        result = await ok(app, "order_preview", {**BUY, "trde_tp": "5"})
        assert result["params"]["ord_uv"] == "70000"
        assert result["estimated_amount"] is None
        assert any("상한가로 검사" in w for w in result["warnings"])
        assert any("KIWOOM_MCP_MAX_ORDER_AMOUNT" in e for e in result["errors"])
        assert "confirm_token" not in result

    async def test_raw_mid_price_preview_has_no_price_based_amount(self, httpx_mock, api):
        app = _app(api)
        params = {**BUY_PARAMS, "trde_tp": "29"}
        result = await ok(app, "order_preview", {"tool": "order_buy_order", "params": params})
        assert result["estimated_amount"] is None
        assert any("상한가로 검사" in w for w in result["warnings"])

    async def test_gold_spot_preview_keeps_its_estimate(self, httpx_mock, api):
        app = _app(api)
        args = {"tool": "order_gold_spot_buy_order", "params": GOLD_PARAMS}
        result = await ok(app, "order_preview", args)
        assert result["estimated_amount"] == 150_000
        assert not any("상한가로 검사" in w for w in result["warnings"])

    async def test_place_order_cannot_get_past_the_allowlist(self, httpx_mock, api):
        policy = OrderPolicy(allowed_stocks=frozenset({"000660"}))
        app, _ = build_server(api, allow_live_orders=True, order_policy=policy)
        args = {"stock": "005930", "side": "buy", "qty": 10, "price": 70000}
        preview = await ok(app, "order_preview", args)
        assert preview["errors"] and "confirm_token" not in preview
        await refused(app, "place_order", {**args, "confirm_token": "1.2.3"})
        assert order_requests(httpx_mock) == []

    async def test_token_issued_before_a_limit_still_meets_the_send_check(self, httpx_mock, api):
        """The limits are re-checked at send time, not trusted from the preview."""
        app, _ = build_server(
            api, allow_live_orders=True, order_policy=OrderPolicy(daily_order_limit=1)
        )
        first = await ok(app, "order_preview", BUY)
        second = await ok(app, "order_preview", BUY)
        await ok(
            app, "order_buy_order", {"params": BUY_PARAMS, "confirm_token": first["confirm_token"]}
        )
        await refused(
            app, "order_buy_order", {"params": BUY_PARAMS, "confirm_token": second["confirm_token"]}
        )
        assert len(order_requests(httpx_mock)) == 1
