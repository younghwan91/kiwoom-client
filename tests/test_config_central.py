"""kiwoom_client.config: the central defaults equal the values that used to be
hard-coded across the package, and every older name still resolves to them.

The refactor that introduced ``config`` was meant to change nothing at
runtime. These tests pin the literals so a later edit of ``config`` cannot
quietly move a default that trading daemons rely on.
"""

from __future__ import annotations

import ast
import dataclasses
import importlib
import inspect
from pathlib import Path

import pytest

from kiwoom_client import (
    AsyncKiwoomAPI,
    KiwoomAPI,
    _env,
    _errors,
    _redact,
    auth,
    base,
    config,
    profiles,
    websocket,
)
from kiwoom_client.demo import DemoWebSocket
from kiwoom_client.mcp import (
    demo,
    guard,
    masking,
    modes,
    response_size,
    spec_only,
    toolsets,
)
from kiwoom_client.mcp.orders import policy

PROD_URL = "https://api.kiwoom.com"
MOCK_URL = "https://mockapi.kiwoom.com"
PROD_WS_URL = "wss://api.kiwoom.com:10000/api/dostk/websocket"
MOCK_WS_URL = "wss://mockapi.kiwoom.com:10000/api/dostk/websocket"
AUDIT_LOG = "~/.kiwoom-client/mcp-audit.jsonl"


def _same(value: object, expected: object) -> None:
    """Equal *and* the same type: the generated docs print ``repr()`` of
    signature defaults, so ``30`` instead of ``30.0`` would show up there."""
    assert value == expected
    assert type(value) is type(expected)


def _defaults(fn) -> dict[str, object]:
    params = inspect.signature(fn).parameters
    return {
        name: p.default for name, p in params.items() if p.default is not inspect.Parameter.empty
    }


# --- server URLs ---------------------------------------------------------------


def test_server_urls_equal_the_old_literals():
    servers = config.SERVERS
    _same(servers.prod_host, "api.kiwoom.com")
    _same(servers.mock_host, "mockapi.kiwoom.com")
    _same(servers.rest_prod_url, PROD_URL)
    _same(servers.rest_mock_url, MOCK_URL)
    _same(servers.ws_prod_url, PROD_WS_URL)
    _same(servers.ws_mock_url, MOCK_WS_URL)


@pytest.mark.parametrize("cls", [base.BaseClient, base.AsyncBaseClient])
def test_old_rest_url_names_still_resolve(cls):
    _same(cls.PROD_URL, PROD_URL)
    _same(cls.MOCK_URL, MOCK_URL)


def test_old_websocket_url_names_still_resolve():
    _same(websocket.KiwoomWebSocket.PROD_WS_URL, PROD_WS_URL)
    _same(websocket.KiwoomWebSocket.MOCK_WS_URL, MOCK_WS_URL)
    assert websocket.KiwoomWebSocket("t").ws_url == PROD_WS_URL
    assert websocket.KiwoomWebSocket("t", is_mock=True).ws_url == MOCK_WS_URL


def test_rest_server_selection_unchanged():
    with base.BaseClient("k", "s") as live:
        assert live.base_url == PROD_URL
    with base.BaseClient("k", "s", is_mock=True) as mock:
        assert mock.base_url == MOCK_URL


def test_host_checks_unchanged():
    _same(_errors._PROD_HOST, "api.kiwoom.com")
    _same(_errors._MOCK_HOST, "mockapi.kiwoom.com")
    mock_text = "모의투자 서버(mockapi.kiwoom.com, is_mock=True)"
    live_text = "실전투자 서버(api.kiwoom.com, is_mock=False)"
    assert _errors.describe_server(MOCK_URL) == mock_text
    assert _errors.describe_server(PROD_URL) == live_text
    assert _redact.server_label(MOCK_URL) == "mock"
    assert _redact.server_label(PROD_URL) == "live"
    assert _redact.server_label("https://demo.kiwoom-client.invalid") == "demo"
    assert _redact.server_label("http://localhost:8080") == "custom"


# --- client defaults -----------------------------------------------------------


def test_http_defaults_equal_the_old_literals():
    http = config.HTTP
    _same(http.timeout, 30.0)
    _same(http.rate_limit, 1.0)
    _same(http.rate_burst, 2)
    _same(http.max_retries, 3)
    _same(http.retry_backoff, 1.1)
    _same(http.max_pages, 100)


@pytest.mark.parametrize("cls", [base.BaseClient, base.AsyncBaseClient])
def test_old_client_default_names_still_resolve(cls):
    _same(cls.DEFAULT_RATE_LIMIT, 1.0)
    _same(cls.DEFAULT_RATE_BURST, 2)
    _same(cls.DEFAULT_TIMEOUT, 30.0)
    # Added alongside, same values as the literals they replaced.
    _same(cls.DEFAULT_MAX_RETRIES, 3)
    _same(cls.DEFAULT_RETRY_BACKOFF, 1.1)
    _same(cls.DEFAULT_MAX_PAGES, 100)


