"""A fake Kiwoom WebSocket for demo mode: LOGIN, real-time REG/REAL, condition search.

:class:`DemoWebSocket` is a :class:`~kiwoom_client.websocket.KiwoomWebSocket`
whose connection is an in-process object (:class:`DemoConnection`) instead of
a socket, so ``subscribe``/``listen``/callbacks and the MCP session above
them run unchanged. Real-time trades (0B) are a small random walk around the
demo's synthetic price; they are not real ticks. Every frame carries
``"_demo"``.

``DemoWebSocket(backend, market="us")`` fakes the US-stock socket instead:
FE (체결가) and FT (10호가) for a handful of US tickers at **made-up dollar
prices** (not real quotes, and unrelated to the domestic demo market), and
``GCNSRLST``/``GCNSRREQ``/``GCNSRCLR`` condition search. F4/F5 (US order
notices) register but never push: the demo places no US orders.
"""

from __future__ import annotations

import asyncio
import contextlib
import json
import random
from datetime import datetime
from typing import TYPE_CHECKING, Any

import websockets

from kiwoom_client import spec
from kiwoom_client.demo.backend import (
    DEMO_KEY,
    DEMO_NOTICE,
    directed,
    rate,
    sign_code,
    signed,
)
from kiwoom_client.demo.market import BY_CODE, KST, UNIVERSE, DemoStock
from kiwoom_client.tick_size import add_ticks
from kiwoom_client.websocket import KiwoomWebSocket, Market

if TYPE_CHECKING:
    from kiwoom_client.demo.backend import DemoBackend

DEMO_WS_URL = "demo://kiwoom-client.invalid/websocket"

#: Seconds between real-time pushes.
TICK_INTERVAL = 0.2

#: Saved conditions of the demo account (seq, name).
CONDITIONS: tuple[tuple[str, str], ...] = (
    ("0", "급등주"),
    ("1", "거래량 급증"),
    ("2", "52주 신고가 근접"),
    ("3", "대형 우량주"),
)

#: Demo US tickers: (jmcode, stex_tp, name). Prices are synthetic.
US_UNIVERSE: tuple[tuple[str, str, str], ...] = (
    ("NVDA", "ND", "엔비디아"),
    ("AAPL", "ND", "애플"),
    ("MSFT", "ND", "마이크로소프트"),
    ("TSLA", "ND", "테슬라"),
    ("KO", "NY", "코카콜라"),
    ("IBM", "NY", "IBM"),
)

#: Saved US conditions of the demo account (seq, name).
US_CONDITIONS: tuple[tuple[str, str], ...] = (
    ("0", "미국 급등주"),
    ("1", "미국 대형주"),
)


