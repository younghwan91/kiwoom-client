"""``kiwoom-client-mcp --spec-only`` / ``KIWOOM_MCP_SPEC_ONLY``: keyless TR spec server.

Only the four spec tools and the ``kiwoom://tr/{api_id}`` template; no client,
no network, no order tool, keys ignored.
"""

from __future__ import annotations

import ast
import json

import pytest
from mcp import types

import kiwoom_client
from kiwoom_client import spec
from kiwoom_client.mcp import cli, spec_tools
from kiwoom_client.mcp import server as mcp_server
from kiwoom_client.mcp.client_config import APP_KEY_PLACEHOLDER, CLIENTS, render
from kiwoom_client.mcp.doctor import Overrides, diagnose
from kiwoom_client.mcp.spec_only import ENV_VAR, spec_only_from_env
from kiwoom_client.mcp.tools import GUARDED_MODULES, discover_rest_tools
from tests.demo_support import no_network  # noqa: F401

SPEC_TOOL_NAMES = {"spec_search", "spec_show", "spec_snippet", "spec_error_code"}


@pytest.fixture
def no_client(monkeypatch):
    """Fail if anything builds a Kiwoom client (the only thing that could reach Kiwoom)."""

    def refuse(*_args, **_kwargs):
        raise AssertionError("spec-only mode built a Kiwoom client")

    monkeypatch.setattr(kiwoom_client.AsyncKiwoomAPI, "__init__", refuse)
    monkeypatch.setattr(kiwoom_client.KiwoomAPI, "__init__", refuse)


def _handler(app, method):
    return app.get_request_handler(method).handler


async def _call(app, name: str, arguments: dict) -> types.CallToolResult:
    return await _handler(app, "tools/call")(
        None, types.CallToolRequestParams(name=name, arguments=arguments)
    )


async def _call_json(app, name: str, arguments: dict):
    result = await _call(app, name, arguments)
    assert not result.is_error, result.content[0].text
    return json.loads(result.content[0].text)


# --- the switch ------------------------------------------------------------------


@pytest.mark.parametrize(("value", "expected"), [("", False), ("true", True), ("0", False)])
def test_env_switch(value, expected):
    assert spec_only_from_env({ENV_VAR: value}) is expected


def test_env_switch_rejects_a_typo():
    with pytest.raises(ValueError, match=ENV_VAR):
        spec_only_from_env({ENV_VAR: "ture"})


# --- tool list: no order tool, no tool that reaches Kiwoom -----------------------


async def test_lists_only_the_spec_tools(no_client):
    app, _tools = spec_tools.build_spec_only_server()
    listed = await _handler(app, "tools/list")(None, types.PaginatedRequestParams())
    names = {tool.name for tool in listed.tools}
    assert names == SPEC_TOOL_NAMES
    for tool in listed.tools:
        assert tool.annotations.read_only_hint is True
        assert tool.annotations.destructive_hint is False
        assert tool.annotations.open_world_hint is False
    every_tr_tool = {s.tool_name for s in discover_rest_tools()}
    assert not names & every_tr_tool
    assert not {n for n in names if n.split("_")[0] in GUARDED_MODULES}
    assert not names & {"call_tool", "place_order", "modify_order", "cancel_order"}


async def test_only_the_tr_template_is_a_resource(no_client):
    app, _tools = spec_tools.build_spec_only_server()
    listed = await _handler(app, "resources/list")(None, types.PaginatedRequestParams())
    assert listed.resources == []
    templates = await _handler(app, "resources/templates/list")(
        None, types.PaginatedRequestParams()
    )
    assert [t.uri_template for t in templates.resource_templates] == ["kiwoom://tr/{api_id}"]
    read = await _handler(app, "resources/read")(
        None, types.ReadResourceRequestParams(uri="kiwoom://tr/ust20000")
    )
    assert json.loads(read.contents[0].text)["api_id"] == "ust20000"
    with pytest.raises(ValueError):
        await _handler(app, "resources/read")(
            None, types.ReadResourceRequestParams(uri="kiwoom://guide")
        )
    assert app.get_request_handler("prompts/list") is None


@pytest.mark.usefixtures("no_network", "no_client")
async def test_every_tool_runs_without_http(httpx_mock):
    app, _tools = spec_tools.build_spec_only_server()
    calls = {
        "spec_search": {"query": "일봉"},
        "spec_show": {"api_id": "ka10081"},
        "spec_snippet": {"api_id": "ust20000"},
        "spec_error_code": {"code": "8005"},
    }
    for name, arguments in calls.items():
        await _call_json(app, name, arguments)
    await _call_json(app, "spec_search", {})
    await _call_json(app, "spec_error_code", {})
    assert httpx_mock.get_requests() == []


