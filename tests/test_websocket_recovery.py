"""KiwoomWebSocket 회복 — 거부된 토큰 재발급, 백오프 중 재시작, on_reconnect.

키움 서버에는 아무것도 보내지 않는다. 로컬 가짜 서버나 메모리 안 가짜 연결(`FakeConn`)만 쓴다.
"""

from __future__ import annotations

import asyncio
import json
from typing import Any

import pytest
import websockets

from kiwoom_client import AsyncKiwoomAPI, KiwoomAPI
from kiwoom_client.websocket import KiwoomWebSocket, KiwoomWebSocketError
from tests.test_websocket import _until
from tests.test_websocket_resilience import KEY, SECRET, FakeConn, TokenCheckingServer


class RejectingServer(TokenCheckingServer):
    """토큰 거부를 REST 와 같은 모양(return_code 3)으로 알리는 서버."""

    def __init__(self, accepted: set[str]) -> None:
        super().__init__(accepted)
        self.refusal: dict[str, Any] = {
            "return_code": 3, "return_msg": "인증에 실패했습니다[8005:Token이 유효하지 않습니다]",
        }  # fmt: skip

    async def _handler(self, conn: Any) -> None:
        self._conns.append(conn)
        try:
            async for raw in conn:
                msg = json.loads(raw)
                self.received.append(msg)
                if msg.get("trnm") == "LOGIN":
                    self.logins += 1
                    self.tokens.append(msg["token"])
                    ok = msg["token"] in self.accepted
                    reply = {"return_code": 0, "return_msg": ""} if ok else self.refusal
                    await conn.send(json.dumps({"trnm": "LOGIN", **reply}))
        except websockets.ConnectionClosed:
            pass


class TestRejectedToken:
    """다른 곳에서 폐기된 토큰은 만료 전이라 provider 가 계속 돌려준다 — LOGIN 거부로만 안다."""

    @staticmethod
    def _socket(server: RejectingServer, reissued: list[str]) -> KiwoomWebSocket:
        current = ["t1"]

        async def provider() -> str:
            return current[0]

        async def refresher(stale: str) -> str:
            reissued.append(stale)
            current[0] = f"t{len(reissued) + 1}"
            return current[0]

        return KiwoomWebSocket(
            "t1", ws_url=server.url, reconnect_delay=0.01, max_reconnect_delay=0.02,
            token_provider=provider, token_refresher=refresher,
        )  # fmt: skip

    async def test_reconnect_reissues_the_refused_token(self):
        async with RejectingServer(accepted={"t1"}) as server:
            reissued: list[str] = []
            ws = self._socket(server, reissued)
            await ws.connect()
            listener = asyncio.create_task(ws.listen())
            server.accepted = {"t2"}
            for conn in list(server._conns):
                await conn.close()
            await _until(lambda: server.tokens[-1] == "t2")
            assert server.tokens == ["t1", "t1", "t2"]
            assert reissued == ["t1"]
            await ws.disconnect()
            await asyncio.wait_for(listener, 2.0)

    async def test_a_later_outage_reissues_again(self):
        async with RejectingServer(accepted={"t1"}) as server:
            reissued: list[str] = []
            ws = self._socket(server, reissued)
            await ws.connect()
            listener = asyncio.create_task(ws.listen())
            for n in (2, 3):
                server.accepted = {f"t{n}"}
                for conn in list(server._conns):
                    await conn.close()
                await _until(lambda n=n: server.tokens[-1] == f"t{n}")
                await server._conns[-1].send('{"trnm": "PING"}')  # 프레임을 받으면 끊김이 끝난다
                await _until(
                    lambda n=n: [m["trnm"] for m in server.received].count("PING") == n - 1
                )
            assert reissued == ["t1", "t2"]
            await ws.disconnect()
            await asyncio.wait_for(listener, 2.0)

    async def test_one_reissue_per_outage(self):
        async with RejectingServer(accepted={"t1"}) as server:
            reissued: list[str] = []
            ws = self._socket(server, reissued)
            await ws.connect()
            listener = asyncio.create_task(ws.listen())
            server.accepted = set()
            for conn in list(server._conns):
                await conn.close()
            await _until(lambda: server.logins >= 6)
            assert reissued == ["t1"], "계속 거부돼도 재발급을 되풀이하지 않는다"
            await ws.disconnect()
            await asyncio.wait_for(listener, 2.0)

    async def test_a_refused_replacement_is_replaced_after_the_cooldown(self, monkeypatch):
        """새 토큰까지 거부돼도(다른 프로세스의 캐시 등) 영영 멈추지 않는다."""
        monkeypatch.setattr("kiwoom_client.websocket.REISSUE_COOLDOWN", 0.05, raising=False)
        async with RejectingServer(accepted={"t1"}) as server:
            reissued: list[str] = []
            ws = self._socket(server, reissued)
            await ws.connect()
            listener = asyncio.create_task(ws.listen())
            server.accepted = {"t3"}
            for conn in list(server._conns):
                await conn.close()
            await _until(lambda: server.tokens[-1] == "t3")
            assert reissued == ["t1", "t2"]
            await ws.disconnect()
            await asyncio.wait_for(listener, 2.0)

    async def test_first_connect_also_replaces_a_dead_cached_token(self):
        async with RejectingServer(accepted={"t2"}) as server:
            reissued: list[str] = []
            ws = self._socket(server, reissued)
            await ws.connect()
            assert ws.access_token == "t2"
            await ws.disconnect()

    async def test_other_login_failures_do_not_reissue(self):
        async with RejectingServer(accepted=set()) as server:
            server.refusal = {"return_code": 1, "return_msg": "일시적인 오류"}
            reissued: list[str] = []
            with pytest.raises(KiwoomWebSocketError, match="일시적인 오류"):
                await self._socket(server, reissued).connect()
            assert reissued == []
            assert server.logins == 1

    async def test_facades_hand_over_their_token_refresh(self, monkeypatch):
        with KiwoomAPI(KEY, SECRET, is_mock=True) as api:
            api._auth._token = "old"
            monkeypatch.setattr(api._auth, "refresh_token", lambda stale=None: f"after-{stale}")
            ws = api.create_websocket()
            assert ws.token_refresher is not None
            assert await ws.token_refresher("old") == "after-old"
        async with AsyncKiwoomAPI(KEY, SECRET, is_mock=True) as aapi:
            aapi._auth._token = "old"
            ws = await aapi.create_websocket()
            assert ws.token_refresher == aapi._auth.refresh_token


