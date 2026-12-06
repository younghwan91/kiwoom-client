"""미국주식 (``api.us.*``) 모듈 — 모든 메서드가 맞는 URL·api-id 로 나가는지 (pytest-httpx 목).

실서버로 확인한 적은 없다 (실서버 미검증). 여기서는 전송 모양만 본다: POST, ``api-id`` 헤더,
요청 필드가 그대로 JSON 본문이 되는지, 연속조회 헤더, sync·async 둘 다.
"""

from __future__ import annotations

import inspect
import json
import keyword

import pytest

from kiwoom_client import AsyncKiwoomAPI, KiwoomAPI, spec
from kiwoom_client._registry import MODULE_NAMES, REST_MODULE_PATHS, module_at
from kiwoom_client.mcp.tools import discover_rest_tools
from kiwoom_client.overseas import US_MODULE_NAMES, USStock

BASE = "https://mockapi.kiwoom.com"
TOKEN_URL = f"{BASE}/oauth2/token"

US_PATHS = [p for p in REST_MODULE_PATHS if p.startswith("us.")]

#: (모듈 경로, 메서드, api_id) — 미국주식 REST 메서드 전부.
US_METHODS = sorted(
    (module, method, api_id)
    for (module, method), api_id in spec.endpoint_index().items()
    if module.startswith("us.")
)


def _token(httpx_mock) -> None:
    httpx_mock.add_response(
        url=TOKEN_URL, json={"token": "t", "token_type": "Bearer", "expires_dt": "20991231235959"}
    )


@pytest.fixture
def api(httpx_mock):
    _token(httpx_mock)
    client = KiwoomAPI("key", "secret", is_mock=True)
    client.login()
    yield client
    client.close()


def test_us_module_set():
    assert [p.removeprefix("us.") for p in US_PATHS] == list(US_MODULE_NAMES)
    assert len(US_METHODS) == 121
    # api_id 는 usa*/ust* 이고 한 메서드에 하나씩이다.
    ids = [api_id for _, _, api_id in US_METHODS]
    assert len(ids) == len(set(ids))
    assert all(i[:3] in {"usa", "ust"} and i[3:].isdigit() and len(i) == 8 for i in ids)


def test_every_us_rest_tr_in_the_catalog_has_a_method():
    wrapped = {api_id for _, _, api_id in US_METHODS}
    cataloged = {
        a for a in spec.api_ids()
        if spec.get(a).url.startswith("/api/us/") and spec.get(a).transport == "rest"
    }
    assert wrapped == cataloged


def test_resource_urls_by_module():
    expected = {
        "account": "/api/us/acnt",
        "chart": "/api/us/chart",
        "currency_exchange": "/api/us/exchange",
        "investment_info": "/api/us/invtinfo",
        "market": "/api/us/mrkcond",
        "order": "/api/us/ordr",
        "ranking": "/api/us/rkinfo",
        "sector": "/api/us/sect",
        "stock_info": "/api/us/stkinfo",
        "watchlist": "/api/us/watchlist",
    }
    us = USStock(object())  # type: ignore[arg-type]
    assert {name: getattr(us, name).RESOURCE_URL for name in US_MODULE_NAMES} == expected


def test_docstrings_name_the_tr_in_korean_and_english():
    api = KiwoomAPI("k", "s", is_mock=True)
    for module, method, api_id in US_METHODS:
        doc = inspect.getdoc(getattr(module_at(api, module), method)) or ""
        first = doc.splitlines()[0]
        assert first.startswith(spec.get(api_id).name + " ("), (module, method, first)
        assert first.endswith(")"), first


