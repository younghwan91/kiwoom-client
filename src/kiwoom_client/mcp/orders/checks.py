"""Server-side checks ``order_preview`` runs against live data (lookups only).

``order_preview`` alone checks the shape of an order (tick size, fields). With
a connection it also asks Kiwoom what the order would run into:

- 상한가/하한가 — ka10001 주식기본정보 ``upl_pric``/``lst_pric`` (and
  ``cur_prc`` for a market order's estimate). A limit price outside the band
  is an error; within :data:`NEAR_LIMIT_PCT` of it is a warning.
- 매수 주문가능수량 — kt00011 증거금율별주문가능수량조회 at the order price:
  the quantity for the account's applied margin rate (``aplc_rt``). More than
  that is an error; more than the cash-only quantity (``min_ord_alowq``) is a
  warning (미수 발생 가능).
- 매도 가능수량 — kt00018 계좌평가잔고내역 ``trde_able_qty``. More than that is
  an error.

Errors stop the preview from issuing a confirm token. A lookup that fails or
returns nothing usable becomes a warning — the check is reported as not done,
never as passed. Every request here is a lookup; none goes to an order TR.
"""

from __future__ import annotations

import math
from collections.abc import Awaitable, Callable
from dataclasses import dataclass, field
from decimal import Decimal, InvalidOperation
from typing import Any

import httpx

from kiwoom_client.base import KiwoomAPIError
from kiwoom_client.mcp.intents.normalize import price as to_price
from kiwoom_client.mcp.intents.normalize import stock_code

#: A limit price within this many percent of 상한가/하한가 gets a warning.
NEAR_LIMIT_PCT = Decimal("2")

_NEW = frozenset({"order_buy_order", "order_sell_order"})
_MODIFY = "order_modify_order"


@dataclass
class CheckResult:
    """What the live-data checks found for one preview.

    Attributes:
        errors: Problems that stop the preview from issuing a token.
        warnings: Problems to show, including checks that couldn't be done.
        facts: Looked-up values (price limits, orderable/sellable quantity ...).
    """

    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    facts: dict[str, Any] = field(default_factory=dict)


def _int(value: Any) -> int | None:
    """Kiwoom price/quantity text as a non-negative int (sign dropped).

    Args:
        value: A Kiwoom numeric value.

    Returns:
        The truncated absolute value, or ``None`` if not a finite number.
    """
    number = to_price(value)
    return None if number is None or not math.isfinite(number) else int(number)


def _whole(value: Any, *, truncate: bool = False) -> int | None:
    """An order field's quantity or price as an int, ``,`` separators allowed.

    Args:
        value: The request body value (usually a string).
        truncate: Drop a fraction instead of refusing it (prices).

    Returns:
        The int, or ``None`` when it is not a finite number (``Infinity``,
        ``NaN``, ``sNaN``, text) or, without ``truncate``, has a fraction.
    """
    try:
        number = Decimal(str(value).strip().replace(",", ""))
    except InvalidOperation:
        return None
    if not number.is_finite():
        return None
    if not truncate and number != number.to_integral_value():
        return None
    return int(number)


async def _quote(api: Any, stk_cd: str, out: CheckResult) -> dict[str, int | None] | None:
    """Look up 상한가/하한가/현재가 (ka10001) and add them to ``out.facts``.

    Args:
        api: The server's ``AsyncKiwoomAPI``.
        stk_cd: Stock code.
        out: Result to add facts or a warning to.

    Returns:
        ``upper_limit``/``lower_limit``/``current_price`` (each possibly
        ``None``), or ``None`` when the lookup failed (a warning is added).
    """
    try:
        resp = await api.stock_info.basic_stock_info(stk_cd=stk_cd)
    except (KiwoomAPIError, httpx.HTTPError) as exc:
        out.warnings.append(f"상·하한가 확인 실패(ka10001): {exc} — 검사하지 못했습니다")
        return None
    quote = {
        "upper_limit": _int(resp.get("upl_pric")),
        "lower_limit": _int(resp.get("lst_pric")),
        "current_price": _int(resp.get("cur_prc")),
    }
    out.facts.update({k: v for k, v in quote.items() if v is not None})
    return quote


