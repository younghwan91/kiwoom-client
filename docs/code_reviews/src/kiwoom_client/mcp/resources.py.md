# `src/kiwoom_client/mcp/resources.py` — 코드 리뷰·데이터 흐름 명세

## 역할

MCP resources·prompts 와 서버 `instructions` 문자열을 제공한다. 네트워크 없이 TR 카탈로그(`kiwoom_client.spec`), 코드표(`.codes`), 서버가 이미 가드·필터를 적용한 도구 카탈로그에서 데이터를 만든다. 에이전트에게 "의도 도구 먼저 → 없으면 `search_tools` → 주문은 `order_preview` 후 사용자 확인 → 토큰 그대로 전달 → 주문 도구가 없으면 우회하지 않는다" 는 사용 규칙을 전달하는 것이 핵심 역할이다.

## 공개 인터페이스

| name | kind | signature | returns | raises |
|---|---|---|---|---|
| `GUIDE_URI` | 상수 | `"kiwoom://guide"` | — | — |
| `TOOLS_URI` | 상수 | `"kiwoom://tools"` | — | — |
| `TRADE_TYPES_URI` | 상수 | `"kiwoom://codes/trade-types"` | — | — |
| `MARKETS_URI` | 상수 | `"kiwoom://codes/markets"` | — | — |
| `TR_URI_PREFIX` / `TR_URI_TEMPLATE` | 상수 | `"kiwoom://tr/"` / `"kiwoom://tr/{api_id}"` | — | — |
| `GUIDE` | 상수 | `str`(markdown) | 에이전트 가이드 | — |
| `INSTRUCTIONS` | 상수 | `str` | `initialize` 결과의 instructions | — |
| `DEMO_INSTRUCTIONS` | 상수 | `str` | 데모 모드 접두 | — |
| `market_codes` | 함수 | `() -> dict[str, str]` | 시장구분 코드표 사본 | — |
| `tool_index` | 함수 | `(catalog: list[CatalogEntry]) -> list[dict[str, Any]]` | 도구별 name/title/toolset/read_only(/api_id) | — |
| `tr_detail` | 함수 | `(api_id: str) -> dict[str, Any]` | TR 하나의 요청·응답 필드 | `KeyError`(알 수 없는 api_id) |
| `register` | 함수 | `(app: Any, catalog: list[CatalogEntry]) -> None` | — | — |

비공개: `_JSON`, `_MARKDOWN`, `_Resource`(dataclass, `to_mcp`), `_dumps`, `_field_json`, `_resources`, `_Prompt`(dataclass, `to_mcp`), `_NOT_LISTED`, `_analyze_stock`, `_review_account`, `_market_today`, `_rebalance`, `_order_checklist`, `_PROMPTS`, `register` 내부 핸들러 5개.

## 데이터 흐름

1. `build_server` 가 카탈로그를 만든 뒤 `register(app, catalog)` 를 호출한다(`src/kiwoom_client/mcp/server.py:248`). 같은 파일에서 `INSTRUCTIONS`(데모면 `DEMO_INSTRUCTIONS` 를 앞에)를 `Server(instructions=...)` 에 넣는다(`src/kiwoom_client/mcp/server.py:160-164`).
2. `register` (`src/kiwoom_client/mcp/resources.py:348-409`) 가 핸들러를 등록한다:
   - `resources/list` → 고정 리소스 4개(`resources.py:354-355`).
   - `resources/templates/list` → `kiwoom://tr/{api_id}` 템플릿 1개(`resources.py:357-368`).
   - `resources/read` (`resources.py:370-387`): 고정 URI 면 해당 `read()` 를 호출, `kiwoom://tr/` 접두면 `tr_detail(api_id)`(없으면 `ValueError("Unknown resource")`), 그 외 `ValueError`. 결과는 `TextResourceContents` 1개.
   - `prompts/list` → 프롬프트 5개, `prompts/get` → `render(arguments)` 로 사용자 메시지 1개(`resources.py:389-402`). 필수 인자 누락은 각 렌더 함수가 `ValueError`.
3. `kiwoom://tools` 는 읽을 때마다 `tool_index(catalog)` 를 계산한다(`resources.py:184`). `catalog` 는 가드·toolset 필터 이후의 카탈로그이므로 가드가 뺀 주문 도구는 색인에 나타나지 않는다. smart/discovery 모드에서도 메타 도구가 아니라 카탈로그 전체를 나열한다.

부수 효과: 없음(파일·네트워크·env 없음). 카탈로그 JSON(`spec`) 읽기는 `kiwoom_client.spec` 이 담당한다.

## 의존 관계

- import: `mcp.types`, `kiwoom_client.spec`, `.codes`(`EXCHANGES`, `STOCK_LIST_MARKETS`, `TRADE_TYPES`), `.discovery.CatalogEntry`.
- 이 모듈을 import 하는 곳: `src/kiwoom_client/mcp/server.py:25`(`mcp_resources`). 테스트: `tests/test_mcp_resources.py`, 문서 테스트(`tests/test_docs_prompts.py` 등은 서버 경유).

