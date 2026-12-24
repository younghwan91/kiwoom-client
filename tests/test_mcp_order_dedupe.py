"""The same order sent again within the duplicate window is refused, unsent."""

from __future__ import annotations

import asyncio
import json
from datetime import timedelta

import httpx
import pytest

from kiwoom_client import AsyncKiwoomAPI
from kiwoom_client.base import KiwoomAPIError
from kiwoom_client.mcp.orders.audit import AuditLog
from kiwoom_client.mcp.orders.gate import (
    OrderCall,
    OrderGate,
    OrderOutcomeUnknown,
    OrderRejected,
)
from kiwoom_client.mcp.orders.policy import DUPLICATE_WINDOW_ENV, OrderPolicy
from kiwoom_client.mcp.server import build_server
from tests.mcp_order_helpers import (
    BUY,
    BUY_PARAMS,
    ORDR,
    mock_lookups,
    mock_orders,
    mock_token,
    ok,
    order_requests,
    refused,
)


class Clock:
    def __init__(self) -> None:
        self.now = 100.0

    def __call__(self) -> float:
        return self.now


async def _sender():
    return {"return_code": 0}


async def _times_out():
    raise httpx.ReadTimeout("timed out")


class TestTimedOutSendIsSpent:
    """답 없이 끝난 전송 — 주문이 들어갔을 수 있으니 확인 토큰과 하루 한도를 이미 쓴 것으로 본다."""

    async def test_the_confirm_token_is_spent(self):
        clock = Clock()
        gate = OrderGate(OrderPolicy(), monotonic=clock)
        call = OrderCall("order_buy_order", BUY_PARAMS)
        token = gate.issue(call)["confirm_token"]
        with pytest.raises(OrderOutcomeUnknown):
            await gate.send(call, token, require_token=True, sender=_times_out)
        clock.now += 11  # 중복 창(10초)은 지났고 토큰(120초)은 아직 살아 있다
        with pytest.raises(OrderRejected, match="이미 쓴"):
            await gate.send(call, token, require_token=True, sender=_sender)

    async def test_it_counts_toward_the_daily_limit(self):
        gate = OrderGate(OrderPolicy(require_confirm=False, daily_order_limit=1))
        call = OrderCall("order_buy_order", BUY_PARAMS)
        with pytest.raises(OrderOutcomeUnknown):
            await gate.send(call, None, require_token=False, sender=_times_out)
        assert any("DAILY_ORDER_LIMIT" in problem for problem in await gate.problems(call))


def test_the_daily_limit_resets_at_midnight_in_korea():
    assert OrderGate(OrderPolicy())._now().utcoffset() == timedelta(hours=9)


