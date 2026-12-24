"""``order_preview`` — check and summarise a stock order without sending it.

Lets an agent (and the person watching it) see exactly what an order would
look like — tick-size-corrected price, filled-in fields, estimated amount,
warnings — before anything reaches Kiwoom. It sends no order and is not an
order tool: the real ``order_*`` tools remain behind the live-order guard.
The only request it may make is a stock lookup (ka10099) when given a name.

When order tools are registered it also returns a ``confirm_token`` bound to
the exact order (:mod:`kiwoom_client.mcp.orders.confirm`); the order tools
require it (``place_order``/``modify_order``/``cancel_order`` always, the raw
TR tools per ``KIWOOM_MCP_REQUIRE_CONFIRM``).
"""

from __future__ import annotations

import re
from decimal import Decimal, InvalidOperation
from functools import lru_cache
from typing import Any

from mcp import types

from kiwoom_client import spec
from kiwoom_client.codes import StockListMarket
from kiwoom_client.mcp.codes import (
    EXCHANGES,
    LIMIT_PRICE_TRADE_TYPES,
    NO_PRICE_TRADE_TYPES,
    TRADE_TYPES,
    price_bounded,
)
from kiwoom_client.mcp.local_tools import LocalTool
from kiwoom_client.mcp.orders.checks import market_checks
from kiwoom_client.mcp.orders.confirm import normalize_params
from kiwoom_client.mcp.orders.gate import OrderCall, OrderGate, order_facts
from kiwoom_client.mcp.tools import discover_rest_tools
from kiwoom_client.stocks import NAME_MARKETS, StockCache
from kiwoom_client.tick_size import round_to_tick, tick_size

TOOL_NAME = "order_preview"

_SIDES = {"buy": ("매수", "order_buy_order"), "sell": ("매도", "order_sell_order")}
#: A KRX short code (at least one digit, so a six-letter name such as SIMPAC is
#: looked up), optionally with the A/J/Q prefix Kiwoom puts on it in balances.
_STOCK_CODE = re.compile(r"^[AJQ]?((?=.*\d)[0-9A-Z]{6})$")

#: ``action`` values. ``new`` (default) is a buy/sell; the others act on an
#: open order (``order_no``).
ACTIONS = ("new", "modify", "cancel")
MODIFY_TOOL = "order_modify_order"
CANCEL_TOOL = "order_cancel_order"

#: ``price`` value meaning a market order (trde_tp 3).
MARKET = "market"
_MARKET_TRADE_TYPE = "3"

INPUT_SCHEMA: dict[str, Any] = {
    "type": "object",
    "properties": {
        "action": {
            "type": "string",
            "enum": list(ACTIONS),
            "default": "new",
            "description": (
                "new=신규 매수/매도, modify=정정, cancel=취소 (modify/cancel 은 order_no 필요)"
            ),
        },
        "side": {
            "type": "string",
            "enum": list(_SIDES),
            "description": "buy=매수, sell=매도 (new 에서 필수, modify 에서는 호가단위 보정 방향)",
        },
        "stock": {"type": "string", "description": "종목명 또는 종목코드 (예: 삼성전자, 005930)"},
        "stk_cd": {"type": "string", "description": "종목코드 6자리 (stock 대신 써도 된다)"},
        "qty": {
            "type": ["integer", "string"],
            "description": "수량 (주, 양의 정수). cancel 은 'all' = 잔량 전부(기본)",
        },
        "price": {
            "type": ["number", "string"],
            "description": "단가 (원) 또는 'market'(시장가). 지정가 계열·modify 에서 필수",
        },
        "order_no": {"type": "string", "description": "원주문번호 (modify/cancel)"},
        "ord_qty": {"type": ["integer", "string"], "description": "qty 와 같음 (TR 필드명)"},
        "ord_uv": {"type": ["number", "string"], "description": "price 와 같음 (TR 필드명)"},
        "trde_tp": {
            "type": "string",
            "default": "0",
            "description": "매매구분 (0 보통, 3 시장가, 5 조건부지정가, 6 최유리 ...)",
        },
        "dmst_stex_tp": {
            "type": "string",
            "enum": list(EXCHANGES),
            "default": "KRX",
            "description": "국내거래소구분",
        },
        "tool": {
            "type": "string",
            "description": (
                "TR 주문 도구 이름(예: credit_order_margin_buy_order, order_gold_spot_buy_order). "
                "주면 params 를 그대로 검사해 그 도구용 토큰을 만든다(위 필드는 무시)"
            ),
        },
        "params": {"type": "object", "description": "tool 과 함께: 그 TR 의 요청 필드"},
    },
}

