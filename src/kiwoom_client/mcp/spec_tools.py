"""Spec-only MCP server: TR search, field detail, call snippets and error codes.

``kiwoom-client-mcp --spec-only`` (or ``KIWOOM_MCP_SPEC_ONLY=true``) serves
only what the packaged TR catalog (:mod:`kiwoom_client.spec`) can answer:

- ``spec_search``     — find TRs (domestic and US stocks) by keyword
- ``spec_show``       — one TR's request/response fields with descriptions and codes
- ``spec_snippet``    — a kiwoom-client Python call for one TR (``api.<module>.<method>(...)``,
  US stocks as ``api.us.<module>.<method>(...)``)
- ``spec_error_code`` — Kiwoom's official error-code table

plus the ``kiwoom://tr/{api_id}`` resource template. No key, no client object,
no network call and no tool that reaches Kiwoom — so no order tool either.
The server is built here without :class:`~kiwoom_client.AsyncKiwoomAPI` at all.
"""

from __future__ import annotations

import asyncio
import json
import logging
from typing import Any

from mcp import types
from mcp.server import Server, ServerRequestContext
from mcp.server.stdio import stdio_server

from kiwoom_client import __version__, spec
from kiwoom_client.mcp.local_tools import LocalTool
from kiwoom_client.mcp.resources import TR_URI_PREFIX, TR_URI_TEMPLATE, tr_detail

logger = logging.getLogger(__name__)

WEBSITE_URL = "https://github.com/younghwan91/kiwoom-client/blob/main/docs/mcp.md"

SPEC_SEARCH = "spec_search"
SPEC_SHOW = "spec_show"
SPEC_SNIPPET = "spec_snippet"
SPEC_ERROR_CODE = "spec_error_code"

DOMESTIC = "domestic"
US = "us"
MARKETS: tuple[str, ...] = ("all", DOMESTIC, US)

DEFAULT_LIMIT = 20
MAX_LIMIT = 50

#: Modules (and one method) whose calls move real money when ``is_mock=False``.
_REAL_MONEY_MODULES = frozenset({"order", "credit_order", "us.order"})
_REAL_MONEY_METHODS = frozenset({("us.currency_exchange", "request_exchange")})

#: Sent in the ``initialize`` result.
INSTRUCTIONS = (
    "[명세 전용 모드] 키움 REST API 의 TR 명세만 답하는 서버다. 키움에 연결하지 않고 "
    "시세·계좌·주문 도구가 없다. spec_search 로 TR(국내·미국주식)을 찾고, spec_show 로 "
    "요청·응답 필드와 코드값을 보고, spec_snippet 으로 kiwoom-client 파이썬 호출 코드를 만들고, "
    "spec_error_code 로 키움 오류코드를 찾는다. TR 하나의 명세는 kiwoom://tr/{api_id} 리소스로도 "
    "읽는다. 실제 데이터가 필요하면 사용자가 키를 넣고 --spec-only 없이 서버를 다시 띄워야 한다."
)


def market_of(tr: spec.TRSpec) -> str:
    """``"us"`` for a 미국주식 TR, else ``"domestic"``.

    Args:
        tr: A catalog TR.

    Returns:
        :data:`US` or :data:`DOMESTIC`.
    """
    return US if tr.menu and tr.menu[0] == "미국주식" else DOMESTIC


def python_path(api_id: str) -> str | None:
    """``api.<module>.<method>`` that calls ``api_id``, or ``None`` when nothing wraps it.

    Args:
        api_id: TR id.

    Returns:
        E.g. ``"api.chart.stock_daily_chart"`` or ``"api.us.chart.daily_chart"``.
    """
    where = spec.method_for(api_id)
    return None if where is None else f"api.{where[0]}.{where[1]}"


def _resolve(target: str) -> spec.TRSpec:
    """A TR by api_id, ``module.method`` or ``api.module.method``.

    Args:
        target: What the agent passed.

    Returns:
        The TR.

    Raises:
        ValueError: when nothing matches.
    """
    name = target.strip()
    if not name:
        raise ValueError("api_id 가 필요합니다 (예: ka10081, ust20000, chart.stock_daily_chart)")
    try:
        return spec.resolve(name)
    except KeyError:
        raise ValueError(f"카탈로그에 없는 TR: {name!r} — spec_search 로 찾으세요") from None