class TestRestartDuringBackoff:
    async def test_old_listener_stays_dead_after_disconnect_and_connect(self, monkeypatch):
        first, second, spare = FakeConn(), FakeConn(), FakeConn()
        script = [first, second, spare]

        async def connect(url: str, *args: Any, **kwargs: Any) -> FakeConn:
            return script.pop(0)

        monkeypatch.setattr(websockets, "connect", connect)
        ws = KiwoomWebSocket("tok", ws_url="ws://fake", reconnect_delay=0.05)
        await ws.connect()
        old = asyncio.create_task(ws.listen())
        first.drop()
        await asyncio.sleep(0.01)  # old 는 백오프에서 잔다

        await ws.disconnect()
        await ws.connect()
        new = asyncio.create_task(ws.listen())
        await asyncio.wait_for(old, 2.0)

        assert script == [spare], "옛 listen() 이 또 접속하지 않는다"
        assert ws._ws is second and not second.closed
        assert not new.done()
        await ws.disconnect()
        await asyncio.wait_for(new, 2.0)

    async def test_reconnect_in_flight_does_not_replace_the_new_connection(self, monkeypatch):
        first, second, late = FakeConn(), FakeConn(), FakeConn()
        gate = asyncio.Event()
        calls = 0

        async def connect(url: str, *args: Any, **kwargs: Any) -> FakeConn:
            nonlocal calls
            calls += 1
            if calls == 2:  # 옛 listen() 의 재접속: disconnect()·connect() 뒤에야 끝난다
                await gate.wait()
                return late
            return first if calls == 1 else second

        monkeypatch.setattr(websockets, "connect", connect)
        ws = KiwoomWebSocket("tok", ws_url="ws://fake", reconnect_delay=0.0)
        await ws.connect()
        old = asyncio.create_task(ws.listen())
        first.drop()
        await _until(lambda: calls == 2)
        await ws.disconnect()
        await ws.connect()
        new = asyncio.create_task(ws.listen())
        gate.set()
        await asyncio.wait_for(old, 2.0)

        assert late.closed and late.sent == []
        assert ws._ws is second and not second.closed
        await ws.disconnect()
        await asyncio.wait_for(new, 2.0)


async def test_on_reconnect_runs_after_registrations_are_restored(monkeypatch, caplog):
    first, second = FakeConn(), FakeConn()
    script = [first, second]

    async def connect(url: str, *args: Any, **kwargs: Any) -> FakeConn:
        return script.pop(0)

    monkeypatch.setattr(websockets, "connect", connect)
    ws = KiwoomWebSocket("tok", ws_url="ws://fake", reconnect_delay=0.0)

    def broken() -> None:
        raise RuntimeError("boom")

    async def search_again() -> None:
        await ws.send({"trnm": "CNSRREQ", "seq": "1"})

    ws.on_reconnect(broken)
    ws.on_reconnect(search_again)
    await ws.connect()
    await ws.subscribe("0B", "005930")
    listener = asyncio.create_task(ws.listen())
    await asyncio.sleep(0)
    assert [m["trnm"] for m in first.sent] == ["LOGIN", "REG"], "첫 접속에는 부르지 않는다"

    first.drop()
    await _until(lambda: len(second.sent) == 3)
    assert [m["trnm"] for m in second.sent] == ["LOGIN", "REG", "CNSRREQ"]
    assert "on_reconnect callback error" in caplog.text
    await ws.disconnect()
    await asyncio.wait_for(listener, 2.0)
