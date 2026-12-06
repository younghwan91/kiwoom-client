"""KiwoomWebSocket 회복력 — 재연결 토큰 갱신·백오프·LOGIN 시간 초과 (#173),
재구독 중 끊김·객체가 아닌 프레임 (#174), 구독 집합 (#176).

키움 서버에는 아무것도 보내지 않는다. 로컬 가짜 서버나 메모리 안 가짜 연결(`FakeConn`)만 쓴다.
"""

from __future__ import annotations

import asyncio
import json
import logging
import random
from typing import Any

import pytest
import websockets

from kiwoom_client import AsyncKiwoomAPI, KiwoomAPI
from kiwoom_client.websocket import KiwoomWebSocket, KiwoomWebSocketError
from tests.test_websocket import FakeKiwoomServer, _until

KEY = "PSappkey0123456789ABCDEFkeyTAIL"
SECRET = "secretvalue-0123456789-abcdefghij"


class FakeConn:
    """websockets 연결 대역: 보낸 프레임을 적고 시나리오대로 답한다.

    Args:
        login_code: LOGIN 응답의 return_code. ``None`` 이면 LOGIN 에 답하지 않는다.
        close_on: 이 trnm 을 보내는 순간 서버가 끊은 것처럼 ConnectionClosed 를 낸다.
    """

    def __init__(self, *, login_code: int | None = 0, close_on: str | None = None) -> None:
        self.login_code = login_code
        self.close_on = close_on
        self.sent: list[dict[str, Any]] = []
        self.inbox: asyncio.Queue[str | None] = asyncio.Queue()
        self.closed = False

    async def send(self, raw: str) -> None:
        if self.closed:
            raise websockets.ConnectionClosedOK(None, None)
        msg = json.loads(raw)
        if msg.get("trnm") == self.close_on:
            self.drop()
            raise websockets.ConnectionClosedOK(None, None)
        self.sent.append(msg)
        if msg.get("trnm") == "LOGIN" and self.login_code is not None:
            self.inbox.put_nowait(json.dumps({
                "trnm": "LOGIN", "return_code": self.login_code, "return_msg": "거절"
            }))

    async def recv(self) -> str:
        item = await self.inbox.get()
        if item is None:
            self.inbox.put_nowait(None)  # 한 번 닫히면 계속 닫혀 있다
            raise websockets.ConnectionClosedOK(None, None)
        return item

    async def close(self) -> None:
        if not self.closed:
            self.drop()

    def drop(self) -> None:
        """서버가 연결을 끊은 것처럼 만든다."""
        self.closed = True
        self.inbox.put_nowait(None)

    def regs(self) -> list[dict[str, Any]]:
        return [m for m in self.sent if m.get("trnm") == "REG"]


@pytest.fixture
def scripted(monkeypatch):
    """``websockets.connect`` 가 목록의 FakeConn 을 차례로 돌려주게 한다 (다 쓰면 OSError)."""
    script: list[FakeConn] = []

    async def connect(url: str, *args: Any, **kwargs: Any) -> FakeConn:
        if not script:
            raise OSError("no scripted connection left")
        return script.pop(0)

    monkeypatch.setattr(websockets, "connect", connect)
    return script


def _reconnect_warnings(caplog: pytest.LogCaptureFixture) -> list[logging.LogRecord]:
    return [
        r for r in caplog.records
        if r.levelno == logging.WARNING and r.getMessage().startswith("Reconnection")
    ]


class TokenCheckingServer(FakeKiwoomServer):
    """``accepted`` 에 든 토큰만 LOGIN 을 받아 준다."""

    def __init__(self, accepted: set[str]) -> None:
        super().__init__()
        self.accepted = accepted

    async def _handler(self, conn: Any) -> None:
        self._conns.append(conn)
        try:
            async for raw in conn:
                msg = json.loads(raw)
                self.received.append(msg)
                if msg.get("trnm") == "LOGIN":
                    self.logins += 1
                    self.tokens.append(msg.get("token", ""))
                    ok = msg.get("token") in self.accepted
                    await conn.send(json.dumps({
                        "trnm": "LOGIN",
                        "return_code": 0 if ok else 1,
                        "return_msg": "" if ok else "토큰 만료",
                    }))
                elif msg.get("trnm") in ("REG", "REMOVE"):
                    await conn.send(json.dumps({
                        "trnm": msg["trnm"], "return_code": 0, "return_msg": ""
                    }))
        except websockets.ConnectionClosed:
            pass


