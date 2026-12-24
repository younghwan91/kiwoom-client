"""Small helpers several intent modules share: today's date in Korea, date
arguments, and following Kiwoom's continuation headers."""

from __future__ import annotations

import re
from collections.abc import Awaitable, Callable
from datetime import datetime, timedelta, timezone
from typing import Any

#: Korea Standard Time. Fixed offset (no DST), so no tz database is needed.
KST = timezone(timedelta(hours=9))

#: Pages followed at most for one intent call, whatever ``count`` asks for.
MAX_PAGES = 10

_DATE_ARG = re.compile(r"^(\d{4})-?(\d{2})-?(\d{2})$")


def today_kst() -> str:
    """Today in Korea as ``YYYYMMDD`` (Kiwoom's date format).

    Returns:
        The current KST date as ``YYYYMMDD``.
    """
    return datetime.now(KST).strftime("%Y%m%d")


def date_arg(value: Any, name: str = "date") -> str | None:
    """``"2026-11-24"`` or ``"20261124"`` → ``"20261124"``; ``None`` if unset.

    Args:
        value: The raw date argument; ``None`` or blank means unset.
        name: Argument name used in the error message.

    Returns:
        The date as ``YYYYMMDD``, or ``None`` when unset.

    Raises:
        ValueError: anything else.
    """
    if value is None or not str(value).strip():
        return None
    match = _DATE_ARG.match(str(value).strip())
    if match is None:
        raise ValueError(f"{name} 는 YYYY-MM-DD 또는 YYYYMMDD 형식이어야 합니다: {value!r}")
    return "".join(match.groups())


async def fetch_rows_more(
    method: Callable[..., Awaitable[dict[str, Any]]],
    key: str,
    params: dict[str, Any],
    *,
    want: int,
    max_pages: int = MAX_PAGES,
) -> tuple[dict[str, Any], list[dict[str, Any]], bool]:
    """Call ``method`` page after page until ``want`` rows of ``key`` are in.

    Returns ``(first_page, rows, more)``. Stops early when Kiwoom says there is no
    next page (``cont-yn`` not ``Y``). Each page goes through the client's
    per-TR rate limiter like any other call.

    Args:
        method: Async endpoint method taking ``cont_yn``/``next_key`` plus ``params``.
        key: Response key holding the row list.
        params: Request parameters sent with every page.
        want: Rows wanted; paging stops once this many are collected.
        max_pages: Most pages to request in one call.

    Returns:
        ``(first_page, rows, more)``: the first response (empty dict if no page
        was fetched), every dict row collected (possibly more than ``want``),
        and whether rows exist beyond the first ``want``.
    """
    first: dict[str, Any] | None = None
    rows: list[dict[str, Any]] = []
    cont_yn, next_key = "N", ""
    pages_left = False
    for _ in range(max_pages):
        resp = await method(cont_yn=cont_yn, next_key=next_key, **params)
        if first is None:
            first = resp
        rows.extend(row for row in resp.get(key) or [] if isinstance(row, dict))
        next_key = str(resp.get("next-key") or "")
        pages_left = resp.get("cont-yn") == "Y" and bool(next_key)
        if len(rows) >= want or not pages_left:
            break
        cont_yn = "Y"
    return first or {}, rows, pages_left or len(rows) > want


async def fetch_rows(
    method: Callable[..., Awaitable[dict[str, Any]]],
    key: str,
    params: dict[str, Any],
    *,
    want: int,
    max_pages: int = MAX_PAGES,
) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    """:func:`fetch_rows_more` for "latest N" lists, where more rows are expected.

    Args:
        method: Async endpoint method taking ``cont_yn``/``next_key`` plus ``params``.
        key: Response key holding the row list.
        params: Request parameters sent with every page.
        want: Rows wanted; paging stops once this many are collected.
        max_pages: Most pages to request in one call.

    Returns:
        ``(first_page, rows)``.
    """
    first, rows, _more = await fetch_rows_more(
        method, key, params, want=want, max_pages=max_pages
    )
    return first, rows
