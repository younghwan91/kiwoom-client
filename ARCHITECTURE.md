# 아키텍처

kiwoom-client 0.5.0(`main` f76a171) 기준 구조 문서다. 사용법은 `README.md`, 키움 엔드포인트 목록은
`docs/endpoints.md`, MCP 서버 설계 의도는 `docs/superpowers/specs/2026-09-07-mcp-server-design.md` 를 본다.
`파일:줄` 표기는 이 커밋 기준이며, 코드가 바뀌면 줄 번호는 어긋날 수 있다.

## 한눈에 보기

```text
           사용자 코드 · kiwoom CLI · MCP 클라이언트(Claude 등)
                │                │                │
                ▼                ▼                ▼
        KiwoomAPI /       cli.py (조회 전용)   mcp/cli.py → mcp/server.py
        AsyncKiwoomAPI ◄──────────┴──────────────── (AsyncKiwoomAPI 사용)
                │
   _registry.ModuleRegistry  ── 지연 생성 ──►  domestic/* (TR 1개 = 메서드 1개, 182개)
                │                                      │
                │                     ValidatingClient (validate_params 일 때만)
                ▼                                      ▼
        auth.KiwoomAuth  ◄── token_provider ──  base.BaseClient.request
        (토큰 발급·캐시)                         (재시도 · TR별 속도 제한 · 오류 매핑)
                │                                      │
                └────────── httpx ─────────────────────┘
                                 │
           https://api.kiwoom.com  |  https://mockapi.kiwoom.com  |  demo.DemoBackend(MockTransport)

        websocket.KiwoomWebSocket ── wss://…:10000/api/dostk/websocket  (demo: DemoWebSocket)
```

- 응답은 키움이 보낸 그대로의 `dict`(값은 대부분 문자열)다. 숫자 변환·표 변환은 호출하는 쪽이
  `parsing.py`(`to_number`, `normalize`, `to_dataframe`, `to_ohlcv`)로 고른다.
- 동기(`KiwoomAPI`)와 비동기(`AsyncKiwoomAPI`)는 같은 `domestic/*` 모듈을 공유한다. 모듈은
  `base.ClientProtocol` 과 제네릭 `ResponseT` 에만 의존한다(`src/kiwoom_client/base.py:22-24`, `:137-149`).

## 디렉터리 구조

```text
kiwoom-client/
├── src/kiwoom_client/
│   ├── __init__.py          KiwoomAPI · AsyncKiwoomAPI 퍼사드, from_env · demo · stock_code, 재수출
│   ├── _registry.py         ModuleRegistry, MODULE_NAMES (엔드포인트 모듈 목록의 단일 출처)
│   ├── base.py              BaseClient · AsyncBaseClient (request, request_all), 오류 클래스
│   ├── auth.py              KiwoomAuth · AsyncKiwoomAuth (발급 · 폐기 · 만료 추적)
│   ├── _token_file.py       선택적 토큰 파일 캐시 (0600, 원자적 교체)
│   ├── rate_limiter.py      TR별 토큰 버킷
│   ├── websocket.py         KiwoomWebSocket (LOGIN · REG · PING · REAL · 재연결)
│   ├── parsing.py           to_number · normalize · to_dataframe · to_ohlcv
│   ├── stocks.py            ka10099 종목 목록 캐시와 이름 검색
│   ├── tick_size.py         KRX 호가단위 (krx-quant-core 의 정본)
│   ├── codes.py             코드값 Enum (Exchange, OrderType, Market …)
│   ├── cli.py               kiwoom 명령 (quote · chart · balance · find · endpoints)
│   ├── config.py            기본값과 환경변수 이름의 단일 출처 (frozen dataclass)
│   ├── _env.py · _errors.py · errors.py · _redact.py · _console.py
│   ├── domestic/            14개 REST 모듈 + condition_search (.pyi 스텁은 생성물)
│   ├── spec/                catalog.json(TR 요청·응답 필드), responses.py(생성 TypedDict), validation.py
│   ├── demo/                키 없는 가상 서버: backend · market · paper · websocket
│   └── mcp/                 MCP 서버 (cli · server · tools · schema · guard · modes · toolsets …)
│       ├── intents/         조회용 의도 도구 (stock_snapshot, get_portfolio, investor_flow …)
│       └── orders/          주문 안전장치 (policy · gate · confirm · audit · checks · fields · tools)
├── tests/                   pytest (HTTP 는 pytest-httpx 목). integration_*_smoke.py 는 실서버 스크립트라 수집 안 함
├── examples/                is_mock=True 예제 스크립트
├── docs/                    MkDocs 사이트 (한국어 + .en.md), cookbook · tutorials · reference(생성물)
├── scripts/                 생성기(gen_docs, build_stubs, build_spec_catalog …)와 점검 스크립트
├── mcpb/                    Claude Desktop 번들 (manifest.json, 서버 코드는 PyPI 에서 받음)
├── server.json              공식 MCP Registry 매니페스트
└── .github/workflows/       CI · 링크 점검 · 감사 · 배포 워크플로 8개
```