class TestTokenRefresh:
    async def test_reconnect_logs_in_with_a_fresh_token_from_the_provider(self):
        async with TokenCheckingServer(accepted={"old"}) as server:
            handed = iter(["old", "old", "new"])
            calls = 0

            async def provider() -> str:
                nonlocal calls
                calls += 1
                return next(handed)

            ws = KiwoomWebSocket(
                "stale", ws_url=server.url, reconnect_delay=0.01, token_provider=provider
            )
            await ws.connect()
            await ws.subscribe("0B", "005930")
            listener = asyncio.create_task(ws.listen())

            server.accepted = {"new"}  # 옛 토큰이 만료됐다
            for conn in list(server._conns):
                await conn.close()
            await _until(lambda: server.logins == 3 and len(server.sent("REG")) == 2)

            # 접속(old) → 재연결 1회차 옛 토큰으로 실패 → provider 다시 호출 → 새 토큰으로 성공
            assert server.tokens == ["old", "old", "new"]
            assert calls == 3
            assert ws.access_token == "new"
            assert not listener.done()
            await ws.disconnect()
            await asyncio.wait_for(listener, 2.0)

    async def test_without_a_provider_the_constructor_token_is_used(self):
        async with FakeKiwoomServer() as server:
            ws = KiwoomWebSocket("tok-1", ws_url=server.url)
            await ws.connect()
            await ws.disconnect()
        assert server.tokens == ["tok-1"]

    async def test_sync_facade_hands_its_token_getter_to_the_socket(self):
        with KiwoomAPI(KEY, SECRET, is_mock=True) as api:
            api._auth._token = "tok-a"
            ws = api.create_websocket()
            assert ws.access_token == "tok-a"
            assert ws.ws_url == KiwoomWebSocket.MOCK_WS_URL
            api._auth._token = "tok-b"
            assert ws.token_provider is not None
            assert await ws.token_provider() == "tok-b"

    async def test_async_facade_hands_its_token_getter_to_the_socket(self):
        async with AsyncKiwoomAPI(KEY, SECRET, is_mock=True) as api:
            api._auth._token = "tok-a"
            ws = await api.create_websocket()
            assert ws.access_token == "tok-a"
            api._auth._token = "tok-b"
            assert ws.token_provider is not None
            assert await ws.token_provider() == "tok-b"


class TestBackoff:
    def test_delay_doubles_up_to_the_cap(self, monkeypatch):
        monkeypatch.setattr(random, "uniform", lambda a, b: a)
        ws = KiwoomWebSocket("t", reconnect_delay=1.0)
        assert [ws._backoff_delay(n) for n in range(8)] == [1, 2, 4, 8, 16, 32, 60, 60]
        assert ws._backoff_delay(100_000) == 60, "지수가 커져도 넘치지 않는다"

    def test_jitter_stretches_by_up_to_half_within_the_cap(self, monkeypatch):
        monkeypatch.setattr(random, "uniform", lambda a, b: b)
        ws = KiwoomWebSocket("t", reconnect_delay=2.0, max_reconnect_delay=5.0)
        assert ws._backoff_delay(0) == 3.0
        assert ws._backoff_delay(9) == 5.0

    def test_reconnect_delay_above_the_cap_is_kept(self, monkeypatch):
        monkeypatch.setattr(random, "uniform", lambda a, b: b)
        ws = KiwoomWebSocket("t", reconnect_delay=90.0)
        assert ws._backoff_delay(0) == 90.0
        assert ws._backoff_delay(3) == 90.0

    def test_defaults(self):
        ws = KiwoomWebSocket("t")
        assert ws.max_reconnect_delay == 60.0
        assert ws.login_timeout == 10.0
        assert ws.token_provider is None

    async def test_failed_attempts_wait_longer_close_their_socket_and_log_once_in_full(
        self, scripted, caplog
    ):
        first, good = FakeConn(), FakeConn()
        rejected = [FakeConn(login_code=1) for _ in range(4)]
        scripted += [first, *rejected, good]

        ws = KiwoomWebSocket(
            "tok", ws_url="ws://fake", reconnect_delay=0.01, max_reconnect_delay=0.05
        )
        delays: list[float] = []
        real = ws._backoff_delay

        def recording(attempt: int) -> float:
            delays.append(real(attempt))
            return delays[-1]

        ws._backoff_delay = recording  # type: ignore[method-assign]
        await ws.connect()
        await ws.subscribe("0B", "005930")
        listener = asyncio.create_task(ws.listen())

        with caplog.at_level(logging.WARNING, logger="kiwoom_client.websocket"):
            first.drop()
            await _until(lambda: good.regs())

        assert len(delays) == 5
        assert delays[2] > delays[0], "재시도 간격이 늘어난다"
        assert all(d <= 0.05 for d in delays), "상한을 넘지 않는다"
        assert all(c.closed for c in rejected), "실패한 소켓은 닫는다"
        warnings = _reconnect_warnings(caplog)
        assert len(warnings) == 4
        assert warnings[0].exc_info is not None, "첫 실패만 트레이스를 남긴다"
        assert all(w.exc_info is None for w in warnings[1:])
        assert good.regs() == first.regs()

        await ws.disconnect()
        await asyncio.wait_for(listener, 2.0)

    async def test_backoff_restarts_after_a_frame_arrives(self, scripted):
        first, second = FakeConn(), FakeConn()
        scripted += [first, second]
        ws = KiwoomWebSocket("tok", ws_url="ws://fake", reconnect_delay=0.01)
        await ws.connect()
        listener = asyncio.create_task(ws.listen())

        first.drop()
        await _until(lambda: ws._ws is second)
        assert ws._reconnect_attempts == 1
        second.inbox.put_nowait(json.dumps({"trnm": "PING"}))
        await _until(lambda: ws._reconnect_attempts == 0)

        await ws.disconnect()
        await asyncio.wait_for(listener, 2.0)