## 함수·클래스별 상세

### `GUIDE` (`resources.py:43-77`)
도구 선택 순서(의도 도구 → `search_tools`), TR 도구 사용법(`params`, `max_rows`, 연속조회), 주문 규칙 5단계. 5번은 "가드를 끄라고 권하지 않는다" 를 명시한다.

### `INSTRUCTIONS` / `DEMO_INSTRUCTIONS` (`resources.py:82-97`)
짧은 요약판. 데모 접두는 모든 응답의 `_demo` 필드를 근거로 가상 데이터임을 밝히라고 지시한다.

### `_Resource` (`resources.py:100-116`)
URI·이름·제목·설명·MIME·지연 `read` 콜러블.

### `market_codes` (`resources.py:123-124`)
`STOCK_LIST_MARKETS` 사본.

### `tool_index` (`resources.py:127-144`)
`spec.endpoint_index()` 로 `module_method → api_id` 를 만들어 TR 도구에만 `api_id` 를 단다. 로컬 도구에는 없다.

### `_field_json` / `tr_detail` (`resources.py:147-172`)
필드의 `id`, `name`, `type`, 선택적 `required`/`length`/`parent`. TR 은 `api_id`, `name`, `menu`, `method`, `url`, `request`, `response`, 선택적 `note`.

### `_resources` (`resources.py:175-196`)
고정 리소스 4개. 코드표 리소스는 `trde_tp`+`dmst_stex_tp`, `mrkt_tp`.

### 프롬프트 렌더 함수 (`resources.py:223-299`)
- `_analyze_stock`: `stock` 필수. 조회만, 주문·권유 금지.
- `_review_account`: 인자 없음. 조회만.
- `_market_today`: `focus` 선택. 조회만.
- `_rebalance`: `target` 필수. `rebalance_plan` → `order_preview` → 확인 전 정지 → 확인받은 주문만 하나씩, 토큰 그대로.
- `_order_checklist`: `request` 필수. 확인 전 주문 금지, `order_tools_enabled=false` 면 정지하고 가드 해제를 권하지 않는다.
- `_NOT_LISTED`(`resources.py:217-220`) 꼬리말은 `_order_checklist` 를 뺀 네 개에 붙는다.

### `_PROMPTS` (`resources.py:302-345`)
5개 프롬프트 정의(이름·제목·설명·인자·렌더러).

### `register` (`resources.py:348-409`)
위 흐름 참고.

## 동시성·오류 처리

상태는 생성 시점의 불변 데이터뿐이다. 오류는 `ValueError` 로 던지고, `resources/read`·`prompts/get` 핸들러는 `tools/call` 과 달리 이를 잡지 않으므로 SDK 가 JSON-RPC 오류로 바꾼다 — 리소스·프롬프트에는 `is_error` 결과 형식이 없으므로 적절하다.

## 리뷰 소견

1. [Info] `src/kiwoom_client/mcp/resources.py:62` — 가이드는 다음 페이지 키를 "응답의 `cont-yn`/`next-key`" 로 안내하고, 이는 응답 헤더를 본문에 접어 넣는 `src/kiwoom_client/base.py:399-402` 와 맞다. 반면 TR 도구 설명은 "응답 cont_yn=Y 면" 이라고 밑줄 표기를 쓴다(`src/kiwoom_client/mcp/schema.py:133`). 같은 개념의 표기가 두 곳에서 다르다(`schema.py` 쪽이 실제 키와 어긋난다).
2. [Info] `src/kiwoom_client/mcp/resources.py:283-299` — `_order_checklist` 만 `_NOT_LISTED` 꼬리말이 없다. 이 프롬프트가 쓰는 `stock_search`·`stock_snapshot`·`order_preview` 는 smart 모드에서 직접 노출되므로 실질 문제는 없고, discovery 모드에서만 안내가 빠진다.

주문 안전 관점: 가이드·instructions·주문 관련 프롬프트가 모두 "미리보기 → 명시적 확인 → 토큰 그대로 → 없으면 우회 금지" 를 일관되게 말한다. 색인 리소스는 가드 이후 카탈로그만 본다. 특이 사항 없음.

## 관련 테스트

- `tests/test_mcp_resources.py` — 코드표가 enum 과 일치, 가격 분류 코드 중복 없음, 리소스·템플릿 목록, capabilities, 가이드의 주문 규칙, 색인이 가드를 따름, discovery 모드 색인, TR 템플릿, 알 수 없는 URI, instructions 길이·흐름, smart 목록에 있는 도구 이름, 프롬프트 목록·인자·주문 프롬프트의 토큰 안내, 프롬프트가 언급한 도구 존재, 카탈로그 id 일치.
- `tests/test_mcp_live_order_regression.py` `test_not_listed_indexed_or_searchable` — 색인에서 주문 도구 제외.
- `tests/test_docs_prompts.py`, `tests/test_mcp_packaging.py`(`test_initialize_reports_version_and_instructions`).
- 공백: 특이 사항 없음.