def _summary(tr: spec.TRSpec) -> dict[str, Any]:
    """Search-result form of one TR.

    Args:
        tr: A catalog TR.

    Returns:
        ``api_id``, ``name``, ``menu``, ``market``, ``transport`` and ``python``.
    """
    return {
        "api_id": tr.api_id,
        "name": tr.name,
        "menu": " > ".join(tr.menu),
        "market": market_of(tr),
        "transport": tr.transport,
        "python": python_path(tr.api_id),
    }


def search(query: str = "", *, market: str = "all", limit: int = DEFAULT_LIMIT) -> dict[str, Any]:
    """Keyword search over api_id, TR name, menu and Python method (every word must match).

    With no query, returns the TR counts per market and menu.

    Args:
        query: Space-separated keywords (case-insensitive), Korean or English.
        market: ``"all"``, ``"domestic"`` or ``"us"``.
        limit: Most TRs to return, clamped to ``[1, MAX_LIMIT]``.

    Returns:
        ``{"menus", "total", "hint"}`` without a query, else
        ``{"total", "trs", "truncated"}`` ranked by hits in api_id/name first.

    Raises:
        ValueError: for an unknown market or a non-integer limit.
    """
    if market not in MARKETS:
        raise ValueError(f"market 은 {', '.join(MARKETS)} 중 하나입니다: {market!r}")
    limit = max(1, min(int(limit), MAX_LIMIT))
    pool = [
        spec.get(api_id)
        for api_id in spec.api_ids()
        if market == "all" or market_of(spec.get(api_id)) == market
    ]
    words = query.lower().split()
    if not words:
        menus: dict[str, int] = {}
        for tr in pool:
            key = " > ".join(tr.menu)
            menus[key] = menus.get(key, 0) + 1
        return {
            "menus": menus,
            "total": len(pool),
            "hint": "query(예: '일봉', '잔고', 'ust', '해외 주문') 로 다시 검색",
        }

    def rank(tr: spec.TRSpec) -> tuple[int, str] | None:
        """Sort key (more api_id/name hits first), ``None`` if a word misses."""
        head = f"{tr.api_id}\n{tr.name}".lower()
        path = python_path(tr.api_id) or ""
        haystack = f"{head}\n{' '.join(tr.menu)}\n{path}".lower()
        if not all(word in haystack for word in words):
            return None
        return (-sum(word in head for word in words), tr.api_id)

    ranked = sorted((order, tr.api_id) for tr in pool if (order := rank(tr)) is not None)
    found = [_summary(spec.get(api_id)) for _key, api_id in ranked]
    return {"total": len(found), "trs": found[:limit], "truncated": len(found) > limit}


def show(target: str) -> dict[str, Any]:
    """One TR's full catalog entry plus where it lives in kiwoom-client.

    Args:
        target: api_id, ``module.method`` or ``api.module.method``.

    Returns:
        :func:`~kiwoom_client.mcp.resources.tr_detail` plus ``market``,
        ``transport``, ``python`` and ``required_fields``.

    Raises:
        ValueError: for an unknown TR.
    """
    tr = _resolve(target)
    detail = tr_detail(tr.api_id)
    detail.update(
        market=market_of(tr),
        transport=tr.transport,
        python=python_path(tr.api_id),
        required_fields=list(tr.required_fields),
    )
    return detail


def _comment(field: spec.Field) -> str:
    """One-line comment for a request field: name, required mark, codes or description.

    Args:
        field: A top-level request field.

    Returns:
        The comment text (no leading ``#``), on one line.
    """
    text = f"{field.name} ({'필수' if field.required else '선택'})"
    if field.codes:
        codes = ", ".join(f"{k}={v}" for k, v in field.codes.items())
        detail = f"코드: {codes}"
    else:
        detail = " ".join(field.desc.split())
    if detail:
        if len(detail) > 80:
            detail = detail[:79] + "…"
        text += f": {detail}"
    return text


