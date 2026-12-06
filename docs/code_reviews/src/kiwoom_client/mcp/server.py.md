# `src/kiwoom_client/mcp/server.py` — 코드 리뷰·데이터 흐름 명세

## 역할

MCP stdio 서버의 조립·실행 모듈이다. 리플렉션으로 찾은 REST TR 도구(`tools.discover_rest_tools`), 손으로 정의한 condition_search 4종, 고수준 로컬 도구(`order_preview`·intent 도구·고수준 주문 도구)를 하나의 카탈로그로 묶고, 실주문 opt-in 가드·toolset 필터·listing 모드(smart/full/discovery)를 적용해 `tools/list`·`tools/call` 핸들러를 등록한다. 주문 계열 호출은 모두 `OrderGate`(`mcp/orders/gate.py`)를 거친다. 응답에는 행 수 제한(`response_size`), 계좌번호 마스킹(`masking`), 데모 표식을 순서대로 적용한다.

설계 문서(`docs/superpowers/specs/2026-09-07-mcp-server-design.md`)의 "도구 등록 단계에서 걸러낸다" 원칙이 이 파일의 `build_server` 에 구현돼 있다. 설계 이후 추가된 것: 실행 직전 주문 게이트(확인 토큰·한도·중복·감사 로그), listing 모드, 데모 모드, 마스킹. 설계 문서의 "스코프 밖 — confirm 파라미터·금액 한도" 는 이후 `orders/` 하위 패키지로 뒤집혔다.

## 공개 인터페이스

| name | kind | signature | returns | raises |
|---|---|---|---|---|
| `logger` | 상수 | `logging.getLogger(__name__)` | — | — |
| `WEBSITE_URL` | 상수 | `str` | 문서 URL | — |
| `build_server` | 함수 | `(api: AsyncKiwoomAPI \| None, *, allow_live_orders: bool, session: ConditionSearchSession \| None = None, toolsets: Collection[str] \| None = None, discovery: bool = False, max_rows: int \| None = None, mode: str \| None = None, order_policy: OrderPolicy \| None = None, mask_accounts: bool = True, demo: bool = False)` | `tuple[Server, list[RestToolSpec]]` | `ValueError`(알 수 없는 mode) |
| `dispatch_tool` | async 함수 | `(api, session, spec_by_name: dict[str, RestToolSpec], name: str, arguments: dict[str, Any])` | `dict[str, Any] \| None` | `ValueError`(알 수 없는 도구), `KeyError`(`seq` 누락), `KiwoomAPIError`, `ConditionSearchTimeout`, 기타 전송 예외 |
| `run_server` | 함수 | `(*, app_key: str, app_secret: str, is_mock: bool, toolsets=None, discovery=False, max_rows=None, mode=None, mask_accounts: bool \| None = None, demo=False)` | `None` (클라이언트 연결이 끊길 때까지 블록) | `ValueError`(env 파싱 실패), `RuntimeError`(데모 클라이언트 아님) |
| `client_and_order_settings` | 함수 | `(*, app_key, app_secret, is_mock, demo=False, env: Mapping[str, str] \| None = None)` | `tuple[AsyncKiwoomAPI, bool, OrderPolicy]` | `ValueError`(OrderPolicy/READ_ONLY 파싱), `RuntimeError` |
| `main` | 함수 | `() -> None` | — | `SystemExit`(cli 경유) |

비공개: `_CONDITION_SEARCH_SPECS`, `_with_demo_marker`, `_local_tools`, `_condition_search_input_schema`, `_input_schema`, `_connect_condition_search`.

## 데이터 흐름

### 1. 기동 (`run_server`, `src/kiwoom_client/mcp/server.py:365`)

