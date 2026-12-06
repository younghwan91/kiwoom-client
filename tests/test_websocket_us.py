"""US-stock (미국주식) WebSocket: ``/api/us/websocket``, FE/FT/F4/F5, ``GCNSR*`` condition search.

메시지 모양의 근거는 키움 공식 저장소 예제(``examples/미국주식/실시간시세``·``조건검색``)다
— ``item`` 은 ``{"jmcode", "stex_tp"}`` 맵, 조건검색 ``trnm`` 은 ``G`` 접두.
실서버로는 확인하지 않았다.
"""

from __future__ import annotations

import asyncio

import pytest

from kiwoom_client import AsyncKiwoomAPI, KiwoomAPI
from kiwoom_client.config import SERVERS
from kiwoom_client.demo import DEMO_KEY, DemoBackend
from kiwoom_client.demo.websocket import US_CONDITIONS, US_UNIVERSE, DemoWebSocket
from kiwoom_client.overseas import US_MODULE_NAMES, USConditionSearch
from kiwoom_client.websocket import (
    REALTIME_TYPES,
    US_REALTIME_TYPES,
    KiwoomWebSocket,
    us_item,
)
from tests.demo_support import no_network  # noqa: F401
from tests.test_websocket import FakeKiwoomServer, _until

NVDA = {"jmcode": "NVDA", "stex_tp": "ND"}


class TestUrl:
    def test_us_market_picks_the_us_socket_on_the_same_hosts(self):
        assert KiwoomWebSocket("t", market="us").ws_url == (
            "wss://api.kiwoom.com:10000/api/us/websocket"
        )
        assert KiwoomWebSocket("t", is_mock=True, market="us").ws_url == (
            "wss://mockapi.kiwoom.com:10000/api/us/websocket"
        )
        assert SERVERS.ws_us_prod_url == KiwoomWebSocket.US_PROD_WS_URL

    def test_domestic_stays_the_default(self):
        ws = KiwoomWebSocket("t")
        assert ws.market == "domestic"
        assert ws.ws_url == KiwoomWebSocket.PROD_WS_URL

    def test_explicit_url_wins(self):
        assert KiwoomWebSocket("t", ws_url="ws://x", market="us").ws_url == "ws://x"

    def test_unknown_market_is_rejected(self):
        with pytest.raises(ValueError, match="market"):
            KiwoomWebSocket("t", market="kr")  # type: ignore[arg-type]


class TestCreateWebsocket:
    async def test_sync_client(self):
        with KiwoomAPI("k", "s") as api:
            api._auth._token = "tok-a"
            assert api.create_websocket().ws_url == KiwoomWebSocket.PROD_WS_URL
            us = api.create_websocket(market="us")
            assert us.market == "us"
            assert us.ws_url == KiwoomWebSocket.US_PROD_WS_URL
            assert us.access_token == "tok-a"
            api._auth._token = "tok-b"
            assert us.token_provider is not None
            assert await us.token_provider() == "tok-b"

    async def test_async_client_mock_server(self):
        async with AsyncKiwoomAPI("k", "s", is_mock=True) as api:
            api._auth._token = "tok-a"
            us = await api.create_websocket(market="us")
            assert us.ws_url == KiwoomWebSocket.US_MOCK_WS_URL
            assert us.token_provider is not None


class TestUsItem:
    def test_builds_the_official_map(self):
        assert us_item("NVDA", "ND") == NVDA

    @pytest.mark.parametrize(("code", "stex_tp"), [("", "ND"), ("NVDA", "NASDAQ"), ("NVDA", "")])
    def test_rejects_bad_input(self, code, stex_tp):
        with pytest.raises(ValueError):
            us_item(code, stex_tp)

    def test_us_types_are_separate_from_the_domestic_table(self):
        assert set(US_REALTIME_TYPES) == {"FE", "FT", "F4", "F5"}
        assert not set(US_REALTIME_TYPES) & set(REALTIME_TYPES)


