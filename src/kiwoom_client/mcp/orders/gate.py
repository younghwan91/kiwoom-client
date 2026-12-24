"""The single checkpoint every MCP order passes right before it is sent.

Both kinds of order tool go through :meth:`OrderGate.send`:

- the raw TR tools (``order_buy_order`` ... ``credit_order_margin_cancel_order``),
  from the server's ``tools/call`` handler (and ``call_tool`` in discovery mode),
- the high-level tools of :mod:`.tools` (``place_order`` ...).

The gate only ever adds refusals. It runs after the live-order opt-in guard,
which already decided at registration whether order tools exist at all.

With an active profile (``--profile``) the gate binds every confirm token to
it and writes its name and mock/live on every audit line
(:mod:`kiwoom_client.mcp.active_profile`).
"""

from __future__ import annotations

import asyncio
import time
from collections.abc import Awaitable, Callable, Mapping
from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone
from decimal import Decimal, InvalidOperation
from typing import Any

from kiwoom_client.base import KiwoomAPIError
from kiwoom_client.mcp.active_profile import ActiveProfile
from kiwoom_client.mcp.codes import price_bounded
from kiwoom_client.mcp.orders.audit import AuditLog, summarize_response
from kiwoom_client.mcp.orders.confirm import ConfirmTokens, canonical, normalize_params
from kiwoom_client.mcp.orders.fields import unknown_fields
from kiwoom_client.mcp.orders.policy import OrderPolicy

#: Tool argument carrying the token. Never forwarded to Kiwoom.
TOKEN_ARGUMENT = "confirm_token"


def with_token_argument(schema: dict[str, Any]) -> dict[str, Any]:
    """Input schema of a raw TR order tool plus the ``confirm_token`` argument.

    ``params`` is closed (``additionalProperties: false``): the gate refuses
    any field the TR catalog doesn't list, and the schema says so up front.

    Args:
        schema: The raw TR tool's input schema; not modified.

    Returns:
        A new schema with ``confirm_token`` added and, when ``params`` lists
        properties, ``params`` closed with a note in its description.
    """
    properties = dict(schema.get("properties", {}))
    params = properties.get("params")
    if isinstance(params, dict) and params.get("properties"):
        properties["params"] = {
            **params,
            "additionalProperties": False,
            "description": (params.get("description", "") + " — 목록에 없는 필드는 거부").strip(),
        }
    properties[TOKEN_ARGUMENT] = {
        "type": "string",
        "description": (
            "order_preview 가 돌려준 1회용 확인 토큰. 실전 서버는 기본으로 필수"
            "(KIWOOM_MCP_REQUIRE_CONFIRM) — 요청 필드로 전송되지 않는다"
        ),
    }
    return {**schema, "properties": properties}


class OrderRejected(ValueError):
    """The gate refused the order; nothing was sent. The message says why."""


class OrderOutcomeUnknown(OrderRejected):
    """The order was handed to Kiwoom, but no answer came back (timeout,
    dropped connection ...): it may or may not have been placed. Still an
    :class:`OrderRejected` (a ``ValueError``), so the server returns it as a
    tool error; the message tells the agent to check before sending again."""


#: Message of :class:`OrderOutcomeUnknown`, before the underlying error.
OUTCOME_UNKNOWN = (
    "주문 결과 불명: 주문을 키움에 보냈지만 응답을 받지 못했습니다 — 접수됐을 수도 있습니다. "
    "다시 보내기 전에 get_orders(미체결·체결 조회)로 접수 여부를 먼저 확인하세요"
)


@dataclass(frozen=True)
class OrderCall:
    """One order as it would reach Kiwoom: the TR tool and its request body.

    Attributes:
        tool: Raw TR order tool name (e.g. ``order_buy_order``).
        params: Request body as it will be sent.
    """

    tool: str
    params: Mapping[str, Any] = field(default_factory=dict)

    @property
    def body(self) -> dict[str, str]:
        """The request body normalised as tokens see it (:func:`normalize_params`)."""
        return normalize_params(self.params)


def pop_token(arguments: dict[str, Any]) -> tuple[dict[str, Any], str | None]:
    """Take ``confirm_token`` out of tool arguments (top level or inside
    ``params``) so it is never sent to Kiwoom as a request field.

    A top-level token wins over one inside ``params``; both are removed.

    Args:
        arguments: Tool arguments; not modified.

    Returns:
        ``(arguments without the token, token)``; the token is ``None`` when
        absent or empty.
    """
    arguments = dict(arguments)
    token = arguments.pop(TOKEN_ARGUMENT, None)
    nested = arguments.get("params")
    if isinstance(nested, dict) and TOKEN_ARGUMENT in nested:
        nested = dict(nested)
        inner = nested.pop(TOKEN_ARGUMENT)
        token = token if token not in (None, "") else inner
        arguments["params"] = nested
    return arguments, None if token in (None, "") else str(token)