1. `logging.basicConfig(level=logging.INFO)` (`server.py:385`) — 루트 로거를 INFO 로 설정한다. stdio 서버라 로그는 stderr 로 간다(stdout 은 MCP 프로토콜 채널).
2. `client_and_order_settings(...)` (`server.py:387-389`):
   - 실모드(`demo=False`, `server.py:462-465`): `OrderPolicy.from_env(is_mock)` → `AsyncKiwoomAPI(app_key, app_secret, is_mock)` 생성(이 시점엔 네트워크 호출 없음) → `order_tools_allowed(is_mock, env)` 로 주문 도구 등록 여부 결정.
   - 데모(`server.py:466-476`): env 를 복사해 `KIWOOM_MCP_AUDIT_LOG` 가 비어 있으면 `"off"` 로 채운다(데모 주문이 실제 감사 로그에 섞이지 않게). `AsyncKiwoomAPI.demo()` 로 만든 클라이언트가 `is_demo` 가 아니면 `RuntimeError` — 키움에 닿을 수 있는 클라이언트에 주문 도구를 붙이지 않는 방어. 주문 등록 여부와 정책은 `is_mock=True` 로 계산한다(READ_ONLY 는 여전히 우선).
3. `mask_accounts` 가 `None` 이면 `mask_from_env()` (`server.py:390-391`).
4. `ConditionSearchSession(connect=lambda: _connect_condition_search(api))` (`server.py:392`) — WebSocket 은 첫 condition_search/watch 호출 때 지연 연결된다.
5. mode 해석: `discovery=True` 면 `"discovery"`, 아니면 `mode or DEFAULT_MODE("smart")` (`server.py:393`).
6. `build_server(...)` 호출 (`server.py:394-404`).
7. 상태 로그(`server.py:405-431`): 데모, 마스킹 해제, 읽기 전용 / opt-in 미설정 시 제외된 TR 주문 도구 수(`discover_rest_tools()` 를 한 번 더 돈다, `server.py:415`) / confirm 요구, 감사 로그 경로, toolset 필터, 모드, max_rows. 키·시크릿은 로그에 나가지 않는다.
8. `asyncio.run(_run())` (`server.py:433-441`): `stdio_server()` 로 스트림을 열고 `app.run` 실행, 종료 시 `finally` 에서 `session.close()` → `api.close()`.

### 2. 서버 조립 (`build_server`, `src/kiwoom_client/mcp/server.py:89`)

1. mode 검증 (`server.py:136-138`): 직접 호출의 기본은 `"full"`(CLI 기본 smart 와 다름 — 의도된 차이, docstring 명시).
2. `OrderGate` 생성 (`server.py:139-142`): `order_policy` 가 없으면 `OrderPolicy()`(엄격한 실전 기본값: `require_confirm=True`, 감사 로그 없음). `api` 가 있으면 시장가 금액 상한 추정용 `upper_limit_quote(api)`(ka10001 상한가 조회)를 붙인다.
3. **실주문 가드 적용** (`server.py:143-145`): `spec.guarded`(order·credit_order 모듈)이면 `allow_live_orders` 일 때만 남긴다.
4. condition_search 4종 추가(`server.py:146`) → **toolset 필터**(`server.py:147-148`, 제거만 가능).
5. 로컬 도구 (`server.py:150-155`): `_local_tools(allow_live_orders, session, gate)` 결과를 toolset 으로 거른다. 고수준 주문 도구(`place_order` 등)는 `allow_live_orders` 일 때만 포함된다(`server.py:281-282`).
6. `Server(...)` 생성 (`server.py:156-166`): 데모면 instructions 앞에 `DEMO_INSTRUCTIONS` 를 붙인다.
7. 카탈로그 (`server.py:168-184`): TR 도구마다 `types.Tool` 을 만든다. 입력 스키마는 주문 도구면 `with_token_argument`(confirm_token 추가 + `params` 를 `additionalProperties: false` 로 닫음), 조회 도구면 `with_max_rows_argument`. 제목·annotations 는 `annotations.py`.
8. 메타 도구 (`server.py:206-207`): full 이 아니면 `discovery_tools(catalog, call_catalog_tool)`.
9. listing (`server.py:209-214`): full = 카탈로그 전부, smart = 로컬 도구 + 메타 도구 3개, discovery = 메타 도구 3개.
10. resources/prompts 등록 (`server.py:248`) 후 `tools/list`·`tools/call` 핸들러 등록(`server.py:249-250`). 반환값은 `(app, all_specs)` — `all_specs` 에는 로컬 도구가 포함되지 않는다.

### 3. 도구 호출 (`on_call_tool` → `call_listed_tool` → `call_catalog_tool`)