DESCRIPTION = (
    "주문 미리보기 — 실제로 보내지 않는다(주문 요청 없음, 종목명이면 종목 조회만). 주문·정정·"
    "취소 전에 호출해 호가단위 보정(매수는 내림·매도는 올림), 필드 검증, 예상 주문금액, 경고를 "
    "확인하고, 결과를 사용자에게 보여 준 뒤에만 주문 도구를 쓴다. 주문 도구가 등록된 서버면 "
    "그 주문에만 쓸 수 있는 1회용 confirm_token(기본 120초)을 돌려준다 — 주문 도구에 그대로 "
    "넣는다. 종목·수량·단가가 하나라도 바뀌면 토큰이 맞지 않는다. order_tools_enabled 가 "
    "false 면 이 서버에는 주문 도구가 등록돼 있지 않다."
)


def _positive_int(value: Any, field: str) -> int:
    """Parse a positive whole number, allowing ``,`` separators.

    Args:
        value: The raw value.
        field: Field name for the error message.

    Returns:
        The number.

    Raises:
        ValueError: if it is not a finite number, not whole, or not positive.
    """
    try:
        number = Decimal(str(value).strip().replace(",", ""))
    except InvalidOperation as exc:
        raise ValueError(f"{field} 는 숫자여야 합니다: {value!r}") from exc
    if not number.is_finite():
        raise ValueError(f"{field} 는 유한한 숫자여야 합니다(Infinity·NaN 불가): {value!r}")
    if number <= 0 or number != number.to_integral_value():
        raise ValueError(f"{field} 는 양의 정수여야 합니다: {value!r}")
    return int(number)


def _price(value: Any, field: str = "ord_uv") -> Decimal:
    """Parse a positive price, allowing ``,`` separators.

    Args:
        value: The raw value.
        field: Field name for the error message.

    Returns:
        The price as a ``Decimal``.

    Raises:
        ValueError: if it is not a finite number or not positive.
    """
    try:
        price = Decimal(str(value).strip().replace(",", ""))
    except InvalidOperation as exc:
        raise ValueError(f"{field} 는 숫자여야 합니다: {value!r}") from exc
    if not price.is_finite():
        raise ValueError(f"{field} 는 유한한 숫자여야 합니다(Infinity·NaN 불가): {value!r}")
    if price <= 0:
        raise ValueError(f"{field} 는 0보다 커야 합니다: {value!r}")
    return price


def _snap(price: Decimal, side: str) -> Decimal:
    """Nearest valid tick that is never worse for the caller than ``price``:
    down for a buy (don't pay more), up for a sell (don't sell for less).

    Args:
        price: Requested price.
        side: ``buy`` or ``sell`` (anything but ``buy`` rounds up).

    Returns:
        ``price`` when already on a tick, else the tick below (buy) or above (sell).
    """
    down = round_to_tick(price)
    if side == "buy" or down == price:
        return down
    return down + tick_size(down)


#: ka10099 markets (``mrkt_tp``/``marketCode``) whose quotes don't follow the
#: stock tick table in :mod:`kiwoom_client.tick_size`. Their prices are sent as
#: given, never snapped or refused by that table.
NON_STOCK_TICK_MARKETS: dict[str, str] = {
    StockListMarket.ETF.value: "ETF",
    StockListMarket.ETN.value: "ETN",
    StockListMarket.LOSS_LIMITED_ETN.value: "ETN",
    StockListMarket.VOLATILITY_ETN.value: "ETN",
    StockListMarket.ELW.value: "ELW",
}


