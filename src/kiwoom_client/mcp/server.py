"""MCP stdio server exposing every kiwoom-client REST endpoint as a tool.

Tool list is generated at startup by reflection (see :mod:`.tools`) — no
per-endpoint mapping is maintained here. Order/credit_order tools are
registered only when :func:`kiwoom_client.mcp.guard.order_tools_allowed`
says so.
"""

from __future__ import annotations

import asyncio
import json
import logging
import os
from collections.abc import Collection, Mapping
from typing import Any

import httpx
import websockets
from mcp import types
from mcp.server import Server, ServerRequestContext
from mcp.server.stdio import stdio_server

from kiwoom_client import AsyncKiwoomAPI, __version__
from kiwoom_client._errors import KiwoomError
from kiwoom_client.domestic.condition_search import ConditionSearch
from kiwoom_client.mcp import resources as mcp_resources
from kiwoom_client.mcp.active_profile import ActiveProfile
from kiwoom_client.mcp.annotations import tool_annotations, tool_title
from kiwoom_client.mcp.condition_search_session import (
    ConditionSearchSession,
    ConditionSearchTimeout,
)
from kiwoom_client.mcp.discovery import CatalogEntry, discovery_tools
from kiwoom_client.mcp.guard import order_tools_allowed, read_only
from kiwoom_client.mcp.intents import intent_tools
from kiwoom_client.mcp.local_tools import LocalTool
from kiwoom_client.mcp.masking import mask_accounts as mask_account_fields
from kiwoom_client.mcp.masking import mask_from_env
from kiwoom_client.mcp.modes import DEFAULT_MODE, DISCOVERY, FULL, MODES, SMART
from kiwoom_client.mcp.order_preview import order_preview_tool
from kiwoom_client.mcp.orders.checks import upper_limit_quote
from kiwoom_client.mcp.orders.gate import OrderGate, with_token_argument
from kiwoom_client.mcp.orders.policy import AUDIT_LOG_ENV, OrderPolicy
from kiwoom_client.mcp.orders.tools import order_tools
from kiwoom_client.mcp.response_size import ARGUMENT as MAX_ROWS_ARGUMENT
from kiwoom_client.mcp.response_size import limit_rows, parse_max_rows, with_max_rows_argument
from kiwoom_client.mcp.schema import rest_input_schema, split_arguments
from kiwoom_client.mcp.tools import RestToolSpec, discover_rest_tools
from kiwoom_client.websocket import KiwoomWebSocket

logger = logging.getLogger(__name__)

WEBSITE_URL = "https://github.com/younghwan91/kiwoom-client/blob/main/docs/mcp.md"

#: The 4 condition_search tools don't fit the generic **kwargs pattern (they
#: have real, non-passthrough parameters), so they're spelled out here.
_CONDITION_SEARCH_SPECS: list[RestToolSpec] = [
    RestToolSpec(
        module_name="condition_search", method_name="condition_list",
        tool_name="condition_search_condition_list",
        description=(
            "조건검색 목록조회 — 다른 condition_search 도구를 쓰기 전에 먼저 호출해 "
            "seq 값을 얻는다."
        ),
        guarded=False,
    ),
    RestToolSpec(
        module_name="condition_search", method_name="condition_search",
        tool_name="condition_search_condition_search",
        description="조건검색 요청 일반. seq: condition_list 로 얻은 조건검색식 일련번호.",
        guarded=False,
    ),
    RestToolSpec(
        module_name="condition_search", method_name="condition_search_realtime",
        tool_name="condition_search_condition_search_realtime",
        description=(
            "조건검색 요청 실시간. 최초 응답 프레임만 반환한다 — 이후 조건 "
            "편입/이탈에 따라 계속 도착하는 후속 프레임은 이 도구로 받을 수 없다."
        ),
        guarded=False,
    ),
    RestToolSpec(
        module_name="condition_search", method_name="condition_search_cancel",
        tool_name="condition_search_condition_search_cancel",
        description="조건검색 실시간 해제. 키움 프로토콜상 ack 프레임이 없어 전송만 하고 반환한다.",
        guarded=False,
    ),
]