1. `on_call_tool` (`server.py:229-246`) 이 `call_listed_tool(params.name, params.arguments or {})` 를 부른다.
2. `call_listed_tool` (`server.py:216-222`): full 모드이거나 smart 모드의 직접 노출 로컬 도구면 `call_catalog_tool` 로, 아니면 메타 도구만 허용(그 외는 `ValueError`). smart/discovery 에서 TR 도구를 이름으로 직접 부르면 거부된다.
3. `call_catalog_tool` (`server.py:186-204`):
   - 로컬 도구면 `local.handler(api, arguments)` 를 바로 부른다(`max_rows` 처리는 각 핸들러 몫).
   - TR 도구면 인자를 복사해 `max_rows` 를 꺼내고(`server.py:190-192`) 호출별 값이 없으면 서버 기본값을 limit 으로 쓴다(호출별 값의 `parse_max_rows` 실패 → `ValueError`).
   - **주문 TR 도구(`spec.guarded`)** 는 `gate.send_tr(name, arguments, dispatch, body_of=split_arguments(...)[0])` (`server.py:195-202`).
   - 그 밖은 `dispatch_tool` 직행 후 `limit_rows`.
4. 결과 후처리 (`server.py:240-246`): `mask_accounts` 이면 `mask_account_fields(result)` → 데모면 `_with_demo_marker` → `json.dumps(ensure_ascii=False)` 텍스트 1개.
5. 오류 (`server.py:234-239`): `KiwoomAPIError`, `ConditionSearchTimeout`, `ValueError`(게이트의 `OrderRejected` 포함)는 `is_error=True` 결과로 돌린다(데모면 `[데모] ` 접두). 그 밖의 예외는 MCP SDK 러너가 JSON-RPC 오류로 바꾼다.

### 4. 주문 경로의 안전 검사 순서 (raw TR 주문 도구, 예: `order_buy_order`)

등록 시점(서버 기동 1회):

1. `read_only()` — `KIWOOM_MCP_READ_ONLY` 가 참이면 주문 도구 0개 (`src/kiwoom_client/mcp/guard.py:50-51`).
2. `live_orders_allowed` — 모의투자/데모는 허용, 실전은 `KIWOOM_MCP_ALLOW_LIVE_ORDERS` 가 정확히 `true`(대소문자 무시)일 때만 (`src/kiwoom_client/mcp/guard.py:29-32`).
3. 2의 결과가 거짓이면 raw TR 주문 도구(`server.py:143-145`)와 고수준 주문 도구(`server.py:281-282`)가 카탈로그에 들어가지 않는다 → `tools/list`·`search_tools`·`describe_tool`·`call_tool`·`kiwoom://tools` 어디에도 없다.
4. toolset 필터(`server.py:147-148`, `server.py:153`)는 제거만 한다.

호출 시점(매 호출):

5. listing 모드 검사 (`server.py:216-222`) — smart/discovery 에서는 `call_tool` 경유만 허용되고, `call_tool` 도 같은 `call_catalog_tool` 로 들어온다(`src/kiwoom_client/mcp/discovery.py:136`).
6. `max_rows` 제거 (`server.py:191`).
7. `OrderGate.send_tr` (`src/kiwoom_client/mcp/orders/gate.py:328-346`): `pop_token` 으로 `confirm_token` 을 최상위·`params` 안에서 꺼낸다 → `split_arguments` 로 요청 바디를 만든다(바디 구성 실패는 `ValueError`, 감사 로그 없이 오류 응답).
8. `OrderGate.send` (`src/kiwoom_client/mcp/orders/gate.py:254-298`):
   a. `problems()` — TR 카탈로그에 없는 요청 필드, `KIWOOM_MCP_ALLOWED_STOCKS`, 수량 한도, 금액 한도(시장가류는 상한가로 추정, 추정 실패 시 거부), 일일 주문 수.
   b. 중복 주문 창(`KIWOOM_MCP_DUPLICATE_WINDOW`, 기본 10초).
   c. a·b 가 통과하고 (토큰이 주어졌거나 `require_confirm`) 이면 토큰 검증(1회용, TTL, 도구·바디 일치).
   d. 하나라도 실패하면 감사 로그 `rejected` 후 `OrderRejected`(ValueError) — `dispatch_tool` 은 호출되지 않는다.
   e. 통과 시 토큰 소진 → 일일 카운트 증가 → 중복 창 기록 → `dispatch_tool(api, ..., clean)` → `api.order.<method>(cont_yn, next_key, **params)` → 감사 로그 `sent`/`failed`.