@pytest.mark.parametrize(("module", "method", "api_id"), US_METHODS, ids=lambda v: str(v))
def test_every_us_method_posts_to_its_url_with_its_api_id(httpx_mock, api, module, method, api_id):
    url = spec.get(api_id).url
    httpx_mock.add_response(
        url=f"{BASE}{url}", method="POST", json={"return_code": 0, "return_msg": "OK"}
    )
    result = getattr(module_at(api, module), method)(stk_cd="AAPL")
    assert result["return_code"] == 0
    request = httpx_mock.get_requests()[-1]
    assert request.method == "POST"
    assert request.url.path == url
    assert request.headers["api-id"] == api_id
    assert request.headers["cont-yn"] == "N"
    assert json.loads(request.content) == {"stk_cd": "AAPL"}


def test_continuation_headers_and_reserved_word_fields(httpx_mock, api):
    # usa21670 의 요청 필드 ``from`` 은 파이썬 예약어 — 예전 철자 **{...} 도 그대로 된다.
    httpx_mock.add_response(
        url=f"{BASE}/api/us/acnt",
        json={"return_code": 0, "return_msg": "OK"},
        headers={"cont-yn": "Y", "next-key": "K2"},
    )
    api.us.account.daily_account_return(
        cont_yn="Y", next_key="K1", **{"from": "20261101", "to": "20261130"}
    )
    request = httpx_mock.get_requests()[-1]
    assert request.headers["cont-yn"] == "Y"
    assert request.headers["next-key"] == "K1"
    assert json.loads(request.content) == {"from": "20261101", "to": "20261130"}


#: 요청 필드에 파이썬 예약어가 있는 TR 과 그 메서드 — 지금은 계좌 수익률 6개의 ``from``.
KEYWORD_FIELD_METHODS = sorted(
    (module, method, api_id, fid)
    for (module, method), api_id in spec.endpoint_index().items()
    for fid in (f.id for f in spec.get(api_id).request_fields)
    if keyword.iskeyword(fid)
)


def test_keyword_field_trs_are_the_six_account_returns():
    assert {m[2] for m in KEYWORD_FIELD_METHODS} == {
        "usa21670", "usa21680", "usa21690", "usa21730", "usa21731", "usa21732"
    }


@pytest.mark.parametrize(("module", "method", "api_id", "fid"), KEYWORD_FIELD_METHODS)
def test_keyword_field_accepts_trailing_underscore(httpx_mock, api, module, method, api_id, fid):
    # 예약어 필드가 있는 TR 은 전부 ``from_=`` 을 받아 ``from`` 으로 보낸다 (#210).
    httpx_mock.add_response(json={"return_code": 0, "return_msg": "OK"})
    getattr(module_at(api, module), method)(**{f"{fid}_": "20261101", "to": "20261130"})
    request = httpx_mock.get_requests()[-1]
    assert request.headers["api-id"] == api_id
    assert json.loads(request.content) == {fid: "20261101", "to": "20261130"}
    assert list(json.loads(request.content)) == [fid, "to"]  # 키 순서 유지


def test_keyword_field_both_spellings_is_an_error(httpx_mock, api):
    with pytest.raises(TypeError, match=r"'from_' 와 'from'"):
        api.us.account.daily_account_return(from_="20261101", to="20261130", **{"from": "2026"})
    assert all(r.url.path != "/api/us/acnt" for r in httpx_mock.get_requests())


def test_trailing_underscore_is_left_alone_without_a_keyword_field(httpx_mock, api):
    # 예약어가 아니거나 그 TR 의 카탈로그 필드가 아니면 바꾸지 않는다 — 알아서 고치지 않는다.
    httpx_mock.add_response(json={"return_code": 0, "return_msg": "OK"})
    api.us.account.daily_account_return(from_="20261101", to="20261130", class_="x", stk_cd_="y")
    body = json.loads(httpx_mock.get_requests()[-1].content)
    assert body == {"from": "20261101", "to": "20261130", "class_": "x", "stk_cd_": "y"}


