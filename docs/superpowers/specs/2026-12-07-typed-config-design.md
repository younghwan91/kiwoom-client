# 설정 값 중앙화 (typed config) — 설계

- 날짜: 2026-12-07
- 브랜치: `refactor/typed-configs-and-schemas` (기준 `origin/main` f76a171)
- 성격: **동작을 바꾸지 않는 내부 리팩터**. 공개 이름·기본값·환경변수 해석 규칙·에러 메시지는 그대로다.

## 배경

`src/kiwoom_client` 곳곳에 서버 URL, 타임아웃, 레이트리밋, 재시도 횟수, 토큰 만료 여유, WebSocket 재접속 간격,
MCP 주문 안전 기본값, `KIWOOM_*` 환경변수 이름이 각 모듈의 리터럴로 흩어져 있었다. 같은 값이 두 군데 이상 적힌
곳도 있다(`30.0` 이 `base.py`·`auth.py` 에 네 번, `"api.kiwoom.com"` 이 `base.py`·`websocket.py`·`_errors.py`·`_redact.py`
에). 한 곳을 고치고 다른 곳을 잊으면, `>=` 로 핀을 건 실매매 데몬(scalp-it·daytrade-it·quant-airflow)이 다음 재빌드 때
조용히 다른 기본값을 받는다.

목표: 기본값과 환경변수 이름을 **한 모듈(`kiwoom_client.config`)에 타입 있는 형태로** 모으고, 기존 모듈은 거기서
값을 읽게 한다. 외부에서 보이는 것은 하나도 바꾸지 않는다.

## 조사 (변경 전, f76a171 기준)

### 클라이언트 기본값

| 위치 | 이름 | 값 | 이번에 |
|---|---|---|---|
| `base.py:155` | `_ClientCore.PROD_URL` | `"https://api.kiwoom.com"` | 이동 (별칭 유지) |
| `base.py:156` | `_ClientCore.MOCK_URL` | `"https://mockapi.kiwoom.com"` | 이동 (별칭 유지) |
| `base.py:159` | `DEFAULT_RATE_LIMIT` | `1.0` | 이동 (별칭 유지) |
| `base.py:160` | `DEFAULT_RATE_BURST` | `2` | 이동 (별칭 유지) |
| `base.py:162` | `DEFAULT_TIMEOUT` | `30.0` | 이동 (별칭 유지) |
| `base.py:299,495` · `__init__.py:175,426` | `max_retries=` | `3` | 이동 (`DEFAULT_MAX_RETRIES` 추가) |
| `base.py:300,496` · `__init__.py:176,427` | `retry_backoff=` | `1.1` | 이동 (`DEFAULT_RETRY_BACKOFF` 추가) |
| `base.py:439,623` | `request_all(max_pages=)` | `100` | 이동 (`DEFAULT_MAX_PAGES` 추가) |
| `base.py:165` | `TOKEN_ERROR_STATUSES` | `(401,)` | 남김 — 프로토콜 판정 규칙이지 설정이 아니다 |
| `base.py:172` | `TOKEN_ERROR_RETURN_CODES` | `frozenset({3})` | 남김 (같은 이유) |
| `base.py:371,559` / `405,591` | 429 / `return_code == 5` 재시도 판정 | 리터럴 | 남김 (같은 이유) |
| `auth.py:97` | `_TokenCache.DEFAULT_EXPIRY_MARGIN` | `60.0` | 이동 (별칭 유지) |
| `auth.py:257,376` | `KiwoomAuth`/`AsyncKiwoomAuth` `timeout=` | `30.0` | 이동 (`_TokenCache.DEFAULT_TIMEOUT` 추가) |
| `auth.py:20` | `_KST` | `UTC+9` | 남김 — 키움 응답 형식의 사실이다 |
| `websocket.py:92` | `KiwoomWebSocket.PROD_WS_URL` | `"wss://api.kiwoom.com:10000/api/dostk/websocket"` | 이동 (별칭 유지) |
| `websocket.py:93` | `KiwoomWebSocket.MOCK_WS_URL` | `"wss://mockapi.kiwoom.com:10000/api/dostk/websocket"` | 이동 (별칭 유지) |
| `websocket.py:100` | `reconnect_delay=` | `1.0` | 이동 (`DEFAULT_RECONNECT_DELAY` 추가) |
| `websocket.py` | ping 간격 | 지정 안 함 (`websockets` 기본값, 서버 `PING` 은 그대로 echo) | 남김 — 지정하면 동작이 바뀐다 |
| `demo/websocket.py:230` | `DemoWebSocket(reconnect_delay=)` | `1.0` | 이동 (`KiwoomWebSocket.DEFAULT_RECONNECT_DELAY`) |
| `_errors.py:35-36` | `_PROD_HOST`/`_MOCK_HOST` | `"api.kiwoom.com"`/`"mockapi.kiwoom.com"` | 이동 (별칭 유지) |
| `_redact.py:38,40` | `server_label` 의 호스트 리터럴 | 같음 | 이동 (검사 순서 유지: mock 먼저) |
| `rate_limiter.py` | — | 기본값 없음 (호출자가 `rate` 를 넘김) | 해당 없음 |
| `_token_file.py:35` | `_VERSION` | `1` | 남김 — 파일 형식 버전 |
| `demo/backend.py:57,63,64` | `DEMO_BASE_URL`, `CHART_PAGE`, `MINUTE_PAGE` | `"https://demo.kiwoom-client.invalid"`, `300`, `900` | 남김 — 데모 백엔드 내부 |
| `demo/websocket.py:38,41` | `DEMO_WS_URL`, `TICK_INTERVAL` | `"demo://kiwoom-client.invalid/websocket"`, `0.2` | 남김 (같은 이유) |
| `demo/market.py:27-35`, `demo/paper.py:19-20` | 합성 시세·수수료율 | 여러 값 | 남김 (같은 이유) |