def build_server(
    api: AsyncKiwoomAPI | None,
    *,
    allow_live_orders: bool,
    session: ConditionSearchSession | None = None,
    toolsets: Collection[str] | None = None,
    discovery: bool = False,
    max_rows: int | None = None,
    mode: str | None = None,
    order_policy: OrderPolicy | None = None,
    mask_accounts: bool = True,
    demo: bool = False,
    profile: ActiveProfile | None = None,
) -> tuple[Server, list[RestToolSpec]]:
    """Assemble the MCP Server, wired with its ``tools/list``/``tools/call``
    handlers, and the filtered list of tool specs.

    No stdio, no network of its own. ``api``/``session`` may be ``None`` when
    the caller only wants ``specs`` for tool-filtering tests — that's safe as
    long as the registered handlers are never actually invoked, since both
    are closures that only touch ``api``/``session`` when called.

    ``toolsets`` (module names, ``None`` = all) narrows the list further. It
    is applied after the live-order guard and can only remove tools.

    ``mode`` (see :mod:`.modes`) picks what ``tools/list`` shows from that
    filtered catalog: ``"full"`` every tool, ``"discovery"`` only the meta
    tools of :mod:`.discovery`, ``"smart"`` the hand-written high-level tools
    (:func:`_local_tools`) plus the meta tools. The meta tools search and call
    into the same filtered catalog — never beyond it. ``discovery=True`` is the
    older spelling of ``mode="discovery"``. Unset, this function lists
    ``"full"`` so direct callers keep the full list; the CLI/:func:`run_server`
    default is ``"smart"``.

    ``max_rows`` is the default row limit for lookup tools' list responses
    (``None`` = no limit); a call can override it with its own ``max_rows``.

    ``mask_accounts`` masks account-number fields in every tool response
    (:mod:`.masking`); ``False`` returns them as Kiwoom sent them.

    ``order_policy`` sets the checks every order passes right before it is
    sent (:mod:`.orders.gate`). ``None`` means the strict live defaults.

    ``demo`` marks a server whose ``api`` is a demo client
    (:meth:`AsyncKiwoomAPI.demo`): the instructions say the data is
    synthetic, and every tool result gets ``"_demo"`` (errors a ``[데모]``
    prefix) so the agent can't present it as real.

    ``profile`` is the named auth profile the server runs under
    (``--profile``): its name and mock/live open the instructions, and the
    order gate shows it in ``order_preview``, writes it on every audit line
    and binds every confirm token to it. ``None`` changes nothing.

    Args:
        api: The client the handlers call, or ``None`` for listing only.
        allow_live_orders: Whether order tools are registered (the guard's
            decision, made by the caller).
        session: Shared WebSocket session for condition search and watches.
        toolsets: Module names to keep; ``None`` keeps all.
        discovery: Older spelling of ``mode="discovery"``.
        max_rows: Default row limit for list responses; ``None`` = no limit.
        mode: ``"smart"``, ``"full"`` or ``"discovery"``; ``None`` = ``"full"``.
        order_policy: Checks applied by the order gate; ``None`` = strict defaults.
        mask_accounts: Whether to mask account numbers in tool responses.
        demo: Whether ``api`` is a demo client.
        profile: The active auth profile, or ``None``.

    Returns:
        ``(server, specs)``: the wired server and the REST/condition-search tool
        specs left after the guard and the toolset filter.

    Raises:
        ValueError: for an unknown ``mode``.
    """
    mode = DISCOVERY if discovery else (mode or FULL)
    if mode not in MODES:
        raise ValueError(f"unknown mode: {mode!r} (choose from {', '.join(MODES)})")
    gate = OrderGate(
        order_policy if order_policy is not None else OrderPolicy(),
        quote=upper_limit_quote(api) if api is not None else None,
        profile=profile,
    )
    rest_specs = [
        spec for spec in discover_rest_tools() if not spec.guarded or allow_live_orders
    ]
    all_specs = rest_specs + _CONDITION_SEARCH_SPECS
    if toolsets is not None:
        all_specs = [spec for spec in all_specs if spec.module_name in toolsets]
    spec_by_name = {spec.tool_name: spec for spec in all_specs}
    local_tools = [
        tool
        for tool in _local_tools(allow_live_orders=allow_live_orders, session=session, gate=gate)
        if toolsets is None or tool.toolset in toolsets
    ]
    local_by_name = {tool.name: tool for tool in local_tools}
    app: Server = Server(
        "kiwoom-client",
        version=__version__,
        title="Kiwoom Securities REST API",
        instructions=(profile.instructions() if profile is not None else "")
        + (
            mcp_resources.DEMO_INSTRUCTIONS + mcp_resources.INSTRUCTIONS
            if demo
            else mcp_resources.INSTRUCTIONS
        ),
        website_url=WEBSITE_URL,
    )

    catalog = [
        CatalogEntry(
            tool=types.Tool(
                name=spec.tool_name,
                title=tool_title(spec),
                description=spec.description,
                input_schema=(
                    with_token_argument(_input_schema(spec))
                    if spec.guarded
                    else with_max_rows_argument(_input_schema(spec))
                ),
                annotations=tool_annotations(spec),
            ),
            toolset=spec.module_name,
        )
        for spec in all_specs
    ] + [CatalogEntry(tool=tool.to_mcp(), toolset=tool.toolset) for tool in local_tools]

    async def call_catalog_tool(name: str, arguments: dict[str, Any]) -> Any:
        """Run any catalog tool: a local tool, an order TR via the gate, or a lookup.

        ``max_rows`` is taken out of the arguments and applied to the result.

        Raises:
            ValueError: for an unknown tool or a bad ``max_rows``.
            OrderRejected: when the gate refuses an order.
        """
        local = local_by_name.get(name)
        if local is not None:
            return await local.handler(api, arguments)
        arguments = dict(arguments)
        requested = arguments.pop(MAX_ROWS_ARGUMENT, None)
        limit = max_rows if requested is None else parse_max_rows(requested)
        assert api is not None
        spec = spec_by_name.get(name)
        if spec is not None and spec.guarded:
            sent = await gate.send_tr(
                name,
                arguments,
                lambda clean: dispatch_tool(api, session, spec_by_name, name, clean),
                body_of=lambda clean: split_arguments(clean)[0],
            )
            return limit_rows(sent, limit)
        result = await dispatch_tool(api, session, spec_by_name, name, arguments)
        return limit_rows(result, limit)

    meta_tools = discovery_tools(catalog, call_catalog_tool) if mode != FULL else []
    meta_by_name = {tool.name: tool for tool in meta_tools}
    # smart: the hand-written tools stay directly callable next to the meta tools.
    direct_names = set(local_by_name) if mode == SMART else set()
    if mode == FULL:
        listed = [entry.tool for entry in catalog]
    else:
        listed = [tool.to_mcp() for tool in local_tools if tool.name in direct_names]
        listed += [tool.to_mcp() for tool in meta_tools]

    async def call_listed_tool(name: str, arguments: dict[str, Any]) -> Any:
        """Run a tool by a name ``tools/list`` shows in the current mode.

        Raises:
            ValueError: for a name not listed in this mode.
        """
        if mode == FULL or name in direct_names:
            return await call_catalog_tool(name, arguments)
        meta = meta_by_name.get(name)
        if meta is None:
            raise ValueError(f"Unknown tool: {name} — {mode} 모드에서는 call_tool 로 부른다")
        return await meta.handler(api, arguments)

    async def on_list_tools(
        _ctx: ServerRequestContext[Any], _params: types.PaginatedRequestParams | None
    ) -> types.ListToolsResult:
        """Handle ``tools/list``: the tools listed for the current mode."""
        return types.ListToolsResult(tools=listed)

    async def on_call_tool(
        _ctx: ServerRequestContext[Any], params: types.CallToolRequestParams
    ) -> types.CallToolResult:
        """Handle ``tools/call``: run the tool and return its result as JSON text.

        Kiwoom errors (login and WebSocket ones too), network failures,
        condition-search timeouts and ``ValueError`` (order refusals included)
        become an error result; the SDK would hide them as "Internal server error".
        """
        try:
            result = await call_listed_tool(params.name, params.arguments or {})
        except (
            KiwoomError,
            ConditionSearchTimeout,
            ValueError,
            httpx.HTTPError,
            OSError,  # the WebSocket port refused, DNS failed ...
            websockets.WebSocketException,
        ) as exc:
            text = str(exc)
            if isinstance(exc, (httpx.HTTPError, OSError, websockets.WebSocketException)):
                text = f"키움 서버 통신 실패({type(exc).__name__}): {exc}"
            if demo:
                text = f"[데모] {text}"
            return types.CallToolResult(
                content=[types.TextContent(type="text", text=text)],
                is_error=True,
            )
        if mask_accounts:
            result = mask_account_fields(result)
        if demo:
            result = _with_demo_marker(result)
        return types.CallToolResult(
            content=[types.TextContent(type="text", text=json.dumps(result, ensure_ascii=False))]
        )

    mcp_resources.register(app, catalog)
    app.add_request_handler("tools/list", types.PaginatedRequestParams, on_list_tools)
    app.add_request_handler("tools/call", types.CallToolRequestParams, on_call_tool)

    return app, all_specs


