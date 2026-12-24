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

US stocks (미국주식) use their own socket, ``/api/us/websocket`` on the same
hosts and port (``KiwoomWebSocket(..., market="us")``). It speaks the same
protocol with the real-time types in :data:`US_REALTIME_TYPES`, registration
items that are ``{"jmcode", "stex_tp"}`` maps (:func:`us_item`) rather than
plain codes, and condition search under ``GCNSRLST`` / ``GCNSRREQ`` /
``GCNSRCLR``. Sources: Kiwoom's official REST API repository
(``examples/미국주식/실시간시세``, ``examples/미국주식/조건검색``).

Note: this follows Kiwoom's published protocol but has not been verified
against a live account yet — the US socket even less so (실서버 미검증).
"""

from __future__ import annotations

import asyncio
import contextlib
import inspect
import json
import logging
import random
import time
from collections.abc import Awaitable, Callable, Mapping, Sequence
from typing import Any, Literal

import websockets
from websockets.asyncio.client import ClientConnection

from kiwoom_client._errors import KiwoomError, parse_error_code
from kiwoom_client.config import SERVERS, WEBSOCKET

logger = logging.getLogger(__name__)

# While LOGIN keeps being refused, ask for another token only this often (seconds).
REISSUE_COOLDOWN = 600.0

# The websockets library logs every frame at DEBUG — LOGIN carries the token.
# Its own logger, held at INFO, keeps the token out of an app-wide DEBUG log.
_transport_logger = logging.getLogger(__name__ + ".transport")
_transport_logger.setLevel(logging.INFO)

#: Callback for a real-time item or a raw frame. May be sync or async.
Callback = Callable[[dict[str, Any]], Any | Awaitable[Any]]

#: Async callable returning a currently-valid access token.
TokenGetter = Callable[[], Awaitable[str]]

#: Async callable given the token the server refused; returns a new one.
TokenRefresher = Callable[[str], Awaitable[str]]

#: Codes in a LOGIN refusal that mean "this token is no good" (REST treats the
#: same ones, and ``return_code`` 3, as a rejected token).
_TOKEN_REJECTED_CODES = frozenset({8003, 8005, 8103})

#: Which Kiwoom WebSocket to open: domestic (``/api/dostk/websocket``) or US
#: stocks (``/api/us/websocket``).
Market = Literal["domestic", "us"]

#: One registration element: a stock code (``"005930"``) on the domestic
#: socket, a ``{"jmcode", "stex_tp"}`` map (:func:`us_item`) on the US one.
Item = str | Mapping[str, str]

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

#: Real-time types of the US-stock socket (``market="us"``), from Kiwoom's
#: spec. F4/F5 push notices about your own US orders; they never send one.
#: 실서버 미검증 — not yet verified against the live server.
US_REALTIME_TYPES = {
    "FE": "미국주식 실시간 체결가",
    "FT": "미국주식 10호가",
    "F4": "미국주식 실시간 주문 확인",
    "F5": "미국주식 실시간 체결",
}

#: US exchange codes for :func:`us_item` (``stex_tp``), as Kiwoom's US TRs use them.
US_EXCHANGES = {"ND": "NASDAQ", "NY": "NYSE", "NA": "AMEX"}


def us_item(code: str, stex_tp: str) -> dict[str, str]:
    """A US-stock registration element: ``{"jmcode": code, "stex_tp": stex_tp}``.

    The US socket registers a ticker together with its exchange — Kiwoom's
    official examples send ``"item": [{"jmcode": "NVDA", "stex_tp": "ND"}]``::

        await ws.subscribe("FE", us_item("NVDA", "ND"))

    Args:
        code: Ticker, e.g. ``"NVDA"``.
        stex_tp: Exchange code — ``"ND"`` NASDAQ, ``"NY"`` NYSE, ``"NA"`` AMEX.

    Returns:
        The map to pass as (one of) ``items`` of :meth:`KiwoomWebSocket.subscribe`.

    Raises:
        ValueError: If ``code`` is empty or ``stex_tp`` is not a known exchange.
    """
    if not code:
        raise ValueError("us_item: 종목코드(code)가 비어 있습니다.")
    if stex_tp not in US_EXCHANGES:
        raise ValueError(
            f"us_item: stex_tp 는 {sorted(US_EXCHANGES)} 중 하나여야 합니다 (받은 값 {stex_tp!r})."
        )
    return {"jmcode": code, "stex_tp": stex_tp}


def _item_list(items: Item | Sequence[Item]) -> list[Item]:
    """``items`` as a list: one code or one map becomes a one-element list.

    Args:
        items: A code, a map, or a sequence of them.

    Returns:
        A new list.
    """
    if isinstance(items, (str, Mapping)):
        return [items]
    return list(items)


def _item_key(item: Item) -> str:
    """A hashable, order-independent key for one registration element.

    Args:
        item: A code or a ``{"jmcode", "stex_tp"}`` map.

    Returns:
        The code itself, or the map as sorted-key JSON.
    """
    if isinstance(item, Mapping):
        return json.dumps(dict(item), sort_keys=True, ensure_ascii=False)
    return str(item)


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

    #: True when the server refused LOGIN because of the token itself.
    token_rejected: bool = False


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
        market: ``"domestic"`` (default) opens ``/api/dostk/websocket``;
            ``"us"`` opens the US-stock socket ``/api/us/websocket`` (same
            hosts, port 10000), whose items are :func:`us_item` maps.
            Ignored for the URL when ``ws_url`` is given. 실서버 미검증 for ``"us"``.
        token_refresher: Async callable that takes the refused token and
            returns a new one. Used once per :meth:`connect` or outage (again
            after ``REISSUE_COOLDOWN`` seconds of refusals), and only when the
            server refuses LOGIN because of the token (``return_code`` 3, or
            8003/8005/8103 in the message) —
            ``token_provider`` alone keeps returning a token that was revoked
            elsewhere until its recorded expiry. ``api.create_websocket()``
            passes the client's token refresh.
    """

    # Values come from kiwoom_client.config; these names stay as aliases.
    PROD_WS_URL = SERVERS.ws_prod_url
    MOCK_WS_URL = SERVERS.ws_mock_url
    US_PROD_WS_URL = SERVERS.ws_us_prod_url
    US_MOCK_WS_URL = SERVERS.ws_us_mock_url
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
        market: Market = "domestic",
        token_refresher: TokenRefresher | None = None,
    ) -> None:
        if market not in ("domestic", "us"):
            raise ValueError(f"market 은 'domestic' 또는 'us' 입니다 (받은 값 {market!r}).")
        self.access_token = access_token
        self.market: Market = market
        if ws_url:
            self.ws_url = ws_url
        elif market == "us":
            self.ws_url = self.US_MOCK_WS_URL if is_mock else self.US_PROD_WS_URL
        else:
            self.ws_url = self.MOCK_WS_URL if is_mock else self.PROD_WS_URL
        self.reconnect_delay = reconnect_delay
        self.token_provider = token_provider
        self.token_refresher = token_refresher
        self.max_reconnect_delay = max_reconnect_delay
        self.login_timeout = login_timeout
        self._ws: ClientConnection | None = None
        self._callbacks: dict[str, list[Callback]] = {}
        self._trnm_callbacks: dict[str, list[Callback]] = {}
        self._message_callbacks: list[Callback] = []
        self._reconnect_callbacks: list[Callable[[], Any | Awaitable[Any]]] = []
        # Registered (grp_no, type, item key) -> the item as subscribed, kept
        # so a reconnect can restore them. A dict keeps insertion order, so
        # the REG frames a reconnect resends come out in the order they were
        # first subscribed. The key of a code is the code itself; of a US map,
        # its sorted JSON (see _item_key).
        self._registered: dict[tuple[str, str, str], Item] = {}
        # Reconnect attempts since a frame last arrived; drives the backoff.
        self._reconnect_attempts = 0
        # When a refused token was last replaced (time.monotonic()); None since
        # connect() or a received frame.
        self._token_reissued_at: float | None = None
        self._running = False
        # Bumped by disconnect(), so a listen() still sleeping in its backoff
        # does not come back to life when connect()/listen() are called again.
        self._generation = 0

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
        self._token_reissued_at = None
        try:
            await self._open()
        except BaseException:
            self._ws = None
            raise
        self._reconnect_attempts = 0
        logger.info("WebSocket connected to %s", self.ws_url)

    async def _open(self, generation: int | None = None) -> None:
        """Refresh the token if a provider is set, connect and log in.

        When the server refuses the token itself, ``token_refresher`` replaces
        it and LOGIN is tried once more. If that one is refused too, the next
        replacement waits ``REISSUE_COOLDOWN`` seconds.

        Args:
            generation: For a reconnect, the listener's generation: once
                :meth:`disconnect` has run, the new socket is dropped instead
                of replacing whatever ``connect()`` opened since.

        Raises:
            KiwoomWebSocketError: If the LOGIN handshake fails.
        """
        if self.token_provider is not None:
            self.access_token = await self.token_provider()
        try:
            await self._dial(generation)
        except KiwoomWebSocketError as exc:
            last = self._token_reissued_at
            waiting = last is not None and time.monotonic() - last < REISSUE_COOLDOWN
            if not exc.token_rejected or self.token_refresher is None or waiting:
                raise
            logger.warning("WebSocket LOGIN refused the token. Reissuing it once...")
            self._token_reissued_at = time.monotonic()
            self.access_token = await self.token_refresher(self.access_token)
            await self._dial(generation)

    async def _dial(self, generation: int | None) -> None:
        """Connect and log in with the current token.

        A socket whose LOGIN fails is closed before the error propagates.

        Args:
            generation: See :meth:`_open`.

        Raises:
            KiwoomWebSocketError: If the LOGIN handshake fails, or
                :meth:`disconnect` ran while a reconnect was connecting.
        """
        ws = await websockets.connect(self.ws_url, logger=_transport_logger)
        if generation is not None and generation != self._generation:
            with contextlib.suppress(Exception):
                await ws.close()
            raise KiwoomWebSocketError("재연결 중 disconnect() 가 호출됐습니다.")
        self._ws = ws
        try:
            await self._login()
        except BaseException:
            with contextlib.suppress(Exception):
                await ws.close()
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
        ws = self._ws
        assert ws is not None
        await ws.send(json.dumps({"trnm": "LOGIN", "token": self.access_token}))

        # The login reply is the first frame back; anything else means the
        # handshake changed, so surface it instead of guessing.
        try:
            raw = await asyncio.wait_for(ws.recv(), self.login_timeout)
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
            error = KiwoomWebSocketError(f"WebSocket 로그인 실패: {msg}")
            error.token_rejected = (
                str(data["return_code"]) == "3" or parse_error_code(msg) in _TOKEN_REJECTED_CODES
            )
            raise error
        logger.info("WebSocket login succeeded")

    async def disconnect(self) -> None:
        """Close the connection and stop the listener."""
        self._running = False
        self._generation += 1
        ws = self._ws
        if ws:
            await ws.close()
            if self._ws is ws:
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

        Keep callbacks short. :meth:`listen` runs them one at a time and
        answers the server's PING in the same loop, so a callback that waits
        (a database write, a REST call) delays every later tick and the PING
        reply. Put slow work on your own ``asyncio.Queue`` and handle it in
        another task.

        Args:
            data_type: Real-time data type code (e.g., "0B" for 주식체결;
                "FE" 미국주식 실시간 체결가 on a ``market="us"`` socket).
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

    def on_reconnect(self, callback: Callable[[], Any | Awaitable[Any]]) -> None:
        """Register a callback run after ``listen()`` has reconnected.

        ``subscribe()`` registrations are restored before it runs. Anything
        sent with :meth:`send` is not: a real-time condition search
        (``search_type="1"``) ends with the old connection, so send it again
        here — its first reply is the full result list once more::

            async def search_again():
                await ws.send(api.condition_search.condition_search_realtime(seq="1"))

            ws.on_reconnect(search_again)

        Args:
            callback: Sync or async function taking no arguments. An exception
                is logged and does not stop ``listen()``.
        """
        self._reconnect_callbacks.append(callback)

    # --- subscriptions ---

    async def subscribe(
        self,
        types: list[str] | str,
        items: Item | Sequence[Item],
        grp_no: str = "1",
        refresh: str = "1",
    ) -> None:
        """Register real-time data for the given types and items.

        Args:
            types: Real-time type code(s), e.g. "0B" or ["0B", "0D"].
            items: Stock code(s), e.g. "005930" or ["005930", "000660"]. On a
                ``market="us"`` socket: :func:`us_item` map(s), e.g.
                ``us_item("NVDA", "ND")``.
            grp_no: Group number. Kiwoom keys registrations by group.
            refresh: "1" keeps existing registrations, "0" replaces them.

        Raises:
            ValueError: On a ``market="us"`` socket, for a non-empty plain
                code — the US socket needs the exchange too.
        """
        self._check_items(items)
        payload = self._registration("REG", types, items, grp_no, refresh)
        await self.send(payload)
        if str(refresh) == "0":
            # The server dropped the group's earlier registrations; so do we.
            for key in [k for k in self._registered if k[0] == str(grp_no)]:
                del self._registered[key]
        for key, item in self._registration_keys(types, items, grp_no):
            self._registered[key] = item
        logger.info("Subscribed: %s", payload["data"])

    async def unsubscribe(
        self,
        types: list[str] | str,
        items: Item | Sequence[Item],
        grp_no: str = "1",
        refresh: str = "1",
    ) -> None:
        """Unregister real-time data for the given types and items."""
        self._check_items(items)
        payload = self._registration("REMOVE", types, items, grp_no, refresh)
        await self.send(payload)
        # Exactly these (type, item) pairs: the rest of the group stays registered.
        for key, _item in self._registration_keys(types, items, grp_no):
            self._registered.pop(key, None)
        logger.info("Unsubscribed: %s", payload["data"])

    def _check_items(self, items: Item | Sequence[Item]) -> None:
        """Reject plain codes on the US socket, which registers ticker + exchange.

        An empty string stays allowed (no item).

        Args:
            items: What ``subscribe``/``unsubscribe`` was given.

        Raises:
            ValueError: On a ``market="us"`` socket, for a non-empty string item.
        """
        if self.market != "us":
            return
        for item in _item_list(items):
            if isinstance(item, str) and item:
                raise ValueError(
                    f"미국주식 WebSocket 의 item 은 종목코드와 거래소를 함께 넘깁니다: "
                    f"us_item({item!r}, 'ND') → {{'jmcode': {item!r}, 'stex_tp': 'ND'}} "
                    f"(ND NASDAQ, NY NYSE, NA AMEX)."
                )

    @staticmethod
    def _registration_keys(
        types: list[str] | str, items: Item | Sequence[Item], grp_no: str
    ) -> list[tuple[tuple[str, str, str], Item]]:
        """Every ``(grp_no, type, item key)`` one REG/REMOVE call covers.

        Args:
            types: Real-time type code(s); a single string is one type.
            items: Stock code(s) or US maps; a single one is one item.
            grp_no: Group number.

        Returns:
            ``(key, item)`` pairs, types outermost; keys are all strings.
        """
        type_list = [types] if isinstance(types, str) else list(types)
        return [
            ((str(grp_no), str(t), _item_key(i)), i)
            for t in type_list
            for i in _item_list(items)
        ]

    def _restore_payloads(self) -> list[dict[str, Any]]:
        """REG payloads that re-register everything, one per ``(grp_no, type)``.

        Returns:
            ``refresh="1"`` REG payloads, in first-subscribed order.
        """
        grouped: dict[tuple[str, str], list[Item]] = {}
        for (grp_no, data_type, _key), item in self._registered.items():
            grouped.setdefault((grp_no, data_type), []).append(item)
        return [
            self._registration("REG", data_type, items, grp_no, "1")
            for (grp_no, data_type), items in grouped.items()
        ]

    @staticmethod
    def _registration(
        trnm: str,
        types: list[str] | str,
        items: Item | Sequence[Item],
        grp_no: str,
        refresh: str,
    ) -> dict[str, Any]:
        """Build a REG/REMOVE payload.

        Args:
            trnm: ``"REG"`` or ``"REMOVE"``.
            types: Real-time type code(s); a single string becomes a list.
            items: Stock code(s) or US maps; a single one becomes a list.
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
                "item": [dict(i) if isinstance(i, Mapping) else i for i in _item_list(items)],
                "type": [types] if isinstance(types, str) else list(types),
            }],
        }

    async def send(self, payload: dict[str, Any]) -> None:
        """Send a raw protocol message.

        Use it with the payloads built by ``api.condition_search`` (or
        ``api.us.condition_search`` on a ``market="us"`` socket).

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
        generation = self._generation
        while self._is_current(generation):
            try:
                raw = await self._ws.recv()
            except websockets.ConnectionClosed:
                if not self._is_current(generation) or not await self._reconnect():
                    break
                continue

            # A frame arrived, so the connection works: the next drop starts
            # the backoff from the beginning again.
            self._reconnect_attempts = 0
            self._token_reissued_at = None
            try:
                data = json.loads(raw)
            except (TypeError, ValueError):
                logger.warning("Undecodable WebSocket frame: %r", raw)
                continue
            if not isinstance(data, dict):
                logger.warning("Ignoring non-object WebSocket frame: %r", raw)
                continue

            await self._dispatch(data)

    def _is_current(self, generation: int) -> bool:
        """True while the ``listen()`` that began at ``generation`` should run."""
        return self._running and generation == self._generation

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
        generation = self._generation
        await self._close_quietly()
        failures = 0
        while self._is_current(generation):
            delay = self._backoff_delay(self._reconnect_attempts)
            self._reconnect_attempts += 1
            await asyncio.sleep(delay)
            if not self._is_current(generation):
                break
            try:
                await self._open(generation)
                # Registrations do not survive a new connection. A drop while
                # resending them is one more failed attempt, not the end of
                # listen().
                payloads = self._restore_payloads()
                for payload in payloads:
                    await self.send(payload)
            except Exception as exc:
                if not self._is_current(generation):
                    break  # disconnect() ran; self._ws may be a newer connection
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

            if not self._is_current(generation):  # disconnect() ran and closed our socket
                return False
            logger.info("Reconnected and restored %d registration(s)", len(payloads))
            for callback in self._reconnect_callbacks:
                try:
                    result = callback()
                    if inspect.isawaitable(result):
                        await result
                except Exception:
                    logger.exception("on_reconnect callback error")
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