### 환경변수

| 위치 | 상수 | 변수 | 해석 함수 · 비었을 때 | 이번에 |
|---|---|---|---|---|
| `_env.py:22` | `ENV_APP_KEY` | `KIWOOM_APP_KEY` | `resolve_credentials` · 필수 | 이름 이동 |
| `_env.py:23` | `ENV_APP_SECRET` | `KIWOOM_APP_SECRET` | 같음 · 필수 | 이름 이동 |
| `_env.py:24` | `ENV_IS_MOCK` | `KIWOOM_IS_MOCK` | `parse_bool` · `false` + 경고 | 이름 이동 |
| `_env.py:25` | `ENV_TOKEN_CACHE` | `KIWOOM_TOKEN_CACHE` | 그대로 · 없음 | 이름 이동 |
| `mcp/guard.py:16` | `ENV_VAR` | `KIWOOM_MCP_ALLOW_LIVE_ORDERS` | `live_orders_allowed` · **`"true"` 만** 켬 | 이름 이동 (로직 불변) |
| `mcp/guard.py:20` | `READ_ONLY_ENV` | `KIWOOM_MCP_READ_ONLY` | `read_only` (`parse_bool`) · false | 이름 이동 |
| `mcp/toolsets.py:20` | `ENV_VAR` | `KIWOOM_MCP_TOOLSETS` | `toolsets_from_env` · 전체 | 이름 이동 |
| `mcp/modes.py:23` | `ENV_VAR` | `KIWOOM_MCP_MODE` | `mode_from_env` · `smart` | 이름 이동 |
| `mcp/demo.py:18` | `ENV_VAR` | `KIWOOM_MCP_DEMO` | `demo_from_env` · false (`auto` 허용) | 이름 이동 |
| `mcp/masking.py:20` | `ENV_VAR` | `KIWOOM_MCP_MASK_ACCOUNTS` | `mask_from_env` · true | 이름 이동 |
| `mcp/response_size.py:20` | `ENV_VAR` | `KIWOOM_MCP_MAX_ROWS` | `max_rows_from_env` · 없음 | 이름 이동 |
| `mcp/orders/policy.py:18` | `REQUIRE_CONFIRM_ENV` | `KIWOOM_MCP_REQUIRE_CONFIRM` | `OrderPolicy.from_env` · 실전 true/모의 false | 이름 이동 |
| `mcp/orders/policy.py:24-30` | `MAX_ORDER_AMOUNT_ENV` 등 4개 | `KIWOOM_MCP_MAX_ORDER_AMOUNT`·`_MAX_ORDER_QTY`·`_ALLOWED_STOCKS`·`_DAILY_ORDER_LIMIT` | 같음 · 제한 없음 | 이름 이동 |
| `mcp/orders/policy.py:32-33` | `DUPLICATE_WINDOW_ENV`, `DEFAULT_DUPLICATE_WINDOW` | `KIWOOM_MCP_DUPLICATE_WINDOW` | 같음 · `10` | 이름·기본값 이동 |
| `mcp/orders/policy.py:36-37` | `AUDIT_LOG_ENV`, `DEFAULT_AUDIT_LOG` | `KIWOOM_MCP_AUDIT_LOG` | 같음 · `~/.kiwoom-client/mcp-audit.jsonl` | 이름·기본값 이동 |
| `mcp/orders/policy.py:21` | `DEFAULT_CONFIRM_TTL` | (환경변수 없음) | `120` 초 | 기본값 이동 |
| `cli.py:116` | 리터럴 | `"KIWOOM_APP_KEY"` | — | 남김 (후속) |
| `mcp/cli.py:285-286` | 리터럴 | `"KIWOOM_APP_KEY"`/`"KIWOOM_APP_SECRET"` | — | 남김 (후속) |
| `mcp/cli.py:51-70` | `--help` epilog 문자열 | 변수 이름·기본값 설명 | — | 남김 (후속, 문서 문자열) |
| `mcp/client_config.py:78-88` | 스니펫 dict 키 리터럴 | `KIWOOM_APP_KEY`·`_SECRET`·`_IS_MOCK`·`KIWOOM_MCP_TOOLSETS`·`KIWOOM_MCP_MODE` | — | 남김 (후속) |
| `mcp/server.py:467-468` | 데모 모드에서 감사 로그 끔 | `AUDIT_LOG_ENV` → `"off"` | — | 그대로 (이미 상수 사용) |