class TestLoginTimeout:
    async def test_silent_login_raises_and_closes_the_socket(self, scripted):
        silent = FakeConn(login_code=None)
        scripted.append(silent)
        ws = KiwoomWebSocket("tok", ws_url="ws://fake", login_timeout=0.05)

        with pytest.raises(KiwoomWebSocketError, match=r"LOGIN 응답을 0\.05초"):
            await asyncio.wait_for(ws.connect(), 2.0)
        assert silent.closed
        assert ws._ws is None

    async def test_rejected_login_closes_the_socket(self, scripted):
        rejected = FakeConn(login_code=1)
        scripted.append(rejected)
        ws = KiwoomWebSocket("tok", ws_url="ws://fake")

        with pytest.raises(KiwoomWebSocketError, match="거절"):
            await ws.connect()
        assert rejected.closed
        await ws.disconnect()  # 실패 뒤에 불러도 안전하다

    async def test_silent_relogin_is_retried(self, scripted):
        first, silent, good = FakeConn(), FakeConn(login_code=None), FakeConn()
        scripted += [first, silent, good]
        ws = KiwoomWebSocket("tok", ws_url="ws://fake", reconnect_delay=0.01, login_timeout=0.05)
        await ws.connect()
        listener = asyncio.create_task(ws.listen())

        first.drop()
        await _until(lambda: ws._ws is good)
        assert silent.closed
        assert not listener.done()
        await ws.disconnect()
        await asyncio.wait_for(listener, 2.0)

    async def test_non_object_login_reply_raises(self):
        async def listy(conn: Any) -> None:
            await conn.recv()
            await conn.send("[]")
            await asyncio.sleep(0.2)

        server = await websockets.serve(listy, "127.0.0.1", 0)
        host, port = server.sockets[0].getsockname()[:2]
        try:
            ws = KiwoomWebSocket("tok", ws_url=f"ws://{host}:{port}")
            with pytest.raises(KiwoomWebSocketError, match="객체"):
                await ws.connect()
        finally:
            server.close()
            await server.wait_closed()


