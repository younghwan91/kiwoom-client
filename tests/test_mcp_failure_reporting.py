"""MCP 도구가 실패·잘린 목록·이상한 수량을 정상처럼 보이게 하지 않는지 본다.

HTTP 는 전부 pytest-httpx 목, WebSocket 은 로컬 가짜 서버다.
"""

from __future__ import annotations

import asyncio
import json

import httpx
import pytest
import websockets

from kiwoom_client import AsyncKiwoomAPI
from kiwoom_client.mcp.condition_search_session import ConditionSearchSession
from kiwoom_client.mcp.intents.orders import get_orders
from kiwoom_client.mcp.intents.portfolio import HOLDINGS_KEY
from kiwoom_client.mcp.intents.rebalance import Position, normalize_weights, plan_rebalance
from kiwoom_client.mcp.orders.gate import OrderCall, OrderGate
from kiwoom_client.mcp.orders.policy import OrderPolicy
from kiwoom_client.mcp.server import build_server
from kiwoom_client.websocket import KiwoomWebSocketError
from tests.mcp_order_helpers import (
    ACNT,
    BUY_PARAMS,
    STKINFO,
    mock_holdings,
    mock_lookups,
    mock_orders,
    mock_quote,
    mock_token,
    ok,
    order_requests,
    refused,
)


@pytest.fixture
async def api(httpx_mock):
    mock_token(httpx_mock)
    api = AsyncKiwoomAPI("key", "secret", is_mock=True)
    await api.login()
    yield api
    await api.close()


def _app(api, **policy):
    app, _ = build_server(api, allow_live_orders=True, order_policy=OrderPolicy(**policy))
    return app


class TestQuantity:
    """음수 수량은 어떤 한도보다도 작다 — 한도 검사 전에 거부한다."""

    @pytest.mark.parametrize("qty", ["-1000", "0"])
    async def test_new_order_needs_a_positive_quantity(self, httpx_mock, api, qty):
        mock_orders(httpx_mock)
        mock_lookups(httpx_mock)
        app = _app(api, max_order_qty=10, max_order_amount=1_000_000, require_confirm=False)
        params = {**BUY_PARAMS, "ord_qty": qty}
        assert "1주 이상" in await refused(app, "order_buy_order", {"params": params})
        preview = await ok(app, "order_preview", {"tool": "order_buy_order", "params": params})
        assert preview["errors"] and "confirm_token" not in preview
        assert order_requests(httpx_mock) == []

    @pytest.mark.parametrize(
        ("policy", "refusals"), [(OrderPolicy(), 0), (OrderPolicy(max_order_qty=10), 1)]
    )
    async def test_margin_modify_zero_means_the_rest(self, policy, refusals):
        """kt10008 의 0 은 잔량 전부다. 한도가 있으면 크기를 몰라 거부한다."""
        call = OrderCall(
            "credit_order_margin_modify_order",
            {"dmst_stex_tp": "KRX", "orig_ord_no": "1", "stk_cd": "005930",
             "mdfy_qty": "0", "mdfy_uv": "70000"},
        )  # fmt: skip
        assert len(await OrderGate(policy).problems(call)) == refusals


@pytest.mark.parametrize(("held", "code"), [("Q530031", "530031"), ("J57JD23", "57JD23")])
async def test_held_etn_and_elw_can_be_sold(httpx_mock, api, held, code):
    mock_quote(httpx_mock)
    mock_holdings(httpx_mock, rows=[{"stk_cd": held, "trde_able_qty": "100"}])
    params = {**BUY_PARAMS, "stk_cd": code, "dmst_stex_tp": "SOR"}
    preview = await ok(_app(api), "order_preview", {"tool": "order_sell_order", "params": params})
    assert preview["errors"] == []
    assert preview["checks"]["sellable_qty"] == 100
    (request,) = [r for r in httpx_mock.get_requests() if r.headers.get("api-id") == "kt00018"]
    assert json.loads(request.content)["dmst_stex_tp"] == "KRX"  # kt00018 에는 SOR 이 없다


async def test_cancelled_send_is_audited_as_unknown(tmp_path):
    log = tmp_path / "audit.jsonl"
    gate = OrderGate(OrderPolicy(audit_log=str(log)))
    sent = asyncio.Event()

    async def sender() -> None:
        sent.set()
        await asyncio.sleep(30)

    call = OrderCall("order_buy_order", BUY_PARAMS)
    task = asyncio.create_task(gate.send(call, None, require_token=False, sender=sender))
    await asyncio.wait_for(sent.wait(), 2.0)
    task.cancel()
    with pytest.raises(asyncio.CancelledError):
        await task
    (event,) = [json.loads(line) for line in log.read_text(encoding="utf-8").splitlines()]
    assert (event["event"], event["outcome"]) == ("failed", "unknown")


