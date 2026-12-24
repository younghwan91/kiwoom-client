"""키움이 보내는 값의 뜻(부호·단위·코드)을 공식 명세의 예시대로 읽는지 본다."""

from __future__ import annotations

import pytest

from kiwoom_client import normalize, spec, to_number
from kiwoom_client.demo.backend import DemoBackend
from kiwoom_client.mcp.intents.conditions import rate_pct
from kiwoom_client.mcp.intents.flow import summarize_flow
from kiwoom_client.mcp.intents.lookup import SNAPSHOT_UNITS, stock_snapshot
from kiwoom_client.mcp.intents.normalize import num
from kiwoom_client.mcp.intents.orders import get_orders
from kiwoom_client.mcp.intents.resolve import resolve_stock


@pytest.mark.parametrize(
    ("text", "number"), [("--44900", -44900), ("--1,100", -1100), ("--0.5", -0.5), ("-7", -7)]
)
def test_a_doubled_minus_is_a_negative_number(text, number):
    """ka10044 공식 예시: 평균가 140000, 현재가 -95100, 평균가대비 "--44900"."""
    assert to_number(text) == number
    assert num(text) == number
    assert normalize({"avg_pric_pre": text}) == {"avg_pric_pre": number}


@pytest.mark.parametrize("text", ["--", "---5", "-+5", "+-5"])
def test_other_sign_runs_stay_text(text):
    assert to_number(text) == text
    assert num(text) is None


def test_flow_counts_doubled_minus_days_and_says_when_a_total_is_partial():
    rows = [{"individual": num("--28837")}, {"individual": num("+500")}, {"individual": None}]
    assert summarize_flow(rows)["individual"] == {
        "net_total": -28337, "buy_days": 1, "sell_days": 1, "missing_days": 1,
    }  # fmt: skip


def test_condition_search_rate_is_in_thousandths():
    """ka10172 공식 예시: 75,000원, -100원, 등락율 "-00000130" 은 -0.13%."""
    assert [rate_pct(v) for v in ("000001500", "-00000130", "000000000", "-1.25", "")] == [
        1.5, -0.13, 0.0, -1.25, None,
    ]  # fmt: skip


def test_demo_condition_rows_match_the_same_rule():
    backend = DemoBackend()
    bar = backend.market.today_bar("005930")
    assert rate_pct(f"{round(bar.change_pct * 1000):09d}") == pytest.approx(bar.change_pct)


def test_codes_and_times_do_not_turn_into_numbers():
    rows = [
        {"item": "005930", "20": "090102", "tm_n": "090010", "9203": "1234567", "trde_tp": "3"},
        {"item": "373220", "20": "152028", "tm_n": "152010", "9203": "12345", "trde_tp": "10"},
    ]
    assert normalize(rows) == [
        {**rows[0], "trde_tp": 3},
        {**rows[1], "9203": 12345, "trde_tp": 10},  # 짧은 값은 전처럼 숫자
    ]


@pytest.mark.parametrize("stock", ["005930_NX", "005930_AL", "A005930_NX", "005930_nx"])
async def test_other_exchanges_are_refused_not_answered_with_krx_data(stock):
    with pytest.raises(ValueError, match="거래소 접미사"):
        await resolve_stock(None, stock)


async def test_snapshot_names_the_units_of_large_figures():
    class Info:
        async def basic_stock_info(self, **_):
            return {"stk_cd": "005930", "mac": "3569930", "flo_stk": "5969783"}

    class Api:
        stock_info = Info()

    out = await stock_snapshot(Api(), "005930")
    assert out["units"] == SNAPSHOT_UNITS and out["mac"] == 3569930
    (mac,) = [f for f in spec.get("ka10001").response if f.id == "mac"]
    assert SNAPSHOT_UNITS["mac"] in mac.desc


async def test_past_open_orders_carry_no_cancel_arguments():
    row = {"ord_no": "0000050", "stk_cd": "A005930", "ord_remnq": "0000000010",
           "oso_qty": "10", "io_tp_nm": "현금매수"}  # fmt: skip

    class Account:
        def __getattr__(self, _name):
            async def answer(**_):
                return {"return_code": 0, "oso": [row], "acnt_ord_cntr_prps_dtl": [row]}

            return answer

    class Api:
        account = Account()

    (today,) = (await get_orders(Api()))["orders"]
    (past,) = (await get_orders(Api(), date_value="2026-01-05"))["orders"]
    assert "cancel_preview_args" in today
    assert past["open_qty"] == 10 and "cancel_preview_args" not in past