async def test_unknown_tool_is_an_error_result():
    app, _tools = spec_tools.build_spec_only_server()
    result = await _call(app, "order_buy_order", {"params": {}})
    assert result.is_error and "Unknown tool" in result.content[0].text


# --- search / show ---------------------------------------------------------------


async def test_search_covers_domestic_and_us():
    app, _tools = spec_tools.build_spec_only_server()
    domestic = await _call_json(app, "spec_search", {"query": "일봉", "market": "domestic"})
    assert domestic["trs"][0]["api_id"] == "ka10081"
    assert domestic["trs"][0]["python"] == "api.chart.stock_daily_chart"
    us = await _call_json(app, "spec_search", {"query": "daily chart", "market": "us"})
    assert [tr["python"] for tr in us["trs"]] == ["api.us.chart.daily_chart"]
    assert {tr["market"] for tr in us["trs"]} == {"us"}
    overview = await _call_json(app, "spec_search", {})
    assert overview["total"] == len(spec.api_ids())
    bad = await _call(app, "spec_search", {"query": "x", "market": "eu"})
    assert bad.is_error


async def test_show_has_descriptions_and_codes():
    app, _tools = spec_tools.build_spec_only_server()
    detail = await _call_json(app, "spec_show", {"api_id": "chart.stock_daily_chart"})
    assert detail["api_id"] == "ka10081" and detail["market"] == "domestic"
    assert detail["required_fields"] == ["stk_cd", "base_dt", "upd_stkpc_tp"]
    assert any(f.get("desc") for f in detail["request"])
    us_order = await _call_json(app, "spec_show", {"api_id": "ust20000"})
    trde_tp = next(f for f in us_order["request"] if f["id"] == "trde_tp")
    assert trde_tp["codes"]
    missing = await _call(app, "spec_show", {"api_id": "zz99999"})
    assert missing.is_error and "spec_search" in missing.content[0].text


# --- snippets --------------------------------------------------------------------


def _call_node(code: str) -> ast.Call:
    """The ``resp = api....(...)`` call in a snippet."""
    tree = ast.parse(code)
    (assign,) = [
        n for n in tree.body if isinstance(n, ast.Assign) and ast.unparse(n.targets[0]) == "resp"
    ]
    assert isinstance(assign.value, ast.Call)
    return assign.value


def test_domestic_snippet():
    out = spec_tools.snippet("ka10081")
    assert out["python"] == "api.chart.stock_daily_chart"
    call = _call_node(out["code"])
    assert ast.unparse(call.func) == "api.chart.stock_daily_chart"
    assert [kw.arg for kw in call.keywords] == list(spec.get("ka10081").required_fields)
    assert "is_mock=True" in out["code"]
    assert "주의" not in out["code"]  # a lookup, not an order


def test_us_snippet_uses_api_us_and_warns_about_real_orders():
    out = spec_tools.snippet("ust20000")
    call = _call_node(out["code"])
    assert ast.unparse(call.func) == "api.us.order.buy_order"
    assert {kw.arg for kw in call.keywords} == set(spec.get("ust20000").required_fields)
    assert "is_mock=True" in out["code"] and "실제 주문" in out["code"]
    assert "검증되지 않았습니다" in out["code"]


def test_snippet_spells_keyword_fields_with_an_underscore():
    call = _call_node(spec_tools.snippet("usa21670")["code"])
    assert "from_" in {kw.arg for kw in call.keywords}


def test_snippet_method_exists_on_the_client():
    for api_id in ("ka10081", "ust20000", "usa06012", "kt10000"):
        path = spec_tools.snippet(api_id)["python"].removeprefix("api.")
        module, _, method = path.rpartition(".")
        assert spec.endpoint_index()[(module, method)] == api_id


@pytest.mark.parametrize("api_id", sorted(a for a in spec.api_ids()))
def test_every_snippet_compiles_or_explains(api_id):
    try:
        out = spec_tools.snippet(api_id)
    except ValueError as exc:
        assert api_id in str(exc)
        return
    compile(out["code"], f"<{api_id}>", "exec")


def test_realtime_snippet_subscribes():
    code = spec_tools.snippet("0B")["code"]
    compile(code, "<0B>", "exec")
    assert 'ws.subscribe("0B"' in code and "is_mock=True" in code