### MCP 도구 한도 (남김)

| 위치 | 값 |
|---|---|
| `mcp/condition_search_session.py:22` | `RESPONSE_TIMEOUT = 15.0` |
| `mcp/intents/limits.py:13,16` | `DEFAULT_ROWS = 20`, `MAX_ROWS = 500` |
| `mcp/intents/chart.py:31-32` | `60` / `500` |
| `mcp/intents/conditions.py:22-24` | `50` / `300` / `MAX_PAGES = 10` |
| `mcp/intents/movers.py:116-117,133` | `20` / `100`, `max_pages=3` |
| `mcp/intents/flow.py:47-48` | `20` / `250` |
| `mcp/intents/orders.py:26-27` | `50` / `200` |
| `mcp/intents/watch.py:25-27` | `10` / `60` / `MAX_STOCKS = 10` |
| `mcp/intents/quotes.py:19`, `resolve.py:23`, `portfolio.py:33`, `common.py:15` | `20`, `8`, `10`, `10` |
| `mcp/discovery.py:33-34` | `DEFAULT_LIMIT = 20`, `MAX_LIMIT = 50` |
| `mcp/schema.py:99` | `_RESPONSE_PREVIEW = 6` |
| `mcp/doctor.py:50` | `MCP_MAJOR = 2` |
| `mcp/server.py:51`, `mcp/client_config.py:34` | 문서·릴리스 URL |

## 설계

### `kiwoom_client.config` (새 모듈, 표준 라이브러리만)