def cached_instrument(api: Any, stk_cd: str) -> str | None:
    """``ETF``/``ETN``/``ELW`` when the client's ka10099 cache lists ``stk_cd``
    in one of :data:`NON_STOCK_TICK_MARKETS`; makes no request.

    Args:
        api: The server's ``AsyncKiwoomAPI``, or ``None``.
        stk_cd: Stock code.

    Returns:
        The instrument label, or ``None`` for a stock or an unknown code (the
        stock tick table then applies, as before).
    """
    cache = getattr(api, "_stock_cache", None)
    if not isinstance(cache, StockCache):
        return None
    for market in cache.markets_of(str(stk_cd).strip().upper()):
        label = NON_STOCK_TICK_MARKETS.get(market)
        if label is not None:
            return label
    return None


def instrument_of(api: Any, arguments: dict[str, Any]) -> str | None:
    """:func:`cached_instrument` for the stock in resolved tool arguments.

    ``order_preview`` and the high-level order tools both call this, so the
    two build the same order (and the confirm token matches).

    Args:
        api: The server's ``AsyncKiwoomAPI``, or ``None``.
        arguments: Tool arguments after :func:`resolve_stock`.

    Returns:
        The instrument label, or ``None`` (raw TR mode, no stock, or a stock).
    """
    if api is None or arguments.get("tool") not in (None, ""):
        return None
    stk_cd = str(_first(arguments, "stk_cd", "stock") or "").strip().upper()
    return cached_instrument(api, stk_cd) if stk_cd else None


def _as_given(price: Decimal, instrument: str, warnings: list[str]) -> Decimal:
    """An ETF/ETN/ELW price, unsnapped: the stock tick table doesn't apply.

    Kiwoom checks the instrument's own tick rule; nothing here guesses it.

    Args:
        price: Requested (positive, finite) price.
        instrument: ``ETF``, ``ETN`` or ``ELW``.
        warnings: List the "not adjusted" warning is added to.

    Returns:
        ``price`` as a whole number of won.

    Raises:
        ValueError: if ``price`` has a fraction of a won.
    """
    if price != price.to_integral_value():
        raise ValueError(
            f"{instrument} 단가 {price} 는 원 단위 정수로 넣으세요 — {instrument} 는 주식 "
            "호가단위 표를 쓰지 않아 단가를 맞춰 드리지 않습니다"
        )
    warnings.append(
        f"{instrument} 종목은 주식 호가단위 표를 쓰지 않아 단가를 맞추지 않았습니다 — "
        f"{int(price):,}원 그대로 보내며, {instrument} 호가단위에 맞지 않으면 키움이 거부합니다"
    )
    return Decimal(int(price))


def _first(arguments: dict[str, Any], *names: str) -> Any:
    """The first of ``names`` that has a non-empty value.

    Args:
        arguments: Tool arguments.
        *names: Argument names, in order of preference.

    Returns:
        That value, or ``None`` when all are missing, ``None`` or ``""``.
    """
    for name in names:
        value = arguments.get(name)
        if value not in (None, ""):
            return value
    return None


def _is_market(value: Any) -> bool:
    """Whether a price argument means a market order.

    Args:
        value: The price argument.

    Returns:
        ``True`` for the string ``"market"`` (case and spaces ignored).
    """
    return isinstance(value, str) and value.strip().lower() == MARKET


def _stock_code(arguments: dict[str, Any], warnings: list[str]) -> str:
    """The stock code from ``stk_cd`` or ``stock``, upper-cased.

    Args:
        arguments: Tool arguments.
        warnings: List a warning is added to when the code isn't 6 characters.

    Returns:
        The code.

    Raises:
        ValueError: if neither argument is given.
    """
    stk_cd = str(_first(arguments, "stk_cd", "stock") or "").strip().upper()
    if not stk_cd:
        raise ValueError("stk_cd(종목코드) 또는 stock(종목명·코드)이 필요합니다")
    if not _STOCK_CODE.match(stk_cd):
        warnings.append(f"종목코드 {stk_cd!r} 가 6자리 형식이 아닙니다 — 코드를 다시 확인하세요")
    return stk_cd


def _exchange(arguments: dict[str, Any], warnings: list[str]) -> str:
    """The exchange from ``dmst_stex_tp`` or ``exchange`` (default ``KRX``).

    Args:
        arguments: Tool arguments.
        warnings: List a warning is added to for an unknown exchange.

    Returns:
        The upper-cased exchange code, kept even when unknown.
    """
    exchange = str(_first(arguments, "dmst_stex_tp", "exchange") or "KRX").strip().upper()
    if exchange not in EXCHANGES:
        warnings.append(f"알 수 없는 거래소구분 dmst_stex_tp={exchange!r} (KRX/NXT/SOR)")
    return exchange