# --- error codes -----------------------------------------------------------------


async def test_error_code_lookup():
    app, _tools = spec_tools.build_spec_only_server()
    one = await _call_json(app, "spec_error_code", {"code": 8005})
    assert one["code"] == 8005 and one["message"] == spec.error_code(8005).message
    assert one["exception"] == spec.error_code(8005).exception.__name__
    found = await _call_json(app, "spec_error_code", {"query": "appkey"})
    assert found["total"] >= 1 and all("appkey" in c["message"].lower() for c in found["codes"])
    everything = await _call_json(app, "spec_error_code", {})
    assert everything["total"] == len(spec.error_codes())
    missing = await _call(app, "spec_error_code", {"code": "1"})
    assert missing.is_error


# --- CLI -------------------------------------------------------------------------


@pytest.fixture
def captured(monkeypatch):
    calls: list[str] = []
    monkeypatch.setattr(mcp_server, "run_server", lambda **kw: calls.append("server"))
    monkeypatch.setattr(spec_tools, "run_spec_only_server", lambda: calls.append("spec"))
    for name in ("KIWOOM_APP_KEY", "KIWOOM_APP_SECRET", "KIWOOM_MCP_DEMO", ENV_VAR):
        monkeypatch.delenv(name, raising=False)
    return calls


def test_cli_spec_only_needs_no_key(captured, capsys):
    cli.main(["--spec-only"])
    assert captured == ["spec"]
    assert capsys.readouterr().err == ""


def test_cli_spec_only_from_env(captured, monkeypatch):
    monkeypatch.setenv(ENV_VAR, "true")
    cli.main([])
    assert captured == ["spec"]


@pytest.mark.usefixtures("no_client")
def test_cli_spec_only_ignores_keys_and_says_so(captured, monkeypatch, capsys):
    monkeypatch.setenv("KIWOOM_APP_KEY", "real-key")
    monkeypatch.setenv("KIWOOM_APP_SECRET", "real-secret")
    cli.main(["--spec-only"])
    assert captured == ["spec"]
    assert "쓰지 않습니다" in capsys.readouterr().err


def test_cli_spec_only_wins_over_demo(captured, capsys):
    cli.main(["--spec-only", "--demo"])
    assert captured == ["spec"]
    assert "우선" in capsys.readouterr().err


def test_demo_auto_is_unchanged(captured, monkeypatch):
    """No keys + KIWOOM_MCP_DEMO=auto still means demo; spec-only is explicit only."""
    monkeypatch.setenv("KIWOOM_MCP_DEMO", "auto")
    cli.main([])
    assert captured == ["server"]


def test_cli_bad_env_exits(captured, monkeypatch):
    monkeypatch.setenv(ENV_VAR, "maybe")
    with pytest.raises(SystemExit):
        cli.main([])
    assert captured == []


@pytest.mark.parametrize("client", CLIENTS)
def test_config_snippets(client, capsys):
    cli.main(["config", client, "--spec-only"])
    out = capsys.readouterr()
    assert "--spec-only" in out.out and "--demo" not in out.out
    assert APP_KEY_PLACEHOLDER not in out.out and "KIWOOM_" not in out.out
    assert "명세 전용" in out.err
    if out.out.lstrip().startswith("{"):
        json.loads(out.out)
    if client == "codex":
        tomllib = pytest.importorskip("tomllib")
        tomllib.loads(out.out)


def test_config_spec_only_excludes_demo_and_live():
    with pytest.raises(SystemExit):
        cli.main(["config", "cursor", "--spec-only", "--demo"])
    assert "--spec-only" in render("cursor", spec_only=True).body


# --- doctor ----------------------------------------------------------------------


def _not_called(*_args, **_kwargs):
    raise AssertionError("doctor issued a token in spec-only mode")


@pytest.mark.parametrize(
    "env", [{}, {"KIWOOM_APP_KEY": "k", "KIWOOM_APP_SECRET": "s"}], ids=["no-keys", "keys"]
)
def test_doctor_spec_only(env):
    report = diagnose(
        env=env, flags=Overrides(spec_only=True), check_auth=True, issue_token=_not_called
    )
    text = report.render()
    assert not report.failed, text
    assert "명세 전용 모드" in text and "도구 4개" in text
    assert ("쓰지 않음" in text) is bool(env)


def test_doctor_reads_the_env_switch():
    report = diagnose(env={ENV_VAR: "true"}, issue_token=_not_called)
    assert not report.failed and "명세 전용 모드" in report.render()
