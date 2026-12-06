"""Reflection-based discovery of MCP tools from the REST endpoint modules.

Every public method on the 15 endpoint modules follows the same signature —
``(self, cont_yn="N", next_key="", **kwargs)`` — so no per-endpoint mapping is
maintained here; the module list comes straight from
:data:`kiwoom_client._registry.MODULE_NAMES`.
"""

from __future__ import annotations

import inspect
from dataclasses import dataclass
from typing import Any

from kiwoom_client._registry import MODULE_NAMES, ModuleRegistry
from kiwoom_client.mcp.schema import rest_tool_description

#: Modules whose methods place live orders. Gated by the opt-in guard in
#: :mod:`kiwoom_client.mcp.guard` when the client is not in mock mode.
GUARDED_MODULES: frozenset[str] = frozenset({"order", "credit_order"})

#: condition_search rides the WebSocket, not REST — handled separately by
#: :mod:`kiwoom_client.mcp.condition_search_session`.
_SKIP_MODULES = frozenset({"condition_search"})

#: Appended to every guarded tool's description. Discovery doesn't know
#: whether the running server is mock or live, so the warning is
#: unconditional — it only actually fires when KIWOOM_MCP_ALLOW_LIVE_ORDERS
#: has bypassed the guard, i.e. exactly when it matters most.
_LIVE_ORDER_WARNING = (
    "\n\n⚠️ 실계좌 주문 도구입니다. 이 도구가 노출되어 있다면 opt-in 가드"
    "(KIWOOM_MCP_ALLOW_LIVE_ORDERS)가 설정된 상태이며, 호출 시 모의투자가 아닌 "
    "실계좌에서 실제로 체결되는 되돌릴 수 없는 주문입니다."
)


@dataclass(frozen=True)
class RestToolSpec:
    """One discovered REST endpoint method, ready to become an MCP tool.

    Attributes:
        module_name: Endpoint module name (e.g. ``market``).
        method_name: Public method name on that module.
        tool_name: MCP tool name, ``f"{module_name}_{method_name}"``.
        description: Tool description built from the method's docstring and
            the TR catalog, with the live-order warning on guarded tools.
        guarded: Whether the method places orders (module in
            :data:`GUARDED_MODULES`).
    """

    module_name: str
    method_name: str
    tool_name: str
    description: str
    guarded: bool


def discover_rest_tools() -> list[RestToolSpec]:
    """Scan the REST endpoint modules and list their public methods.

    A throwaway ``ModuleRegistry`` (client=``object()``) is enough — module
    ``__init__`` only stores the client, it never calls it during discovery.

    Returns:
        One spec per public method of every module except ``condition_search``,
        in module order and then method-name order.
    """
    registry: ModuleRegistry[Any] = ModuleRegistry()
    registry._client = object()  # type: ignore[assignment]
    registry._init_modules()

    specs: list[RestToolSpec] = []
    for module_name in MODULE_NAMES:
        if module_name in _SKIP_MODULES:
            continue
        module_obj = getattr(registry, module_name)
        for method_name, method in inspect.getmembers(module_obj, inspect.ismethod):
            if method_name.startswith("_"):
                continue
            guarded = module_name in GUARDED_MODULES
            description = rest_tool_description(
                module_name, method_name, inspect.getdoc(method) or ""
            )
            if guarded:
                description += _LIVE_ORDER_WARNING
            specs.append(
                RestToolSpec(
                    module_name=module_name,
                    method_name=method_name,
                    tool_name=f"{module_name}_{method_name}",
                    description=description,
                    guarded=guarded,
                )
            )
    return specs
