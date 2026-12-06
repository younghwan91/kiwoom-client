"""WebSocket client for Kiwoom REST API real-time data.

The protocol is message-typed by a ``trnm`` field:

- ``LOGIN``  — sent right after connecting, carrying the access token. The
  server answers with the same ``trnm`` and a ``return_code``.
- ``PING``   — sent by the server; echo the frame back verbatim or the
  server drops the connection.
- ``REG`` / ``REMOVE`` — register or unregister real-time items.
- ``REAL``   — the real-time push itself, carrying a ``data`` list whose
  entries each name their own ``type`` (``"0B"``, ``"0D"``, …).
- ``CNSRLST`` / ``CNSRREQ`` / ``CNSRCLR`` — condition search.

Note: this follows Kiwoom's published protocol but has not been verified
against a live account yet.
"""

from __future__ import annotations

import asyncio
import contextlib
import inspect
import json
import logging
from collections.abc import Awaitable, Callable
from typing import Any

import websockets
from websockets.asyncio.client import ClientConnection

from kiwoom_client._errors import KiwoomError
from kiwoom_client.config import SERVERS, WEBSOCKET

logger = logging.getLogger(__name__)

#: Callback for a real-time item or a raw frame. May be sync or async.
Callback = Callable[[dict[str, Any]], Any | Awaitable[Any]]

# Real-time data type codes
REALTIME_TYPES = {
    "00": "주문체결",
    "04": "잔고",
    "0A": "주식기세",
    "0B": "주식체결",
    "0C": "주식우선호가",
    "0D": "주식호가잔량",
    "0E": "주식시간외호가",
    "0F": "주식당일거래원",
    "0G": "ETF NAV",
    "0H": "주식예상체결",
    "0I": "국제금환산가격",
    "0J": "업종지수",
    "0U": "업종등락",
    "0g": "주식종목정보",
    "0m": "ELW 이론가",
    "0s": "장시작시간",
    "0u": "ELW 지표",
    "0w": "종목프로그램매매",
    "1h": "VI발동/해제",
}


def _with_named_values(callback: Callback) -> Callback:
    """Wrap ``callback`` so it receives ``values`` keyed by Korean field names.

    Args:
        callback: A sync or async real-time callback.

    Returns:
        A callback that passes a shallow copy of the item, with ``values``
        relabelled by :func:`kiwoom_client.spec.label`, to ``callback`` and
        returns its result. Items of a type missing from the catalog, or
        whose ``values`` is not a dict, keep their FID keys.
    """
    from kiwoom_client import spec  # loads the TR catalog; only when asked for

    def named(item: dict[str, Any]) -> Any | Awaitable[Any]:
        """Relabel ``item["values"]`` and call the wrapped callback."""
        values = item.get("values")
        if isinstance(values, dict):
            # A type the catalog does not have keeps its FID keys.
            with contextlib.suppress(KeyError):
                values = spec.label(str(item.get("type", "")), values)
            item = {**item, "values": values}
        return callback(item)

    return named


class KiwoomWebSocketError(KiwoomError):
    """WebSocket login or protocol failure."""


