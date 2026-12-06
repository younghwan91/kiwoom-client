"""Which request fields an order TR accepts — straight from the TR catalog.

The raw order tools take a free-form ``params`` object. For lookups an extra
key is harmless, but on an order a key the model was talked into adding (a
prompt-injected ``cond_uv``, a field from another TR) changes what is sent.
The order gate therefore refuses any key that is not one of the catalog's
request fields for that TR.
"""

from __future__ import annotations

from collections.abc import Iterable
from functools import lru_cache

from kiwoom_client import spec
from kiwoom_client.mcp.tools import discover_rest_tools


@lru_cache(maxsize=1)
def _order_fields() -> dict[str, frozenset[str] | None]:
    """Raw order tool name -> its request field ids (``None``: not in the catalog).

    Computed once and cached; only guarded (order/credit_order) REST tools are
    included.

    Returns:
        A mapping from each order tool name to the frozenset of request field
        ids the TR catalog lists for it, or ``None`` when the catalog has no
        entry for that method.
    """
    fields: dict[str, frozenset[str] | None] = {}
    for tool in discover_rest_tools():
        if not tool.guarded:
            continue
        try:
            tr = spec.for_method(tool.module_name, tool.method_name)
        except KeyError:
            fields[tool.tool_name] = None
            continue
        fields[tool.tool_name] = frozenset(f.id for f in tr.request_fields)
    return fields


def order_tool_names() -> frozenset[str]:
    """Names of every raw order tool the field check knows about.

    Not used by the server itself; kept for compatibility and because tests
    use it to check the order-field table covers every guarded tool.

    Returns:
        The raw order tool names, whether or not the catalog describes them.
    """
    return frozenset(_order_fields())


def unknown_fields(tool: str, keys: Iterable[str]) -> list[str] | None:
    """Keys of ``keys`` that ``tool`` doesn't accept, sorted.

    ``None`` when ``tool`` is not an order TR the catalog describes — the
    caller must refuse rather than guess.

    Args:
        tool: Raw order tool name.
        keys: Request keys the caller wants to send.

    Returns:
        The sorted keys not among the TR's request fields (empty when all are
        allowed), or ``None`` when the catalog does not describe ``tool``.
    """
    allowed = _order_fields().get(tool)
    if allowed is None:
        return None
    return sorted(set(keys) - allowed)