생성물(손으로 고치지 않는다): `docs/endpoints.md`, `docs/reference/*`, `llms*.txt`, `AGENTS.md`, `skills/`,
`src/kiwoom_client/domestic/*.pyi`, `src/kiwoom_client/spec/catalog.json`, `src/kiwoom_client/spec/responses.py`.
`scripts/` 의 생성기가 만들고, 테스트가 생성 결과와 비교한다.

## 데이터 흐름

### REST 호출 — `api.chart.stock_daily_chart(...)`

| 단계 | 하는 일 | 위치 |
|---|---|---|
| 1. 퍼사드 생성 | `BaseClient`(httpx.Client, TR별 limiter) 생성. `validate_params` 가 있으면 `ValidatingClient` 로 감싼다. `KiwoomAuth` 를 만들어 `token_provider` 로 꽂는다 | `src/kiwoom_client/__init__.py:183-199` |
| 2. 모듈 지연 생성 | `api.chart` 첫 접근 때 `Chart(self._client)` 를 한 번 만든다 | `src/kiwoom_client/_registry.py:352-357` |
| 3. 모듈 메서드 | kwargs 를 JSON 본문 그대로 `client.request("/api/dostk/chart", "ka10081", kwargs, cont_yn, next_key)` 로 넘긴다 | `src/kiwoom_client/domestic/chart.py:46-50` |
| 4. 선택 검증 | 카탈로그로 모르는 필드·빠진 필수 필드를 본다. `"error"` 면 보내기 전에 `KiwoomParamError`, `"warn"` 이면 경고 | `src/kiwoom_client/spec/validation.py:65-130` |
| 5. 재시도 루프 | `max_retries + 1` 번(기본 4번) 시도 | `src/kiwoom_client/base.py:354-356` |
| 6. 토큰 | 시도마다 `token_provider.get_valid_token()`. 잠금 안에서 메모리 토큰 → 파일 캐시 → 새 발급 순. 만료 60초 전이면 새로 받는다 | `src/kiwoom_client/auth.py:330-340` |
| 7. 속도 제한 | `PerKeyRateLimiter.acquire(api_id)` — TR마다 초당 1회, 버스트 2. 동기는 `time.sleep`, 비동기는 `asyncio.sleep` | `src/kiwoom_client/rate_limiter.py:32-74` |
| 8. HTTP | `POST {base_url}{resource}` (기본 타임아웃 30초) | `src/kiwoom_client/base.py:364` |
| 9. HTTP 429 · `return_code 5` | `retry_backoff * (attempt + 1)` 만큼 쉬고 재시도 | `src/kiwoom_client/base.py:371-411` |
| 10. HTTP 401 · `return_code 3` | 호출당 한 번만 토큰을 새로 받아 재시도 (3 은 HTTP 200 으로 온다) | `src/kiwoom_client/base.py:380-423` |
| 11. 연속조회 헤더 | 응답 헤더 `cont-yn`·`next-key` 를 dict 에 복사 | `src/kiwoom_client/base.py:393-402` |
| 12. 오류 매핑 | `return_code != 0` 이면 `return_msg` 의 4자리 코드(`[8005:...]`)로 가장 구체적인 예외를 고르고 `error_hint` 를 붙인다 | `src/kiwoom_client/base.py:105-134`, `src/kiwoom_client/_errors.py` |
| 13. 반환 | 원본 `dict` | `src/kiwoom_client/base.py:426-427` |