def _disabled_warning(order_tools_enabled: bool, warnings: list[str]) -> None:
    """Warn that this server has no order tools, when that is the case.

    Args:
        order_tools_enabled: Whether order tools are registered.
        warnings: List the warning is added to.
    """
    if not order_tools_enabled:
        warnings.append(
            "이 서버에는 주문 도구가 등록돼 있지 않습니다 (읽기 전용 모드 "
            "KIWOOM_MCP_READ_ONLY 이거나, 실전 계좌에 KIWOOM_MCP_ALLOW_LIVE_ORDERS opt-in 이 없음)"
        )


def preview_order(
    arguments: dict[str, Any], *, order_tools_enabled: bool, instrument: str | None = None
) -> dict[str, Any]:
    """Validate and normalise one new stock order (buy/sell). Pure: no I/O.

    Accepts the TR field names (``stk_cd``/``ord_qty``/``ord_uv``) or the
    friendlier ``stock``/``qty``/``price`` (``price="market"`` = 시장가).
    ``stock`` must already be a code here — see :func:`resolve_stock`.

    Args:
        arguments: Tool arguments (``side``, stock, quantity, price, ``trde_tp``,
            exchange).
        order_tools_enabled: Whether order tools are registered (reported, and
            a warning when not).
        instrument: ``ETF``/``ETN``/``ELW`` when known (:func:`instrument_of`):
            the price is then sent as given (whole won), not snapped to the
            stock tick table. ``None`` snaps as before.

    Returns:
        ``{"sent": False, "summary", "would_call", "params", "price",
        "estimated_amount", "order_tools_enabled", "warnings"}``.

    Raises:
        ValueError: for input that can't form an order at all (bad side,
            quantity, price). Softer problems come back in ``warnings``.
    """
    side = str(arguments.get("side", "")).strip().lower()
    if side not in _SIDES:
        raise ValueError(f"side 는 buy 또는 sell 이어야 합니다: {arguments.get('side')!r}")
    side_label, tool_name = _SIDES[side]

    warnings: list[str] = []
    stk_cd = _stock_code(arguments, warnings)
    qty = _positive_int(_first(arguments, "ord_qty", "qty"), "ord_qty")

    raw_price = _first(arguments, "ord_uv", "price")
    market = _is_market(raw_price)
    if market:
        raw_price = None
    trde_tp = str(arguments.get("trde_tp") or (_MARKET_TRADE_TYPE if market else "0")).strip()
    trde_label = TRADE_TYPES.get(trde_tp)
    if market and trde_tp not in NO_PRICE_TRADE_TYPES:
        raise ValueError(
            f"price='market' 과 지정가 계열 trde_tp={trde_tp!r} 를 함께 쓸 수 없습니다"
        )
    if trde_label is None:
        warnings.append(
            f"알 수 없는 매매구분 trde_tp={trde_tp!r} — 키움 가이드에서 확인하세요"
            "(예상금액은 계산하지 않고, 금액 한도는 상한가로 검사합니다)"
        )

    exchange = _exchange(arguments, warnings)

    has_price = raw_price not in (None, "")
    price_info: dict[str, Any] | None = None
    ord_uv = ""

    if trde_tp in NO_PRICE_TRADE_TYPES:
        if has_price:
            warnings.append(f"{trde_label} 주문은 단가를 쓰지 않습니다 — ord_uv 를 비웠습니다")
    elif has_price:
        requested = _price(raw_price)
        if instrument:
            adjusted = _as_given(requested, instrument, warnings)
        else:
            adjusted = _snap(requested, side)
        ord_uv = str(adjusted)
        price_info = {
            "requested": str(requested),
            "adjusted": ord_uv,
            "tick_size": None if instrument else str(tick_size(adjusted)),
            "changed": adjusted != requested,
        }
        if adjusted != requested:
            direction = "내림" if side == "buy" else "올림"
            warnings.append(
                f"단가 {requested} 는 호가단위가 아니어서 {adjusted} 로 {direction}했습니다"
            )
    elif trde_tp in LIMIT_PRICE_TRADE_TYPES:
        raise ValueError(f"{trde_label} 주문에는 ord_uv(주문단가)가 필요합니다")

    params = {
        "dmst_stex_tp": exchange,
        "stk_cd": stk_cd,
        "ord_qty": str(qty),
        "ord_uv": ord_uv,
        "trde_tp": trde_tp,
    }
    # Same rule as the order gate (order_facts): only a pure limit type is
    # bounded by its price; the gate checks every other type at the upper limit.
    bounded = price_bounded(tool_name, trde_tp)
    if ord_uv and not bounded and trde_label is not None:
        warnings.append(
            f"{trde_label} 주문은 단가(ord_uv)와 다른 가격에 체결될 수 있어 예상금액을 "
            "계산하지 않습니다 — 금액 한도는 상한가로 검사합니다"
        )
    amount = int(Decimal(ord_uv) * qty) if ord_uv and bounded else None
    price_text = f"{int(Decimal(ord_uv)):,}원" if ord_uv else "시장가격"
    summary = f"{stk_cd} {qty:,}주 {price_text} {trde_label or trde_tp} {side_label} ({exchange})"
    _disabled_warning(order_tools_enabled, warnings)

    return {
        "sent": False,
        "summary": summary,
        "would_call": tool_name,
        "params": params,
        "price": price_info,
        "estimated_amount": amount,
        "order_tools_enabled": order_tools_enabled,
        "warnings": warnings,
    }