9. 결과에 `limit_rows` → 마스킹 → 데모 표식.

고수준 주문 도구(`place_order`/`modify_order`/`cancel_order`)는 `call_catalog_tool` 의 로컬 분기(`server.py:187-189`)로 들어가 `orders/tools.py` 안에서 `gate.send(..., require_token=True)` 를 부른다(`src/kiwoom_client/mcp/orders/tools.py:153`). 즉 고수준 도구는 정책과 무관하게 항상 토큰이 필요하다.

### 부수 효과 정리

- 네트워크: `build_server` 자체는 없음. 호출 시 REST(`AsyncKiwoomAPI`), WebSocket(`_connect_condition_search`, `server.py:486-489`), 게이트의 상한가 조회(ka10001).
- 파일: 게이트의 감사 로그(JSONL, `OrderPolicy.audit_log`). 데모는 기본 off.
- 환경변수: `client_and_order_settings` 와 `run_server` 가 `KIWOOM_MCP_ALLOW_LIVE_ORDERS`, `KIWOOM_MCP_READ_ONLY`, `KIWOOM_MCP_REQUIRE_CONFIRM`, 한도 4종, `KIWOOM_MCP_DUPLICATE_WINDOW`, `KIWOOM_MCP_AUDIT_LOG`, `KIWOOM_MCP_MASK_ACCOUNTS` 를 읽는다. 키는 인자로 받는다(`cli.py` 가 env 에서 읽음).
- 로깅: 기동 시 INFO 로그만. 호출 단위 로그는 없다.

## 의존 관계

- 패키지 내부 import: `kiwoom_client.AsyncKiwoomAPI`, `__version__`, `kiwoom_client.base.KiwoomAPIError`, `kiwoom_client.domestic.condition_search.ConditionSearch`, `kiwoom_client.websocket.KiwoomWebSocket`, `kiwoom_client.demo`(지연 import, `server.py:257`), `.resources`, `.annotations`, `.condition_search_session`, `.discovery`, `.guard`, `.intents`, `.local_tools`, `.masking`, `.modes`, `.order_preview`, `.orders.checks`, `.orders.gate`, `.orders.policy`, `.orders.tools`, `.response_size`, `.schema`, `.tools`, `.cli`(지연 import, `server.py:481`).
- 외부: `mcp.types`, `mcp.server.Server`, `ServerRequestContext`, `mcp.server.stdio.stdio_server`.
- 이 모듈을 import 하는 곳: `src/kiwoom_client/mcp/cli.py:353`(`run_server`, 지연), `src/kiwoom_client/mcp/doctor.py:131`(`build_server`, 지연), `scripts/demo_mock_session.py:28`, 그리고 다수 테스트.

## 함수·클래스별 상세

### `_CONDITION_SEARCH_SPECS` (`server.py:55-86`)
condition_search 4종의 `RestToolSpec`. `guarded=False`. 설명은 한글 고정 문자열이며 realtime 도구는 "최초 응답 프레임만" 한계를, cancel 은 "ack 없음"을 명시한다(설계 문서와 일치).

### `build_server` (`server.py:89-252`)
- 목적: 서버 객체와 필터링된 TR 스펙 목록 생성. 네트워크·stdio 없음.
- `api=None`/`session=None` 허용: 핸들러가 실제 호출되지 않는 한 안전(doctor·테스트용). 호출되면 `assert api is not None`(`server.py:193`)·`assert session is not None`(`server.py:304`)에서 실패한다.
- `discovery=True` 는 `mode="discovery"` 의 옛 표기이며 `mode` 보다 우선한다(`server.py:136`).
- 내부 클로저: `call_catalog_tool`(`186-204`), `call_listed_tool`(`216-222`), `on_list_tools`(`224-227`, 페이지네이션 무시하고 전체 반환), `on_call_tool`(`229-246`).
- 엣지: 로컬 도구와 TR 도구 이름이 겹치면 로컬 도구가 이긴다(`server.py:187-189`). 테스트가 충돌 없음을 보장한다(`tests/test_mcp_helpers.py` `test_names_do_not_collide_with_rest_tools`).