예외 계층(`src/kiwoom_client/errors.py`): `KiwoomError` → `KiwoomAuthError`, `KiwoomWebSocketError`,
`KiwoomParamError`, `KiwoomAPIError` → `KiwoomTokenError` · `KiwoomServerMismatchError` · `KiwoomRateLimitError` ·
`KiwoomRequestError` · `KiwoomStockNotFoundError` · `KiwoomUnsupportedError`. 재시도 뒤에도 남은 HTTP 오류는
`httpx.HTTPStatusError` 로 올라간다.

### 연속조회(페이지)

- 요청 헤더 `cont-yn: Y` + `next-key` 로 다음 페이지를 받는다. 모든 모듈 메서드가 `cont_yn`, `next_key` 를 받는다.
- `request_all` 은 `BaseClient`/`AsyncBaseClient` 에 있다(최대 100쪽, `data_key` 리스트를 이어 붙이고 리스트가 없는 쪽은
  건너뜀, 남은 쪽이 있는데 `max_pages` 에 닿으면 경고 — `strict=True` 면 예외). 퍼사드의 공개 `api.request_all()` 은
  `api._client` 를 거쳐 `validate_params` 가 걸린다(`ValidatingClient.request_all`). `stock_list()`(ka10099)는 저수준 쪽을 쓴다.
- MCP 에서는 `cont_yn`/`next_key` 가 예약 인자라 `split_arguments` 가 떼어 모듈 메서드로 넘긴다.

### WebSocket

| 단계 | 하는 일 | 위치 |
|---|---|---|
| 생성 | `api.create_websocket()` → `KiwoomWebSocket(token, is_mock, token_provider=auth.get_valid_token)` (데모면 `DemoWebSocket`) | `src/kiwoom_client/__init__.py:348-361` |
| 접속 · LOGIN | `token_provider` 가 있으면 토큰을 새로 받고 `websockets.connect` 뒤 `{"trnm":"LOGIN","token":...}`. 첫 응답이 `login_timeout`(10초) 안에 오지 않거나 `return_code 0` 이 아니면 소켓을 닫고 `KiwoomWebSocketError` | `src/kiwoom_client/websocket.py:175-256` |
| 구독 | `REG` 페이로드를 보내고 `(grp_no, type, item)` 을 `_registered` 집합에 기억(`refresh="0"` 은 그 그룹을 바꾼다). `unsubscribe` 는 `REMOVE` 를 보내고 그 항목만 뺀다 | `src/kiwoom_client/websocket.py:319-420` |
| 수신 | `listen()` 이 프레임을 받아 PING 은 그대로 돌려 보내고, REAL 은 `item["type"]` 별 콜백으로, 그 밖의 `trnm` 은 `on_trnm` 콜백으로 보낸다 | `src/kiwoom_client/websocket.py:436-569` |
| 재연결 | 연결이 끊기면 `reconnect_delay`(1초)에서 두 배씩 늘어나는 간격(지터, 상한 `max_reconnect_delay` 60초)으로 다시 접속·LOGIN·그룹·타입별 REG 재전송. 실패한 시도는 소켓을 닫고 다음 시도로 넘어간다 | `src/kiwoom_client/websocket.py:466-537` |
| 조건검색 | `api.condition_search.*` 가 `CNSRLST`/`CNSRREQ`/`CNSRCLR` 페이로드를 만든다 | `src/kiwoom_client/domestic/condition_search.py` |

REAL 프레임의 항목 필드명(`item`/`values`)은 장중 실서버로만 확인할 수 있어 아직 미확정이다(README "검증 상태").

### MCP 서버

