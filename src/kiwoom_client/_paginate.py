"""Lazy continuation (연속조회) over an endpoint method (#193).

``api.paginate`` / ``api.paginate_rows`` call into here.

``request_all()`` takes a URL, an api_id and a list key and returns everything at
once. These iterators take the endpoint method itself
(``api.chart.stock_daily_chart``), call it page by page with ``cont_yn``/``next_key``
and hand each page (or each row) over as it arrives, so a caller can stop early.

Every page goes through the method, so the client underneath does what it
always does — per-TR rate limiting, retries, token refresh, ``validate_params``.
The page loop itself is the one ``request_all()`` runs
(:func:`kiwoom_client.base._iter_pages`), so the continuation rule and the
``max_pages`` warning cannot differ between them.
"""

from __future__ import annotations

import inspect
from collections.abc import AsyncIterator, Awaitable, Callable, Iterator, Mapping
from typing import Any

from kiwoom_client import spec
from kiwoom_client.base import PageT, _aiter_pages, _iter_pages, _rows

#: Keyword arguments the iterator sends itself, page by page.
_CONTINUATION_ARGS = ("cont_yn", "next_key")


def _tr(method: Any) -> spec.TRSpec | None:
    """The TR an endpoint method calls, or None for any other callable."""
    try:
        return spec.resolve(method)
    except KeyError:
        return None


def _label(method: Any) -> str:
    """api_id for messages, or the callable's name when it is not an endpoint method."""
    tr = _tr(method)
    if tr is not None:
        return tr.api_id
    return str(getattr(method, "__qualname__", None) or repr(method))


def list_fields(api_id: str) -> list[str]:
    """Top-level ``list`` response fields of a TR, per the catalog.

    Args:
        api_id: TR code (e.g. ``"ka10081"``).

    Returns:
        The field ids, in catalog order (``["stk_dt_pole_chart_qry"]``).
    """
    return [f.id for f in spec.get(api_id).response if f.type == "list" and f.parent is None]


def list_key(method: Any, data_key: str | None = None) -> str:
    """The response key whose list holds the rows of ``method``'s TR.

    Args:
        method: An endpoint method (``api.chart.stock_daily_chart``,
            ``api.us.chart.daily_chart``).
        data_key: Explicit key; returned as is when given.

    Returns:
        ``data_key``, or the TR's only list field in the catalog.

    Raises:
        ValueError: No ``data_key`` and the TR has no list field, or several.
        TypeError: No ``data_key`` and ``method`` is not an endpoint method.
    """
    if data_key:
        return data_key
    tr = _tr(method)
    if tr is None:
        raise TypeError(
            f"{_label(method)} is not an endpoint method (api.<module>.<method>), so its "
            "list key cannot be looked up; pass data_key="
        )
    keys = list_fields(tr.api_id)
    if len(keys) == 1:
        return keys[0]
    if not keys:
        raise ValueError(
            f"{tr.api_id} ({tr.name}) has no list field in its response, so there are no rows "
            "to iterate; use paginate() for whole pages, or pass data_key="
        )
    raise ValueError(
        f"{tr.api_id} ({tr.name}) has several list fields in its response "
        f"({', '.join(keys)}); pass data_key= with the one to iterate"
    )


def _check_fields(fields: Mapping[str, Any]) -> None:
    """Reject ``cont_yn``/``next_key``: the iterator sends them itself."""
    clash = [name for name in _CONTINUATION_ARGS if name in fields]
    if clash:
        raise TypeError(
            f"paginate sets {', '.join(clash)} itself for every page; pass only the request fields"
        )


def _sync_pages(
    method: Callable[..., PageT],
    fields: dict[str, Any],
    max_pages: int,
    strict: bool,
    key: str | None,
) -> Iterator[PageT]:
    """Call ``method`` page by page; warn (or raise) if ``max_pages`` leaves pages."""

    def fetch(cont_yn: str, next_key: str) -> PageT:
        page = method(cont_yn=cont_yn, next_key=next_key, **fields)
        if inspect.isawaitable(page):
            if inspect.iscoroutine(page):
                page.close()  # never awaited: don't leave a "never awaited" warning
            raise TypeError(
                f"{_label(method)} is an async method; iterate AsyncKiwoomAPI.paginate() "
                "with `async for`"
            )
        return page

    return _iter_pages(fetch, lambda: _label(method), max_pages, strict, key, _caller(key))


def _async_pages(
    method: Callable[..., Awaitable[PageT]],
    fields: dict[str, Any],
    max_pages: int,
    strict: bool,
    key: str | None,
) -> AsyncIterator[PageT]:
    """Async counterpart of :func:`_sync_pages`."""
    return _aiter_pages(
        lambda cont_yn, next_key: method(cont_yn=cont_yn, next_key=next_key, **fields),
        lambda: _label(method), max_pages, strict, key, _caller(key),
    )  # fmt: skip


def _caller(key: str | None) -> str:
    """The public method name for the ``max_pages`` message."""
    return "paginate_rows" if key else "paginate"


def paginate(
    method: Callable[..., PageT], fields: dict[str, Any], max_pages: int, strict: bool
) -> Iterator[PageT]:
    """Pages of ``method``, lazily. See :meth:`kiwoom_client.KiwoomAPI.paginate`."""
    _check_fields(fields)
    return _sync_pages(method, fields, max_pages, strict, None)


def paginate_rows(
    method: Callable[..., Mapping[str, Any]],
    fields: dict[str, Any],
    data_key: str | None,
    max_pages: int,
    strict: bool,
) -> Iterator[dict[str, Any]]:
    """Rows of ``method``'s list field, lazily.

    See :meth:`kiwoom_client.KiwoomAPI.paginate_rows`.
    """
    _check_fields(fields)
    key = list_key(method, data_key)  # eager: a bad TR fails at the call, not mid-loop

    def rows() -> Iterator[dict[str, Any]]:
        for page in _sync_pages(method, fields, max_pages, strict, key):
            yield from _rows(page, key)

    return rows()


def apaginate(
    method: Callable[..., Awaitable[PageT]], fields: dict[str, Any], max_pages: int, strict: bool
) -> AsyncIterator[PageT]:
    """Async pages of ``method``. See :meth:`kiwoom_client.AsyncKiwoomAPI.paginate`."""
    _check_fields(fields)
    return _async_pages(method, fields, max_pages, strict, None)


def apaginate_rows(
    method: Callable[..., Awaitable[Mapping[str, Any]]],
    fields: dict[str, Any],
    data_key: str | None,
    max_pages: int,
    strict: bool,
) -> AsyncIterator[dict[str, Any]]:
    """Async rows of ``method``. See :meth:`kiwoom_client.AsyncKiwoomAPI.paginate_rows`."""
    _check_fields(fields)
    key = list_key(method, data_key)

    async def rows() -> AsyncIterator[dict[str, Any]]:
        async for page in _async_pages(method, fields, max_pages, strict, key):
            for row in _rows(page, key):
                yield row

    return rows()