def _rest_snippet(tr: spec.TRSpec, module: str, method: str) -> str:
    """Sync kiwoom-client call for a wrapped REST TR, on the paper-trading server.

    Required fields are arguments with a ``"..."`` placeholder; optional ones
    are commented-out lines. Each carries the field name and its codes.

    Args:
        tr: The TR.
        module: Module path (``"chart"``, ``"us.chart"``).
        method: Method name.

    Returns:
        Python source that compiles.
    """
    from kiwoom_client._keyword_fields import arg_name

    lines = [f"# {tr.api_id} {tr.name}"]
    if module in _REAL_MONEY_MODULES or (module, method) in _REAL_MONEY_METHODS:
        lines.append(
            "# 주의: 실제 주문·환전을 내는 TR 입니다. "
            "is_mock=False(실전)면 실계좌에서 그대로 체결됩니다."
        )
    if module.startswith("us."):
        lines.append("# 미국주식 엔드포인트는 실서버에서 아직 검증되지 않았습니다.")
    lines += [
        "from kiwoom_client import KiwoomAPI",
        "",
        "api = KiwoomAPI.from_env(is_mock=True)"
        "  # 모의투자 서버, 키는 KIWOOM_APP_KEY·KIWOOM_APP_SECRET",
    ]
    call = f"resp = api.{module}.{method}("
    fields = tr.request_fields
    if not fields:
        lines.append(call + ")")
    else:
        lines.append(call)
        for field in fields:
            arg = f'{arg_name(field.id)}="...",  # {_comment(field)}'
            lines.append(f"    {arg}" if field.required else f"    # {arg}")
        lines.append(")")
    lines.append("print(resp)")
    return "\n".join(lines) + "\n"


def _realtime_snippet(tr: spec.TRSpec) -> str:
    """Async WebSocket subscription for a domestic real-time type (``0B`` ...).

    Args:
        tr: The real-time TR.

    Returns:
        Python source that compiles.
    """
    return (
        f"# {tr.api_id} {tr.name} (실시간, WebSocket) — values 키는 FID 번호\n"
        "import asyncio\n"
        "\n"
        "from kiwoom_client import AsyncKiwoomAPI, spec\n"
        "\n"
        "\n"
        "async def main() -> None:\n"
        "    api = AsyncKiwoomAPI.from_env(is_mock=True)  # 모의투자 서버\n"
        "    ws = await api.create_websocket()\n"
        "    await ws.connect()\n"
        f'    ws.on("{tr.api_id}", lambda data: print(spec.label("{tr.api_id}", data["values"])))\n'
        f'    await ws.subscribe("{tr.api_id}", "005930")  # 종목코드\n'
        "    await ws.listen()\n"
        "\n"
        "\n"
        "asyncio.run(main())\n"
    )


def snippet(target: str) -> dict[str, Any]:
    """A kiwoom-client Python snippet that calls one TR (paper-trading server).

    Args:
        target: api_id, ``module.method`` or ``api.module.method``.

    Returns:
        ``api_id``, ``name``, ``python`` (call path or ``None``), ``required_fields``
        and ``code``.

    Raises:
        ValueError: for an unknown TR, or one kiwoom-client does not wrap.
    """
    tr = _resolve(target)
    where = spec.method_for(tr.api_id)
    if where is not None:
        code = _rest_snippet(tr, *where)
    elif tr.transport == "websocket" and tr.menu == ("국내주식", "실시간시세"):
        code = _realtime_snippet(tr)
    elif tr.api_id in ("au10001", "au10002"):
        raise ValueError(
            f"{tr.api_id} {tr.name}: 클라이언트가 토큰을 자동으로 발급·갱신하므로 "
            "직접 부를 메서드가 없습니다"
        )
    elif tr.menu[1:] == ("조건검색",) and market_of(tr) == DOMESTIC:
        raise ValueError(
            f"{tr.api_id} {tr.name}: 조건검색은 WebSocket 으로 보냅니다 — "
            "api.condition_search 가 만든 payload 를 ws.send() 로 보냅니다 (docs/guide.md)"
        )
    else:
        raise ValueError(
            f"{tr.api_id} {tr.name}: kiwoom-client 에 이 TR 을 감싼 메서드가 아직 없습니다"
        )
    return {
        "api_id": tr.api_id,
        "name": tr.name,
        "python": python_path(tr.api_id),
        "required_fields": list(tr.required_fields),
        "code": code,
    }


def _error_json(item: spec.ErrorCode) -> dict[str, Any]:
    """One error code as plain JSON.

    Args:
        item: An official error code.

    Returns:
        ``code``, ``message``, ``exception`` (class name) and ``hint`` when there is one.
    """
    out: dict[str, Any] = {
        "code": item.code,
        "message": item.message,
        "exception": item.exception.__name__,
    }
    if item.hint:
        out["hint"] = item.hint
    return out