def test_keyword_alias_passes_validate_params(httpx_mock):
    # validate_params 는 번역된 바디를 본다 — from_ 이 '모르는 필드' 로 걸리지 않는다.
    _token(httpx_mock)
    httpx_mock.add_response(json={"return_code": 0, "return_msg": "OK"})
    api = KiwoomAPI("key", "secret", is_mock=True, validate_params="error")
    api.us.account.yearly_stock_return(from_="2025", to="2026", stk_cd="AAPL")
    assert json.loads(httpx_mock.get_requests()[-1].content) == {
        "from": "2025", "to": "2026", "stk_cd": "AAPL"
    }


async def test_async_keyword_field_both_spellings(httpx_mock):
    _token(httpx_mock)
    for _ in range(2):
        httpx_mock.add_response(json={"return_code": 0, "return_msg": "OK"})
    async with AsyncKiwoomAPI("key", "secret", is_mock=True) as api:
        await api.login()
        await api.us.account.monthly_account_return(from_="202611", to="202612")
        await api.us.account.monthly_account_return(**{"from": "202611", "to": "202612"})
        with pytest.raises(TypeError):
            await api.us.account.monthly_account_return(from_="202611", **{"from": "202611"})
    requests = httpx_mock.get_requests()
    bodies = [json.loads(r.content) for r in requests if r.url.path == "/api/us/acnt"]
    assert bodies == [{"from": "202611", "to": "202612"}] * 2


def test_us_namespace_is_lazy_and_cached():
    api = KiwoomAPI("k", "s", is_mock=True)
    assert api.us is api.us
    assert api.us.chart is api.us.chart
    assert api.us.order is not api.order


async def test_async_facade_awaits_us_methods(httpx_mock):
    _token(httpx_mock)
    httpx_mock.add_response(
        url=f"{BASE}/api/us/chart", json={"return_code": 0, "return_msg": "OK", "result_list": []}
    )
    async with AsyncKiwoomAPI("key", "secret", is_mock=True) as api:
        await api.login()
        result = await api.us.chart.daily_chart(stex_tp="NASD", stk_cd="AAPL")
    assert result["result_list"] == []
    request = httpx_mock.get_requests()[-1]
    assert request.headers["api-id"] == "usa06012"


async def test_async_facade_has_every_us_module():
    api = AsyncKiwoomAPI("key", "secret", is_mock=True)
    try:
        for name in US_MODULE_NAMES:
            assert getattr(api.us, name) is getattr(api.us, name)
    finally:
        await api.close()


class TestSpecLookups:
    def test_for_method_resolve_and_method_for(self):
        api = KiwoomAPI("k", "s", is_mock=True)
        assert spec.for_method("us.chart", "daily_chart").api_id == "usa06012"
        assert spec.resolve("us.order.buy_order").api_id == "ust20000"
        assert spec.resolve("api.us.order.buy_order()").api_id == "ust20000"
        assert spec.resolve(api.us.chart.daily_chart).api_id == "usa06012"
        assert spec.method_for("ust20000") == ("us.order", "buy_order")
        # 국내 쪽 같은 이름 메서드는 그대로 국내 TR 이다.
        assert spec.resolve(api.order.buy_order).api_id == "kt10000"

    def test_describe_call_example(self):
        text = spec.describe("usa06012")
        assert text.splitlines()[0] == "usa06012 미국주식 일 차트 — POST /api/us/chart"
        assert "api.us.chart.daily_chart(" in text

    def test_describe_uses_trailing_underscore_for_reserved_words(self):
        line = spec.describe("usa21670").splitlines()[1]
        assert line.strip() == 'api.us.account.daily_account_return(from_="...", to="...")'
        compile(line.strip(), "<describe>", "eval")  # 문법상 맞는 호출 예


class TestMcpDoesNotExposeUsStocks:
    """미국주식은 MCP 도구가 아니다 — 미국주식 주문 가드 설계 전까지 (MCP 설계 문서 참고)."""

    def test_no_us_tools(self):
        tools = discover_rest_tools()
        assert all(not t.module_name.startswith("us") for t in tools)
        assert all(not t.tool_name.startswith("us_") for t in tools)

    def test_registry_module_names_stay_domestic(self):
        assert "us" not in MODULE_NAMES