```text
@dataclass(frozen=True)  -- 개요 (실제 코드는 src/kiwoom_client/config.py)
class ServerUrls:      prod_host, mock_host, rest_prod_url, rest_mock_url, ws_prod_url, ws_mock_url
class HttpDefaults:    timeout=30.0, rate_limit=1.0, rate_burst=2, max_retries=3, retry_backoff=1.1, max_pages=100
class TokenDefaults:   expiry_margin=60.0, timeout=30.0
class WebSocketDefaults: reconnect_delay=1.0
class OrderSafetyDefaults: confirm_ttl=120, duplicate_window=10, audit_log="~/.kiwoom-client/mcp-audit.jsonl"
class ClientDefaults:  servers, http, token, websocket, order_safety   (default_factory 로 조립)

DEFAULTS = ClientDefaults();  SERVERS/HTTP/TOKEN/WEBSOCKET/ORDER_SAFETY = DEFAULTS.<필드>

ENV_APP_KEY = "KIWOOM_APP_KEY"  ... ENV_MCP_AUDIT_LOG = "KIWOOM_MCP_AUDIT_LOG"   (18개)

@dataclass(frozen=True)
class EnvVar: name, default(비었을 때 의미, 문자열), reader("모듈:함수"), meaning, scope("client"|"mcp")
ENV_VARS: tuple[EnvVar, ...];  env_var(name) -> EnvVar  (없으면 KeyError)
```

원칙:

1. **값의 정본은 `config`, 옛 이름은 별칭**. `BaseClient.DEFAULT_TIMEOUT = HTTP.timeout`,
   `mcp.guard.ENV_VAR = ENV_MCP_ALLOW_LIVE_ORDERS` 처럼 옛 이름을 그 자리에 남겨 값만 `config` 에서 받는다.
   클래스 속성으로 남기므로 `self.PROD_URL` 을 읽는 코드(하위 클래스에서 덮어쓰는 경우 포함)는 그대로 동작한다.