class TestGate:
    async def test_same_order_while_the_first_is_in_flight_is_refused(self):
        gate = OrderGate(OrderPolicy(require_confirm=False))
        call = OrderCall("order_buy_order", BUY_PARAMS)
        release, sent = asyncio.Event(), []

        async def slow_sender():
            sent.append(1)
            await release.wait()
            return {"return_code": 0}

        first = asyncio.create_task(
            gate.send(call, None, require_token=False, sender=slow_sender)
        )
        while not sent:
            await asyncio.sleep(0)
        with pytest.raises(OrderRejected, match="중복"):
            await asyncio.wait_for(
                gate.send(call, None, require_token=False, sender=slow_sender), 2.0
            )
        release.set()
        await first
        assert sent == [1]

    async def test_same_order_within_the_window_is_refused(self):
        clock = Clock()
        gate = OrderGate(OrderPolicy(require_confirm=False), monotonic=clock)
        call = OrderCall("order_buy_order", BUY_PARAMS)
        await gate.send(call, None, require_token=False, sender=_sender)
        clock.now += 9.9
        with pytest.raises(ValueError, match="중복"):
            await gate.send(call, None, require_token=False, sender=_sender)
        clock.now += 0.1
        await gate.send(call, None, require_token=False, sender=_sender)

    async def test_normalised_equal_orders_count_as_the_same(self):
        gate = OrderGate(OrderPolicy(require_confirm=False), monotonic=Clock())
        await gate.send(OrderCall("order_buy_order", BUY_PARAMS), None,
                        require_token=False, sender=_sender)  # fmt: skip
        same = {**BUY_PARAMS, "ord_qty": 10, "cond_uv": ""}
        with pytest.raises(ValueError, match="중복"):
            await gate.send(OrderCall("order_buy_order", same), None,
                            require_token=False, sender=_sender)  # fmt: skip

    @pytest.mark.parametrize(
        ("tool", "change"),
        [
            ("order_buy_order", {"ord_qty": "11"}),
            ("order_sell_order", {}),
            ("credit_order_margin_buy_order", {}),
        ],
    )
    async def test_a_different_order_is_not_a_duplicate(self, tool, change):
        gate = OrderGate(OrderPolicy(require_confirm=False), monotonic=Clock())
        await gate.send(OrderCall("order_buy_order", BUY_PARAMS), None,
                        require_token=False, sender=_sender)  # fmt: skip
        await gate.send(OrderCall(tool, {**BUY_PARAMS, **change}), None,
                        require_token=False, sender=_sender)  # fmt: skip

    async def test_zero_turns_it_off(self):
        gate = OrderGate(OrderPolicy(require_confirm=False, duplicate_window=0))
        call = OrderCall("order_buy_order", BUY_PARAMS)
        await gate.send(call, None, require_token=False, sender=_sender)
        await gate.send(call, None, require_token=False, sender=_sender)

    async def test_a_refused_order_is_not_remembered(self):
        gate = OrderGate(OrderPolicy(require_confirm=False, max_order_qty=1), monotonic=Clock())
        call = OrderCall("order_buy_order", BUY_PARAMS)
        with pytest.raises(ValueError, match="MAX_ORDER_QTY"):
            await gate.send(call, None, require_token=False, sender=_sender)
        assert gate.duplicate_of_recent(call) is None

    async def test_zero_remembers_nothing(self):
        gate = OrderGate(OrderPolicy(require_confirm=False, duplicate_window=0))
        await gate.send(OrderCall("order_buy_order", BUY_PARAMS), None,
                        require_token=False, sender=_sender)  # fmt: skip
        assert gate._recent == {}

    async def test_window_counts_from_the_answer_not_the_send(self):
        clock = Clock()
        gate = OrderGate(OrderPolicy(require_confirm=False), monotonic=clock)
        call = OrderCall("order_buy_order", BUY_PARAMS)

        async def slow():
            clock.now += 25  # a slow reply, longer than the 10 s window
            return {"return_code": 0}

        await gate.send(call, None, require_token=False, sender=slow)
        clock.now += 1
        with pytest.raises(ValueError, match="중복"):
            await gate.send(call, None, require_token=False, sender=_sender)


class TestUnknownOutcome:
    """A send that ends without Kiwoom's answer may have placed the order."""

    async def test_timeout_is_refused_as_unknown_and_blocks_an_immediate_retry(self, tmp_path):
        clock = Clock()
        log = tmp_path / "a.jsonl"
        gate = OrderGate(OrderPolicy(require_confirm=False), monotonic=clock,
                         audit=AuditLog(log))  # fmt: skip
        call = OrderCall("order_buy_order", BUY_PARAMS)

        async def times_out():
            clock.now += 30  # the HTTP timeout, well past the 10 s window
            raise httpx.ReadTimeout("timed out")

        with pytest.raises(OrderRejected, match="주문 결과 불명") as info:
            await gate.send(call, None, require_token=False, sender=times_out)
        assert isinstance(info.value, OrderOutcomeUnknown)
        assert "get_orders" in str(info.value)
        assert isinstance(info.value.__cause__, httpx.ReadTimeout)

        lines = [json.loads(line) for line in log.read_text(encoding="utf-8").splitlines()]
        (failed,) = lines
        assert failed["event"] == "failed" and failed["outcome"] == "unknown"
        assert "ReadTimeout" in failed["error"]

        with pytest.raises(OrderRejected, match="중복"):
            await gate.send(call, None, require_token=False, sender=_sender)

    async def test_kiwoom_error_is_passed_on_unchanged(self):
        gate = OrderGate(OrderPolicy(require_confirm=False), monotonic=Clock())
        error = KiwoomAPIError(20, "주문 실패")

        async def answers_with_an_error():
            raise error

        with pytest.raises(KiwoomAPIError) as info:
            await gate.send(OrderCall("order_buy_order", BUY_PARAMS), None,
                            require_token=False, sender=answers_with_an_error)  # fmt: skip
        assert info.value is error
        assert not isinstance(info.value, OrderRejected)

    async def test_through_the_server_it_is_a_tool_error(self, httpx_mock):
        mock_token(httpx_mock)
        httpx_mock.add_exception(httpx.ReadTimeout("timed out"), url=ORDR)
        api = AsyncKiwoomAPI("key", "secret", is_mock=True)
        await api.login()
        try:
            policy = OrderPolicy(require_confirm=False)
            app, _ = build_server(api, allow_live_orders=True, order_policy=policy)
            text = await refused(app, "order_buy_order", {"params": BUY_PARAMS})
            assert "주문 결과 불명" in text and "get_orders" in text
            assert "중복" in await refused(app, "order_buy_order", {"params": BUY_PARAMS})
            assert len(order_requests(httpx_mock)) == 1
        finally:
            await api.close()


