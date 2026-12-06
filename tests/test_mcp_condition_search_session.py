"""Tests for ConditionSearchSession's WebSocket request/response correlation."""

from __future__ import annotations

import asyncio
import contextlib
import json

import pytest
import websockets

from kiwoom_client.demo import DemoBackend
from kiwoom_client.demo.websocket import DemoWebSocket
from kiwoom_client.domestic.condition_search import ConditionSearch
from kiwoom_client.mcp.condition_search_session import (
    ConditionSearchBusy,
    ConditionSearchSession,
    ConditionSearchTimeout,
)
from kiwoom_client.websocket import KiwoomWebSocket
from tests.demo_support import no_network  # noqa: F401


class FakeConditionServer:
    """LOGIN + CNSRLST/CNSRREQ/CNSRCLR 을 흉내내는 로컬 WebSocket 서버."""

    def __init__(self) -> None:
        self.received: list[dict] = []
        self._server: websockets.asyncio.server.Server | None = None
        self._conns: list = []

    async def __aenter__(self) -> FakeConditionServer:
        self._server = await websockets.serve(self._handler, "127.0.0.1", 0)
        return self

    async def __aexit__(self, *args) -> None:
        assert self._server is not None
        self._server.close()
        await self._server.wait_closed()

    @property
    def url(self) -> str:
        assert self._server is not None
        host, port = self._server.sockets[0].getsockname()[:2]
        return f"ws://{host}:{port}"

    async def _handler(self, conn) -> None:
        self._conns.append(conn)
        try:
            async for raw in conn:
                msg = json.loads(raw)
                self.received.append(msg)
                if msg.get("trnm") == "LOGIN":
                    await conn.send(json.dumps(
                        {"trnm": "LOGIN", "return_code": 0, "return_msg": ""}
                    ))
                elif msg.get("trnm") == "CNSRLST":
                    await conn.send(json.dumps({
                        "trnm": "CNSRLST",
                        "data": [["0", "급등주 조건"], ["1", "거래량 급증"]],
                    }))
                elif msg.get("trnm") == "CNSRREQ":
                    # seq "999": 응답은 오지만 다른 seq를 달고 와서 매칭되지 않는
                    # 상황(콜백 응답의 실제 순서 뒤섞임 등)을 흉내낸다.
                    reply_seq = "998" if msg["seq"] == "999" else msg["seq"]
                    await conn.send(json.dumps({
                        "trnm": "CNSRREQ", "seq": reply_seq, "data": [{"jmcode": "005930"}],
                    }))
                # CNSRCLR: 키움 프로토콜상 ack 프레임 없음 — 응답하지 않는다.
        except websockets.ConnectionClosed:
            pass

    async def close_all_connections(self) -> None:
        for conn in list(self._conns):
            with contextlib.suppress(websockets.ConnectionClosed):
                await conn.close()


async def _connect(url: str) -> KiwoomWebSocket:
    ws = KiwoomWebSocket("tok-123", ws_url=url)
    await ws.connect()
    return ws


class TestConditionSearchSession:
    async def test_condition_list_returns_matching_reply(self):
        async with FakeConditionServer() as server:
            session = ConditionSearchSession(connect=lambda: _connect(server.url))
            result = await session.request({"trnm": "CNSRLST"})
            assert result["trnm"] == "CNSRLST"
            assert result["data"][0] == ["0", "급등주 조건"]

    async def test_condition_search_matches_by_seq(self):
        async with FakeConditionServer() as server:
            session = ConditionSearchSession(connect=lambda: _connect(server.url))
            result = await session.request(
                {"trnm": "CNSRREQ", "seq": "3", "search_type": "0", "stex_tp": "K",
                 "cont_yn": "N", "next_key": ""}
            )
            assert result["seq"] == "3"
            assert result["data"] == [{"jmcode": "005930"}]

    async def test_reuses_the_same_connection_across_calls(self):
        async with FakeConditionServer() as server:
            connect_calls = 0

            async def counted_connect() -> KiwoomWebSocket:
                nonlocal connect_calls
                connect_calls += 1
                return await _connect(server.url)

            session = ConditionSearchSession(connect=counted_connect)
            await session.request({"trnm": "CNSRLST"})
            await session.request(
                {"trnm": "CNSRREQ", "seq": "1", "search_type": "0", "stex_tp": "K",
                 "cont_yn": "N", "next_key": ""}
            )
            assert connect_calls == 1

    async def test_expect_reply_false_sends_without_waiting(self):
        async with FakeConditionServer() as server:
            session = ConditionSearchSession(connect=lambda: _connect(server.url))
            result = await session.request({"trnm": "CNSRCLR", "seq": "3"}, expect_reply=False)
            assert result is None

            async def _sent() -> bool:
                return any(m.get("trnm") == "CNSRCLR" for m in server.received)

            for _ in range(50):
                if await _sent():
                    break
                await asyncio.sleep(0.01)
            assert await _sent()

    async def test_times_out_when_no_reply_arrives(self, monkeypatch):
        import kiwoom_client.mcp.condition_search_session as mod

        monkeypatch.setattr(mod, "RESPONSE_TIMEOUT", 0.05)
        async with FakeConditionServer() as server:
            session = ConditionSearchSession(connect=lambda: _connect(server.url))
            with pytest.raises(ConditionSearchTimeout):
                # seq "999" 는 서버가 응답하지 않는 값이 아니라, CNSRREQ 자체는
                # 응답하지만 seq 불일치로 매칭되지 않는 상황을 흉내낸다.
                await session.request(
                    {"trnm": "CNSRREQ", "seq": "999", "search_type": "0", "stex_tp": "K",
                     "cont_yn": "N", "next_key": ""}
                )