def _with_demo_marker(result: Any) -> Any:
    """Put ``"_demo"`` first in a demo tool result (wrapping non-dict results).

    Args:
        result: A tool result.

    Returns:
        A new dict with the demo notice first; a non-dict result goes under
        ``"result"``.
    """
    from kiwoom_client.demo import DEMO_KEY, DEMO_NOTICE

    if isinstance(result, dict):
        return {DEMO_KEY: DEMO_NOTICE, **{k: v for k, v in result.items() if k != DEMO_KEY}}
    return {DEMO_KEY: DEMO_NOTICE, "result": result}


def _local_tools(
    *,
    allow_live_orders: bool,
    session: ConditionSearchSession | None = None,
    gate: OrderGate | None = None,
) -> list[LocalTool]:
    """Hand-written high-level tools: order_preview, the intent tools
    (:mod:`.intents`) and — only where the live-order guard registers the raw
    order tools — the high-level order tools of :mod:`.orders.tools`. Only
    those last three can place an order, and only through the order gate.

    This is the one registration point: whatever is returned here is listed
    directly in smart mode (subject to the toolset filter), so a new intent
    tool shows up there as soon as it is registered in :mod:`.intents`.

    Args:
        allow_live_orders: Whether order tools are registered.
        session: Shared WebSocket session for the intent tools.
        gate: Order gate; ``None`` makes one with the strict default policy.

    Returns:
        ``order_preview``, the high-level order tools (only when
        ``allow_live_orders``), then every intent tool.
    """
    gate = gate if gate is not None else OrderGate(OrderPolicy())
    tools = [order_preview_tool(order_tools_enabled=allow_live_orders, gate=gate)]
    if allow_live_orders:
        tools += order_tools(gate)
    return [*tools, *intent_tools(session)]


