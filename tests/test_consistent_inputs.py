"""같은 입력을 CLI·주문 미리보기·의도 도구·서버·doctor 가 똑같이 읽는지 본다.

전부 데모 클라이언트나 가짜 객체다. 키움 서버에는 아무것도 보내지 않는다.
"""

from __future__ import annotations

from datetime import datetime, timezone

import pytest

from kiwoom_client import AsyncKiwoomAPI, KiwoomAPI
from kiwoom_client import cli as kiwoom_cli
from kiwoom_client.demo.backend import DemoBackend, DemoRefusal
from kiwoom_client.mcp import cli as mcp_cli
from kiwoom_client.mcp import server as server_module
from kiwoom_client.mcp.doctor import ERROR, diagnose
from kiwoom_client.mcp.intents.rebalance import Position, plan_rebalance, rebalance_plan
from kiwoom_client.mcp.intents.resolve import resolve_stock as resolve_for_intents
from kiwoom_client.mcp.order_preview import cached_instrument
from kiwoom_client.mcp.order_preview import resolve_stock as resolve_for_orders

ETF = "069500"


class Listing:
    """이름 → 코드 표 하나만 가진 가짜 클라이언트. 코스피·코스닥만 있다."""

    async def stock_code(self, name, **_):
        if name != "SIMPAC":
            raise LookupError(name)
        return "009160"


@pytest.mark.parametrize(
    ("stock", "code"),
    [("005930", "005930"), ("A005930", "005930"), ("a005930", "005930"),
     ("삼성전자", "005930"), ("KODEX 200", ETF)],
)  # fmt: skip
async def test_cli_orders_and_intents_resolve_the_same_code(stock, code):
    async with AsyncKiwoomAPI.demo() as api:
        assert (await resolve_for_intents(api, stock)).code == code
        resolved = await resolve_for_orders(api, {"stock": stock})
        assert resolved.get("stk_cd", resolved["stock"]) == code
    with KiwoomAPI.demo() as sync_api:
        assert kiwoom_cli._resolve_code(sync_api, stock) == code


async def test_a_six_letter_name_is_not_taken_for_a_code():
    resolved = await resolve_for_orders(Listing(), {"stock": "SIMPAC"})
    assert resolved["stk_cd"] == "009160"
    with pytest.raises(ValueError):
        await resolve_for_orders(Listing(), {"stock": "ABCDEF"})


async def test_an_exchange_suffix_is_not_dropped_silently_from_an_order():
    with pytest.raises(ValueError):  # 거래소는 dmst_stex_tp 로 고른다
        await resolve_for_orders(Listing(), {"stock": "005930_NX"})


async def test_an_etf_found_by_name_is_known_as_one():
    async with AsyncKiwoomAPI.demo() as api:
        await resolve_for_orders(api, {"stock": "KODEX 200"})
        assert cached_instrument(api, ETF) == "ETF"


def test_rebalance_leaves_an_etf_price_off_the_stock_tick_table():
    held = [Position(ETF, "KODEX 200", qty=100, sellable_qty=100, price=36855)]
    kwargs = {"targets": {ETF: 0.5}, "prices": {}}
    (as_stock,) = plan_rebalance(held, 0, **kwargs).orders
    (as_etf,) = plan_rebalance(held, 0, **kwargs, other_ticks=frozenset({ETF})).orders
    assert (as_stock["price"], as_etf["price"]) == (36900, 36855)


@pytest.mark.parametrize("target", ["KODEX 200", ETF])
async def test_rebalance_plan_knows_an_etf_given_by_code(target, monkeypatch):
    async def quotes(_api, codes):
        return {code: {"price": 36855, "name": code} for code in codes}

    monkeypatch.setattr("kiwoom_client.mcp.intents.rebalance.fetch_quotes", quotes)
    async with AsyncKiwoomAPI.demo() as api:
        plan = await rebalance_plan(api, {target: 0.5})
    assert [o["price"] for o in plan["orders"] if o["code"] == ETF] == [36855]


def test_demo_accepts_an_etf_price_off_the_stock_tick_table():
    backend = DemoBackend()
    etf, stock = (backend.market.price(code) // 50 * 50 + 5 for code in (ETF, "005930"))
    backend._check_limit_price(ETF, etf)
    with pytest.raises(DemoRefusal, match="호가단위"):
        backend._check_limit_price("005930", stock)


def test_cli_today_is_the_korean_date(monkeypatch):
    class Clock(datetime):
        @classmethod
        def now(cls, tz=None):
            return datetime(2026, 12, 24, 23, 30, tzinfo=timezone.utc).astimezone(tz)

    monkeypatch.setattr(kiwoom_cli, "datetime", Clock)
    assert kiwoom_cli._today() == "20261225"


@pytest.mark.parametrize(
    "bad",
    [{"KIWOOM_MCP_MAX_ORDER_AMOUNT": "abc"}, {"KIWOOM_MCP_MASK_ACCOUNTS": "maybe"}],
    ids=lambda env: next(iter(env)),
)
def test_doctor_reports_settings_the_server_refuses(bad):
    good = {"KIWOOM_APP_KEY": "k", "KIWOOM_APP_SECRET": "s", "KIWOOM_IS_MOCK": "true"}
    assert not diagnose(env=good).failed
    errors = [text for level, text in diagnose(env={**good, **bad}).lines if level == ERROR]
    assert len(errors) == 1 and next(iter(bad)) in errors[0]


def test_server_trims_keys_like_from_env(monkeypatch, capsys):
    started: list[dict] = []
    monkeypatch.setattr(server_module, "run_server", lambda **kwargs: started.append(kwargs))
    monkeypatch.setenv("KIWOOM_IS_MOCK", "true")
    monkeypatch.setenv("KIWOOM_APP_KEY", "fake-key\n")
    monkeypatch.setenv("KIWOOM_APP_SECRET", " fake-secret ")
    mcp_cli.main([])
    assert (started[0]["app_key"], started[0]["app_secret"]) == ("fake-key", "fake-secret")

    monkeypatch.setenv("KIWOOM_APP_KEY", "  ")
    with pytest.raises(SystemExit):
        mcp_cli.main([])
    assert len(started) == 1 and "must be set" in capsys.readouterr().err