def _price_band(price: int, quote: dict[str, int | None], out: CheckResult) -> None:
    """Check a limit price against the day's price band.

    Outside the band is an error; within :data:`NEAR_LIMIT_PCT` of either
    limit is a warning; a missing limit is a warning that the check wasn't done.

    Args:
        price: Limit price (원).
        quote: Result of :func:`_quote`.
        out: Result to add errors or warnings to.
    """
    upper, lower = quote["upper_limit"], quote["lower_limit"]
    if not upper or not lower:
        out.warnings.append("상·하한가를 응답에서 찾지 못해 가격 범위를 검사하지 못했습니다")
        return
    if price > upper:
        out.errors.append(f"단가 {price:,}원이 상한가 {upper:,}원보다 높습니다")
    elif price < lower:
        out.errors.append(f"단가 {price:,}원이 하한가 {lower:,}원보다 낮습니다")
    else:
        if Decimal(upper - price) * 100 <= Decimal(upper) * NEAR_LIMIT_PCT:
            out.warnings.append(f"단가 {price:,}원이 상한가 {upper:,}원에 가깝습니다")
        if Decimal(price - lower) * 100 <= Decimal(lower) * NEAR_LIMIT_PCT:
            out.warnings.append(f"단가 {price:,}원이 하한가 {lower:,}원에 가깝습니다")


async def _buyable(api: Any, stk_cd: str, price: int, qty: int, out: CheckResult) -> None:
    """Check a buy quantity against the orderable quantity (kt00011).

    More than the applied-margin quantity is an error; more than the cash-only
    quantity, or at least 90% of the orderable quantity, is a warning.

    Args:
        api: The server's ``AsyncKiwoomAPI``.
        stk_cd: Stock code.
        price: Price the quantity is computed at (원).
        qty: Order quantity.
        out: Result to add facts, errors or warnings to.
    """
    try:
        resp = await api.account.orderable_qty_by_margin(stk_cd=stk_cd, uv=str(price))
    except (KiwoomAPIError, httpx.HTTPError) as exc:
        out.warnings.append(f"주문가능수량 확인 실패(kt00011): {exc} — 검사하지 못했습니다")
        return
    rate = _int(resp.get("aplc_rt"))
    allowed = _int(resp.get(f"profa_{rate}ord_alowq")) if rate else None
    cash_only = _int(resp.get("min_ord_alowq"))
    if allowed is None:
        allowed = cash_only
    if allowed is None:
        out.warnings.append("주문가능수량을 응답에서 찾지 못해 검사하지 못했습니다(kt00011)")
        return
    out.facts["orderable_qty"] = allowed
    if cash_only is not None:
        out.facts["orderable_qty_cash_only"] = cash_only
    cash = _int(resp.get("ord_alowa"))
    if cash is not None:
        out.facts["orderable_cash"] = cash
    if qty > allowed:
        out.errors.append(f"수량 {qty:,}주가 주문가능수량 {allowed:,}주보다 많습니다")
    elif cash_only is not None and qty > cash_only:
        out.warnings.append(
            f"수량 {qty:,}주가 미수 없이 살 수 있는 {cash_only:,}주보다 많습니다 — "
            "미수가 생길 수 있습니다"
        )
    elif qty * 100 >= allowed * 90:
        out.warnings.append(f"수량 {qty:,}주가 주문가능수량 {allowed:,}주에 가깝습니다")