async def dispatch_tool(
    api: AsyncKiwoomAPI,
    session: ConditionSearchSession | None,
    spec_by_name: dict[str, RestToolSpec],
    name: str,
    arguments: dict[str, Any],
) -> dict[str, Any] | None:
    """Run one tool call and return the raw response dict.

    REST tools call straight through to the matching ``AsyncKiwoomAPI``
    module method. condition_search tools build their WebSocket payload and
    send it through ``session``.

    Args:
        api: The client.
        session: Shared WebSocket session; required for condition_search tools.
        spec_by_name: Tool specs by tool name.
        name: Tool name.
        arguments: Tool arguments (token already removed for order tools).

    Returns:
        The response dict; a ``CNSRCLR`` "sent" stub for
        ``condition_search_cancel``.

    Raises:
        ValueError: for an unknown tool or a bad ``params`` argument.
        KiwoomAPIError: if Kiwoom reports an error.
        ConditionSearchTimeout: if a condition-search reply doesn't arrive.
    """
    spec = spec_by_name.get(name)
    if spec is None:
        raise ValueError(f"Unknown tool: {name}")

    if spec.module_name == "condition_search":
        assert session is not None
        cs = ConditionSearch()
        if spec.method_name == "condition_list":
            return await session.request(cs.condition_list())
        if spec.method_name == "condition_search":
            payload = cs.condition_search(
                seq=arguments["seq"],
                search_type=arguments.get("search_type", "0"),
                stex_tp=arguments.get("stex_tp", "K"),
                cont_yn=arguments.get("cont_yn", "N"),
                next_key=arguments.get("next_key", ""),
            )
            return await session.request(payload)
        if spec.method_name == "condition_search_realtime":
            payload = cs.condition_search_realtime(
                seq=arguments["seq"],
                stex_tp=arguments.get("stex_tp", "K"),
                cont_yn=arguments.get("cont_yn", "N"),
                next_key=arguments.get("next_key", ""),
            )
            return await session.request(payload)
        if spec.method_name == "condition_search_cancel":
            payload = cs.condition_search_cancel(seq=arguments["seq"])
            await session.request(payload, expect_reply=False)
            return {"trnm": "CNSRCLR", "seq": arguments["seq"], "status": "sent"}
        raise ValueError(f"Unknown condition_search tool: {name}")

    module_obj = getattr(api, spec.module_name)
    method = getattr(module_obj, spec.method_name)
    params, cont_yn, next_key = split_arguments(arguments)
    return await method(cont_yn=cont_yn, next_key=next_key, **params)


