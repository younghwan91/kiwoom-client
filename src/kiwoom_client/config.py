"""Central, typed defaults and the environment-variable registry.

Every default the client and the MCP server start from — server URLs,
timeouts, the per-TR rate limit, retries, the token expiry margin, the
WebSocket reconnect delay, the MCP order-safety defaults — and the name of
every ``KIWOOM_*`` environment variable live here, once.

The older names stay where they were and keep their values; they are now
aliases of what is defined here (``BaseClient.DEFAULT_TIMEOUT``,
``KiwoomWebSocket.PROD_WS_URL``, ``kiwoom_client.mcp.guard.ENV_VAR``,
``kiwoom_client.mcp.orders.policy.DEFAULT_DUPLICATE_WINDOW`` ...).

This module is **read-only documentation of the defaults**, not a runtime
switch: the dataclasses are frozen, and the values are copied into signatures
and class attributes when those modules are imported. To change a setting,
pass the constructor argument or set the environment variable, as before.

It imports nothing from :mod:`kiwoom_client` (stdlib only), so any module —
including the light ``mcp`` CLI modules that must not import ``mcp`` — can
import it without a cycle or an import-time cost.

How each variable is *parsed* deliberately stays in its own module
(:attr:`EnvVar.reader` names the function). The parsers differ on purpose:
``KIWOOM_MCP_ALLOW_LIVE_ORDERS`` accepts only ``true`` (case-insensitive),
while the other booleans accept ``true/false``, ``1/0``, ``yes/no`` ... —
folding them into one parser would loosen the live-order opt-in.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Literal

# --- defaults ----------------------------------------------------------------


@dataclass(frozen=True)
class ServerUrls:
    """Kiwoom endpoints. ``is_mock=True`` picks the ``mock`` ones."""

    #: Host of the live (실전투자) server.
    prod_host: str = "api.kiwoom.com"
    #: Host of the mock (모의투자) server.
    mock_host: str = "mockapi.kiwoom.com"
    #: REST base URL, live. Alias: ``BaseClient.PROD_URL``.
    rest_prod_url: str = "https://api.kiwoom.com"
    #: REST base URL, mock. Alias: ``BaseClient.MOCK_URL``.
    rest_mock_url: str = "https://mockapi.kiwoom.com"
    #: WebSocket URL, live. Alias: ``KiwoomWebSocket.PROD_WS_URL``.
    ws_prod_url: str = "wss://api.kiwoom.com:10000/api/dostk/websocket"
    #: WebSocket URL, mock. Alias: ``KiwoomWebSocket.MOCK_WS_URL``.
    ws_mock_url: str = "wss://mockapi.kiwoom.com:10000/api/dostk/websocket"
    #: US-stock (미국주식) WebSocket URL, live. Alias: ``KiwoomWebSocket.US_PROD_WS_URL``.
    ws_us_prod_url: str = "wss://api.kiwoom.com:10000/api/us/websocket"
    #: US-stock WebSocket URL, mock. Alias: ``KiwoomWebSocket.US_MOCK_WS_URL``.
    ws_us_mock_url: str = "wss://mockapi.kiwoom.com:10000/api/us/websocket"


@dataclass(frozen=True)
class HttpDefaults:
    """REST client defaults (``BaseClient``/``AsyncBaseClient`` and the facades)."""

    #: Seconds before an HTTP request gives up. Alias: ``BaseClient.DEFAULT_TIMEOUT``.
    timeout: float = 30.0
    #: Per-TR sustained requests/second (measured Kiwoom limit).
    #: Alias: ``BaseClient.DEFAULT_RATE_LIMIT``.
    rate_limit: float = 1.0
    #: Per-TR burst. Alias: ``BaseClient.DEFAULT_RATE_BURST``.
    rate_burst: int = 2
    #: Automatic retries on HTTP 429 / ``return_code`` 5 (and one token reissue).
    max_retries: int = 3
    #: Base seconds before a retry; attempt ``n`` waits ``retry_backoff * n``.
    retry_backoff: float = 1.1
    #: Safety limit on pages ``request_all`` fetches.
    max_pages: int = 100


@dataclass(frozen=True)
class TokenDefaults:
    """Access-token defaults (``KiwoomAuth``/``AsyncKiwoomAuth``)."""

    #: Reissue this many seconds before the token expires.
    #: Alias: ``KiwoomAuth.DEFAULT_EXPIRY_MARGIN``.
    expiry_margin: float = 60.0
    #: Seconds before a token issue/revoke request gives up.
    timeout: float = 30.0


@dataclass(frozen=True)
class WebSocketDefaults:
    """``KiwoomWebSocket`` defaults.

    No ping interval is set here on purpose: the client echoes the server's
    ``PING`` frames and leaves the transport keep-alive to the ``websockets``
    library's own defaults.
    """

    #: Seconds to wait before retrying a lost connection.
    reconnect_delay: float = 1.0
    #: Ceiling of the doubling wait between reconnect attempts.
    max_reconnect_delay: float = 60.0
    #: Seconds to wait for the LOGIN reply before giving up.
    login_timeout: float = 10.0


@dataclass(frozen=True)
class OrderSafetyDefaults:
    """Defaults of the MCP server's order gate.

    The settings themselves are :class:`kiwoom_client.mcp.orders.policy.OrderPolicy`
    (read with ``OrderPolicy.from_env``); only its default values live here.
    """

    #: Seconds a ``confirm_token`` from ``order_preview`` stays valid.
    confirm_ttl: int = 120
    #: Seconds within which the exact same order is refused again (0 = off).
    duplicate_window: int = 10
    #: Audit log path used by ``OrderPolicy.from_env`` when the variable is unset.
    audit_log: str = "~/.kiwoom-client/mcp-audit.jsonl"


@dataclass(frozen=True)
class ClientDefaults:
    """All the defaults above, in one value."""

    servers: ServerUrls = field(default_factory=ServerUrls)
    http: HttpDefaults = field(default_factory=HttpDefaults)
    token: TokenDefaults = field(default_factory=TokenDefaults)
    websocket: WebSocketDefaults = field(default_factory=WebSocketDefaults)
    order_safety: OrderSafetyDefaults = field(default_factory=OrderSafetyDefaults)


#: The package defaults. The names below are shortcuts into it.
DEFAULTS = ClientDefaults()
SERVERS = DEFAULTS.servers
HTTP = DEFAULTS.http
TOKEN = DEFAULTS.token
WEBSOCKET = DEFAULTS.websocket
ORDER_SAFETY = DEFAULTS.order_safety


#: Default path of the named auth profiles file (``kiwoom_client.profiles``).
PROFILES_FILE = "~/.kiwoom-client/profiles.json"


# --- environment variables ---------------------------------------------------

# Client (KiwoomAPI.from_env, the ``kiwoom`` CLI and the MCP server).
ENV_APP_KEY = "KIWOOM_APP_KEY"
ENV_APP_SECRET = "KIWOOM_APP_SECRET"
ENV_IS_MOCK = "KIWOOM_IS_MOCK"
ENV_TOKEN_CACHE = "KIWOOM_TOKEN_CACHE"
ENV_PROFILES_FILE = "KIWOOM_PROFILES_FILE"

# MCP server.
ENV_MCP_ALLOW_LIVE_ORDERS = "KIWOOM_MCP_ALLOW_LIVE_ORDERS"
ENV_MCP_READ_ONLY = "KIWOOM_MCP_READ_ONLY"
ENV_MCP_TOOLSETS = "KIWOOM_MCP_TOOLSETS"
ENV_MCP_MODE = "KIWOOM_MCP_MODE"
ENV_MCP_DEMO = "KIWOOM_MCP_DEMO"
ENV_MCP_SPEC_ONLY = "KIWOOM_MCP_SPEC_ONLY"
ENV_MCP_MASK_ACCOUNTS = "KIWOOM_MCP_MASK_ACCOUNTS"
ENV_MCP_MAX_ROWS = "KIWOOM_MCP_MAX_ROWS"

# MCP server order safety (kiwoom_client.mcp.orders.policy).
ENV_MCP_REQUIRE_CONFIRM = "KIWOOM_MCP_REQUIRE_CONFIRM"
ENV_MCP_MAX_ORDER_AMOUNT = "KIWOOM_MCP_MAX_ORDER_AMOUNT"
ENV_MCP_MAX_ORDER_QTY = "KIWOOM_MCP_MAX_ORDER_QTY"
ENV_MCP_ALLOWED_STOCKS = "KIWOOM_MCP_ALLOWED_STOCKS"
ENV_MCP_DAILY_ORDER_LIMIT = "KIWOOM_MCP_DAILY_ORDER_LIMIT"
ENV_MCP_DUPLICATE_WINDOW = "KIWOOM_MCP_DUPLICATE_WINDOW"
ENV_MCP_AUDIT_LOG = "KIWOOM_MCP_AUDIT_LOG"

#: Who reads a variable: the client library, or only the MCP server.
EnvScope = Literal["client", "mcp"]


@dataclass(frozen=True)
class EnvVar:
    """One ``KIWOOM_*`` environment variable."""

    #: The variable name.
    name: str
    #: What an unset (or blank) variable means, as the reader implements it.
    default: str
    #: ``"module:qualname"`` of the function that reads and validates it.
    reader: str
    #: One line on what it does.
    meaning: str
    scope: EnvScope = "mcp"


_CREDENTIALS_READER = "kiwoom_client._env:resolve_credentials"
_POLICY_READER = "kiwoom_client.mcp.orders.policy:OrderPolicy.from_env"

#: Every environment variable the package reads, client ones first.
ENV_VARS: tuple[EnvVar, ...] = (
    EnvVar(ENV_APP_KEY, "필수 (없으면 ValueError)", _CREDENTIALS_READER, "앱키", "client"),
    EnvVar(ENV_APP_SECRET, "필수 (없으면 ValueError)", _CREDENTIALS_READER, "앱 시크릿", "client"),
    EnvVar(
        ENV_IS_MOCK,
        "false = 실전투자 서버 (경고 로그)",
        _CREDENTIALS_READER,
        "true 면 모의투자 서버. true/false, 1/0, yes/no, y/n, on/off 외의 값은 ValueError",
        "client",
    ),
    EnvVar(
        ENV_TOKEN_CACHE,
        "없음 = 토큰을 메모리에만",
        _CREDENTIALS_READER,
        "토큰 파일 캐시 경로 (0600 JSON)",
        "client",
    ),
    EnvVar(
        ENV_PROFILES_FILE,
        PROFILES_FILE,
        "kiwoom_client.profiles:default_profiles_path",
        "이름 붙인 인증 프로필 파일 경로 (--profile, from_profile(); 비밀값 없음)",
        "client",
    ),
    EnvVar(
        ENV_MCP_ALLOW_LIVE_ORDERS,
        "false",
        "kiwoom_client.mcp.guard:live_orders_allowed",
        "실전투자에서 주문 도구를 등록하는 opt-in. 'true'(대소문자 무시)만 켠다",
    ),
    EnvVar(
        ENV_MCP_READ_ONLY,
        "false",
        "kiwoom_client.mcp.guard:read_only",
        "true 면 주문 도구를 하나도 등록하지 않는다 (모의투자 포함)",
    ),
    EnvVar(
        ENV_MCP_TOOLSETS,
        "전체",
        "kiwoom_client.mcp.toolsets:toolsets_from_env",
        "노출할 엔드포인트 모듈 (쉼표 구분)",
    ),
    EnvVar(
        ENV_MCP_MODE,
        "smart",
        "kiwoom_client.mcp.modes:mode_from_env",
        "tools/list 노출 방식: smart, full, discovery",
    ),
    EnvVar(
        ENV_MCP_DEMO,
        "false",
        "kiwoom_client.mcp.demo:demo_from_env",
        "true 면 데모 백엔드 (키 불필요, 연결 없음). auto = 키가 없을 때만",
    ),
    EnvVar(
        ENV_MCP_SPEC_ONLY,
        "false",
        "kiwoom_client.mcp.spec_only:spec_only_from_env",
        "true 면 명세 전용 (TR 검색·필드·코드 스니펫·오류코드 도구만, 키·네트워크·주문 도구 없음)",
    ),
    EnvVar(
        ENV_MCP_MASK_ACCOUNTS,
        "true",
        "kiwoom_client.mcp.masking:mask_from_env",
        "false 면 MCP 응답의 계좌번호를 가리지 않는다",
    ),
    EnvVar(
        ENV_MCP_MAX_ROWS,
        "없음 = 자르지 않음",
        "kiwoom_client.mcp.response_size:max_rows_from_env",
        "응답 리스트를 앞에서 N개만 남기는 서버 기본값 (양의 정수)",
    ),
    EnvVar(
        ENV_MCP_REQUIRE_CONFIRM,
        "실전 true, 모의 false",
        _POLICY_READER,
        "TR 주문 도구에 order_preview 의 confirm_token 요구",
    ),
    EnvVar(
        ENV_MCP_MAX_ORDER_AMOUNT,
        "없음 = 제한 없음",
        _POLICY_READER,
        "주문 1건의 최대 금액 (원)",
    ),
    EnvVar(
        ENV_MCP_MAX_ORDER_QTY,
        "없음 = 제한 없음",
        _POLICY_READER,
        "주문 1건의 최대 수량 (주)",
    ),
    EnvVar(
        ENV_MCP_ALLOWED_STOCKS,
        "없음 = 제한 없음",
        _POLICY_READER,
        "주문할 수 있는 종목코드 (쉼표 구분)",
    ),
    EnvVar(
        ENV_MCP_DAILY_ORDER_LIMIT,
        "없음 = 제한 없음",
        _POLICY_READER,
        "서버 프로세스가 하루(KST)에 보낼 수 있는 주문 수",
    ),
    EnvVar(
        ENV_MCP_DUPLICATE_WINDOW,
        str(ORDER_SAFETY.duplicate_window),
        _POLICY_READER,
        "같은 주문을 이 초 안에 다시 보내면 거부 (0 = 끔)",
    ),
    EnvVar(
        ENV_MCP_AUDIT_LOG,
        ORDER_SAFETY.audit_log,
        _POLICY_READER,
        "주문 감사 로그 JSONL 경로. off/false/0/no/none 이면 끔",
    ),
)

_BY_NAME: dict[str, EnvVar] = {var.name: var for var in ENV_VARS}


def env_var(name: str) -> EnvVar:
    """The registry entry for ``name``.

    Raises:
        KeyError: if the package does not read a variable of that name.
    """
    return _BY_NAME[name]