### `_with_demo_marker` (`server.py:255-261`)
dict 결과는 `_demo` 키를 맨 앞에 두고(기존 `_demo` 는 덮어씀), dict 가 아니면 `{"_demo": ..., "result": result}` 로 감싼다. `kiwoom_client.demo` 를 지연 import 한다.

### `_local_tools` (`server.py:264-283`)
`order_preview_tool(order_tools_enabled=allow_live_orders, gate)` 를 항상 넣고, `allow_live_orders` 면 `order_tools(gate)` 를, 마지막에 `intent_tools(session)` 을 붙인다. `gate` 가 없으면 `OrderGate(OrderPolicy())` 를 새로 만든다. 로컬 도구 등록의 단일 지점이다.

### `dispatch_tool` (`server.py:286-334`)
- 알 수 없는 이름 → `ValueError` (`server.py:300-301`).
- condition_search: `ConditionSearch()` 로 payload 를 만들고 `session.request` 로 보낸다. `seq` 는 `arguments["seq"]` 로 직접 읽어 누락 시 `KeyError`. cancel 은 `expect_reply=False` 로 보내고 `{"trnm": "CNSRCLR", "seq": ..., "status": "sent"}` 를 합성해 돌린다(`server.py:325-328`).
- REST: `getattr(api, module)` → `getattr(module_obj, method)` → `split_arguments` → `await method(cont_yn=..., next_key=..., **params)` (`server.py:331-334`).

### `_condition_search_input_schema` / `_input_schema` (`server.py:337-362`)
condition_list 는 빈 객체, cancel 은 `seq` 필수, 나머지는 `seq` 필수 + `search_type`/`stex_tp`/`cont_yn`/`next_key` 기본값. REST 는 `schema.rest_input_schema`.

### `run_server` (`server.py:365-441`)
위 "기동" 절 참고. `read_only()` 를 여기서 다시 읽는다(`server.py:412`) — `client_and_order_settings` 가 쓴 env 와 같은 `os.environ` 이다.

### `client_and_order_settings` (`server.py:444-476`)
실모드/데모 분기. 데모에서 `api.is_demo` 확인은 주문 도구를 실제 서버 클라이언트에 붙이지 않기 위한 런타임 방어다.

### `main` (`server.py:479-483`)
옛 진입점 호환용. `cli.main` 을 지연 import 해 호출한다. `pyproject.toml` 의 스크립트는 이제 `kiwoom_client.mcp.cli:main` 을 가리킨다.

### `_connect_condition_search` (`server.py:486-489`)
`api.create_websocket()` → `ws.connect()`.

## 동시성·오류 처리

- MCP SDK(2.x) 디스패처는 요청마다 태스크를 띄워 동시에 처리한다. 따라서 `call_catalog_tool` 이 동시에 여러 번 실행될 수 있고, 공유 상태는 `OrderGate`(토큰·카운트·중복 창)와 `ConditionSearchSession` 이다. 게이트의 `send` 는 일일 한도 검사(`problems()` 의 마지막 부분)부터 중복 검사·토큰 검증·토큰 소진·카운트 증가·중복 창 기록까지를 `await` 없이 이어서 실행하므로(`src/kiwoom_client/mcp/orders/gate.py:205-212`, `273-291`), 단일 이벤트 루프에서 같은 주문 두 건이 동시에 들어와도 두 번째는 중복으로 걸린다. 세션 쪽 경합은 `condition_search_session.py` 리뷰 참고.
- 예외 매핑: 위 "도구 호출" 5번. `KeyError`(condition_search `seq` 누락), `RuntimeError`/`websockets` 예외, `httpx` 예외, `json.dumps` 의 `TypeError` 는 `is_error` 결과가 아니라 JSON-RPC 오류가 된다.
- 종료: `_run` 의 `finally` 가 세션과 API 를 닫는다. `api.close()` 는 토큰을 폐기하지 않는다(공유 앱키 데몬 보호와 일치).

## 리뷰 소견