async def _sellable(api: Any, stk_cd: str, qty: int, exchange: str, out: CheckResult) -> None:
    """Check a sell quantity against the sellable quantity (kt00018, first page).

    Not holding the stock is an error only when the first page lists holdings
    and there is no next page; otherwise it is a warning that the check wasn't
    done. Selling more than the sellable quantity is an error.

    Args:
        api: The server's ``AsyncKiwoomAPI``.
        stk_cd: Stock code.
        qty: Order quantity.
        exchange: ``dmst_stex_tp`` for the balance lookup.
        out: Result to add facts, errors or warnings to.
    """
    if exchange not in ("KRX", "NXT"):  # kt00018 has no SOR; KRX lists the same holdings
        exchange = "KRX"
    try:
        resp = await api.account.evaluation_balance_detail(qry_tp="1", dmst_stex_tp=exchange)
    except (KiwoomAPIError, httpx.HTTPError) as exc:
        out.warnings.append(f"매도가능수량 확인 실패(kt00018): {exc} — 검사하지 못했습니다")
        return
    rows = [r for r in resp.get("acnt_evlt_remn_indv_tot") or [] if isinstance(r, dict)]
    # kt00018 prefixes the code with its kind: A stock, J ELW, Q ETN.
    held = [r for r in rows if stock_code(r.get("stk_cd")) == stock_code(stk_cd)]
    if not held:
        if rows and resp.get("cont-yn") != "Y" and resp.get("cont_yn") != "Y":
            out.errors.append(f"{stk_cd} 를 보유하고 있지 않습니다(kt00018 잔고)")
        else:
            out.warnings.append(
                f"잔고 첫 페이지에 {stk_cd} 가 없어 매도가능수량을 검사하지 못했습니다"
            )
        return
    sellable = sum(_int(r.get("trde_able_qty")) or 0 for r in held)
    out.facts["sellable_qty"] = sellable
    if qty > sellable:
        out.errors.append(f"수량 {qty:,}주가 매도가능수량 {sellable:,}주보다 많습니다")


def upper_limit_quote(api: Any) -> Callable[[str], Awaitable[int | None]]:
    """For the order gate: a market order's amount is bounded at 상한가 (ka10001).

    Args:
        api: The server's ``AsyncKiwoomAPI``.

    Returns:
        A coroutine function mapping a stock code to its upper price limit.
    """

    async def quote(stk_cd: str) -> int | None:
        """The stock's 상한가, or ``None`` when the lookup fails or has none."""
        try:
            resp = await api.stock_info.basic_stock_info(stk_cd=stk_cd)
        except (KiwoomAPIError, httpx.HTTPError):
            return None
        return _int(resp.get("upl_pric")) or None

    return quote


async def market_checks(api: Any, preview: dict[str, Any]) -> CheckResult:
    """Lookups for one preview (see module docstring). Cancels need none.

    Modifies get only the price-band check. A buy is checked at the limit
    price, else the upper limit, else the current price.

    Args:
        api: The server's ``AsyncKiwoomAPI``.
        preview: The preview, with ``would_call`` and ``params``.

    Returns:
        The errors, warnings and facts found (empty for cancels and other TRs).
    """
    out = CheckResult()
    tool, params = preview["would_call"], preview["params"]
    if tool not in _NEW and tool != _MODIFY:
        return out
    stk_cd = params["stk_cd"]
    raw_qty = params.get("ord_qty") or params.get("mdfy_qty") or "0"
    raw_price = params.get("ord_uv") or params.get("mdfy_uv") or ""
    qty = _whole(raw_qty)
    limit_price = _whole(raw_price, truncate=True) if raw_price else None
    if qty is None or (raw_price and limit_price is None):
        # A raw TR preview passes params through unparsed: "Infinity", "sNaN"
        # or "abc" must become an error, not OverflowError/InvalidOperation.
        out.errors.append(
            "수량·단가를 유한한 숫자로 읽지 못해 검사할 수 없습니다: "
            f"수량={raw_qty!r}, 단가={raw_price!r}"
        )
        return out

    quote = await _quote(api, stk_cd, out)
    if quote is not None and limit_price is not None:
        _price_band(limit_price, quote, out)
    if tool == _MODIFY:
        return out
    if tool == "order_buy_order":
        basis = limit_price or (quote or {}).get("upper_limit") or (quote or {}).get(
            "current_price"
        )
        if basis:
            await _buyable(api, stk_cd, int(basis), qty, out)
        else:
            out.warnings.append("기준 가격을 몰라 주문가능수량을 검사하지 못했습니다")
    else:
        await _sellable(api, stk_cd, qty, params.get("dmst_stex_tp") or "KRX", out)
    return out