#: Returns a conservative unit price (원) for a stock — the upper price limit —
#: to bound a market order's amount; ``None`` when it can't be looked up.
Quote = Callable[[str], Awaitable[int | None]]

_KST = timezone(timedelta(hours=9))


@dataclass(frozen=True)
class OrderFacts:
    """What the limits look at, read from a TR call's body.

    Attributes:
        kind: ``new``, ``modify``, ``cancel`` or ``other``.
        stock: Upper-cased ``stk_cd`` (empty when missing).
        qty: Order quantity, or ``None`` when absent or unreadable.
        price: Positive unit price, or ``None`` (market-type orders included).
    """

    kind: str  # "new" | "modify" | "cancel" | "other"
    stock: str
    qty: int | None
    price: int | None


def _int(value: Any) -> int | None:
    """Parse a whole number, allowing ``,`` separators.

    Args:
        value: Any value; converted with ``str``.

    Returns:
        The integer, or ``None`` when it is not a number, not finite
        (``Infinity``, ``NaN``, ``sNaN``) or has a fraction.
    """
    number = _decimal(value)
    if number is None or not number.is_finite():
        return None
    return int(number) if number == number.to_integral_value() else None


def _decimal(value: Any) -> Decimal | None:
    """``value`` as a Decimal (``,`` separators allowed), or ``None`` if it isn't one.

    Args:
        value: Any value; converted with ``str``.

    Returns:
        The Decimal, which may be ``Infinity`` or ``NaN``; ``None`` when unreadable.
    """
    try:
        return Decimal(str(value).strip().replace(",", ""))
    except InvalidOperation:
        return None


#: Body fields holding a quantity or a price. ``Infinity``/``NaN`` there is
#: never an order, and would otherwise read as "no price" (bounded by 상한가).
_NUMBER_FIELDS = ("ord_qty", "ord_uv", "cond_uv", "mdfy_qty", "mdfy_uv", "mdfy_cond_uv", "cncl_qty")


def non_finite_fields(body: Mapping[str, Any]) -> list[str]:
    """Quantity/price fields of ``body`` whose value is ``Infinity`` or ``NaN``.

    Args:
        body: An order's request body.

    Returns:
        ``key=value`` texts, in :data:`_NUMBER_FIELDS` order; empty when none.
    """
    found: list[str] = []
    for key in _NUMBER_FIELDS:
        if key in body:
            number = _decimal(body[key])
            if number is not None and not number.is_finite():
                found.append(f"{key}={body[key]!r}")
    return found


def order_facts(call: OrderCall) -> OrderFacts:
    """Read the kind, stock, quantity and price the limits check from ``call``.

    The kind comes from the tool name suffix. For a new order whose ``trde_tp``
    is not a pure limit type (see :func:`price_bounded`) the price is left
    ``None`` so the amount limit uses the upper price limit instead.

    Args:
        call: The order.

    Returns:
        The facts.
    """
    body = call.body
    stock = body.get("stk_cd", "").strip().upper()
    if call.tool.endswith(("_buy_order", "_sell_order")):
        kind, qty, price = "new", body.get("ord_qty"), body.get("ord_uv")
    elif call.tool.endswith("_modify_order"):
        kind, qty, price = "modify", body.get("mdfy_qty"), body.get("mdfy_uv")
    elif call.tool.endswith("_cancel_order"):
        kind, qty, price = "cancel", body.get("cncl_qty"), None
    else:
        kind, qty, price = "other", None, None
    if kind == "new" and not price_bounded(call.tool, body.get("trde_tp", "")):
        # Only pure limit types fill at ord_uv or better. The rest (시장가·최유리,
        # 조건부지정가 turning into a market order at the close, 중간가, unknown
        # codes) may fill above it, so ord_uv must not shrink the amount: bound
        # it by the upper limit.
        price = None
    unit = None if price is None else _int(price)
    return OrderFacts(
        kind=kind,
        stock=stock,
        qty=None if qty is None else _int(qty),
        price=unit if unit is not None and unit > 0 else None,
    )