1. [Low] `src/kiwoom_client/mcp/server.py:234` — `on_call_tool` 이 잡는 예외가 `KiwoomAPIError`/`ConditionSearchTimeout`/`ValueError` 뿐이다. condition_search 에서 `seq` 를 빠뜨리면 `arguments["seq"]`(`server.py:310`, `319`, `326`)가 `KeyError` 를 내고, WebSocket 전송 실패는 `RuntimeError`/`ConnectionClosed`, HTTP 전송 실패는 `httpx.HTTPError` 다. 이들은 SDK 가 JSON-RPC 오류로 바꾸므로 에이전트가 실패는 알지만, 도구 오류(`is_error`) 형식이 아니고 데모의 `[데모]` 접두도 붙지 않는다. 이 핸들러 경로에는 inputSchema 검증 단계가 없으므로 필수 인자 누락이 그대로 여기까지 온다.
2. [Low] `src/kiwoom_client/mcp/server.py:193`, `src/kiwoom_client/mcp/server.py:304` — `assert` 로 `api`/`session` 존재를 확인한다. `python -O` 에서는 사라져 `AttributeError` 로 바뀐다. 실서버 경로(`run_server`)는 둘 다 채우므로 실제 영향은 테스트·doctor 의 오용에 한정된다.
3. [Info] `src/kiwoom_client/mcp/server.py:415-416` — opt-in 미설정 로그의 "주문 도구 N개" 는 raw TR 도구만 센다. 함께 빠지는 고수준 주문 도구(`place_order` 등)는 세지 않는다. 또 이 계산을 위해 `discover_rest_tools()` 를 한 번 더 돈다.
4. [Info] `src/kiwoom_client/mcp/server.py:235` — 오류 텍스트 `str(exc)` 는 마스킹을 거치지 않는다(`server.py:240-241` 은 정상 결과에만 적용). 키움 오류 메시지에 계좌번호가 실릴 일은 드물지만 마스킹 보장 범위가 "정상 응답" 이라는 점은 알아 둘 만하다.
5. [Info] `src/kiwoom_client/mcp/server.py:136` 과 `src/kiwoom_client/mcp/server.py:393` — `build_server` 직접 호출의 기본 모드는 full, `run_server`/CLI 기본은 smart 다. docstring 에 명시돼 있으나 테스트·스크립트에서 `build_server` 를 쓸 때 혼동 여지가 있다.
6. [Info] 설계 문서의 "스코프 밖: confirm 파라미터나 금액 한도" 는 현재 코드(`OrderGate`, `with_token_argument`)와 다르다. 설계 문서가 갱신되지 않았다.

주문 경로 자체(가드 → toolset → 모드 → 게이트)는 모든 진입로(full 직접 호출, smart/discovery 의 `call_tool`, 고수준 도구)가 `OrderGate` 를 지나도록 짜여 있고, 가드가 뺀 도구는 어느 경로에서도 이름 해석이 되지 않는다. 우회 경로는 찾지 못했다.

## 관련 테스트

- `tests/test_mcp_server.py` — 가드에 따른 등록, condition_search 항상 존재, 파라미터 전달, `KiwoomAPIError` 전파·`is_error` 변환, 알 수 없는 도구.
- `tests/test_mcp_live_order_regression.py`, `tests/test_mcp_order_safety_regression.py` — 모든 모드·경로에서 차단된 주문이 키움에 닿지 않는지, 허용 시 정확히 1회 전송되는지(파라미터화된 회귀 테스트).
- `tests/test_mcp_smart_mode.py`, `tests/test_mcp_discovery.py`, `tests/test_mcp_toolsets.py`, `tests/test_mcp_read_only.py`, `tests/test_mcp_response_size.py`, `tests/test_mcp_mask_accounts.py`, `tests/test_mcp_demo.py`, `tests/test_mcp_demo_cli.py`, `tests/test_mcp_is_mock_env.py`, `tests/test_mcp_packaging.py`(initialize 버전·instructions), `tests/test_mcp_order_*.py`(게이트 경유 흐름), `tests/test_mcp_intent_*.py`.
- 공백: (1) `KeyError`/전송 예외가 `is_error` 가 아닌 JSON-RPC 오류로 나가는 경로를 직접 검사하는 테스트가 없다. (2) 동시 `tools/call` 에서의 게이트·세션 경합 테스트가 없다. (3) `run_server` 의 기동 로그 분기는 `test_mcp_mask_accounts.py` 의 env 읽기 외에는 검사하지 않는다.
