"""Correlates condition_search WebSocket requests with their replies.

condition_search rides the same WebSocket as real-time data: a request is
sent as one frame (``trnm`` + optionally ``seq``) and the reply arrives later
as a separate frame carrying the same ``trnm``/``seq``. This wraps that in an
async request/response call so each MCP tool call can simply await one.

The same connection also serves short real-time watches (:meth:`realtime`,
used by the ``watch`` intent tool), so the server keeps one WebSocket.
"""

from __future__ import annotations

import asyncio
import contextlib
import logging
from collections.abc import AsyncIterator, Awaitable, Callable, Sequence
from typing import Any

from kiwoom_client.websocket import KiwoomWebSocket

logger = logging.getLogger(__name__)

#: How long to wait for a matching reply frame before giving up.
RESPONSE_TIMEOUT = 15.0


class ConditionSearchTimeout(Exception):
    """No matching reply arrived within RESPONSE_TIMEOUT."""


class ConditionSearchBusy(ValueError):
    """A request with the same ``trnm``/``seq`` is still waiting for its reply.

    A ``ValueError`` so the MCP server reports it as a tool error.
    """


def _seq_key(seq: Any) -> str | None:
    """Normalise a ``seq`` for matching: Kiwoom answers ``"1"`` to a request of ``1``.

    Args:
        seq: The ``seq`` of a request or reply frame, or ``None``.

    Returns:
        ``str(seq)``, or ``None`` when there is no ``seq``.
    """
    return None if seq is None else str(seq)


