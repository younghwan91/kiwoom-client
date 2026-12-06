"""spec/responses.py (scripts/build_response_types.py) — 카탈로그와 같고 mypy 가 읽는다.

``TypedKiwoomAPI`` 는 이 TypedDict 를 반환 타입으로 쓰고, ``KiwoomAPI`` 는
``dict[str, Any]`` 그대로다.
"""

from __future__ import annotations

import importlib.util
import re
import sys
from pathlib import Path
from typing import get_type_hints

import pytest

from kiwoom_client import AsyncKiwoomAPI, KiwoomAPI, spec
from kiwoom_client.spec import responses
from kiwoom_client.typed import AsyncTypedKiwoomAPI, TypedKiwoomAPI

_SCRIPT = Path(__file__).resolve().parent.parent / "scripts" / "build_response_types.py"

#: 처음(0.6.0) 내보낸 이름 — 그대로 남아 있어야 ``cast(...)`` 쓰던 코드가 안 깨진다.
_V060_NAMES = {
    "AccountEvaluationItem",
    "AccountEvaluationResponse",
    "BasicStockInfoResponse",
    "BuyOrderResponse",
    "DepositDetailItem",
    "DepositDetailResponse",
    "EvaluationBalanceDetailItem",
    "EvaluationBalanceDetailResponse",
    "StockDailyChartItem",
    "StockDailyChartResponse",
    "StockMinuteChartItem",
    "StockMinuteChartResponse",
    "StockQuoteResponse",
    "TopVolumeTodayItem",
    "TopVolumeTodayResponse",
    "UnfilledOrdersItem",
    "UnfilledOrdersResponse",
}


@pytest.fixture(scope="module")
def build():
    module_spec = importlib.util.spec_from_file_location("build_response_types", _SCRIPT)
    assert module_spec is not None and module_spec.loader is not None
    module = importlib.util.module_from_spec(module_spec)
    sys.modules["build_response_types"] = module
    module_spec.loader.exec_module(module)
    return module


def test_responses_module_is_up_to_date(build):
    assert Path(responses.__file__).read_text(encoding="utf-8") == build.render(), (
        "`uv run python scripts/build_response_types.py` 로 다시 만들 것"
    )


def test_every_rest_endpoint_has_a_response_type(build):
    endpoints = build.endpoints()
    assert len(endpoints) == len(spec.endpoint_index())
    for module_path, method, api_id in endpoints:
        name, item_name = build.type_names(module_path, method)
        hints = get_type_hints(getattr(responses, name))
        assert hints["return_code"] is int, name
        assert hints["cont-yn"] is str, name
        tr = spec.get(api_id)
        assert {f.id for f in tr.response if f.parent is None} <= set(hints), api_id
        for f in tr.response:
            if f.type == "list":
                item = getattr(responses, item_name)
                assert hints[f.id] == list[item], api_id
                children = {c.id for c in tr.response if c.parent == f.id}
                assert children == set(get_type_hints(item)), api_id


def test_names_are_unique_and_v060_names_stay(build):
    names = [build.type_names(m, meth)[0] for m, meth, _ in build.endpoints()]
    assert len(names) == len(set(names))
    assert set(responses.__all__) >= _V060_NAMES
    # 국내와 메서드 이름이 겹치는 미국주식은 US 를 앞에 붙인다.
    assert build.type_names("us.order", "buy_order") == ("USBuyOrderResponse", "USBuyOrderItem")


def test_list_field_points_at_item_type():
    hints = get_type_hints(responses.StockDailyChartResponse)
    assert hints["stk_dt_pole_chart_qry"] == list[responses.StockDailyChartItem]
    assert get_type_hints(responses.StockDailyChartItem)["cur_prc"] is str


def test_non_identifier_keys_use_functional_syntax():
    hints = get_type_hints(responses.BasicStockInfoResponse)
    assert {"250hgst", "stk_cd", "next-key"} <= set(hints)
    # 식별자 키는 클래스 문법이라 필드 설명이 독스트링으로 IDE 에 보인다 (설명은 카탈로그에서).
    src = Path(responses.__file__).read_text(encoding="utf-8")
    assert '    cur_prc: str\n    """현재가' in src


def test_typed_facades_are_plain_subclasses():
    # 런타임은 그대로 — 메서드도 응답도 KiwoomAPI 와 같다. 다른 것은 스텁(typed.pyi)뿐.
    assert TypedKiwoomAPI.__mro__[1] is KiwoomAPI
    assert AsyncTypedKiwoomAPI.__mro__[1] is AsyncKiwoomAPI
    for cls in (TypedKiwoomAPI, AsyncTypedKiwoomAPI):
        assert all(name.startswith("__") for name in vars(cls)), cls


_SNIPPET = """\
from typing import Any
from kiwoom_client import KiwoomAPI, to_dataframe
from kiwoom_client.typed import AsyncTypedKiwoomAPI, TypedKiwoomAPI

def take(d: dict[str, Any]) -> None: ...

def plain(api: KiwoomAPI) -> None:
    resp = api.chart.stock_daily_chart(stk_cd='005930')
    reveal_type(resp)
    resp['not_in_catalog']
    take(resp)

def typed(api: TypedKiwoomAPI) -> None:
    resp = api.chart.stock_daily_chart(stk_cd='005930', base_dt='20260326', upd_stkpc_tp='1')
    reveal_type(resp['stk_dt_pole_chart_qry'][0]['cur_prc'])
    reveal_type(resp['return_code'])
    reveal_type(api.stock_info.basic_stock_info(stk_cd='005930')['250hgst'])
    reveal_type(api.us.chart.daily_chart(stex_tp='NASD', stk_cd='AAPL'))
    to_dataframe(resp)
    resp['stk_dt_pole_chart_qry'][0]['cur_prcc']  # E: 오타 키

async def typed_async(api: AsyncTypedKiwoomAPI) -> None:
    resp = await api.chart.stock_daily_chart(stk_cd='005930')
    reveal_type(resp)
    async with api as again:
        reveal_type(await again.order.buy_order(stk_cd='005930'))
"""


def test_mypy_reads_the_types(tmp_path):
    api = pytest.importorskip("mypy.api")
    snippet = tmp_path / "snippet.py"
    snippet.write_text(_SNIPPET, encoding="utf-8")
    stdout, _, _ = api.run([str(snippet), "--no-error-summary", "--hide-error-context"])
    revealed = re.findall(r":(\d+): note: Revealed type is \"(.*)\"", stdout)
    by_line = dict(revealed)
    # KiwoomAPI 는 그대로 dict[str, Any] — 모르는 키·dict 인자도 지금처럼 통과한다.
    assert by_line["9"] == "dict[str, Any]", stdout
    # mypy 버전에 따라 "builtins.str" 또는 "str" 로 찍는다.
    assert re.fullmatch(r"(builtins\.)?str", by_line["15"]), stdout
    assert re.fullmatch(r"(builtins\.)?int", by_line["16"]), stdout
    assert re.fullmatch(r"(builtins\.)?str", by_line["17"]), stdout
    assert "USDailyChartResponse" in by_line["18"], stdout
    assert "StockDailyChartResponse" in by_line["24"], stdout
    assert "BuyOrderResponse" in by_line["26"], stdout
    errors = [ln for ln in stdout.splitlines() if ": error:" in ln]
    assert len(errors) == 1 and ":20:" in errors[0] and "cur_prcc" in errors[0], stdout