class TestErrorsReachTheAgent:
    """SDK 는 모르는 예외를 "Internal server error" 로 가린다."""

    async def test_network_failure(self, httpx_mock, api):
        httpx_mock.add_exception(httpx.ReadTimeout("slow"), url=STKINFO, is_reusable=True)
        text = await refused(_app(api), "stock_snapshot", {"stk_cd": "005930"})
        assert "ReadTimeout" in text

    async def test_websocket_login_failure(self, api):
        async def connect():
            raise KiwoomWebSocketError("WebSocket 로그인 실패: 거절")

        session = ConditionSearchSession(connect=connect)
        app, _ = build_server(api, allow_live_orders=False, session=session)
        text = await refused(app, "condition_search_condition_list", {})
        assert "로그인 실패" in text

    @pytest.mark.parametrize(
        "error",
        [ConnectionRefusedError(111, "Connect call failed"), websockets.InvalidHandshake("503")],
        ids=lambda e: type(e).__name__,
    )
    async def test_websocket_that_cannot_connect(self, api, error):
        async def connect():
            raise error

        session = ConditionSearchSession(connect=connect)
        app, _ = build_server(api, allow_live_orders=False, session=session)
        text = await refused(app, "condition_search_condition_list", {})
        assert "키움 서버 통신 실패" in text and type(error).__name__ in text

    async def test_failed_name_lookup_says_nothing_was_sent(self, httpx_mock, api):
        httpx_mock.add_exception(httpx.ReadTimeout("slow"), url=STKINFO, is_reusable=True)
        text = await refused(
            _app(api), "place_order",
            {"side": "buy", "stock": "삼성전자", "qty": 1, "price": 70000, "confirm_token": "x"},
        )  # fmt: skip
        assert "전송 안 함" in text and "종목 조회 실패" in text
        assert order_requests(httpx_mock) == []


class TestCutOffLists:
    async def test_get_orders_says_more_exist(self, httpx_mock, api):
        rows = [{"ord_no": str(i), "stk_cd": "005930", "oso_qty": "1"} for i in range(3)]
        httpx_mock.add_response(url=ACNT, json={"return_code": 0, "oso": rows}, is_reusable=True)
        app = _app(api)
        cut = await ok(app, "get_orders", {"count": 2})
        assert (cut["count"], cut["more_available"]) == (2, True)
        assert (await ok(app, "get_orders", {"count": 3}))["more_available"] is False

    async def test_get_orders_says_more_when_kiwoom_has_a_next_page(self):
        class Account:
            async def unfilled_orders(self, **_):
                rows = [{"ord_no": str(i), "stk_cd": "005930", "oso_qty": "1"} for i in (1, 2)]
                return {"return_code": 0, "oso": rows, "cont-yn": "Y", "next-key": "k"}

        class Api:
            account = Account()

        assert (await get_orders(Api(), count=2))["more_available"] is True

    async def test_account_summary_says_more_pages_exist(self, httpx_mock, api):
        page = {"return_code": 0, HOLDINGS_KEY: [{"stk_cd": "A005930", "rmnd_qty": "1"}]}
        httpx_mock.add_response(url=ACNT, json=page, headers={"cont-yn": "Y", "next-key": "2"})
        httpx_mock.add_response(url=ACNT, json=page)
        app = _app(api)
        first = await ok(app, "account_summary", {})
        assert first["more_available"] is True and "get_portfolio" in first["note"]
        assert "more_available" not in await ok(app, "account_summary", {})

    async def test_unread_holdings_warn_and_stop_a_rebalance(self, httpx_mock, api, monkeypatch):
        monkeypatch.setattr("kiwoom_client.mcp.intents.portfolio.MAX_HOLDING_PAGES", 1)
        row = {"stk_cd": "A005930", "rmnd_qty": "1", "cur_prc": "1000", "evlt_amt": "1000"}
        for api_id, body in (
            ("kt00018", {HOLDINGS_KEY: [row]}), ("kt00001", {"d2_entra": "0"}),
            ("ka00001", {"acctNo": "1234567890"}),
        ):  # fmt: skip
            httpx_mock.add_response(
                url=ACNT, match_headers={"api-id": api_id}, json={"return_code": 0, **body},
                headers={"cont-yn": "Y", "next-key": "2"}, is_reusable=True,
            )  # fmt: skip
        app = _app(api)
        portfolio = await ok(app, "get_portfolio", {})
        assert portfolio["more_available"] is True and "비중" in portfolio["warning"]
        text = await refused(app, "rebalance_plan", {"targets": {"005930": 0.5}})
        assert "끝까지 읽지 못해" in text


class TestRebalanceInputs:
    def test_percent_sign_is_always_a_percent(self):
        assert normalize_weights({"a": "1%"}) == ({"a": 0.01}, 0.0)
        assert normalize_weights({"a": "0.5%", "b": "0.5%"})[0] == {"a": 0.005, "b": 0.005}
        assert normalize_weights({"a": "50%", "b": 30, "c": 0})[0] == {"a": 0.5, "b": 0.3, "c": 0}

    def test_percent_sign_mixed_with_a_fraction_is_refused(self):
        with pytest.raises(ValueError, match="모호"):
            normalize_weights({"a": "50%", "b": 0.3})

    def test_unpriced_holding_is_left_alone(self):
        plan = plan_rebalance(
            [Position("111111", "거래정지", qty=5, sellable_qty=5, price=0),
             Position("222222", "보유", qty=5, sellable_qty=5, price=1000)],
            1_000_000, {"005930": 0.5}, {"005930": 70_000}, sell_unlisted=True,
        )  # fmt: skip
        assert {r["code"] for r in plan.orders} == {"005930", "222222"}
        assert plan.basis["untouched"] == ["111111"]
        assert any("111111" in w for w in plan.warnings)