def _order_no(arguments: dict[str, Any]) -> str:
    """The original order number from ``order_no`` or ``orig_ord_no``.

    Args:
        arguments: Tool arguments.

    Returns:
        The stripped order number.

    Raises:
        ValueError: if neither argument is given.
    """
    order_no = str(_first(arguments, "order_no", "orig_ord_no") or "").strip()
    if not order_no:
        raise ValueError("order_no(원주문번호)가 필요합니다")
    return order_no


def preview_modify(
    arguments: dict[str, Any], *, order_tools_enabled: bool, instrument: str | None = None
) -> dict[str, Any]:
    """Validate and normalise a price/quantity change of an open order. Pure.

    The price must be on a tick. With ``side`` it is snapped like a new order
    (buy down, sell up); without it an off-tick price is an error, since the
    safe direction depends on the original order's side. For a known
    ETF/ETN/ELW (``instrument``) the stock tick table doesn't apply: the price
    is sent as given (whole won) and Kiwoom checks the tick.

    Args:
        arguments: Tool arguments (``order_no``, stock, quantity, price,
            optional ``side``, exchange).
        order_tools_enabled: Whether order tools are registered.
        instrument: ``ETF``/``ETN``/``ELW`` when known (:func:`instrument_of`),
            else ``None``.

    Returns:
        The preview dict for ``order_modify_order`` (same keys as
        :func:`preview_order`).

    Raises:
        ValueError: missing order number or stock, a bad quantity, a missing,
            market or bad price, or an off-tick price without ``side``.
    """
    warnings: list[str] = []
    order_no = _order_no(arguments)
    stk_cd = _stock_code(arguments, warnings)
    qty = _positive_int(_first(arguments, "mdfy_qty", "qty", "ord_qty"), "qty")
    raw_price = _first(arguments, "mdfy_uv", "price", "ord_uv")
    if raw_price is None or _is_market(raw_price):
        raise ValueError(
            "modify 에는 price(정정단가, 원)가 필요합니다 — 시장가 정정은 지원하지 않습니다"
        )
    requested = _price(raw_price, "price")
    side = str(arguments.get("side", "")).strip().lower()
    if instrument:
        adjusted = _as_given(requested, instrument, warnings)
    elif side in _SIDES:
        adjusted = _snap(requested, side)
        if adjusted != requested:
            direction = "내림" if side == "buy" else "올림"
            warnings.append(f"단가 {requested} 를 호가단위 {adjusted} 로 {direction}했습니다")
    else:
        adjusted = round_to_tick(requested)
        if adjusted != requested:
            up = adjusted + tick_size(adjusted)
            raise ValueError(
                f"정정단가 {requested} 는 호가단위가 아닙니다 — {adjusted} 또는 {up} 로 넣거나 "
                "side(buy/sell)를 주면 안전한 쪽으로 맞춥니다"
            )
    exchange = _exchange(arguments, warnings)
    params = {
        "dmst_stex_tp": exchange,
        "orig_ord_no": order_no,
        "stk_cd": stk_cd,
        "mdfy_qty": str(qty),
        "mdfy_uv": str(adjusted),
    }
    _disabled_warning(order_tools_enabled, warnings)
    return {
        "sent": False,
        "summary": f"주문 {order_no} 정정: {stk_cd} {qty:,}주 {int(adjusted):,}원 ({exchange})",
        "would_call": MODIFY_TOOL,
        "params": params,
        "price": {"requested": str(requested), "adjusted": str(adjusted),
                  "tick_size": None if instrument else str(tick_size(adjusted)),
                  "changed": adjusted != requested},
        "estimated_amount": int(adjusted * qty),
        "order_tools_enabled": order_tools_enabled,
        "warnings": warnings,
    }  # fmt: skip