def _condition_search_input_schema(method_name: str) -> dict[str, Any]:
    """Input schema of one condition_search tool.

    Args:
        method_name: ``condition_list``, ``condition_search``,
            ``condition_search_realtime`` or ``condition_search_cancel``.

    Returns:
        No arguments for ``condition_list``, only ``seq`` for the cancel, and
        ``seq`` plus search/paging options otherwise.
    """
    if method_name == "condition_list":
        return {"type": "object", "properties": {}}
    if method_name == "condition_search_cancel":
        return {
            "type": "object",
            "properties": {"seq": {"type": "string", "description": "조건검색식 일련번호"}},
            "required": ["seq"],
        }
    return {
        "type": "object",
        "properties": {
            "seq": {"type": "string", "description": "조건검색식 일련번호"},
            "search_type": {"type": "string", "default": "0"},
            "stex_tp": {"type": "string", "default": "K"},
            "cont_yn": {"type": "string", "default": "N"},
            "next_key": {"type": "string", "default": ""},
        },
        "required": ["seq"],
    }


def _input_schema(spec: RestToolSpec) -> dict[str, Any]:
    """Input schema of one REST or condition_search tool (before extra arguments).

    Args:
        spec: The tool spec.

    Returns:
        The tool's input schema.
    """
    if spec.module_name == "condition_search":
        return _condition_search_input_schema(spec.method_name)
    return rest_input_schema(spec.module_name, spec.method_name)


def run_server(
    *,
    app_key: str,
    app_secret: str,
    is_mock: bool,
    toolsets: Collection[str] | None = None,
    discovery: bool = False,
    max_rows: int | None = None,
    mode: str | None = None,
    mask_accounts: bool | None = None,
    demo: bool = False,
    profile: str | None = None,
) -> None:
    """Start the stdio MCP server and block until the client disconnects.

    ``mode`` defaults to :data:`~kiwoom_client.mcp.modes.DEFAULT_MODE`
    (``"smart"``); ``discovery=True`` is the older spelling of ``"discovery"``.

    ``demo=True`` ignores the key and the server choice and runs on
    :meth:`AsyncKiwoomAPI.demo` — see :func:`client_and_order_settings`.

    Args:
        app_key: Kiwoom app key (unused in demo mode).
        app_secret: Kiwoom app secret (unused in demo mode).
        is_mock: Whether to use the mock-trading server (unused in demo mode).
        toolsets: Module names to keep; ``None`` keeps all.
        discovery: Older spelling of ``mode="discovery"``.
        max_rows: Default row limit for list responses; ``None`` = no limit.
        mode: Listing mode; ``None`` = the default (smart).
        mask_accounts: Whether to mask account numbers; ``None`` reads
            ``KIWOOM_MCP_MASK_ACCOUNTS``.
        demo: Whether to run on the demo client.
        profile: Name of the auth profile the keys came from (``--profile``);
            shown with ``is_mock`` in the instructions, previews and audit log,
            and bound into every confirm token. Not used in demo mode.

    Raises:
        ValueError: for an invalid order, read-only or masking setting.
    """
    logging.basicConfig(level=logging.INFO)
    active = ActiveProfile(profile, is_mock) if profile is not None and not demo else None

    api, allow_live_orders, order_policy = client_and_order_settings(
        app_key=app_key, app_secret=app_secret, is_mock=is_mock, demo=demo
    )
    if mask_accounts is None:
        mask_accounts = mask_from_env()
    session = ConditionSearchSession(connect=lambda: _connect_condition_search(api))
    mode = DISCOVERY if discovery else (mode or DEFAULT_MODE)
    app, specs = build_server(
        api,
        allow_live_orders=allow_live_orders,
        session=session,
        toolsets=toolsets,
        max_rows=max_rows,
        mode=mode,
        order_policy=order_policy,
        mask_accounts=mask_accounts,
        demo=demo,
        profile=active,
    )
    if active is not None:
        logger.info("활성 프로필: %s", active.label)
    if demo:
        logger.info(
            "데모 모드 — 가상 데이터, 키움 서버에 연결하지 않습니다. 주문은 메모리 안의 "
            "종이 거래입니다 (실제 전송 없음)."
        )
    if not mask_accounts:
        logger.info("KIWOOM_MCP_MASK_ACCOUNTS=false — 응답에 계좌번호가 그대로 나갑니다.")
    if read_only():
        logger.info("읽기 전용 모드(KIWOOM_MCP_READ_ONLY) — 주문 도구를 등록하지 않았습니다.")
    elif not allow_live_orders:
        excluded = sum(1 for s in discover_rest_tools() if s.guarded)
        logger.info("실주문 opt-in 미설정 — 주문 도구 %d개를 등록하지 않았습니다.", excluded)
    elif order_policy.require_confirm:
        logger.info("주문 도구는 order_preview 의 confirm_token 이 있어야 전송합니다.")
    if allow_live_orders and order_policy.audit_log:
        logger.info("주문 시도를 감사 로그에 남깁니다: %s", order_policy.audit_log)
    if toolsets is not None:
        logger.info("toolset 필터 %s — 도구 %d개를 등록했습니다.", sorted(toolsets), len(specs))
    if mode == DISCOVERY:
        logger.info("discovery 모드 — search_tools/describe_tool/call_tool 만 노출합니다.")
    elif mode == SMART:
        logger.info(
            "smart 모드 — 고수준 도구 + search_tools/describe_tool/call_tool 을 노출합니다 "
            "(TR 도구 전부를 목록에 올리려면 --full)."
        )
    if max_rows is not None:
        logger.info("리스트 응답을 기본 %d행으로 자릅니다 (호출별 max_rows 로 변경).", max_rows)

    async def _run() -> None:
        """Serve over stdio, then close the session and the client."""
        try:
            async with stdio_server() as (read_stream, write_stream):
                await app.run(read_stream, write_stream, app.create_initialization_options())
        finally:
            await session.close()
            await api.close()

    asyncio.run(_run())