class OrderGate:
    """Holds this server process's tokens, order policy and daily count.

    Attributes:
        policy: The order policy enforced.
        audit: Audit log, or ``None`` when auditing is off.
        tokens: Confirmation token store.
        sent_today: Orders sent to Kiwoom on the current KST day.
        profile: The server's active profile, or ``None`` (no ``--profile``).
    """

    def __init__(
        self,
        policy: OrderPolicy,
        *,
        tokens: ConfirmTokens | None = None,
        quote: Quote | None = None,
        now: Callable[[], datetime] = lambda: datetime.now(_KST),
        monotonic: Callable[[], float] = time.monotonic,
        audit: AuditLog | None = None,
        profile: ActiveProfile | None = None,
    ) -> None:
        """Set up the gate for one server process.

        Args:
            policy: The order policy to enforce.
            tokens: Token store; ``None`` makes one with ``policy.confirm_ttl``.
            quote: Upper-limit price lookup for market orders' amount check;
                ``None`` means such orders can't be bounded.
            now: Clock for the daily count (KST by default).
            monotonic: Clock for the duplicate window.
            audit: Audit log; ``None`` opens ``policy.audit_log`` when set.
            profile: Active profile: scopes every token and is written on
                every audit line. ``None`` = no profile (the old behaviour).
        """
        self.policy = policy
        self.profile = profile
        self._scope = profile.token_scope if profile is not None else ""
        if audit is None and policy.audit_log is not None:
            audit = AuditLog(policy.audit_log)
        self.audit = audit
        self.tokens = tokens if tokens is not None else ConfirmTokens(ttl=policy.confirm_ttl)
        self._quote = quote
        self._now = now
        self._day = now().date()
        self.sent_today = 0
        self._monotonic = monotonic
        self._recent: dict[bytes, float] = {}  # canonical order -> when it was sent

    def issue(self, call: OrderCall) -> dict[str, Any]:
        """Token fields to add to a preview of ``call``.

        Args:
            call: The previewed order.

        Returns:
            ``{"confirm_token": ..., "confirm_expires_in": <seconds>}``.
        """
        return {
            TOKEN_ARGUMENT: self.tokens.issue(call.tool, call.body, scope=self._scope),
            "confirm_expires_in": self.tokens.ttl,
        }

    def _roll_day(self) -> None:
        """Reset the daily count when the KST date has changed."""
        today = self._now().date()
        if today != self._day:
            self._day, self.sent_today = today, 0

    async def problems(self, call: OrderCall) -> list[str]:
        """Why ``call`` can't be sent: request fields the TR doesn't accept,
        or a configured limit (empty = fine).

        Used both by ``order_preview`` (as errors, no token) and right before
        sending (as a refusal). Unset limits check nothing.

        Args:
            call: The order.

        Returns:
            Human-readable reasons in Korean; empty when the order may go.
        """
        policy, facts = self.policy, order_facts(call)
        found: list[str] = []
        # Raw keys, not the normalised body: an unknown key with an empty value
        # would still be sent.
        unknown = unknown_fields(call.tool, call.params)
        if unknown is None:
            found.append(f"{call.tool} 는 TR 카탈로그에 요청 필드가 없는 주문 도구입니다")
        elif unknown:
            found.append(
                f"{call.tool} 가 받지 않는 필드가 있습니다: {', '.join(unknown)} — "
                "TR 카탈로그의 요청 필드만 보낼 수 있습니다(입력 스키마 참고)"
            )
        not_finite = non_finite_fields(call.body)
        if not_finite:
            found.append(
                f"수량·단가가 유한한 숫자가 아닙니다(Infinity·NaN): {', '.join(not_finite)}"
            )
        if policy.allowed_stocks is not None and facts.stock not in policy.allowed_stocks:
            found.append(
                f"종목 {facts.stock or '(없음)'} 은 허용 목록(KIWOOM_MCP_ALLOWED_STOCKS)에 없습니다"
            )
        if facts.kind in ("new", "modify"):
            if facts.qty is None:
                found.append("수량을 읽을 수 없어 한도를 검사할 수 없습니다")
            elif facts.qty < 0 or (facts.qty == 0 and facts.kind == "new"):
                # A negative quantity is under every limit.
                found.append(f"수량은 1주 이상이어야 합니다: {facts.qty:,}주")
            elif facts.qty == 0 and (
                policy.max_order_qty is not None or policy.max_order_amount is not None
            ):
                # Margin modify (kt10008): 0 means the whole open quantity.
                found.append(
                    "정정수량 0(잔량 전부)은 실제 수량을 몰라 한도를 검사할 수 없습니다 — "
                    "수량을 숫자로 적으세요"
                )
            elif policy.max_order_qty is not None and facts.qty > policy.max_order_qty:
                found.append(
                    f"수량 {facts.qty:,}주가 한도 {policy.max_order_qty:,}주"
                    "(KIWOOM_MCP_MAX_ORDER_QTY)를 넘습니다"
                )
            if policy.max_order_amount is not None and facts.qty is not None:
                found += await self._amount_problems(facts, policy.max_order_amount)
        if policy.daily_order_limit is not None:
            self._roll_day()
            if self.sent_today >= policy.daily_order_limit:
                found.append(
                    f"오늘 이 서버가 보낸 주문이 한도 {policy.daily_order_limit:,}건"
                    "(KIWOOM_MCP_DAILY_ORDER_LIMIT)에 닿았습니다"
                )
        return found

    def duplicate_of_recent(self, call: OrderCall) -> float | None:
        """Seconds since the exact same order was sent, if within the window.

        Entries older than the window are forgotten on each call.

        Args:
            call: The order.

        Returns:
            Seconds since the same order was sent, or ``None`` when it wasn't
            sent within the window or the window is off.
        """
        window = self.policy.duplicate_window
        if window <= 0:
            return None
        now = self._monotonic()
        for key in [k for k, t in self._recent.items() if now - t >= window]:
            del self._recent[key]
        sent = self._recent.get(canonical(call.tool, call.body))
        return None if sent is None else now - sent

    def _duplicate_problem(self, call: OrderCall) -> str | None:
        """Refusal reason when ``call`` repeats a recent order.

        Args:
            call: The order.

        Returns:
            The Korean reason, or ``None`` when it is not a duplicate.
        """
        ago = self.duplicate_of_recent(call)
        if ago is None:
            return None
        return (
            f"같은 주문을 {ago:.0f}초 전에 보냈습니다 — 중복으로 보고 거부합니다"
            f"({self.policy.duplicate_window}초 안 재전송, KIWOOM_MCP_DUPLICATE_WINDOW). "
            "정말 한 번 더 보내려면 잠시 뒤 다시 시도하세요"
        )

    async def _amount_problems(self, facts: OrderFacts, limit: int) -> list[str]:
        """Check the order amount (price x quantity) against ``limit``.

        Without a unit price the upper price limit from the quote lookup is
        used; if that can't be had, the order is refused as uncheckable.

        Args:
            facts: The order's facts; ``qty`` must not be ``None``.
            limit: Largest amount allowed (원).

        Returns:
            One Korean reason, or an empty list when within the limit.
        """
        assert facts.qty is not None
        price, basis = facts.price, "단가"
        if price is None:
            price = await self._quote(facts.stock) if self._quote is not None else None
            basis = "상한가"
            if price is None:
                return [
                    "단가로 금액이 묶이지 않는 주문(시장가·조건부지정가 등)의 금액을 상한가로 "
                    "추정하지 못해 금액 한도(KIWOOM_MCP_MAX_ORDER_AMOUNT)를 검사할 수 없습니다"
                ]
        amount = price * facts.qty
        if amount > limit:
            return [
                f"주문금액 {amount:,}원({basis} {price:,}원 x {facts.qty:,}주)이 한도 {limit:,}원"
                "(KIWOOM_MCP_MAX_ORDER_AMOUNT)을 넘습니다"
            ]
        return []

    async def send(
        self,
        call: OrderCall,
        token: str | None,
        *,
        require_token: bool,
        sender: Callable[[], Awaitable[Any]],
        via: str | None = None,
    ) -> Any:
        """Check ``call``; if every check passes, use up the token and send.
        ``via`` is the tool the agent called (for the audit log).

        Limits are checked again here (not only in the preview), then the
        token. A token that was given is always checked, even where none is
        required.

        The order is remembered for the duplicate window when it is handed
        to ``sender`` and again when the outcome is known (answer, error or
        cancellation), so the window counts from the moment a retry becomes
        possible — not from a send whose reply took longer than the window.

        Args:
            call: The order to send.
            token: The ``confirm_token`` given, or ``None``.
            require_token: Whether a token is mandatory for this call.
            sender: Coroutine factory that actually sends the order.
            via: Tool name the agent called; defaults to ``call.tool`` in the log.

        Returns:
            Whatever ``sender`` returned.

        Raises:
            OrderRejected: any check failed — ``sender`` was not called.
            OrderOutcomeUnknown: ``sender`` failed without an answer from
                Kiwoom (timeout, transport error ...) — the order may have
                been placed. The original error is the ``__cause__``.
            KiwoomAPIError: Kiwoom answered with an error — passed on as is.
        """
        found = await self.problems(call)
        duplicate = self._duplicate_problem(call)
        if duplicate:
            found.append(duplicate)
        if not found and (token is not None or require_token):
            try:
                nonce: str | None = self.tokens.check(
                    token or "", call.tool, call.body, scope=self._scope
                )
            except ValueError as exc:
                found.append(str(exc))
        else:
            nonce = None
        if found:
            self._audit("rejected", call, via, reasons=found, token_given=token is not None)
            raise OrderRejected("주문 거부(전송 안 함): " + "; ".join(found))
        if nonce is not None:
            self.tokens.consume(nonce)
        self._roll_day()
        self.sent_today += 1  # an attempt that reaches Kiwoom counts, whatever it answers
        key = canonical(call.tool, call.body)
        self._remember(key)
        try:
            response = await sender()
        except KiwoomAPIError as exc:  # Kiwoom answered: the outcome is known
            self._audit("failed", call, via, error=f"{type(exc).__name__}: {exc}")
            raise
        except asyncio.CancelledError:  # the client gave up; the order may have been placed
            self._audit("failed", call, via, error="CancelledError", outcome="unknown")
            raise
        except Exception as exc:  # no answer: the order may have been placed
            self._audit("failed", call, via, error=f"{type(exc).__name__}: {exc}",
                        outcome="unknown")  # fmt: skip
            raise OrderOutcomeUnknown(f"{OUTCOME_UNKNOWN} ({type(exc).__name__}: {exc})") from exc
        finally:
            # Count the window from when the outcome became known: a reply that
            # timed out after longer than the window must still block a retry.
            self._remember(key)
        self._audit("sent", call, via, result=summarize_response(response))
        return response

    def _remember(self, key: bytes) -> None:
        """Note ``key`` as just sent, for the duplicate window (off at 0, so
        nothing piles up that no check would ever prune)."""
        if self.policy.duplicate_window > 0:
            self._recent[key] = self._monotonic()

    def _audit(self, event: str, call: OrderCall, via: str | None, **fields: Any) -> None:
        """Record one event for ``call`` when auditing is on.

        Args:
            event: Event name (``rejected``, ``sent``, ``failed``).
            call: The order.
            via: Tool name the agent called; ``None`` logs ``call.tool``.
            **fields: Extra fields for the line.
        """
        self._record(event, via=via or call.tool, tool=call.tool, params=dict(call.params),
                     **fields)  # fmt: skip

    def _record(self, event: str, **fields: Any) -> None:
        """Write one audit line, with the active profile's name and server first.

        Args:
            event: Event name.
            **fields: The line's fields.
        """
        if self.audit is None:
            return
        context = self.profile.fields() if self.profile is not None else {}
        self.audit.record(event, **context, **fields)

    def audit_refused(
        self, via: str, arguments: Mapping[str, Any], reasons: list[str], *, token_given: bool
    ) -> None:
        """Log a refusal that came before any TR call could be built (bad or
        unknown tool arguments). ``arguments`` must already be without the token.

        Args:
            via: Tool name the agent called.
            arguments: Tool arguments, token removed.
            reasons: Why the call was refused.
            token_given: Whether the caller sent a token.
        """
        self._record("rejected", via=via, arguments=dict(arguments),
                     reasons=reasons, token_given=token_given)  # fmt: skip

    def audit_preview(self, preview: Mapping[str, Any]) -> None:
        """Log one ``order_preview`` result (never its token).

        Args:
            preview: The preview dict; only its call, params, errors, warning
                count and whether a token was issued are logged.
        """
        self._record(
            "preview",
            via="order_preview",
            tool=preview.get("would_call"),
            params=preview.get("params"),
            errors=preview.get("errors") or None,
            warnings=len(preview.get("warnings") or []),
            token_issued=TOKEN_ARGUMENT in preview,
        )

    async def send_tr(
        self,
        tool: str,
        arguments: dict[str, Any],
        dispatch: Callable[[dict[str, Any]], Awaitable[Any]],
        *,
        body_of: Callable[[dict[str, Any]], Mapping[str, Any]],
    ) -> Any:
        """Raw TR order tool: strip the token, check, then ``dispatch`` the
        remaining arguments. ``body_of`` extracts the request body.

        A token is required when ``policy.require_confirm`` is on.

        Args:
            tool: Raw TR order tool name.
            arguments: Tool arguments, token possibly included.
            dispatch: Coroutine that sends the token-free arguments.
            body_of: Extracts the request body from the token-free arguments.

        Returns:
            Whatever ``dispatch`` returned.

        Raises:
            OrderRejected: any check failed — nothing was sent.
        """
        clean, token = pop_token(arguments)
        call = OrderCall(tool, body_of(clean))
        return await self.send(
            call,
            token,
            require_token=self.policy.require_confirm,
            sender=lambda: dispatch(clean),
            via=tool,
        )