```text
kiwoom-client-mcp (mcp/cli.py)
  ├─ --help · --version · config <client>   키·mcp 패키지 없이 동작
  ├─ doctor [--check-auth]                  설정 점검 (--check-auth 는 토큰 1회 발급, 폐기 안 함)
  └─ 서버 실행
       1. 데모 여부: --demo 또는 KIWOOM_MCP_DEMO (auto = 키가 없으면 데모)
       2. 실서버면 키 · 시크릿 필수, is_mock 은 --mock 또는 KIWOOM_IS_MOCK (없으면 실전)
       3. 모드 · 툴셋 · 주문 정책 · 마스킹 · max_rows 를 먼저 파싱 (잘못된 값이면 시작하지 않음)
       4. run_server → AsyncKiwoomAPI(또는 .demo()) + ConditionSearchSession → build_server → stdio
```

`build_server`(`src/kiwoom_client/mcp/server.py:89-252`)가 도구 목록을 만든다.

| 층 | 하는 일 |
|---|---|
| 반사(reflection) | `MODULE_NAMES` 의 공개 메서드를 모두 `<module>_<method>` 도구로 만든다. `order`·`credit_order` 는 `guarded` |
| 가드 | `guarded` 도구는 `allow_live_orders` 일 때만 남긴다 |
| 툴셋 | `KIWOOM_MCP_TOOLSETS` 로 모듈을 더 뺄 수만 있다 |
| 로컬 도구 | `order_preview` 는 항상, `place_order`·`modify_order`·`cancel_order` 는 주문이 켜졌을 때만, 의도 도구는 데코레이터 레지스트리에서 |
| 모드 | `full` 은 전부 나열, `smart`(CLI 기본)는 로컬 도구 + 메타 도구 3개, `discovery` 는 메타 도구만. 메타 도구도 같은 필터 결과 안에서만 찾고 부른다 |
| 호출 후처리 | `max_rows` 잘라내기(`_truncated`), 계좌번호 마스킹(기본 켬), 데모 표시 |

### 주문 안전 경로 (MCP 전용)

각 층은 도구를 빼거나 거절만 할 수 있고, 다른 층이 막은 것을 다시 열지 못한다.

| 층 | 규칙 | 위치 |
|---|---|---|
| 1. 파이썬 라이브러리 | 막지 않는다. `api.order.*` 를 직접 부르면 그대로 나간다 | `src/kiwoom_client/mcp/guard.py:1-5` |
| 2. 등록 가드 | 읽기 전용이 아니고 (`is_mock` 이거나 `KIWOOM_MCP_ALLOW_LIVE_ORDERS` 가 정확히 `true`) 일 때만 주문 도구 등록. `1`·`yes` 는 켜지 않는다 | `src/kiwoom_client/mcp/guard.py:23-52` |
| 3. 읽기 전용 | `KIWOOM_MCP_READ_ONLY=true` 면 모의투자에서도 주문 도구 없음 | `src/kiwoom_client/mcp/guard.py:35-44` |
| 4. 설정 경로 | 실주문을 켜는 CLI 플래그는 없고, `config` 스니펫에도 넣지 않는다. mcpb 번들은 `false` 로 고정 | `src/kiwoom_client/mcp/cli.py`, `mcpb/manifest.json` |
| 5. `order_preview` | 종목명 → 코드, 호가단위 맞춤, 필드 채움, 가격 범위(ka10001)·매수가능(kt00011)·매도가능(kt00018) 점검. 오류가 없을 때만 `confirm_token` 발급 | `src/kiwoom_client/mcp/order_preview.py`, `src/kiwoom_client/mcp/orders/checks.py` |
| 6. 확인 토큰 | 프로세스별 비밀키 HMAC-SHA256, 120초, 1회용. 고수준 주문 도구는 항상 필요, 원시 TR 도구는 `KIWOOM_MCP_REQUIRE_CONFIRM`(실전 기본 켬) | `src/kiwoom_client/mcp/orders/confirm.py` |
| 7. 전송 직전 재검사 | 모르는 필드, 허용 종목, 최대 수량, 최대 금액(시장가는 상한가로 계산), 일일 건수 | `src/kiwoom_client/mcp/orders/gate.py` |
| 8. 중복 창 | 같은 주문을 `KIWOOM_MCP_DUPLICATE_WINDOW` 초(기본 10) 안에 다시 보내면 거절 | `src/kiwoom_client/mcp/orders/gate.py` |
| 9. 감사 로그 | `preview`/`rejected`/`sent`/`failed` 를 JSONL 로 남긴다. 계좌번호 마스킹, 키·토큰은 기록 안 함. 쓰기 실패는 주문을 막지 않는다 | `src/kiwoom_client/mcp/orders/audit.py` |
| 10. 개발 훅(레포 전용) | `.claude/hooks/live_order_guard.py` 가 키를 불러오면서 주문·토큰 폐기를 부르는 명령을 막는다 | `.claude/hooks/live_order_guard.py` |