def preview_cancel(arguments: dict[str, Any], *, order_tools_enabled: bool) -> dict[str, Any]:
    """Validate and normalise a cancel of an open order. Pure.
    ``qty="all"`` (default) cancels the whole remaining quantity (cncl_qty 0).

    Args:
        arguments: Tool arguments (``order_no``, stock, optional quantity,
            exchange).
        order_tools_enabled: Whether order tools are registered.

    Returns:
        The preview dict for ``order_cancel_order`` (same keys as
        :func:`preview_order`; no price or amount).

    Raises:
        ValueError: missing order number or stock, or a bad quantity.
    """
    warnings: list[str] = []
    order_no = _order_no(arguments)
    stk_cd = _stock_code(arguments, warnings)
    raw_qty = _first(arguments, "cncl_qty", "qty", "ord_qty")
    if raw_qty is None or str(raw_qty).strip().lower() in ("all", "0"):
        cncl_qty, qty_text = "0", "잔량 전부"
    else:
        qty = _positive_int(raw_qty, "qty")
        cncl_qty, qty_text = str(qty), f"{qty:,}주"
    exchange = _exchange(arguments, warnings)
    params = {
        "dmst_stex_tp": exchange,
        "orig_ord_no": order_no,
        "stk_cd": stk_cd,
        "cncl_qty": cncl_qty,
    }
    _disabled_warning(order_tools_enabled, warnings)
    return {
        "sent": False,
        "summary": f"주문 {order_no} 취소: {stk_cd} {qty_text} ({exchange})",
        "would_call": CANCEL_TOOL,
        "params": params,
        "price": None,
        "estimated_amount": None,
        "order_tools_enabled": order_tools_enabled,
        "warnings": warnings,
    }


@lru_cache(maxsize=1)
def _guarded_tools() -> dict[str, tuple[str, str]]:
    """Raw TR order tool name -> (module, method).

    Computed once and cached.

    Returns:
        Every guarded REST tool's name mapped to its module and method.
    """
    return {s.tool_name: (s.module_name, s.method_name) for s in discover_rest_tools() if s.guarded}