class TestSubscribe:
    async def test_reg_payload_matches_the_official_example(self):
        """examples/미국주식/실시간시세/subscribe_overseas_trade_price_async.py 의 REG 와 같다."""
        async with FakeKiwoomServer() as server:
            ws = KiwoomWebSocket("tok", ws_url=server.url, market="us")
            await ws.connect()
            await ws.subscribe("FE", us_item("NVDA", "ND"))
            await _until(lambda: server.sent("REG"))
            await ws.disconnect()

        assert server.sent("REG") == [{
            "trnm": "REG", "grp_no": "1", "refresh": "1",
            "data": [{"item": [NVDA], "type": ["FE"]}],
        }]  # fmt: skip

    async def test_several_items_and_types(self):
        async with FakeKiwoomServer() as server:
            ws = KiwoomWebSocket("tok", ws_url=server.url, market="us")
            await ws.connect()
            await ws.subscribe(["FE", "FT"], [us_item("NVDA", "ND"), us_item("KO", "NY")])
            await ws.unsubscribe("FT", us_item("KO", "NY"))
            await _until(lambda: server.sent("REMOVE"))
            await ws.disconnect()

        assert server.sent("REG")[0]["data"] == [{
            "item": [NVDA, {"jmcode": "KO", "stex_tp": "NY"}], "type": ["FE", "FT"],
        }]  # fmt: skip
        assert server.sent("REMOVE")[0]["data"] == [{
            "item": [{"jmcode": "KO", "stex_tp": "NY"}], "type": ["FT"],
        }]  # fmt: skip
        assert len(ws._registered) == 3

    async def test_plain_code_on_the_us_socket_is_refused_before_sending(self):
        async with FakeKiwoomServer() as server:
            ws = KiwoomWebSocket("tok", ws_url=server.url, market="us")
            await ws.connect()
            with pytest.raises(ValueError, match="us_item"):
                await ws.subscribe("FE", "NVDA")
            await ws.disconnect()
        assert server.sent("REG") == []

    async def test_key_order_of_a_map_does_not_duplicate_a_registration(self):
        async with FakeKiwoomServer() as server:
            ws = KiwoomWebSocket("tok", ws_url=server.url, market="us")
            await ws.connect()
            await ws.subscribe("FE", {"jmcode": "NVDA", "stex_tp": "ND"})
            await ws.subscribe("FE", {"stex_tp": "ND", "jmcode": "NVDA"})
            assert len(ws._registered) == 1
            await ws.unsubscribe("FE", NVDA)
            assert ws._registered == {}
            await ws.disconnect()


class TestNamedFields:
    @pytest.mark.parametrize(
        ("data_type", "values", "expected"),
        [
            (
                "FE",
                {"10": "+187.25", "51020": "093001"},
                {"현재가": "+187.25", "현지 체결시간": "093001"},
            ),
            (
                "FT",
                {"41": "187.26", "51": "187.25"},
                {"매도1호가": "187.26", "매수1호가": "187.25"},
            ),
            ("F4", {"9203": "0000123", "913": "접수"}, {"주문번호": "0000123", "주문상태": "접수"}),
            ("F5", {"9203": "0000123"}, None),
        ],
    )
    async def test_us_types_decode_from_the_catalog(self, data_type, values, expected):
        async with FakeKiwoomServer() as server:
            ws = KiwoomWebSocket("tok", ws_url=server.url, market="us")
            named: list[dict] = []
            raw: list[dict] = []
            ws.on(data_type, named.append, named=True)
            ws.on(data_type, raw.append)
            await ws.connect()
            listener = asyncio.create_task(ws.listen())
            await server.push({"trnm": "REAL", "data": [
                {"type": data_type, "name": "x", "item": "NVDA", "values": values},
            ]})  # fmt: skip
            await _until(lambda: named and raw)
            await ws.disconnect()
            await asyncio.wait_for(listener, 2)

        assert raw[0]["values"] == values
        if expected is not None:
            assert named[0]["values"] == expected
        else:  # every key relabelled away from its FID
            assert not set(named[0]["values"]) & set(values)


class TestReconnect:
    async def test_us_maps_are_restored_as_maps(self):
        async with FakeKiwoomServer() as server:
            ws = KiwoomWebSocket("tok", ws_url=server.url, reconnect_delay=0.01, market="us")
            await ws.connect()
            await ws.subscribe("FE", us_item("NVDA", "ND"))
            await ws.subscribe("FT", us_item("KO", "NY"), grp_no="2")
            await _until(lambda: len(server.sent("REG")) == 2)
            listener = asyncio.create_task(ws.listen())

            for conn in list(server._conns):
                await conn.close()
            await _until(lambda: server.logins == 2 and len(server.sent("REG")) == 4)
            await ws.disconnect()
            await asyncio.wait_for(listener, 2)

        first, restored = server.sent("REG")[:2], server.sent("REG")[2:]
        assert restored == first