### 데모 모드

`KiwoomAPI.demo()`·`kiwoom --demo`·`kiwoom-client-mcp --demo` 는 평범한 퍼사드를 만든 뒤
`DemoBackend.attach()` 로 REST·인증 httpx 클라이언트의 전송 계층을 `httpx.MockTransport` 로 바꾼다
(`src/kiwoom_client/demo/backend.py:156-184`). 토큰·재시도·연속조회·파싱·MCP 는 실서버와 같은 코드가 돈다.
기본 주소가 `https://demo.kiwoom-client.invalid` 라 실수로 전송 계층이 빠져도 실서버에 닿지 않는다.
모든 응답에 `_demo` 표시가 붙고, 주문은 메모리 안의 종이 거래(`demo/paper.py`, 현금 1천만 원)로 처리된다.
WebSocket 은 프로세스 안의 `DemoConnection` 이 0B 체결을 0.2초마다 만든다.

## 모듈 의존 관계

```text
_errors                          (내부 import 없음 — 모든 층이 의존 가능)
_redact, _console, codes, tick_size, rate_limiter, _token_file, _env   (말단 유틸)
auth            → _errors, _redact, _token_file
base            → auth, _errors, rate_limiter, _redact
domestic/*      → base (ClientProtocol, ResponseT 타입만)    condition_search 는 import 없음
_registry       → base, domestic/* ; spec (describe 안에서 지연)
spec            → catalog.json ; _registry (endpoint_index 안에서 지연)
spec/validation → base, _errors, spec
websocket       → _errors ; spec (named=True 일 때 지연)
stocks          → codes
parsing         → (내부 import 없음, pandas 는 지연)
errors          → _errors, base, auth, spec.validation, websocket
__init__        → _env, _redact, _registry, auth, base, codes, errors, parsing,
                  spec.validation, stocks, tick_size, websocket ; demo (.demo() 안에서 지연)
cli             → _console, _errors, parsing ; KiwoomAPI (지연)
demo/*          → tick_size, spec, websocket, demo.*
mcp/cli         → _console, _env, mcp.{client_config, demo, guard, masking, modes,
                  orders.policy, response_size, toolsets} ; mcp.doctor, mcp.server (지연)
mcp/server      → kiwoom_client(AsyncKiwoomAPI), base, domestic.condition_search, websocket,
                  demo (지연), mcp.* 전부
mcp/orders/*    → mcp.codes, orders.{audit, confirm, fields, policy}, base, mcp.intents.normalize
```

지켜지고 있는 층 규칙:

| 규칙 | 근거 |
|---|---|
| `domestic/*` 는 `base` 만 import 한다 | 14개 REST 모듈 전부 확인 |
| 코어(`base`, `auth`, `websocket`, `__init__`)는 `mcp` 를 import 하지 않는다 | `mcp` import 는 `src/kiwoom_client/mcp/` 안에만 있다 |
| `demo` 는 `.demo()` 를 부를 때만 불러온다 | `src/kiwoom_client/__init__.py:258`, `:481` |
| CLI 쪽 설정 모듈은 `mcp` 패키지 없이 import 된다(`--help`·`config` 가 extra 없이 동작) | `src/kiwoom_client/mcp/cli.py:352-353` 에서 server 를 지연 import |
| 엔드포인트 모듈 목록은 `_registry.MODULE_NAMES` 한 곳 | 퍼사드, MCP 반사, 툴셋 이름이 모두 이것을 쓴다 |