def preview_tr(arguments: dict[str, Any], *, order_tools_enabled: bool) -> dict[str, Any]:
    """Any raw TR order tool (신용·금현물 포함) with its ``params`` as given —
    checked for the catalog's required fields, not rewritten. Pure.

    Args:
        arguments: ``tool`` (a raw TR order tool name) and ``params``.
        order_tools_enabled: Whether order tools are registered.

    Returns:
        The preview dict (same keys as :func:`preview_order`), with the
        normalised ``params`` and an estimated amount when quantity and a
        limit price are given.

    Raises:
        ValueError: an unknown tool, non-object ``params``, or a required
            catalog field missing.
    """
    tool = str(arguments.get("tool") or "").strip()
    methods = _guarded_tools()
    if tool not in methods:
        names = ", ".join(sorted(methods))
        raise ValueError(f"tool 은 주문 TR 도구 이름이어야 합니다 ({names}): {tool!r}")
    raw = arguments.get("params") or {}
    if not isinstance(raw, dict):
        raise ValueError("params 는 객체(JSON object)여야 합니다")
    params = normalize_params(raw)
    warnings: list[str] = []
    try:
        tr = spec.for_method(*methods[tool])
    except KeyError:
        tr = None
    if tr is not None:
        missing = [f.id for f in tr.request_fields if f.required and f.id not in params]
        if missing:
            raise ValueError(f"{tool}({tr.api_id}) 필수 필드가 없습니다: {', '.join(missing)}")
    amount = None
    qty = params.get("ord_qty") or params.get("mdfy_qty")
    price = params.get("ord_uv") or params.get("mdfy_uv")
    # The amount is the one the order gate checks (order_facts), never another.
    facts = order_facts(OrderCall(tool, params))
    if price and facts.kind == "new" and not price_bounded(tool, params.get("trde_tp", "")):
        warnings.append(
            f"trde_tp={params.get('trde_tp', '')!r} 는 단가(ord_uv)와 다른 가격에 체결될 수 "
            "있는 주문(시장가·조건부지정가·중간가 등)이라 예상금액은 계산하지 않고, "
            "금액 한도는 상한가로 검사합니다"
        )
    elif qty and price:
        if facts.qty is not None and facts.price is not None:
            amount = facts.price * facts.qty
        else:
            warnings.append("수량·단가를 양의 정수로 읽지 못해 예상금액을 계산하지 못했습니다")
    _disabled_warning(order_tools_enabled, warnings)
    label = f"{tr.api_id} {tr.name}" if tr is not None else tool
    return {
        "sent": False,
        "summary": f"{label}: " + ", ".join(f"{k}={v}" for k, v in params.items()),
        "would_call": tool,
        "params": params,
        "price": None,
        "estimated_amount": amount,
        "order_tools_enabled": order_tools_enabled,
        "warnings": warnings,
    }


def preview_any(
    arguments: dict[str, Any], *, order_tools_enabled: bool, instrument: str | None = None
) -> dict[str, Any]:
    """Dispatch on ``tool`` (raw TR mode) or ``action`` (new/modify/cancel). Pure.

    Args:
        arguments: Tool arguments; ``tool`` wins over ``action`` (default ``new``).
        order_tools_enabled: Whether order tools are registered.
        instrument: ``ETF``/``ETN``/``ELW`` when known (:func:`instrument_of`);
            passed to :func:`preview_order`/:func:`preview_modify`.

    Returns:
        The preview dict from the matching ``preview_*`` function.

    Raises:
        ValueError: for an unknown ``action`` or any error of that function.
    """
    if arguments.get("tool") not in (None, ""):
        return preview_tr(arguments, order_tools_enabled=order_tools_enabled)
    action = str(arguments.get("action") or "new").strip().lower()
    if action == "new":
        return preview_order(
            arguments, order_tools_enabled=order_tools_enabled, instrument=instrument
        )
    if action == "modify":
        return preview_modify(
            arguments, order_tools_enabled=order_tools_enabled, instrument=instrument
        )
    if action == "cancel":
        return preview_cancel(arguments, order_tools_enabled=order_tools_enabled)
    raise ValueError(f"action 은 {'/'.join(ACTIONS)} 중 하나여야 합니다: {action!r}")


async def resolve_stock(api: Any, arguments: dict[str, Any]) -> dict[str, Any]:
    """Turn ``stock`` (a name or a code) into ``stk_cd``.

    A 6-character code is used as is (no request); ``A005930`` loses its
    prefix. A name needs an exact, unique match (ka10099 — cached): KOSPI and
    KOSDAQ first, then ETFs too.

    Args:
        api: The server's ``AsyncKiwoomAPI``, or ``None`` without a connection.
        arguments: Tool arguments; not modified.

    Returns:
        ``arguments`` itself when ``stk_cd`` is set, ``stock`` is blank or
        already a code; otherwise a copy with ``stk_cd`` added.

    Raises:
        ValueError: if a name must be looked up without a connection, or the
            lookup finds no unique match.
    """
    if arguments.get("stk_cd") not in (None, ""):
        return arguments
    stock = str(arguments.get("stock") or "").strip()
    if not stock:
        return arguments
    match = _STOCK_CODE.match(stock.upper())
    if match:
        code = match.group(1)
        return arguments if code == stock.upper() else {**arguments, "stk_cd": code}
    if api is None:
        raise ValueError(
            f"종목명 {stock!r} 을 코드로 바꾸려면 서버 연결이 필요합니다 — 종목코드를 넣으세요"
        )
    try:
        try:
            code = await api.stock_code(stock)
        except LookupError:  # the listings already read are cached
            code = await api.stock_code(stock, markets=NAME_MARKETS)
    except LookupError as exc:
        raise ValueError(str(exc)) from exc
    return {**arguments, "stk_cd": code}