async def _until(condition, timeout: float = 2.0) -> None:
    async def _poll() -> None:
        while not condition():
            await asyncio.sleep(0.01)

    await asyncio.wait_for(_poll(), timeout)


class CountingDemoConnect:
    """데모 WebSocket 을 여는 connect 팩토리 — 몇 번 열었는지 센다.

    네트워크 왕복처럼 접속 중에 한 번 양보해, 잠금이 없으면 병렬 첫 호출이 둘 다 접속하게 한다.
    """

    def __init__(self) -> None:
        self.sockets: list[DemoWebSocket] = []

    async def __call__(self) -> KiwoomWebSocket:
        await asyncio.sleep(0.01)
        ws = DemoWebSocket(DemoBackend())
        await ws.connect()
        self.sockets.append(ws)
        return ws


@pytest.mark.usefixtures("no_network")
class TestConcurrencyAndRecovery:
    async def test_parallel_first_calls_share_one_connection(self):
        connect = CountingDemoConnect()
        session = ConditionSearchSession(connect=connect)
        cs = ConditionSearch()
        try:
            listed, found = await asyncio.wait_for(
                asyncio.gather(
                    session.request(cs.condition_list()),
                    session.request(cs.condition_search(seq="3")),
                ),
                5.0,
            )
            assert len(connect.sockets) == 1
            assert listed["trnm"] == "CNSRLST" and listed["data"]
            assert found["trnm"] == "CNSRREQ" and found["seq"] == "3"
        finally:
            await session.close()

    async def test_integer_seq_matches_the_string_reply(self, monkeypatch):
        import kiwoom_client.mcp.condition_search_session as mod

        monkeypatch.setattr(mod, "RESPONSE_TIMEOUT", 2.0)
        session = ConditionSearchSession(connect=CountingDemoConnect())
        try:
            # 키움(과 데모)은 seq 를 문자열로 돌려준다 — 정수로 보내도 짝이 맞아야 한다.
            reply = await session.request({**ConditionSearch().condition_search(seq="3"), "seq": 3})
            assert reply["seq"] == "3"
        finally:
            await session.close()

    async def test_session_reconnects_after_its_listener_stops(self):
        connect = CountingDemoConnect()
        session = ConditionSearchSession(connect=connect)
        cs = ConditionSearch()
        try:
            await session.request(cs.condition_list())
            listener = session._listen_task
            assert listener is not None

            await connect.sockets[0]._ws.close()  # 서버가 끊었고 다시 붙지 못했다
            await asyncio.wait_for(listener, 2.0)

            reply = await session.request(cs.condition_search(seq="0"))
            assert reply["trnm"] == "CNSRREQ"
            assert len(connect.sockets) == 2
            # 실시간 디스패처도 새 연결에 다시 달린다
            async with session.realtime(["0B"], ["005930"]) as queue:
                item = await asyncio.wait_for(queue.get(), 2.0)
            assert item["item"] == "005930"
        finally:
            await session.close()


class TestDuplicateRequests:
    async def test_duplicate_in_flight_request_is_refused(self, monkeypatch):
        import kiwoom_client.mcp.condition_search_session as mod

        monkeypatch.setattr(mod, "RESPONSE_TIMEOUT", 0.3)
        async with FakeConditionServer() as server:
            session = ConditionSearchSession(connect=lambda: _connect(server.url))
            # seq "999" 는 다른 seq 로 답이 와서 짝이 맞지 않는다 — 계속 기다리는 요청.
            payload = {"trnm": "CNSRREQ", "seq": "999", "search_type": "0", "stex_tp": "K",
                       "cont_yn": "N", "next_key": ""}
            first = asyncio.create_task(session.request(payload))
            await _until(lambda: session._pending)

            with pytest.raises(ConditionSearchBusy, match="999"):
                await session.request({**payload, "seq": 999})
            with pytest.raises(ConditionSearchTimeout):
                await first
            assert session._pending == {}, "시간 초과 뒤에는 같은 요청을 다시 보낼 수 있다"
            await session.close()

    async def test_failed_send_does_not_leave_a_pending_entry(self):
        async with FakeConditionServer() as server:
            session = ConditionSearchSession(connect=lambda: _connect(server.url))
            await session.request({"trnm": "CNSRLST"})
            ws = session._ws
            assert ws is not None

            async def broken_send(payload):
                raise ConnectionError("gone")

            ws.send = broken_send
            with pytest.raises(ConnectionError):
                await session.request({"trnm": "CNSRLST"})
            assert session._pending == {}, "보내지 못한 요청이 다음 요청을 막지 않는다"
            await session.close()