## 외부 인터페이스

### 키움 서버

| 항목 | 값 |
|---|---|
| REST (실전 / 모의) | `https://api.kiwoom.com` / `https://mockapi.kiwoom.com` |
| WebSocket (실전 / 모의) | `wss://api.kiwoom.com:10000/api/dostk/websocket` / `wss://mockapi.kiwoom.com:10000/api/dostk/websocket` |
| 토큰 발급 · 폐기 | `POST /oauth2/token` `{grant_type, appkey, secretkey}` · `POST /oauth2/revoke` `{appkey, secretkey, token}` |
| REST 호출 | 항상 `POST /api/dostk/<resource>` + JSON 본문 |
| 요청 헤더 | `Content-Type: application/json;charset=UTF-8`, `api-id`, `cont-yn`, `next-key`, `authorization: Bearer <token>` |
| 리소스 경로 | `acnt` `stkinfo` `mrkcond` `chart` `ordr` `crdordr` `rkinfo` `sect` `frgnistt` `shsa` `slb` `thme` `elw` `etf` |
| 주문 TR (MCP 가드 대상) | `order`: kt10000–kt10003, kt50000–kt50003 · `credit_order`: kt10006–kt10009 |
| WebSocket `trnm` | `LOGIN` `PING` `REG` `REMOVE` `REAL` `CNSRLST` `CNSRREQ` `CNSRCLR` |
| 측정한 한도 | TR마다 초당 약 1회, 버스트 2. 넘으면 HTTP 429 또는 `return_code 5` |

데이터베이스는 쓰지 않는다.

### 디스크 파일

| 파일 | 기본 위치 | 권한 | 내용 |
|---|---|---|---|
| 토큰 캐시 | 없음 (`token_cache=` 또는 `KIWOOM_TOKEN_CACHE` 로 켬) | 0600, 원자적 교체 | `{"v":1,"tokens":{"<sha256 id>":{"token","expires_at"}}}` — 키·시크릿은 저장 안 함 |
| MCP 주문 감사 로그 | `~/.kiwoom-client/mcp-audit.jsonl` (`off` 로 끔, 데모 기본 끔) | 폴더 0700, 파일 0600 | `{ts, event, via, tool, params(마스킹), ...}` |
| `.env` (읽기만) | `env_file=` / `--env-file` 을 줄 때만. 프로세스 환경변수가 우선 | — | `KEY=VALUE` |
| TR 카탈로그 | 패키지 데이터 `spec/catalog.json` | — | `importlib.resources` 로 읽는다 |

### 환경변수

`src/` 가 읽는 환경변수 전부다.