class ConditionSearchSession:
    """Lazily-connected KiwoomWebSocket shared by all condition_search tools.

    Args:
        connect: Called lazily to obtain a connected KiwoomWebSocket (e.g.
            ``lambda: api.create_websocket()`` followed by ``connect()`` — see
            server.py for the concrete factory). Called once, and again only
            if the listener of the previous connection has stopped.
    """

    def __init__(self, connect: Callable[[], Awaitable[KiwoomWebSocket]]) -> None:
        """Store the connect factory; nothing connects until the first call.

        Args:
            connect: Coroutine factory returning a connected KiwoomWebSocket.
        """
        self._connect = connect
        self._ws: KiwoomWebSocket | None = None
        self._listen_task: asyncio.Task[None] | None = None
        self._pending: dict[tuple[str, str | None], asyncio.Future[dict[str, Any]]] = {}
        self._dispatched_trnms: set[str] = set()
        self._realtime_types: set[str] = set()
        self._watchers: set[asyncio.Queue[dict[str, Any]]] = set()
        self._watches_reg = False
        self._realtime_lock = asyncio.Lock()
        # Parallel first calls must share one connection, not open one each.
        self._connect_lock = asyncio.Lock()

    async def _ensure_connected(self) -> KiwoomWebSocket:
        """Connect on first use and start the listen loop as a background task.

        If the listen task of the current connection has ended (it raised,
        or the socket closed for good), that connection is dropped and a new
        one is opened. Only one caller connects at a time.

        Returns:
            The shared, connected WebSocket.
        """
        async with self._connect_lock:
            task = self._listen_task
            if self._ws is not None and task is not None and task.done():
                await self._drop_connection()
            if self._ws is None:
                ws = await self._connect()
                self._ws = ws
                self._listen_task = asyncio.create_task(ws.listen())
            return self._ws

    async def _drop_connection(self) -> None:
        """Forget a connection whose listener stopped, and fail its waiters.

        The per-trnm and per-type dispatchers lived on the old socket, so
        they are registered again on the next one.
        """
        ws, task = self._ws, self._listen_task
        self._ws = self._listen_task = None
        self._dispatched_trnms.clear()
        self._realtime_types.clear()
        self._watches_reg = False
        if task is not None and task.done() and not task.cancelled():
            exc = task.exception()
            if exc is not None:
                logger.warning("Condition search listener stopped: %r. Reconnecting.", exc)
        for key, future in list(self._pending.items()):
            if not future.done():
                future.set_exception(
                    ConditionSearchTimeout(f"{key[0]} 응답 전에 WebSocket 연결이 끊겼습니다")
                )
            del self._pending[key]
        if ws is not None:
            with contextlib.suppress(Exception):
                await ws.disconnect()

    def _ensure_dispatcher(self, ws: KiwoomWebSocket, trnm: str) -> None:
        """Register one on_trnm callback per trnm that resolves pending futures.

        Registered once and reused across calls — KiwoomWebSocket has no
        ``off()``, so a callback-per-call would leak.

        Args:
            ws: The connected WebSocket.
            trnm: Frame type to dispatch.
        """
        if trnm in self._dispatched_trnms:
            return
        self._dispatched_trnms.add(trnm)

        def _dispatch(data: dict[str, Any]) -> None:
            """Resolve the future waiting on ``(trnm, seq)``, else on ``(trnm, None)``."""
            seq = _seq_key(data.get("seq"))
            for key in ((trnm, seq), (trnm, None)):
                future = self._pending.pop(key, None)
                if future is not None and not future.done():
                    future.set_result(data)
                    return

        ws.on_trnm(trnm, _dispatch)

    async def request(
        self, payload: dict[str, Any], *, expect_reply: bool = True
    ) -> dict[str, Any] | None:
        """Send a condition_search payload and await its matching reply.

        Args:
            payload: One of the dicts built by ``api.condition_search.*``.
            expect_reply: False for CNSRCLR, which the protocol never acks.

        Returns:
            The reply frame with the same ``trnm``/``seq``, or ``None`` when
            ``expect_reply`` is false (sent without waiting).

        Raises:
            ConditionSearchTimeout: if no reply arrives within
                :data:`RESPONSE_TIMEOUT` seconds, or the connection drops
                first.
            ConditionSearchBusy: if a request with the same ``trnm``/``seq``
                is still waiting for its reply.
        """
        ws = await self._ensure_connected()
        trnm = payload["trnm"]

        if not expect_reply:
            await ws.send(payload)
            return None

        self._ensure_dispatcher(ws, trnm)
        seq = _seq_key(payload.get("seq"))
        key = (trnm, seq)
        if key in self._pending:
            # Replies carry only trnm/seq, so a second waiter could not tell
            # which reply is its own.
            label = trnm if seq is None else f"{trnm} (seq={seq})"
            raise ConditionSearchBusy(
                f"같은 {label} 요청이 아직 응답을 기다리고 있습니다. 끝난 뒤 다시 시도하세요"
            )
        loop = asyncio.get_running_loop()
        future: asyncio.Future[dict[str, Any]] = loop.create_future()
        self._pending[key] = future

        try:
            await ws.send(payload)
            return await asyncio.wait_for(future, RESPONSE_TIMEOUT)
        except asyncio.TimeoutError as exc:
            raise ConditionSearchTimeout(
                f"{trnm} 응답을 {RESPONSE_TIMEOUT}초 안에 받지 못했습니다"
            ) from exc
        finally:
            # Resolved futures are popped by the dispatcher; drop ours on any
            # other way out (timeout, failed send, cancellation).
            if self._pending.get(key) is future:
                del self._pending[key]

    def _ensure_realtime_dispatcher(self, ws: KiwoomWebSocket, data_type: str) -> None:
        """One ``on(type)`` callback per real-time type, fanning items out to
        the active watchers' queues (KiwoomWebSocket has no ``off()``).

        Args:
            ws: The connected WebSocket.
            data_type: Real-time type code to dispatch.
        """
        if data_type in self._realtime_types:
            return
        self._realtime_types.add(data_type)

        def _dispatch(item: dict[str, Any]) -> None:
            """Put ``item`` on every active watcher's queue."""
            for queue in list(self._watchers):
                queue.put_nowait(item)

        ws.on(data_type, _dispatch)

    def _ensure_reg_dispatcher(self, ws: KiwoomWebSocket) -> None:
        """Hand a refused registration to the active watchers' queues.

        Args:
            ws: The connected WebSocket.
        """
        if self._watches_reg:
            return
        self._watches_reg = True

        def _dispatch(data: dict[str, Any]) -> None:
            """Queue a REG reply whose ``return_code`` is not 0."""
            if data.get("return_code") not in (None, 0, "0"):
                for queue in list(self._watchers):
                    queue.put_nowait(data)

        ws.on_trnm("REG", _dispatch)

    @contextlib.asynccontextmanager
    async def realtime(
        self, types: Sequence[str], items: Sequence[str], *, grp_no: str = "9"
    ) -> AsyncIterator[asyncio.Queue[dict[str, Any]]]:
        """Register real-time ``types`` for ``items`` while the block runs.

        Yields a queue that receives every REAL item of those types (each a
        dict with ``type``, ``item``, ``values``) — and, if Kiwoom refuses the
        registration, its REG reply (``trnm``, ``return_code``, ``return_msg``).
        On exit the registration
        is removed. One watch at a time: a second caller waits, so one
        caller's REMOVE can't drop the other's items.

        Args:
            types: Real-time type codes to register.
            items: Stock codes (or other items) to register them for.
            grp_no: Registration group number.

        Yields:
            The queue of REAL items for this watch.
        """
        async with self._realtime_lock:
            ws = await self._ensure_connected()
            self._ensure_reg_dispatcher(ws)
            for data_type in types:
                self._ensure_realtime_dispatcher(ws, data_type)
            queue: asyncio.Queue[dict[str, Any]] = asyncio.Queue()
            self._watchers.add(queue)
            try:
                await ws.subscribe(list(types), list(items), grp_no=grp_no, refresh="1")
                yield queue
            finally:
                self._watchers.discard(queue)
                with contextlib.suppress(Exception):
                    await ws.unsubscribe(list(types), list(items), grp_no=grp_no, refresh="1")

    async def close(self) -> None:
        """Cancel the listen task and disconnect, if a connection was made."""
        if self._listen_task is not None:
            self._listen_task.cancel()
        if self._ws is not None:
            await self._ws.disconnect()