async def build_preview(
    api: Any, arguments: dict[str, Any], *, order_tools_enabled: bool, gate: OrderGate | None
) -> dict[str, Any]:
    """Resolve the stock, preview, run the live-data checks when there is a
    connection (:mod:`.orders.checks`), and attach a token when orders are
    possible and no check found an error.

    Args:
        api: The server's ``AsyncKiwoomAPI``, or ``None`` (no live checks).
        arguments: Tool arguments.
        order_tools_enabled: Whether order tools are registered; no token
            is issued when they aren't.
        gate: The order gate (limit checks, duplicate warning, token, audit),
            or ``None``.

    Returns:
        The preview dict plus ``errors``, ``checks`` (when facts were found),
        ``profile`` (``{"name", "server"}``, when the server runs under
        ``--profile``; the summary then starts with ``[프로필 NAME · 모의/실전]``)
        and, when issued, ``confirm_token``/``confirm_expires_in``.

    Raises:
        ValueError: if the stock can't be resolved or the order can't be formed.
    """
    resolved = await resolve_stock(api, arguments)
    result = preview_any(
        resolved,
        order_tools_enabled=order_tools_enabled,
        instrument=instrument_of(api, resolved),
    )
    result["errors"] = []
    profile = gate.profile if gate is not None else None
    if profile is not None:
        # Which account this order is for, in the output the user confirms.
        result["profile"] = {"name": profile.name, "server": profile.server}
        result["summary"] = (
            f"[프로필 {profile.name} · {'모의투자' if profile.is_mock else '실전투자'}] "
            + result["summary"]
        )
    if api is not None:
        checks = await market_checks(api, result)
        result["errors"] = checks.errors
        result["warnings"] += checks.warnings
        if checks.facts:
            result["checks"] = checks.facts
    if gate is not None:
        call = OrderCall(result["would_call"], result["params"])
        result["errors"] += await gate.problems(call)
        ago = gate.duplicate_of_recent(call)
        if ago is not None:
            result["warnings"].append(
                f"같은 주문을 {ago:.0f}초 전에 보냈습니다 — 지금 다시 보내면 중복으로 거부됩니다"
            )
    if result["errors"]:
        result["warnings"].append(
            "errors 가 있어 confirm_token 을 만들지 않았습니다 — 주문을 고치세요"
        )
    elif order_tools_enabled and gate is not None:
        result.update(gate.issue(OrderCall(result["would_call"], result["params"])))
    if gate is not None:
        gate.audit_preview(result)
    return result


def order_preview_tool(*, order_tools_enabled: bool, gate: OrderGate | None = None) -> LocalTool:
    """The ``order_preview`` MCP tool, bound to this server's guard state.

    Args:
        order_tools_enabled: Whether order tools are registered.
        gate: The order gate, or ``None``.

    Returns:
        The tool, annotated read-only (it never sends an order).
    """

    async def handler(api: Any, arguments: dict[str, Any]) -> dict[str, Any]:
        """Call :func:`build_preview` with this tool's guard state and gate."""
        return await build_preview(
            api, arguments, order_tools_enabled=order_tools_enabled, gate=gate
        )

    return LocalTool(
        name=TOOL_NAME,
        title="주문 미리보기 (전송 안 함)",
        description=DESCRIPTION,
        input_schema=INPUT_SCHEMA,
        annotations=types.ToolAnnotations(
            title="주문 미리보기 (전송 안 함)",
            read_only_hint=True,
            idempotent_hint=False,
            open_world_hint=True,
        ),
        toolset="order",
        handler=handler,
    )