@pytest.mark.parametrize("cls", [KiwoomAPI, AsyncKiwoomAPI])
def test_facade_signature_defaults_unchanged(cls):
    defaults = _defaults(cls.__init__)
    expected = {
        "base_url": None,
        "is_mock": False,
        "rate_limit": 1.0,
        "rate_burst": 2,
        "max_retries": 3,
        "retry_backoff": 1.1,
        "expiry_margin": 60.0,
        "validate_params": False,
        "timeout": 30.0,
        "token_cache": None,
    }
    assert set(defaults) == set(expected)
    for name, value in expected.items():
        _same(defaults[name], value)


@pytest.mark.parametrize("cls", [base.BaseClient, base.AsyncBaseClient])
def test_base_client_signature_defaults_unchanged(cls):
    defaults = _defaults(cls.__init__)
    _same(defaults["rate_limit"], 1.0)
    _same(defaults["rate_burst"], 2)
    _same(defaults["max_retries"], 3)
    _same(defaults["retry_backoff"], 1.1)
    _same(defaults["timeout"], 30.0)
    _same(_defaults(cls.request_all)["max_pages"], 100)


def test_token_defaults_equal_the_old_literals():
    _same(config.TOKEN.expiry_margin, 60.0)
    _same(config.TOKEN.timeout, 30.0)


@pytest.mark.parametrize("cls", [auth.KiwoomAuth, auth.AsyncKiwoomAuth])
def test_auth_defaults_unchanged(cls):
    _same(cls.DEFAULT_EXPIRY_MARGIN, 60.0)
    _same(cls.DEFAULT_TIMEOUT, 30.0)
    defaults = _defaults(cls.__init__)
    _same(defaults["expiry_margin"], 60.0)
    _same(defaults["timeout"], 30.0)


def test_token_request_bodies_are_still_plain_dicts():
    body = auth._token_request_body("k", "s")
    assert type(body) is dict
    assert body == {"grant_type": "client_credentials", "appkey": "k", "secretkey": "s"}
    revoke = auth._revoke_request_body("k", "s", "t")
    assert type(revoke) is dict
    assert revoke == {"appkey": "k", "secretkey": "s", "token": "t"}


def test_websocket_defaults_unchanged():
    _same(config.WEBSOCKET.reconnect_delay, 1.0)
    _same(websocket.KiwoomWebSocket.DEFAULT_RECONNECT_DELAY, 1.0)
    _same(_defaults(websocket.KiwoomWebSocket.__init__)["reconnect_delay"], 1.0)
    _same(_defaults(DemoWebSocket.__init__)["reconnect_delay"], 1.0)
    assert websocket.KiwoomWebSocket("t").reconnect_delay == 1.0


# --- MCP order-safety defaults -------------------------------------------------


def test_order_safety_defaults_equal_the_old_literals():
    _same(config.ORDER_SAFETY.confirm_ttl, 120)
    _same(config.ORDER_SAFETY.duplicate_window, 10)
    _same(config.ORDER_SAFETY.audit_log, AUDIT_LOG)
    _same(policy.DEFAULT_CONFIRM_TTL, 120)
    _same(policy.DEFAULT_DUPLICATE_WINDOW, 10)
    _same(policy.DEFAULT_AUDIT_LOG, AUDIT_LOG)


def test_order_policy_defaults_unchanged():
    bare = policy.OrderPolicy()
    assert bare.require_confirm is True
    _same(bare.confirm_ttl, 120)
    _same(bare.duplicate_window, 10)
    assert bare.audit_log is None

    live = policy.OrderPolicy.from_env(is_mock=False, env={})
    assert live.require_confirm is True
    assert live.max_order_amount is None
    assert live.max_order_qty is None
    assert live.allowed_stocks is None
    assert live.daily_order_limit is None
    _same(live.duplicate_window, 10)
    _same(live.audit_log, AUDIT_LOG)
    assert policy.OrderPolicy.from_env(is_mock=True, env={}).require_confirm is False


# --- environment variables -----------------------------------------------------