class TestListenSurvives:
    async def test_drop_while_resubscribing_keeps_reconnecting(self, scripted):
        first, flaky, good = FakeConn(), FakeConn(close_on="REG"), FakeConn()
        scripted += [first, flaky, good]
        ws = KiwoomWebSocket("tok", ws_url="ws://fake", reconnect_delay=0.01)
        await ws.connect()
        await ws.subscribe("0B", "005930")
        listener = asyncio.create_task(ws.listen())

        first.drop()
        await _until(lambda: good.regs())

        assert not listener.done(), "재구독 중 끊김이 listen() 을 끝내지 않는다"
        assert flaky.closed
        assert good.regs() == first.regs()
        await ws.disconnect()
        await asyncio.wait_for(listener, 2.0)

    async def test_non_object_frames_are_skipped(self):
        async with FakeKiwoomServer() as server:
            ws = KiwoomWebSocket("tok", ws_url=server.url)
            await ws.connect()
            got: list[dict[str, Any]] = []
            ws.on("0B", got.append)
            listener = asyncio.create_task(ws.listen())

            for conn in list(server._conns):
                for frame in ("[]", "[1, 2]", "1", '"text"', "null"):
                    await conn.send(frame)
            await server.push({
                "trnm": "REAL",
                "data": [{"type": "0B", "item": "005930", "values": {"10": "+70000"}}],
            })
            await _until(lambda: got)

            assert not listener.done()
            assert got[0]["item"] == "005930"
            await ws.disconnect()
            await asyncio.wait_for(listener, 2.0)

    async def test_disconnect_during_a_reconnect_attempt_ends_listen(self, scripted):
        first, good = FakeConn(), FakeConn()
        scripted += [first, good]
        ws = KiwoomWebSocket("tok", ws_url="ws://fake", reconnect_delay=0.01)
        await ws.connect()
        listener = asyncio.create_task(ws.listen())

        real_login = ws._login

        async def login_then_disconnect() -> None:
            await real_login()
            if ws._ws is good:
                await ws.disconnect()

        ws._login = login_then_disconnect  # type: ignore[method-assign]
        first.drop()
        await asyncio.wait_for(listener, 2.0)
        assert good.closed
        assert ws._ws is None


class TestRegistrations:
    async def test_partial_unsubscribe_is_not_restored_after_reconnect(self):
        async with FakeKiwoomServer() as server:
            ws = KiwoomWebSocket("tok", ws_url=server.url, reconnect_delay=0.01)
            await ws.connect()
            await ws.subscribe("0B", ["005930", "000660"])
            await ws.unsubscribe("0B", "005930")
            listener = asyncio.create_task(ws.listen())

            for conn in list(server._conns):
                await conn.close()
            await _until(lambda: server.logins == 2 and len(server.sent("REG")) == 2)

            assert server.sent("REG")[1] == {
                "trnm": "REG", "grp_no": "1", "refresh": "1",
                "data": [{"item": ["000660"], "type": ["0B"]}],
            }
            await ws.disconnect()
            await asyncio.wait_for(listener, 2.0)

    async def test_repeated_subscribe_does_not_grow_the_set(self):
        async with FakeKiwoomServer() as server:
            ws = KiwoomWebSocket("tok", ws_url=server.url)
            await ws.connect()
            for _ in range(3):
                await ws.subscribe("0B", ["005930", "000660"])
            assert len(ws._registered) == 2
            assert "subscriptions=2" in repr(ws)
            await ws.unsubscribe("0B", ["005930", "000660"])
            assert "subscriptions=0" in repr(ws)
            await ws.disconnect()

    async def test_refresh_zero_replaces_only_that_group(self):
        async with FakeKiwoomServer() as server:
            ws = KiwoomWebSocket("tok", ws_url=server.url)
            await ws.connect()
            await ws.subscribe("0B", ["005930", "000660"])
            await ws.subscribe("0D", "005930", grp_no="2")
            await ws.subscribe("0B", "035720", refresh="0")
            assert list(ws._registered) == [("2", "0D", "005930"), ("1", "0B", "035720")]
            await ws.disconnect()

    async def test_restore_sends_one_reg_per_group_and_type(self):
        async with FakeKiwoomServer() as server:
            ws = KiwoomWebSocket("tok", ws_url=server.url)
            await ws.connect()
            await ws.subscribe(["0B", "0D"], ["005930", "000660"])
            await ws.subscribe("0B", "035720", grp_no="2")
            await ws.disconnect()

        def reg(grp: str, data_type: str, items: list[str]) -> dict[str, Any]:
            return {
                "trnm": "REG", "grp_no": grp, "refresh": "1",
                "data": [{"item": items, "type": [data_type]}],
            }

        assert ws._restore_payloads() == [
            reg("1", "0B", ["005930", "000660"]),
            reg("1", "0D", ["005930", "000660"]),
            reg("2", "0B", ["035720"]),
        ]