| 변수 | 기본값 | 뜻 |
|---|---|---|
| `KIWOOM_APP_KEY` · `KIWOOM_APP_SECRET` | 필수(데모 제외) | 앱키 · 시크릿키 |
| `KIWOOM_IS_MOCK` | 없음 → `False` = **실전 서버** | 엄격한 bool (`true/false/1/0/yes/no/y/n/on/off`) |
| `KIWOOM_TOKEN_CACHE` | 없음 = 메모리만 | 토큰 캐시 파일 경로 (`from_env` 만) |
| `KIWOOM_PROFILES_FILE` | `~/.kiwoom-client/profiles.json` | 프로필 파일 경로 (키가 아니라 키 위치만 적는다) |
| `KIWOOM_MCP_DEMO` | `false` | bool 또는 `auto` (키가 없으면 데모) |
| `KIWOOM_MCP_SPEC_ONLY` | `false` | 명세 도구 4개만 등록, 키움에 연결하지 않음 |
| `KIWOOM_MCP_MODE` | `smart` | `smart` / `full` / `discovery` |
| `KIWOOM_MCP_TOOLSETS` | 전부 | 쉼표로 구분한 `MODULE_NAMES` |
| `KIWOOM_MCP_MAX_ROWS` | 제한 없음 | 기본 행 수 제한 (양의 정수) |
| `KIWOOM_MCP_ALLOW_LIVE_ORDERS` | `false` | 정확히 `true` 일 때만 실전 주문 도구 등록 |
| `KIWOOM_MCP_READ_ONLY` | `false` | 주문 도구를 전혀 등록하지 않음 |
| `KIWOOM_MCP_MASK_ACCOUNTS` | `true` | 계좌번호 마스킹 |
| `KIWOOM_MCP_REQUIRE_CONFIRM` | 실전 `true`, 모의 `false` | 원시 주문 TR 도구에 `confirm_token` 요구 |
| `KIWOOM_MCP_MAX_ORDER_AMOUNT` · `KIWOOM_MCP_MAX_ORDER_QTY` | 없음 | 주문당 최대 금액(원) · 수량(주) |
| `KIWOOM_MCP_ALLOWED_STOCKS` | 없음 | 주문 허용 종목 코드 목록 |
| `KIWOOM_MCP_DAILY_ORDER_LIMIT` | 없음 | 프로세스당 하루(KST) 주문 건수 |
| `KIWOOM_MCP_DUPLICATE_WINDOW` | `10` | 중복 주문 거절 창(초), `0` 이면 끔 |
| `KIWOOM_MCP_AUDIT_LOG` | `~/.kiwoom-client/mcp-audit.jsonl` | 감사 로그 경로 또는 `off` |

`server.json` 은 `KIWOOM_IS_MOCK` 기본값을 `"true"` 로 적지만 코드 기본값은 실전(`False`)이다. Registry 로
설치하는 클라이언트가 이 값을 채워 주지 않으면 실전 서버에 붙는다 — `AUDIT_MASTER.md` 에 정리했다.

## 패키징 · CI · 릴리스

| 항목 | 값 |
|---|---|
| 콘솔 스크립트 | `kiwoom = kiwoom_client.cli:main`, `kiwoom-client-mcp = kiwoom_client.mcp.cli:main` |
| 런타임 의존성 | `httpx>=0.27.0`, `websockets>=13.0` |
| extras | `pandas`, `mcp`(`mcp>=2.0,<3`), `docs`, `dev` |
| 파이썬 | 3.10 – 3.14 |
| 빌드 | hatchling. wheel 에 `.pyi`, `catalog.json`, `py.typed` 포함 |
| 버전 | `pyproject.toml` 한 곳. `server.json`, `mcpb/manifest.json`, `mcpb/pyproject.toml` 은 테스트가 맞는지 본다 |

| 워크플로 | 언제 | 하는 일 |
|---|---|---|
| `ci.yml` | main 푸시 · PR | ruff check, ruff format(비차단), mypy, MkDocs `--strict`, pytest 3.10–3.14 + Windows/macOS, mcp 하한 버전, wheel 스모크, mcpb 빌드 |
| `audit.yml` | 의존성 변경 PR · 매주 | extras 별 취약점 감사 |
| `commit-identity.yml` | 모든 푸시 · PR | 커밋 이메일 허용 목록 검사 |
| `links.yml` | main 푸시 · PR · 매주 | lychee 내부 링크(차단) · 외부 링크(경고) |
| `docs-deploy.yml` | main 푸시 | GitHub Pages 배포 |
| `publish.yml` | `v*` 태그 | PyPI 신뢰 게시(OIDC) |
| `mcp-registry.yml` | PyPI 게시 성공 뒤 | `server.json` 을 MCP Registry 에 게시 |
| `mcpb-release.yml` | PyPI 게시 성공 · 릴리스 게시 | `.mcpb` 번들을 GitHub Release 에 첨부 |

릴리스 순서: `pyproject.toml` 버전과 `CHANGELOG.md` 갱신 → `v<버전>` 태그 푸시 → PyPI → MCP Registry · mcpb 첨부.
태그 푸시는 되돌릴 수 없고, 소비자(krx-quant-core, scalp-it, daytrade-it, quant-airflow)가 모두 하한(`>=`)만
걸어 다음 lock 때 새 버전을 받는다.