OLD_ENV_NAMES = [
    (_env.ENV_APP_KEY, "KIWOOM_APP_KEY"),
    (_env.ENV_APP_SECRET, "KIWOOM_APP_SECRET"),
    (_env.ENV_IS_MOCK, "KIWOOM_IS_MOCK"),
    (_env.ENV_TOKEN_CACHE, "KIWOOM_TOKEN_CACHE"),
    (profiles.ENV_PROFILES_FILE, "KIWOOM_PROFILES_FILE"),
    (guard.ENV_VAR, "KIWOOM_MCP_ALLOW_LIVE_ORDERS"),
    (guard.READ_ONLY_ENV, "KIWOOM_MCP_READ_ONLY"),
    (toolsets.ENV_VAR, "KIWOOM_MCP_TOOLSETS"),
    (modes.ENV_VAR, "KIWOOM_MCP_MODE"),
    (demo.ENV_VAR, "KIWOOM_MCP_DEMO"),
    (spec_only.ENV_VAR, "KIWOOM_MCP_SPEC_ONLY"),
    (masking.ENV_VAR, "KIWOOM_MCP_MASK_ACCOUNTS"),
    (response_size.ENV_VAR, "KIWOOM_MCP_MAX_ROWS"),
    (policy.REQUIRE_CONFIRM_ENV, "KIWOOM_MCP_REQUIRE_CONFIRM"),
    (policy.MAX_ORDER_AMOUNT_ENV, "KIWOOM_MCP_MAX_ORDER_AMOUNT"),
    (policy.MAX_ORDER_QTY_ENV, "KIWOOM_MCP_MAX_ORDER_QTY"),
    (policy.ALLOWED_STOCKS_ENV, "KIWOOM_MCP_ALLOWED_STOCKS"),
    (policy.DAILY_ORDER_LIMIT_ENV, "KIWOOM_MCP_DAILY_ORDER_LIMIT"),
    (policy.DUPLICATE_WINDOW_ENV, "KIWOOM_MCP_DUPLICATE_WINDOW"),
    (policy.AUDIT_LOG_ENV, "KIWOOM_MCP_AUDIT_LOG"),
]


@pytest.mark.parametrize(("old", "literal"), OLD_ENV_NAMES, ids=[n for _, n in OLD_ENV_NAMES])
def test_old_env_names_keep_their_values(old, literal):
    assert old == literal
    assert config.env_var(literal).name == literal


def test_registry_lists_every_variable_once():
    names = [var.name for var in config.ENV_VARS]
    assert len(names) == len(set(names))
    assert set(names) == {literal for _, literal in OLD_ENV_NAMES}
    with pytest.raises(KeyError):
        config.env_var("KIWOOM_NOT_A_VARIABLE")


def test_registry_scopes():
    client = {var.name for var in config.ENV_VARS if var.scope == "client"}
    assert client == {
        "KIWOOM_APP_KEY",
        "KIWOOM_APP_SECRET",
        "KIWOOM_IS_MOCK",
        "KIWOOM_TOKEN_CACHE",
        "KIWOOM_PROFILES_FILE",
    }
    assert {var.scope for var in config.ENV_VARS} == {"client", "mcp"}


@pytest.mark.parametrize("var", config.ENV_VARS, ids=lambda var: var.name)
def test_every_reader_resolves(var):
    module_name, sep, qualname = var.reader.partition(":")
    assert sep and qualname
    target: object = importlib.import_module(module_name)
    for part in qualname.split("."):
        target = getattr(target, part)
    assert callable(target)
    assert var.meaning
    assert var.default


def test_registry_defaults_match_the_readers():
    assert guard.live_orders_allowed(is_mock=False, env={}) is False
    assert guard.read_only({}) is False
    assert toolsets.toolsets_from_env({}) is None
    assert modes.mode_from_env({}) == modes.DEFAULT_MODE
    assert config.env_var("KIWOOM_MCP_MODE").default == modes.DEFAULT_MODE
    assert demo.demo_from_env({}) is False
    assert spec_only.spec_only_from_env({}) is False
    assert masking.mask_from_env({}) is True
    assert response_size.max_rows_from_env({}) is None
    window = config.env_var("KIWOOM_MCP_DUPLICATE_WINDOW").default
    assert int(window) == policy.OrderPolicy.from_env(is_mock=False, env={}).duplicate_window
    assert config.env_var("KIWOOM_MCP_AUDIT_LOG").default == AUDIT_LOG


@pytest.mark.parametrize("value", ["1", "yes", "y", "on"])
def test_live_order_opt_in_parsing_was_not_folded_into_parse_bool(value):
    """The registry keeps the readers apart on purpose: the live-order opt-in
    accepts only "true", where the other booleans also take 1/yes/on."""
    assert guard.live_orders_allowed(is_mock=False, env={guard.ENV_VAR: value}) is False
    assert guard.read_only({guard.READ_ONLY_ENV: value}) is True


# --- the module itself ---------------------------------------------------------


def test_defaults_are_frozen_and_composed():
    with pytest.raises(dataclasses.FrozenInstanceError):
        config.HTTP.timeout = 1.0
    assert config.DEFAULTS.servers is config.SERVERS
    assert config.DEFAULTS.http is config.HTTP
    assert config.DEFAULTS.token is config.TOKEN
    assert config.DEFAULTS.websocket is config.WEBSOCKET
    assert config.DEFAULTS.order_safety is config.ORDER_SAFETY
    assert config.ClientDefaults() == config.DEFAULTS


def test_config_imports_nothing_from_the_package():
    """Stdlib only, so every module (and the light MCP CLI path) can import it
    without a cycle or an import-time cost."""
    tree = ast.parse(Path(config.__file__).read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom):
            assert node.level == 0
            assert node.module is not None
            assert not node.module.startswith("kiwoom_client")
        elif isinstance(node, ast.Import):
            assert not any(alias.name.startswith("kiwoom_client") for alias in node.names)