2. **`config` 는 패키지 안의 아무것도 import 하지 않는다**(`dataclasses`·`typing` 만). 그래서 `_errors`(원래 "import
   없음"을 내세운 모듈)·`_redact`·`_env`·`mcp/modes` 같은 가벼운 모듈이 불러도 순환 import 도, `mcp` SDK 로딩도 없다.
   테스트가 AST 로 이를 검사한다.
3. **해석(파싱)은 각 모듈에 그대로 둔다.** 레지스트리는 어느 함수가 읽는지(`reader`)만 적는다. 해석 규칙이 일부러
   다르기 때문이다: `KIWOOM_MCP_ALLOW_LIVE_ORDERS` 는 `"true"`(대소문자 무시)만 켜고, 나머지 불리언은 `parse_bool`
   (`1/yes/on` 등 허용)이다. 하나의 파서로 합치면 실주문 opt-in 이 느슨해진다 — 하지 않는다. `reader` 를 함수 객체가
   아니라 `"모듈:이름"` 문자열로 둔 것도 같은 이유다: 객체로 들고 있으려면 `config` 가 `mcp` 모듈을 import 해야 한다.
4. **`OrderPolicy` 를 중복하지 않는다.** 주문 안전 설정의 스키마는 계속 `mcp/orders/policy.py` 의 `OrderPolicy`
   (frozen dataclass)다. `config.OrderSafetyDefaults` 는 그 **기본값 세 개**(`confirm_ttl`·`duplicate_window`·
   `audit_log`)만 들고, `policy.DEFAULT_*` 가 그것을 가리킨다.
5. **런타임 스위치가 아니다.** 값은 모듈 import 시점에 시그니처 기본값·클래스 속성으로 복사된다. dataclass 가 frozen
   이라 바꿀 수도 없다. 설정은 지금처럼 생성자 인자와 환경변수로 한다.
6. **타입까지 같게.** `scripts/gen_docs.py` 가 시그니처 기본값을 `repr()` 로 `llms-full.txt` 에 찍으므로 `30.0` 이
   `30` 이 되면 생성 문서가 달라진다. 모든 값은 원래 리터럴과 같은 타입(`float`/`int`/`str`)이다.

### TypedDict

`auth.py` 의 토큰 발급·폐기 요청 바디(`_token_request_body`, `_revoke_request_body`)에 `_TokenRequestBody`·
`_RevokeRequestBody` TypedDict 반환 타입을 붙였다(au10001/au10002 카탈로그 필드와 같다). 런타임에는 여전히 그냥 `dict`
이고 httpx `json=` 에 그대로 넘어간다. 그 밖의 dict(응답 JSON, 감사 로그 줄, `doctor` 설정 요약)는 모양이 TR·이벤트마다
달라 TypedDict 로 고정하면 오히려 거짓말이 되므로 두었다.

## 이번에 옮긴 것

- 새 모듈 `src/kiwoom_client/config.py`.
- `base.py`: `PROD_URL`·`MOCK_URL`·`DEFAULT_RATE_LIMIT`·`DEFAULT_RATE_BURST`·`DEFAULT_TIMEOUT` 를 `config` 에서 받음.
  `DEFAULT_MAX_RETRIES`·`DEFAULT_RETRY_BACKOFF`·`DEFAULT_MAX_PAGES` 를 **추가**하고 `max_retries=3`·`retry_backoff=1.1`·
  `max_pages=100` 리터럴을 그것으로 바꿈.
- `__init__.py`(`KiwoomAPI`/`AsyncKiwoomAPI`): `max_retries`·`retry_backoff` 기본값을 `BaseClient.DEFAULT_*` 로.
- `auth.py`: `DEFAULT_EXPIRY_MARGIN` 을 `config` 에서, `DEFAULT_TIMEOUT` **추가**, 요청 바디 TypedDict.
- `websocket.py`: WS URL 두 개를 `config` 에서, `DEFAULT_RECONNECT_DELAY` **추가**. `demo/websocket.py` 가 그것을 씀.
- `_errors.py`·`_redact.py`: 호스트 문자열을 `config.SERVERS` 에서.
- `_env.py`·`mcp/guard.py`·`mcp/toolsets.py`·`mcp/modes.py`·`mcp/demo.py`·`mcp/masking.py`·`mcp/response_size.py`·
  `mcp/orders/policy.py`: 환경변수 이름(과 policy 기본값 셋)을 `config` 에서.
- `tests/test_config_central.py`: 중앙 값 = 옛 리터럴(값과 타입), 옛 이름이 모두 살아 있음, 시그니처 기본값 불변,
  레지스트리 이름이 옛 상수 집합과 정확히 같음, 모든 `reader` 가 import 가능, 비었을 때 기본값이 실제 해석 함수와
  일치, 실주문 opt-in 이 여전히 `"true"` 만 받음, `config` 가 패키지를 import 하지 않음.

공개 이름은 지우거나 바꾼 것이 없고, 추가만 있다(`kiwoom_client.config` 모듈, 클래스 속성 `DEFAULT_MAX_RETRIES`·
`DEFAULT_RETRY_BACKOFF`·`DEFAULT_MAX_PAGES`·`DEFAULT_RECONNECT_DELAY`, `_TokenCache.DEFAULT_TIMEOUT`).
`kiwoom_client.__all__` 에는 넣지 않았다 — 넣으면 `llms-full.txt` 등 생성 문서가 바뀌어 `gen_docs.py` 재생성이 필요하다.

## 일부러 남긴 것 (후속 후보)

1. **생성 모듈 `domestic/*.py`·`*.pyi`**: TR 카탈로그에서 만든다. 손대면 `build_stubs.py`·`gen_docs.py` 재생성과
   생성물 비교 테스트가 엮인다.
2. **카탈로그 기반 스키마**(`spec/`, `mcp/schema.py`): 요청·응답 필드는 카탈로그가 정본이다. 설정이 아니다.
3. **프로토콜 판정 규칙**(`TOKEN_ERROR_STATUSES`, `TOKEN_ERROR_RETURN_CODES`, 429/`return_code 5`, 에러 코드 → 예외
   클래스 표): 바꿀 수 있는 설정처럼 보이게 만들면 안 된다.
4. **MCP intent 도구 한도**(위 표): 도구 입력 스키마(`count_schema(default, maximum)`)에 그대로 실려 에이전트에게 보이는
   값이다. 옮겨도 값은 같지만 파일 14개가 바뀌어 리뷰가 커진다. 다음 PR 에서 `config.McpToolLimits` 같은 묶음으로.
5. **남은 환경변수 리터럴**: `cli.py:116`, `mcp/cli.py:285-286`, `mcp/client_config.py:78-88`, `mcp/cli.py` 의 `--help`
   epilog, `mcp/doctor.py:216` 의 호스트 문구, `scripts/build_mcpb.py`·`mcpb/manifest.json`. 값은 같아 지금도 맞지만,
   상수로 바꾸면 레지스트리 하나만 고치면 되는 상태가 된다. 그 뒤에 "src 안에 `"KIWOOM_` 문자열 리터럴은 config 에만"
   을 검사하는 테스트를 붙이면 같은 종류의 흩어짐이 다시 생기지 않는다(지금은 위 리터럴 때문에 걸 수 없다).
6. **데모 백엔드 상수**(`demo/*`): 합성 데이터 생성기 내부 값이라 클라이언트 설정과 성격이 다르다.
7. **WebSocket ping 간격·연결 타임아웃**: 지금은 지정하지 않아 `websockets` 라이브러리 기본값을 쓴다. 값을 명시하면
   라이브러리 버전에 따라 동작이 달라질 수 있어 이번에는 "지정 안 함"으로 문서화만 했다.
8. **`kiwoom_client.__all__`·문서 노출**: `config` 를 공개 API 로 알리려면 `gen_docs.py` 재생성과 README/문서 한 절이
   필요하다.

## 호환성·마이그레이션

- 소비자 코드 변경 없음. `BaseClient.PROD_URL`, `KiwoomAuth.DEFAULT_EXPIRY_MARGIN`, `mcp.guard.ENV_VAR`,
  `mcp.orders.policy.DEFAULT_AUDIT_LOG` 등 옛 이름이 같은 값으로 남는다.
- 시그니처 기본값은 값·타입이 같다(`inspect.signature` 와 `gen_docs.py` 출력이 같음). `llms-full.txt` 재생성 불필요.
- 환경변수 이름·해석·에러 메시지 불변. 실주문 opt-in 가드(`mcp/guard.py`)는 상수 정의 두 줄만 별칭으로 바뀌었고
  판정 로직은 한 글자도 바뀌지 않았다. `.claude/hooks/live_order_guard.py` 는 건드리지 않았다.
- 새 코드는 `from kiwoom_client.config import HTTP` 처럼 `config` 에서 읽는 것을 권한다(옛 이름도 계속 지원).

## 위험과 확인 방법

| 위험 | 대응 |
|---|---|
| 순환 import (`_errors`·`_redact` 는 `base` 보다 먼저 로드된다) | `config` 는 패키지 import 가 없다. AST 테스트로 고정 |
| 값·타입이 미묘하게 달라짐 (`30` vs `30.0`) | 테스트가 값과 `type()` 을 둘 다 비교. 시그니처 기본값도 `inspect` 로 비교 |
| 가벼운 모듈의 import 비용 (`mcp/modes`·`policy` 는 "mcp import 없음") | `config` 는 stdlib 만 |
| 실주문 가드 약화 | 파서를 합치지 않음. 테스트가 `1/yes/y/on` 으로는 opt-in 이 안 켜짐을 확인 |
| ruff(I001 import 정렬, E501 100자 — 한글은 폭 2) · mypy | 손으로 확인. 이 PC 에서는 아무것도 실행하지 않았다(공용 PC 규칙). **CI 가 첫 실행이다** |
| 하위 클래스가 `PROD_URL` 등을 덮어쓰는 경우 | 클래스 속성으로 남기고 `self.PROD_URL` 읽기 그대로 |