class TestPolicy:
    def test_default_is_ten_seconds(self):
        assert OrderPolicy.from_env(is_mock=True, env={}).duplicate_window == 10
        assert OrderPolicy.from_env(is_mock=False, env={}).duplicate_window == 10

    def test_env(self):
        env = {DUPLICATE_WINDOW_ENV: "30"}
        assert OrderPolicy.from_env(is_mock=False, env=env).duplicate_window == 30
        env = {DUPLICATE_WINDOW_ENV: "0"}
        assert OrderPolicy.from_env(is_mock=False, env=env).duplicate_window == 0

    @pytest.mark.parametrize("value", ["-1", "ten", "1.5"])
    def test_bad_value(self, value):
        with pytest.raises(ValueError, match=DUPLICATE_WINDOW_ENV):
            OrderPolicy.from_env(is_mock=False, env={DUPLICATE_WINDOW_ENV: value})


@pytest.fixture
async def api(httpx_mock):
    mock_token(httpx_mock)
    mock_orders(httpx_mock)
    mock_lookups(httpx_mock)
    api = AsyncKiwoomAPI("key", "secret", is_mock=True)
    await api.login()
    yield api
    await api.close()


class TestThroughTheServer:
    async def test_second_preview_and_token_cannot_resend_the_same_order(self, httpx_mock, api):
        app, _ = build_server(api, allow_live_orders=True, order_policy=OrderPolicy())
        args = {"stock": "005930", "side": "buy", "qty": 10, "price": 70000}
        first = await ok(app, "order_preview", args)
        await ok(app, "place_order", {**args, "confirm_token": first["confirm_token"]})
        second = await ok(app, "order_preview", args)
        assert any("중복" in w for w in second["warnings"])
        text = await refused(app, "place_order", {**args, "confirm_token": second["confirm_token"]})
        assert "중복" in text
        assert len(order_requests(httpx_mock)) == 1

    async def test_raw_tool_without_confirm_is_deduplicated_too(self, httpx_mock, api):
        policy = OrderPolicy(require_confirm=False)
        app, _ = build_server(api, allow_live_orders=True, order_policy=policy)
        await ok(app, "order_buy_order", {"params": BUY_PARAMS})
        await refused(app, "order_buy_order", {"params": BUY_PARAMS})
        await refused(app, "order_buy_order", BUY_PARAMS)  # flat arguments, same body
        assert len(order_requests(httpx_mock)) == 1

    async def test_preview_alone_never_counts_as_a_send(self, httpx_mock, api):
        policy = OrderPolicy(require_confirm=False)
        app, _ = build_server(api, allow_live_orders=True, order_policy=policy)
        await ok(app, "order_preview", BUY)
        await ok(app, "order_buy_order", {"params": BUY_PARAMS})