class KiwoomWebSocket:
    """WebSocket client for real-time market data from Kiwoom.

    Args:
        access_token: Bearer access token.
        is_mock: Use mock trading WebSocket server if True.
        ws_url: Override the WebSocket URL (mainly for tests).
        reconnect_delay: Seconds to wait before retrying a lost connection.
    """

    # Values come from kiwoom_client.config; these names stay as aliases.
    PROD_WS_URL = SERVERS.ws_prod_url
    MOCK_WS_URL = SERVERS.ws_mock_url
    #: Seconds to wait before retrying a lost connection.
    DEFAULT_RECONNECT_DELAY = WEBSOCKET.reconnect_delay

    def __init__(
        self,
        access_token: str,
        is_mock: bool = False,
        ws_url: str | None = None,
        reconnect_delay: float = DEFAULT_RECONNECT_DELAY,
    ) -> None:
        self.access_token = access_token
        if ws_url:
            self.ws_url = ws_url
        else:
            self.ws_url = self.MOCK_WS_URL if is_mock else self.PROD_WS_URL
        self.reconnect_delay = reconnect_delay
        self._ws: ClientConnection | None = None
        self._callbacks: dict[str, list[Callback]] = {}
        self._trnm_callbacks: dict[str, list[Callback]] = {}
        self._message_callbacks: list[Callback] = []
        # Registered items, kept so a reconnect can restore them.
        self._subscriptions: list[dict[str, Any]] = []
        self._running = False

    def __repr__(self) -> str:
        """URL, connection state, subscription count and token state.

        Returns:
            A repr that never shows the access token.
        """
        # The access token is never shown.
        return (
            f"KiwoomWebSocket(ws_url={self.ws_url!r}, connected={self._ws is not None}, "
            f"subscriptions={len(self._subscriptions)}, "
            f"access_token={'set' if self.access_token else 'none'!r})"
        )

    async def connect(self) -> None:
        """Open the connection and complete the LOGIN handshake.

        Raises:
            KiwoomWebSocketError: If the server rejects the token.
        """
        self._ws = await websockets.connect(self.ws_url)
        logger.info("WebSocket connected to %s", self.ws_url)
        await self._login()

    async def _login(self) -> None:
        """Send LOGIN with the access token and check the first frame back.

        Raises:
            KiwoomWebSocketError: If the server closes the connection before
                answering, the reply is not JSON, the first frame is not a
                LOGIN reply, or its ``return_code`` is not 0.
        """
        assert self._ws is not None
        await self._ws.send(json.dumps({"trnm": "LOGIN", "token": self.access_token}))

        # The login reply is the first frame back; anything else means the
        # handshake changed, so surface it instead of guessing.
        try:
            raw = await self._ws.recv()
        except websockets.ConnectionClosed as exc:
            # Observed against api.kiwoom.com: the server sometimes closes with
            # code 1000 mid-handshake on rapid reconnects. Left alone this
            # surfaces as a bare ConnectionClosedOK, which explains nothing.
            raise KiwoomWebSocketError(
                "서버가 LOGIN 응답 없이 연결을 종료했습니다 "
                f"(code={exc.rcvd.code if exc.rcvd else '?'}). "
                "짧은 간격의 재접속이었다면 잠시 후 다시 시도하세요."
            ) from exc

        try:
            data = json.loads(raw)
        except (TypeError, ValueError) as exc:
            raise KiwoomWebSocketError(f"LOGIN 응답을 해석할 수 없습니다: {raw!r}") from exc

        if data.get("trnm") != "LOGIN":
            raise KiwoomWebSocketError(f"LOGIN 응답 대신 {data.get('trnm')!r} 수신: {data}")
        if data.get("return_code", 0) != 0:
            msg = data.get("return_msg", "알 수 없는 오류")
            raise KiwoomWebSocketError(f"WebSocket 로그인 실패: {msg}")
        logger.info("WebSocket login succeeded")

    async def disconnect(self) -> None:
        """Close the connection and stop the listener."""
        self._running = False
        if self._ws:
            await self._ws.close()
            self._ws = None
            logger.info("WebSocket disconnected")

    async def __aenter__(self) -> KiwoomWebSocket:
        """Connect and log in on entering ``async with``.

        Returns:
            This client, connected.

        Raises:
            KiwoomWebSocketError: If the server rejects the token.
        """
        await self.connect()
        return self

    async def __aexit__(self, *args: Any) -> None:
        """Disconnect on leaving the ``async with`` block.

        Args:
            *args: Exception type, value and traceback; ignored.
        """
        await self.disconnect()

    # --- callbacks ---

    def on(self, data_type: str, callback: Callback, *, named: bool = False) -> None:
        """Register a callback for a real-time data type.

        The callback receives one entry of the REAL frame's ``data`` list —
        a dict carrying ``type``, ``item`` and ``values``. ``values`` is keyed
        by Kiwoom FID numbers (``"10"`` = 현재가) unless ``named=True``::

            ws.on("0B", lambda d: print(d["values"]["현재가"]), named=True)
            # {'체결시간': '165208', '현재가': '-20800', '거래량': '+120', ...}

        Args:
            data_type: Real-time data type code (e.g., "0B" for 주식체결).
            callback: Sync or async function called for each matching item.
            named: Hand the callback a copy whose ``values`` keys are the
                Korean field names from Kiwoom's spec
                (:func:`kiwoom_client.spec.label`). FIDs the spec does not
                know keep their number. Other callbacks still get FID keys.
        """
        if named:
            callback = _with_named_values(callback)
        self._callbacks.setdefault(data_type, []).append(callback)

    def on_trnm(self, trnm: str, callback: Callback) -> None:
        """Register a callback for a non-REAL message type (e.g. "CNSRLST")."""
        self._trnm_callbacks.setdefault(trnm, []).append(callback)

    def on_message(self, callback: Callback) -> None:
        """Register a callback that receives every decoded frame."""
        self._message_callbacks.append(callback)

    # --- subscriptions ---

    async def subscribe(
        self,
        types: list[str] | str,
        items: list[str] | str,
        grp_no: str = "1",
        refresh: str = "1",
    ) -> None:
        """Register real-time data for the given types and items.

        Args:
            types: Real-time type code(s), e.g. "0B" or ["0B", "0D"].
            items: Stock code(s), e.g. "005930" or ["005930", "000660"].
            grp_no: Group number. Kiwoom keys registrations by group.
            refresh: "1" keeps existing registrations, "0" replaces them.
        """
        payload = self._registration("REG", types, items, grp_no, refresh)
        await self.send(payload)
        self._subscriptions.append(payload)
        logger.info("Subscribed: %s", payload["data"])

    async def unsubscribe(
        self,
        types: list[str] | str,
        items: list[str] | str,
        grp_no: str = "1",
        refresh: str = "1",
    ) -> None:
        """Unregister real-time data for the given types and items."""
        await self.send(self._registration("REMOVE", types, items, grp_no, refresh))
        registered = self._registration("REG", types, items, grp_no, refresh)
        self._subscriptions = [s for s in self._subscriptions if s != registered]
        logger.info("Unsubscribed: %s", registered["data"])

    @staticmethod
    def _registration(
        trnm: str,
        types: list[str] | str,
        items: list[str] | str,
        grp_no: str,
        refresh: str,
    ) -> dict[str, Any]:
        """Build a REG/REMOVE payload.

        Args:
            trnm: ``"REG"`` or ``"REMOVE"``.
            types: Real-time type code(s); a single string becomes a list.
            items: Stock code(s); a single string becomes a list.
            grp_no: Group number.
            refresh: ``"1"`` keeps existing registrations, ``"0"`` replaces them.

        Returns:
            ``{"trnm", "grp_no", "refresh", "data": [{"item": [...],
            "type": [...]}]}``.
        """
        return {
            "trnm": trnm,
            "grp_no": grp_no,
            "refresh": refresh,
            "data": [{
                "item": [items] if isinstance(items, str) else list(items),
                "type": [types] if isinstance(types, str) else list(types),
            }],
        }

    async def send(self, payload: dict[str, Any]) -> None:
        """Send a raw protocol message.

        Use it with the payloads built by ``api.condition_search``.

        Raises:
            RuntimeError: If not connected.
        """
        if not self._ws:
            raise RuntimeError("WebSocket not connected. Call connect() first.")
        await self._ws.send(json.dumps(payload))

    # --- listening ---

    async def listen(self) -> None:
        """Receive frames and dispatch them until ``disconnect()`` is called.

        Answers PING frames, restores subscriptions after a reconnect, and
        keeps running when a callback raises.
        """
        if not self._ws:
            raise RuntimeError("WebSocket not connected. Call connect() first.")

        self._running = True
        while self._running:
            try:
                raw = await self._ws.recv()
            except websockets.ConnectionClosed:
                if not self._running or not await self._reconnect():
                    break
                continue

            try:
                data = json.loads(raw)
            except (TypeError, ValueError):
                logger.warning("Undecodable WebSocket frame: %r", raw)
                continue

            await self._dispatch(data)

    async def _reconnect(self) -> bool:
        """Reconnect, log in again and re-register subscriptions.

        Retries every ``reconnect_delay`` seconds, logging each failed
        attempt, until it succeeds or :meth:`disconnect` stops the listener.

        Returns:
            True once reconnected, False if stopped first.
        """
        logger.warning("WebSocket connection lost. Reconnecting...")
        while self._running:
            await asyncio.sleep(self.reconnect_delay)
            if not self._running:
                break
            try:
                self._ws = await websockets.connect(self.ws_url)
                await self._login()
            except (OSError, websockets.WebSocketException, KiwoomWebSocketError):
                logger.exception("Reconnection failed. Retrying...")
                continue

            # Registrations do not survive a new connection.
            for payload in list(self._subscriptions):
                await self.send(payload)
            logger.info(
                "Reconnected and restored %d subscription(s)", len(self._subscriptions)
            )
            return True
        return False

    async def _dispatch(self, data: dict[str, Any]) -> None:
        """Route one decoded frame to the registered callbacks.

        PING is echoed back and goes to no callback. Every other frame goes to
        the ``on_message`` callbacks first; then each REAL ``data`` entry goes
        to the ``on`` callbacks for its ``type``, and any other ``trnm`` to its
        ``on_trnm`` callbacks.

        Args:
            data: The decoded frame.
        """
        trnm = data.get("trnm")

        # PING must be echoed back verbatim or the server drops us.
        if trnm == "PING":
            try:
                await self.send(data)
            except (RuntimeError, websockets.ConnectionClosed):
                logger.warning("Could not answer PING — connection is gone")
            return

        await self._invoke(self._message_callbacks, data)

        if trnm == "REAL":
            for item in data.get("data") or []:
                if isinstance(item, dict):
                    await self._invoke(self._callbacks.get(item.get("type", ""), []), item)
            return

        if trnm:
            await self._invoke(self._trnm_callbacks.get(trnm, []), data)

    @staticmethod
    async def _invoke(callbacks: list[Callback], payload: dict[str, Any]) -> None:
        """Run callbacks, letting one failure not take down the rest.

        Awaitable results are awaited. Exceptions are logged and swallowed,
        except ``asyncio.CancelledError``, which propagates.

        Args:
            callbacks: Callbacks to run in order.
            payload: The item or frame handed to each callback.
        """
        for cb in callbacks:
            try:
                result = cb(payload)
                if inspect.isawaitable(result):
                    await result
            except asyncio.CancelledError:
                raise
            except Exception:
                logger.exception(
                    "Callback error for %s", payload.get("type") or payload.get("trnm")
                )