def error_code_lookup(code: Any = None, query: str = "") -> dict[str, Any]:
    """Kiwoom's official error codes: one by number, a keyword search, or the whole table.

    Args:
        code: The code (``8005`` or ``"8005"``); ``None`` or blank to skip.
        query: Keyword(s) to search the messages for; every word must match.

    Returns:
        One error's JSON for ``code``, else ``{"total", "codes"}``.

    Raises:
        ValueError: for a code that is not in the table.
    """
    if code is not None and str(code).strip():
        try:
            return _error_json(spec.error_code(str(code).strip()))
        except KeyError:
            raise ValueError(f"키움 공식 오류코드 표에 없는 코드: {code!r}") from None
    words = query.lower().split()
    found = [
        _error_json(item)
        for item in spec.error_codes()
        if all(word in f"{item.code} {item.message}".lower() for word in words)
    ]
    return {"total": len(found), "codes": found}


_ANNOTATIONS = {
    "read_only_hint": True,
    "destructive_hint": False,
    "idempotent_hint": True,
    "open_world_hint": False,
}

_TARGET_PROPERTY = {
    "type": "string",
    "description": "api_id(예: ka10081, ust20000) 또는 '모듈.메서드'(예: chart.stock_daily_chart)",
}


def spec_tools() -> list[LocalTool]:
    """The four spec tools. None of them touches ``api`` or the network.

    Returns:
        ``spec_search``, ``spec_show``, ``spec_snippet`` and ``spec_error_code``.
    """

    async def on_search(_api: Any, arguments: dict[str, Any]) -> dict[str, Any]:
        """Serve ``spec_search`` with :func:`search`."""
        return search(
            str(arguments.get("query", "")),
            market=str(arguments.get("market") or "all"),
            limit=arguments.get("limit", DEFAULT_LIMIT),
        )

    async def on_show(_api: Any, arguments: dict[str, Any]) -> dict[str, Any]:
        """Serve ``spec_show`` with :func:`show`."""
        return show(str(arguments.get("api_id", "")))

    async def on_snippet(_api: Any, arguments: dict[str, Any]) -> dict[str, Any]:
        """Serve ``spec_snippet`` with :func:`snippet`."""
        return snippet(str(arguments.get("api_id", "")))

    async def on_error_code(_api: Any, arguments: dict[str, Any]) -> dict[str, Any]:
        """Serve ``spec_error_code`` with :func:`error_code_lookup`."""
        return error_code_lookup(arguments.get("code"), str(arguments.get("query", "")))

    def tool(
        name: str, title: str, description: str, schema: dict[str, Any], handler: Any
    ) -> LocalTool:
        """A read-only, closed-world spec tool."""
        return LocalTool(
            name=name,
            title=title,
            description=description,
            input_schema=schema,
            annotations=types.ToolAnnotations(title=title, **_ANNOTATIONS),
            toolset="spec",
            handler=handler,
        )

    return [
        tool(
            SPEC_SEARCH,
            "TR 검색",
            "키움 TR(국내·미국주식)을 키워드로 찾는다(한글/영문/api_id, 모든 단어 일치). "
            "query 없이 "
            "부르면 메뉴별 TR 수를 돌려준다. 결과의 python 은 kiwoom-client 메서드 경로다.",
            {
                "type": "object",
                "properties": {
                    "query": {"type": "string", "description": "예: '일봉', '잔고', '미국 주문'"},
                    "market": {"type": "string", "enum": list(MARKETS), "default": "all"},
                    "limit": {
                        "type": "integer",
                        "default": DEFAULT_LIMIT,
                        "minimum": 1,
                        "maximum": MAX_LIMIT,
                    },
                },
            },
            on_search,
        ),
        tool(
            SPEC_SHOW,
            "TR 명세",
            "TR 하나의 요청·응답 필드(필수 여부·길이·설명·코드값)와 URL, "
            "kiwoom-client 메서드 경로.",
            {"type": "object", "properties": {"api_id": _TARGET_PROPERTY}, "required": ["api_id"]},
            on_show,
        ),
        tool(
            SPEC_SNIPPET,
            "호출 코드",
            "TR 하나를 kiwoom-client 로 부르는 파이썬 코드(모의투자 서버, 필수 필드는 인자, 선택 "
            "필드는 주석). 국내는 api.<모듈>.<메서드>(...), "
            "미국주식은 api.us.<모듈>.<메서드>(...).",
            {"type": "object", "properties": {"api_id": _TARGET_PROPERTY}, "required": ["api_id"]},
            on_snippet,
        ),
        tool(
            SPEC_ERROR_CODE,
            "오류코드",
            "키움 공식 오류코드(예: 8005, 8030). code 로 하나, query 로 메시지 검색, 둘 다 없으면 "
            "전체 표. kiwoom-client 가 내는 예외 클래스와 다음 할 일 힌트도 준다.",
            {
                "type": "object",
                "properties": {
                    "code": {"type": ["string", "integer"], "description": "예: 8005"},
                    "query": {"type": "string", "description": "예: 토큰, Appkey"},
                },
            },
            on_error_code,
        ),
    ]


