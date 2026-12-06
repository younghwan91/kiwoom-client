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
import random
from collections.abc import Awaitable, Callable
from typing import Any

import websockets
from websockets.asyncio.client import ClientConnection

from kiwoom_client._errors import KiwoomError
from kiwoom_client.config import SERVERS, WEBSOCKET

logger = logging.getLogger(__name__)

#: Callback for a real-time item or a raw frame. May be sync or async.
Callback = Callable[[dict[str, Any]], Any | Awaitable[Any]]

#: Async callable returning a currently-valid access token.
TokenGetter = Callable[[], Awaitable[str]]

#: Backoff exponent ceiling, so ``2 ** attempt`` never overflows a float.
_MAX_BACKOFF_EXPONENT = 30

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
        reconnect_delay: Seconds to wait before the first retry of a lost
            connection; the wait doubles (with jitter) on each further try.
        token_provider: Async callable returning a valid access token. When
            given, it is called before every connect and reconnect, so a
            reconnect after the token expired logs in with a fresh one.
            ``api.create_websocket()`` passes the client's token getter.
        max_reconnect_delay: Ceiling of the doubling reconnect wait, in
            seconds.
        login_timeout: Seconds to wait for the LOGIN reply; ``None`` waits
            forever.
    """

    # Values come from kiwoom_client.config; these names stay as aliases.
    PROD_WS_URL = SERVERS.ws_prod_url
    MOCK_WS_URL = SERVERS.ws_mock_url
    #: Seconds to wait before retrying a lost connection.
    DEFAULT_RECONNECT_DELAY = WEBSOCKET.reconnect_delay
    #: Ceiling of the doubling wait between reconnect attempts.
    DEFAULT_MAX_RECONNECT_DELAY = WEBSOCKET.max_reconnect_delay
    #: Seconds to wait for the LOGIN reply.
    DEFAULT_LOGIN_TIMEOUT = WEBSOCKET.login_timeout

    def __init__(
        self,
        access_token: str,
        is_mock: bool = False,
        ws_url: str | None = None,
        reconnect_delay: float = DEFAULT_RECONNECT_DELAY,
        *,
        token_provider: TokenGetter | None = None,
        max_reconnect_delay: float = DEFAULT_MAX_RECONNECT_DELAY,
        login_timeout: float | None = DEFAULT_LOGIN_TIMEOUT,
    ) -> None:
        self.access_token = access_token
        if ws_url:
            self.ws_url = ws_url
        else:
            self.ws_url = self.MOCK_WS_URL if is_mock else self.PROD_WS_URL
        self.reconnect_delay = reconnect_delay
        self.token_provider = token_provider
        self.max_reconnect_delay = max_reconnect_delay
        self.login_timeout = login_timeout
        self._ws: ClientConnection | None = None
        self._callbacks: dict[str, list[Callback]] = {}
        self._trnm_callbacks: dict[str, list[Callback]] = {}
        self._message_callbacks: list[Callback] = []
        # Registered (grp_no, type, item), kept so a reconnect can restore
        # them. A dict keeps insertion order, so the REG frames a reconnect
        # resends come out in the order they were first subscribed.
        self._registered: dict[tuple[str, str, str], None] = {}
        # Reconnect attempts since a frame last arrived; drives the backoff.
        self._reconnect_attempts = 0
        self._running = False

    def __repr__(self) -> str:
        """URL, connection state, subscription count and token state.

        Returns:
            A repr that never shows the access token.
        """
        # The access token is never shown.
        return (
            f"KiwoomWebSocket(ws_url={self.ws_url!r}, connected={self._ws is not None}, "
            f"subscriptions={len(self._registered)}, "
            f"access_token={'set' if self.access_token else 'none'!r})"
        )

    async def connect(self) -> None:
        """Open the connection and complete the LOGIN handshake.

        Raises:
            KiwoomWebSocketError: If the server rejects the token or does not
                answer LOGIN within ``login_timeout`` seconds.
        """
        try:
            await self._open()
        except BaseException:
            self._ws = None
            raise
        self._reconnect_attempts = 0
        logger.info("WebSocket connected to %s", self.ws_url)

    async def _open(self) -> None:
        """Refresh the token if a provider is set, connect and log in.

        A socket whose LOGIN fails is closed before the error propagates.

        Raises:
            KiwoomWebSocketError: If the LOGIN handshake fails.
        """
        if self.token_provider is not None:
            self.access_token = await self.token_provider()
        self._ws = await websockets.connect(self.ws_url)
        try:
            await self._login()
        except BaseException:
            await self._close_quietly()
            raise

    async def _close_quietly(self) -> None:
        """Close the current socket, ignoring errors from an already-dead one."""
        if self._ws is not None:
            with contextlib.suppress(Exception):
                await self._ws.close()

    async def _login(self) -> None:
        """Send LOGIN with the access token and check the first frame back.

        Raises:
            KiwoomWebSocketError: If the server closes the connection before
                answering, does not answer within ``login_timeout`` seconds,
                the reply is not a JSON object, the first frame is not a
                LOGIN reply, or its ``return_code`` is not 0.
        """
        assert self._ws is not None
        await self._ws.send(json.dumps({"trnm": "LOGIN", "token": self.access_token}))

        # The login reply is the first frame back; anything else means the
        # handshake changed, so surface it instead of guessing.
        try:
            raw = await asyncio.wait_for(self._ws.recv(), self.login_timeout)
        except asyncio.TimeoutError as exc:
            raise KiwoomWebSocketError(
                f"LOGIN 응답을 {self.login_timeout}초 안에 받지 못했습니다."
            ) from exc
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

        if not isinstance(data, dict):
            raise KiwoomWebSocketError(f"LOGIN 응답이 JSON 객체가 아닙니다: {raw!r}")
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
        if str(refresh) == "0":
            # The server dropped the group's earlier registrations; so do we.
            for key in [k for k in self._registered if k[0] == str(grp_no)]:
                del self._registered[key]
        for key in self._registration_keys(types, items, grp_no):
            self._registered[key] = None
        logger.info("Subscribed: %s", payload["data"])

    async def unsubscribe(
        self,
        types: list[str] | str,
        items: list[str] | str,
        grp_no: str = "1",
        refresh: str = "1",
    ) -> None:
        """Unregister real-time data for the given types and items."""
        payload = self._registration("REMOVE", types, items, grp_no, refresh)
        await self.send(payload)
        # Exactly these (type, item) pairs: the rest of the group stays registered.
        for key in self._registration_keys(types, items, grp_no):
            self._registered.pop(key, None)
        logger.info("Unsubscribed: %s", payload["data"])

    @staticmethod
    def _registration_keys(
        types: list[str] | str, items: list[str] | str, grp_no: str
    ) -> list[tuple[str, str, str]]:
        """Every ``(grp_no, type, item)`` one REG/REMOVE call covers.

        Args:
            types: Real-time type code(s); a single string is one type.
            items: Stock code(s); a single string is one item.
            grp_no: Group number.

        Returns:
            The keys, types outermost, all as strings.
        """
        type_list = [types] if isinstance(types, str) else list(types)
        item_list = [items] if isinstance(items, str) else list(items)
        return [(str(grp_no), str(t), str(i)) for t in type_list for i in item_list]

    def _restore_payloads(self) -> list[dict[str, Any]]:
        """REG payloads that re-register everything, one per ``(grp_no, type)``.

        Returns:
            ``refresh="1"`` REG payloads, in first-subscribed order.
        """
        grouped: dict[tuple[str, str], list[str]] = {}
        for grp_no, data_type, item in self._registered:
            grouped.setdefault((grp_no, data_type), []).append(item)
        return [
            self._registration("REG", data_type, items, grp_no, "1")
            for (grp_no, data_type), items in grouped.items()
        ]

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

            # A frame arrived, so the connection works: the next drop starts
            # the backoff from the beginning again.
            self._reconnect_attempts = 0
            try:
                data = json.loads(raw)
            except (TypeError, ValueError):
                logger.warning("Undecodable WebSocket frame: %r", raw)
                continue
            if not isinstance(data, dict):
                logger.warning("Ignoring non-object WebSocket frame: %r", raw)
                continue

            await self._dispatch(data)

    def _backoff_delay(self, attempt: int) -> float:
        """Seconds to wait before reconnect attempt ``attempt`` (0-based).

        ``reconnect_delay`` doubled per attempt and stretched by a random
        0-50% so many clients dropped at once do not all come back in the
        same second, capped at ``max_reconnect_delay`` (or
        ``reconnect_delay`` if that is larger). Never shorter than
        ``reconnect_delay``.

        Args:
            attempt: Attempts made since a frame last arrived.

        Returns:
            The delay in seconds.
        """
        cap = max(self.max_reconnect_delay, self.reconnect_delay)
        delay = self.reconnect_delay * 2 ** min(attempt, _MAX_BACKOFF_EXPONENT)
        return min(cap, delay * random.uniform(1.0, 1.5))

    async def _reconnect(self) -> bool:
        """Reconnect, log in again and re-register subscriptions.

        Waits :meth:`_backoff_delay` seconds before each attempt, refreshing
        the token through ``token_provider`` if one is set, until an attempt
        succeeds or :meth:`disconnect` stops the listener. A socket whose
        attempt failed is closed. The first failure is logged with its
        traceback, later ones as a one-line warning.

        Returns:
            True once reconnected, False if stopped first.
        """
        logger.warning("WebSocket connection lost. Reconnecting...")
        await self._close_quietly()
        failures = 0
        while self._running:
            delay = self._backoff_delay(self._reconnect_attempts)
            self._reconnect_attempts += 1
            await asyncio.sleep(delay)
            if not self._running:
                break
            try:
                await self._open()
                # Registrations do not survive a new connection. A drop while
                # resending them is one more failed attempt, not the end of
                # listen().
                payloads = self._restore_payloads()
                for payload in payloads:
                    await self.send(payload)
            except Exception as exc:
                await self._close_quietly()
                failures += 1
                if failures == 1:
                    logger.warning("Reconnection failed. Retrying with backoff...", exc_info=True)
                else:
                    logger.warning(
                        "Reconnection attempt %d failed (%s: %s). Retrying in up to %.0fs...",
                        failures,
                        type(exc).__name__,
                        exc,
                        max(self.max_reconnect_delay, self.reconnect_delay),
                    )
                continue

            if not self._running:  # disconnect() ran while we were reconnecting
                await self._close_quietly()
                self._ws = None
                return False
            logger.info("Reconnected and restored %d registration(s)", len(payloads))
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