class DemoConnection:
    """Stands in for ``websockets.ClientConnection``: ``send``/``recv``/``close``."""

    def __init__(self, backend: DemoBackend, market: Market = "domestic") -> None:
        """Open an empty in-process connection.

        Args:
            backend: Supplies the synthetic market (and its seed for ticks).
            market: ``"domestic"`` or ``"us"`` — which socket to fake.
        """
        self._backend = backend
        self.market = market
        self._inbox: asyncio.Queue[str | None] = asyncio.Queue()
        #: (grp_no, type, item) currently registered.
        self._registered: set[tuple[str, str, str]] = set()
        self._ticker: asyncio.Task[None] | None = None
        self._prices: dict[str, int] = {}
        self._volumes: dict[str, int] = {}
        self._us_prices: dict[str, int] = {}  # cents
        self._rng = random.Random(f"kiwoom-client-demo:{backend.market.seed}:ticks")
        self.sent: list[dict[str, Any]] = []
        self.closed = False

    # --- the ClientConnection surface KiwoomWebSocket uses ------------------

    async def send(self, raw: str) -> None:
        """Handle one client frame and queue the server's answer.

        LOGIN always succeeds; REG/REMOVE update the registrations (and start
        the ticker); CNSRLST/CNSRREQ/CNSRCLR answer condition search on the
        domestic socket, GCNSRLST/GCNSRREQ/GCNSRCLR on the US one. Other
        frames (e.g. the PING echo) are only recorded in :attr:`sent`.

        Args:
            raw: The JSON frame as sent by ``KiwoomWebSocket``.

        Raises:
            websockets.ConnectionClosedOK: If the connection was closed.
        """
        if self.closed:
            raise websockets.ConnectionClosedOK(None, None)
        message = json.loads(raw)
        self.sent.append(message)
        trnm = message.get("trnm")
        if trnm == "LOGIN":
            self._reply({"trnm": "LOGIN", "return_code": 0, "return_msg": "데모 로그인 (가상)"})
        elif trnm in ("REG", "REMOVE"):
            self._registration(message)
        elif self.market == "us":
            self._us_condition(message)
        elif trnm == "CNSRLST":
            self._reply({
                "trnm": "CNSRLST", "return_code": 0, "return_msg": "",
                "data": [list(c) for c in CONDITIONS],
            })  # fmt: skip
        elif trnm == "CNSRREQ":
            self._condition_search(message)
        elif trnm == "CNSRCLR":
            self._reply({"trnm": "CNSRCLR", "seq": message.get("seq"), "return_code": 0})

    async def recv(self) -> str:
        """Wait for the next queued server frame.

        Returns:
            The frame as a JSON string.

        Raises:
            websockets.ConnectionClosedOK: Once :meth:`close` has run.
        """
        item = await self._inbox.get()
        if item is None:
            raise websockets.ConnectionClosedOK(None, None)
        return item

    async def close(self) -> None:
        """Stop the ticker and wake a waiting :meth:`recv` with a close; idempotent."""
        if self.closed:
            return
        self.closed = True
        if self._ticker is not None:
            self._ticker.cancel()
            with contextlib.suppress(asyncio.CancelledError):
                await self._ticker
        self._inbox.put_nowait(None)

    # --- protocol -----------------------------------------------------------

    def _reply(self, frame: dict[str, Any]) -> None:
        """Queue a server frame for :meth:`recv`, with the ``"_demo"`` notice added.

        Args:
            frame: The frame to send.
        """
        self._inbox.put_nowait(json.dumps({**frame, DEMO_KEY: DEMO_NOTICE}, ensure_ascii=False))

    def _registration(self, message: dict[str, Any]) -> None:
        """Apply a REG/REMOVE frame, acknowledge it, and start ticking if needed.

        ``refresh="0"`` on REG drops the group's earlier registrations first.

        Args:
            message: The decoded REG or REMOVE frame.
        """
        trnm, grp = message["trnm"], str(message.get("grp_no", "1"))
        if trnm == "REG" and str(message.get("refresh", "1")) == "0":
            self._registered = {r for r in self._registered if r[0] != grp}
        for entry in message.get("data") or []:
            for data_type in entry.get("type") or []:
                for item in entry.get("item") or []:
                    if isinstance(item, dict):  # US: {"jmcode", "stex_tp"}
                        item = item.get("jmcode", "")
                    key = (grp, str(data_type), str(item))
                    if trnm == "REG":
                        self._registered.add(key)
                    else:
                        self._registered.discard(key)
        self._reply({"trnm": trnm, "return_code": 0, "return_msg": ""})
        if self._registered and self._ticker is None:
            self._ticker = asyncio.get_running_loop().create_task(self._tick_forever())

    async def _tick_forever(self) -> None:
        """Push one REAL frame for every registered (type, item) each :data:`TICK_INTERVAL`.

        Runs until the connection is closed (or the task is cancelled).
        """
        while not self.closed:
            await asyncio.sleep(TICK_INTERVAL)
            pairs = sorted({(t, i) for _g, t, i in self._registered})
            data = [frame for t, i in pairs if (frame := self._real_item(t, i)) is not None]
            if data:
                self._reply({"trnm": "REAL", "data": data})

    def _real_item(self, data_type: str, item: str) -> dict[str, Any] | None:
        """One entry of a REAL frame's ``data`` list.

        Args:
            data_type: Real-time type code (``"0B"``, ...). 0B/0A get a
                synthetic trade; other catalog fields are filled with
                plausible values from the backend.
            item: Stock code (a leading ``A`` and suffixes are ignored).

        Returns:
            ``{"type", "name", "item", "values"}`` with FID keys, or None for
            a code outside the demo universe.
        """
        if self.market == "us":
            return self._us_real_item(data_type, item)
        stock = BY_CODE.get(item.strip().upper().lstrip("A")[:6])
        if stock is None:
            return None
        values = self._trade(stock) if data_type in ("0B", "0A") else {}
        try:
            tr = spec.get(data_type)
        except KeyError:
            tr = None
        if tr is not None:
            quote = self._backend._quote(stock)
            for f in tr.response:
                if f.parent == "values" and f.id not in values:
                    values[f.id] = self._backend._guess(f, quote, 0)
        name = tr.name if tr is not None else data_type
        return {"type": data_type, "name": name, "item": stock.code, "values": values}

    def _trade(self, stock: DemoStock) -> dict[str, Any]:
        """One synthetic trade: the price moves at most a tick at a time.

        The price stays within ±2% of today's close; cumulative volume grows
        with each trade.

        Args:
            stock: The traded stock.

        Returns:
            0B values keyed by FID (``"10"`` 현재가, ``"15"`` 거래량, ...),
            Kiwoom-formatted with direction signs.
        """
        bar = self._backend.market.today_bar(stock.code)
        price = self._prices.get(stock.code, bar.close)
        step = self._rng.choice((-1, 0, 0, 1))
        moved = int(add_ticks(price, step)) if step else price
        lo, hi = int(bar.close * 0.98), int(bar.close * 1.02)
        price = moved if lo <= moved <= hi else price
        self._prices[stock.code] = price
        qty = self._rng.randint(1, 300) * self._rng.choice((1, -1))
        volume = self._volumes.get(stock.code, bar.volume) + abs(qty)
        self._volumes[stock.code] = volume
        change = price - bar.prev_close
        change_pct = change / bar.prev_close * 100 if bar.prev_close else 0.0
        return {
            "20": datetime.now(KST).strftime("%H%M%S"),
            "10": directed(price, change),
            "11": signed(change),
            "12": rate(change_pct),
            "27": directed(int(add_ticks(price, 1)), change),
            "28": directed(price, change),
            "15": signed(qty),
            "13": str(volume),
            "14": str(volume * price // 1_000_000),
            "16": directed(bar.open, bar.open - bar.prev_close),
            "17": directed(max(bar.high, price), max(bar.high, price) - bar.prev_close),
            "18": directed(min(bar.low, price), min(bar.low, price) - bar.prev_close),
            "25": sign_code(change),
            "290": "2",
            "9081": "1",
        }

    def _condition_search(self, message: dict[str, Any]) -> None:
        """Answer a CNSRREQ with the stocks of the requested condition.

        An unknown ``seq`` is answered with ``return_code`` 1.

        Args:
            message: The decoded CNSRREQ frame.
        """
        seq = str(message.get("seq", ""))
        if seq not in {s for s, _ in CONDITIONS}:
            self._reply({
                "trnm": "CNSRREQ", "seq": seq, "return_code": 1,
                "return_msg": f"조건검색식 번호를 확인하세요: {seq!r} (데모)",
            })  # fmt: skip
            return
        rows = []
        for stock in self._matches(seq):
            bar = self._backend.market.today_bar(stock.code)
            rows.append({
                "9001": f"A{stock.code}",
                "302": stock.name,
                "10": f"{bar.close:09d}",
                "25": sign_code(bar.change),
                "11": f"{bar.change:+010d}" if bar.change else f"{0:010d}",
                "12": f"{round(bar.change_pct * 1000):09d}",  # "000001500" is +1.50%
                "13": f"{bar.volume:012d}",
                "16": f"{bar.open:09d}",
                "17": f"{bar.high:09d}",
                "18": f"{bar.low:09d}",
            })  # fmt: skip
        self._reply({
            "trnm": "CNSRREQ", "seq": seq, "cont_yn": "N", "next_key": "",
            "return_code": 0, "return_msg": "", "data": rows,
        })  # fmt: skip

    # --- US socket (market="us") -------------------------------------------

    def _us_base(self, code: str) -> int:
        """The synthetic previous close of a demo US ticker, in cents.

        Args:
            code: A ticker of :data:`US_UNIVERSE`.

        Returns:
            Between $20 and $500, fixed for the backend's seed.
        """
        rng = random.Random(f"kiwoom-client-demo:{self._backend.market.seed}:us:{code}")
        return rng.randint(2_000, 50_000)

    def _us_real_item(self, data_type: str, item: str) -> dict[str, Any] | None:
        """One REAL ``data`` entry of the US socket — FE or FT, synthetic.

        Args:
            data_type: ``"FE"``, ``"FT"``; F4/F5 and others push nothing.
            item: Ticker (``jmcode``).

        Returns:
            ``{"type", "name", "item", "values"}`` with FID keys, or None for
            F4/F5, other types, or a ticker outside :data:`US_UNIVERSE`.
        """
        code = item.strip().upper()
        if data_type not in ("FE", "FT") or code not in {c for c, _x, _n in US_UNIVERSE}:
            return None
        prev = self._us_base(code)
        price = self._us_prices.get(code, prev)
        moved = price + self._rng.choice((-1, 0, 0, 1))
        price = moved if prev * 0.98 <= moved <= prev * 1.02 else price
        self._us_prices[code] = price
        change = price - prev
        if data_type == "FE":
            qty = self._rng.randint(1, 500)
            volume = self._volumes.get(code, 1_000_000) + qty
            self._volumes[code] = volume
            values = {
                "20": datetime.now(KST).strftime("%H%M%S"),
                "51020": datetime.now(KST).strftime("%H%M%S"),
                "10": _dollars(price, change),
                "11": _dollars(abs(change), change),
                "12": rate(change / prev * 100),
                "25": sign_code(change),
                "15": f"+{qty}",
                "13": str(volume),
                "14": str(volume * price // 100),
                "16": _dollars(prev, 0),
                "17": _dollars(max(prev, price), max(prev, price) - prev),
                "18": _dollars(min(prev, price), min(prev, price) - prev),
                "27": _dollars(price + 1, change),
                "28": _dollars(price, change),
                "290": "2",
            }
        else:
            values = {"21": datetime.now(KST).strftime("%H%M%S")}
            for level in range(10):
                values[str(41 + level)] = f"{(price + 1 + level) / 100:.2f}"  # 매도 n호가
                values[str(51 + level)] = f"{(price - level) / 100:.2f}"  # 매수 n호가
                values[str(61 + level)] = str(self._rng.randint(1, 3000))
                values[str(71 + level)] = str(self._rng.randint(1, 3000))
        tr = spec.get(data_type)
        for f in tr.response:
            if f.parent == "values" and f.id not in values:
                values[f.id] = ""
        return {"type": data_type, "name": tr.name, "item": code, "values": values}

    def _us_condition(self, message: dict[str, Any]) -> None:
        """Answer US condition search (GCNSRLST/GCNSRREQ/GCNSRCLR) with demo tickers.

        Args:
            message: The decoded frame; other ``trnm`` are ignored.
        """
        trnm, seq = message.get("trnm"), str(message.get("seq", ""))
        if trnm == "GCNSRLST":
            self._reply({
                "trnm": "GCNSRLST", "return_code": 0, "return_msg": "",
                "data": [list(c) for c in US_CONDITIONS],
            })  # fmt: skip
        elif trnm == "GCNSRCLR":
            self._reply({"trnm": "GCNSRCLR", "seq": seq, "return_code": 0, "return_msg": ""})
        elif trnm == "GCNSRREQ":
            if seq not in {s for s, _ in US_CONDITIONS}:
                self._reply({
                    "trnm": "GCNSRREQ", "seq": seq, "return_code": 1,
                    "return_msg": f"조건검색식 번호를 확인하세요: {seq!r} (데모)",
                })  # fmt: skip
                return
            picked = US_UNIVERSE[:3] if seq == "0" else US_UNIVERSE
            rows = []
            for code, stex_tp, name in picked:
                prev = self._us_base(code)
                rows.append({
                    "9001": code, "302": name, "10": _dollars(prev, 0), "25": "3",
                    "11": "0.00", "12": "0.00", "13": "0", "16": _dollars(prev, 0),
                    "17": _dollars(prev, 0), "18": _dollars(prev, 0), "318": "",
                    "stex_tp": stex_tp,
                })  # fmt: skip
            self._reply({
                "trnm": "GCNSRREQ", "seq": seq, "cont_yn": "N", "next_key": "",
                "return_code": 0, "return_msg": "", "data": rows,
            })  # fmt: skip

    def _matches(self, seq: str) -> list[DemoStock]:
        """Stocks (ETFs excluded) a demo condition picks today.

        Args:
            seq: ``"0"`` top change rate, ``"1"`` top volume jump against the
                previous day, ``"2"`` closest to the 250-day high; anything
                else: largest market value.

        Returns:
            Five stocks (six for the market-value condition), best first.
        """
        market = self._backend.market
        stats = [(s, market.daily(s.code)) for s in UNIVERSE if s.market != "8"]
        if seq == "0":
            picked = sorted(stats, key=lambda t: -t[1][-1].change_pct)[:5]
        elif seq == "1":
            picked = sorted(stats, key=lambda t: -t[1][-1].volume / max(t[1][-2].volume, 1))[:5]
        elif seq == "2":
            picked = sorted(
                stats, key=lambda t: -t[1][-1].close / max(b.high for b in t[1][-250:])
            )[:5]
        else:
            picked = sorted(stats, key=lambda t: -t[1][-1].close * t[0].shares)[:6]
        return [s for s, _ in picked]


class DemoWebSocket(KiwoomWebSocket):
    """A :class:`KiwoomWebSocket` wired to the demo backend instead of a server."""

    def __init__(
        self,
        backend: DemoBackend,
        reconnect_delay: float = KiwoomWebSocket.DEFAULT_RECONNECT_DELAY,
        *,
        market: Market = "domestic",
    ) -> None:
        """Create the socket with a dummy token and the demo URL.

        Args:
            backend: The demo backend whose market the frames come from.
            reconnect_delay: Kept for the parent's signature; the demo never
                reconnects.
            market: ``"us"`` fakes the US-stock socket (synthetic FE/FT,
                ``GCNSR*`` condition search, :func:`~kiwoom_client.websocket.us_item`
                items).
        """
        super().__init__(
            "demo-token", ws_url=DEMO_WS_URL, reconnect_delay=reconnect_delay, market=market
        )
        self._backend = backend

    async def connect(self) -> None:
        """Open a :class:`DemoConnection` and log in; no network is used."""
        self._ws = DemoConnection(self._backend, self.market)  # type: ignore[assignment]
        await self._login()

    async def _reconnect(self) -> bool:
        """Never reconnect, so ``listen()`` ends when the connection closes.

        Returns:
            Always False.
        """
        return False  # the in-process connection only closes when asked to


def _dollars(cents: int, change: float) -> str:
    """A synthetic US price with the direction sign, e.g. ``"+187.25"``.

    Args:
        cents: The (positive) price in cents.
        change: The move it carries the sign of.

    Returns:
        Two decimals, ``+`` when up, ``-`` when down, bare when flat.
    """
    text = f"{cents / 100:.2f}"
    return f"+{text}" if change > 0 else f"-{text}" if change < 0 else text