def build_spec_only_server() -> tuple[Server, list[LocalTool]]:
    """The spec-only MCP server: the spec tools and the TR resource template.

    No client is built and nothing here opens a connection.

    Returns:
        ``(server, tools)``.
    """
    tools = spec_tools()
    by_name = {t.name: t for t in tools}
    listed = [t.to_mcp() for t in tools]
    app: Server = Server(
        "kiwoom-client",
        version=__version__,
        title="Kiwoom Securities REST API (spec only)",
        instructions=INSTRUCTIONS,
        website_url=WEBSITE_URL,
    )

    async def on_list_tools(
        _ctx: ServerRequestContext[Any], _params: types.PaginatedRequestParams | None
    ) -> types.ListToolsResult:
        """Handle ``tools/list``: the four spec tools."""
        return types.ListToolsResult(tools=listed)

    async def on_call_tool(
        _ctx: ServerRequestContext[Any], params: types.CallToolRequestParams
    ) -> types.CallToolResult:
        """Handle ``tools/call``; an unknown tool or bad argument is an error result."""
        try:
            local = by_name.get(params.name)
            if local is None:
                raise ValueError(f"Unknown tool: {params.name} — 명세 전용 모드의 도구가 아닙니다")
            result = await local.handler(None, params.arguments or {})
        except ValueError as exc:
            return types.CallToolResult(
                content=[types.TextContent(type="text", text=str(exc))], is_error=True
            )
        return types.CallToolResult(
            content=[types.TextContent(type="text", text=json.dumps(result, ensure_ascii=False))]
        )

    async def list_resources(_ctx: Any, _params: Any) -> types.ListResourcesResult:
        """Handle ``resources/list``: no static resources in spec-only mode."""
        return types.ListResourcesResult(resources=[])

    async def list_templates(_ctx: Any, _params: Any) -> types.ListResourceTemplatesResult:
        """Handle ``resources/templates/list``: the ``kiwoom://tr/{api_id}`` template."""
        return types.ListResourceTemplatesResult(
            resource_templates=[
                types.ResourceTemplate(
                    uri_template=TR_URI_TEMPLATE,
                    name="tr",
                    title="TR 명세",
                    description="api_id(예: ka10001) 하나의 요청·응답 필드와 코드값",
                    mime_type="application/json",
                )
            ]
        )

    async def read_resource(
        _ctx: Any, params: types.ReadResourceRequestParams
    ) -> types.ReadResourceResult:
        """Handle ``resources/read`` for ``kiwoom://tr/{api_id}``.

        Raises:
            ValueError: for any other URI or an unknown TR.
        """
        uri = str(params.uri)
        if not uri.startswith(TR_URI_PREFIX):
            raise ValueError(f"Unknown resource: {uri}")
        try:
            detail = tr_detail(uri[len(TR_URI_PREFIX) :])
        except KeyError as exc:
            raise ValueError(f"Unknown resource: {uri}") from exc
        text = json.dumps(detail, ensure_ascii=False, indent=2)
        return types.ReadResourceResult(
            contents=[types.TextResourceContents(uri=uri, mime_type="application/json", text=text)]
        )

    paginated = types.PaginatedRequestParams
    app.add_request_handler("tools/list", paginated, on_list_tools)
    app.add_request_handler("tools/call", types.CallToolRequestParams, on_call_tool)
    app.add_request_handler("resources/list", paginated, list_resources)
    app.add_request_handler("resources/templates/list", paginated, list_templates)
    app.add_request_handler("resources/read", types.ReadResourceRequestParams, read_resource)
    return app, tools


def run_spec_only_server() -> None:
    """Serve the spec-only server over stdio until the client disconnects."""
    logging.basicConfig(level=logging.INFO)
    app, tools = build_spec_only_server()
    logger.info(
        "명세 전용 모드 — 도구 %d개(%s), 키·네트워크 없음, 주문 도구 없음.",
        len(tools),
        ", ".join(t.name for t in tools),
    )

    async def _run() -> None:
        """Serve over stdio."""
        async with stdio_server() as (read_stream, write_stream):
            await app.run(read_stream, write_stream, app.create_initialization_options())

    asyncio.run(_run())