class TestUsConditionSearch:
    def test_payloads_use_the_g_prefixed_trnm_names(self):
        """trnm 은 examples/미국주식/조건검색/*.py 의 GCNSRLST·GCNSRREQ·GCNSRCLR."""
        cs = USConditionSearch()
        assert cs.condition_list() == {"trnm": "GCNSRLST"}
        assert cs.condition_search("3") == {
            "trnm": "GCNSRREQ", "seq": "3", "search_type": "0", "cont_yn": "N", "next_key": "",
        }  # fmt: skip
        assert cs.condition_search_realtime("3") == {
            "trnm": "GCNSRREQ", "seq": "3", "search_type": "1",
        }  # fmt: skip
        assert cs.condition_search_cancel("3") == {"trnm": "GCNSRCLR", "seq": "3"}

    def test_reachable_as_api_us_but_not_a_rest_module(self):
        with KiwoomAPI("k", "s") as api:
            assert isinstance(api.us.condition_search, USConditionSearch)
            assert api.us.condition_search is api.us.condition_search
        assert "condition_search" not in US_MODULE_NAMES

    def test_never_builds_an_order(self):
        """F4/F5·조건검색은 수신·조회 전용 — 어떤 페이로드도 주문 TR 이 아니다."""
        cs = USConditionSearch()
        frames = [
            cs.condition_list(), cs.condition_search("0"),
            cs.condition_search_realtime("0"), cs.condition_search_cancel("0"),
        ]  # fmt: skip
        assert {f["trnm"] for f in frames} == {"GCNSRLST", "GCNSRREQ", "GCNSRCLR"}


@pytest.mark.usefixtures("no_network")
class TestDemo:
    async def test_fe_and_ft_push_synthetic_dollar_prices(self):
        ws = DemoWebSocket(DemoBackend(seed=1), market="us")
        assert ws.market == "us"
        fe: list[dict] = []
        ft: list[dict] = []
        ws.on("FE", fe.append, named=True)
        ws.on("FT", ft.append)
        async with ws:
            listener = asyncio.create_task(ws.listen())
            await ws.subscribe(["FE", "FT"], us_item("NVDA", "ND"))
            await _until(lambda: fe and ft)
        await asyncio.wait_for(listener, 1)
        assert fe[0]["item"] == "NVDA"
        price = float(fe[0]["values"]["현재가"].lstrip("+-"))
        assert 20 * 0.98 <= price <= 500 * 1.02
        assert float(ft[0]["values"]["41"]) > float(ft[0]["values"]["51"])  # 매도1 > 매수1

    async def test_order_notices_never_push_in_the_demo(self):
        ws = DemoWebSocket(DemoBackend(), market="us")
        seen: list[dict] = []
        ws.on("F4", seen.append)
        ws.on("F5", seen.append)
        async with ws:
            listener = asyncio.create_task(ws.listen())
            await ws.subscribe(["F4", "F5"], us_item("NVDA", "ND"))
            await asyncio.sleep(0.5)
        await asyncio.wait_for(listener, 1)
        assert seen == []

    async def test_condition_list_search_and_cancel(self):
        ws = DemoWebSocket(DemoBackend(), market="us")
        frames: dict[str, dict] = {}
        for trnm in ("GCNSRLST", "GCNSRREQ", "GCNSRCLR"):
            ws.on_trnm(trnm, lambda f, t=trnm: frames.__setitem__(t, f))
        cs = USConditionSearch()
        async with ws:
            listener = asyncio.create_task(ws.listen())
            await ws.send(cs.condition_list())
            await ws.send(cs.condition_search("0"))
            await ws.send(cs.condition_search_cancel("0"))
            await _until(lambda: len(frames) == 3)
        await asyncio.wait_for(listener, 1)
        assert frames["GCNSRLST"]["data"] == [list(c) for c in US_CONDITIONS]
        rows = frames["GCNSRREQ"]["data"]
        assert [r["9001"] for r in rows] == [c for c, _s, _n in US_UNIVERSE[:3]]
        assert all(r["stex_tp"] in ("ND", "NY") for r in rows)
        assert frames["GCNSRREQ"][DEMO_KEY]

    async def test_demo_client_opens_a_us_socket(self):
        with KiwoomAPI.demo() as api:
            ws = api.create_websocket(market="us")
        assert isinstance(ws, DemoWebSocket) and ws.market == "us"
        async with AsyncKiwoomAPI.demo() as aapi:
            aws = await aapi.create_websocket(market="us")
        assert aws.market == "us"

    async def test_domestic_demo_socket_ignores_us_condition_frames(self):
        ws = DemoWebSocket(DemoBackend())
        seen: list[dict] = []
        ws.on_trnm("GCNSRLST", seen.append)
        async with ws:
            listener = asyncio.create_task(ws.listen())
            await ws.send(USConditionSearch().condition_list())
            await asyncio.sleep(0.1)
        await asyncio.wait_for(listener, 1)
        assert seen == []