def client_and_order_settings(
    *,
    app_key: str,
    app_secret: str,
    is_mock: bool,
    demo: bool = False,
    env: Mapping[str, str] | None = None,
) -> tuple[AsyncKiwoomAPI, bool, OrderPolicy]:
    """The client, whether order tools are registered, and the order policy.

    Real mode: the live-order opt-in guard decides (:func:`order_tools_allowed`).

    Demo mode never builds a client that could reach Kiwoom — the key and
    ``is_mock`` are not used — so orders are paper trades and the order tools
    are registered like on the paper-trading server (still not with
    ``KIWOOM_MCP_READ_ONLY``). The order audit log defaults to off, so demo
    orders don't land in the real log; setting ``KIWOOM_MCP_AUDIT_LOG`` keeps it.

    Args:
        app_key: Kiwoom app key (unused in demo mode).
        app_secret: Kiwoom app secret (unused in demo mode).
        is_mock: Whether to use the mock-trading server (unused in demo mode).
        demo: Whether to build the demo client.
        env: Environment to read; ``None`` reads ``os.environ``.

    Returns:
        ``(client, order tools allowed, order policy)``.

    Raises:
        ValueError: for an invalid order or read-only setting.
        RuntimeError: if demo mode did not get a demo client.
    """
    if not demo:
        policy = OrderPolicy.from_env(is_mock=is_mock, env=env)
        api = AsyncKiwoomAPI(app_key, app_secret, is_mock=is_mock)
        return api, order_tools_allowed(is_mock=is_mock, env=env), policy
    demo_env = dict(os.environ if env is None else env)
    if not demo_env.get(AUDIT_LOG_ENV, "").strip():
        demo_env[AUDIT_LOG_ENV] = "off"  # empty means "default" = the real log file
    api = AsyncKiwoomAPI.demo()
    if not api.is_demo:  # never registers order tools on a client that could reach Kiwoom
        raise RuntimeError("demo mode needs a demo client")
    return (
        api,
        order_tools_allowed(is_mock=True, env=demo_env),
        OrderPolicy.from_env(is_mock=True, env=demo_env),
    )


def main() -> None:
    """Backward-compatible entry point — the CLI lives in :mod:`.cli`."""
    from kiwoom_client.mcp.cli import main as cli_main

    cli_main()


async def _connect_condition_search(api: AsyncKiwoomAPI) -> KiwoomWebSocket:
    """Open the shared WebSocket for :class:`ConditionSearchSession`.

    Args:
        api: The client.

    Returns:
        A connected WebSocket.
    """
    ws = await api.create_websocket()
    await ws.connect()
    return ws


if __name__ == "__main__":
    main()
