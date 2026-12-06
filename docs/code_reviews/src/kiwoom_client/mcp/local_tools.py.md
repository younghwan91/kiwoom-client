# `src/kiwoom_client/mcp/local_tools.py` — 코드 리뷰·데이터 흐름 명세

## 역할

TR 하나에 1:1 로 대응하지 않고 이 패키지에서 직접 구현한 MCP 도구의 공통 표현(`LocalTool`)을 정의한다. `order_preview`, intent 도구(`stock_snapshot`, `get_portfolio`, `watch` …), 고수준 주문 도구(`place_order` …), 메타 도구(`search_tools` …)가 모두 이 dataclass 다. 각 도구는 자신의 toolset 이름을 가져 `KIWOOM_MCP_TOOLSETS` 필터를 REST 도구와 같은 방식으로 받는다.

## 공개 인터페이스

| name | kind | signature | returns | raises |
|---|---|---|---|---|
| `Handler` | 타입 별칭 | `Callable[[Any, dict[str, Any]], Awaitable[Any]]` | `handler(api, arguments)` | — |
| `LocalTool` | frozen dataclass | `(name: str, title: str, description: str, input_schema: dict[str, Any], annotations: types.ToolAnnotations, toolset: str, handler: Handler, example: dict[str, Any] \| None = None)` | — | — |
| `LocalTool.to_mcp` | 메서드 | `() -> types.Tool` | MCP 도구 정의(`example`·`toolset`·`handler` 제외) | pydantic 검증 오류 |

## 데이터 흐름

1. 생성: 각 모듈이 `LocalTool(...)` 을 만든다 — `order_preview.order_preview_tool`, `intents/*`(registry), `orders/tools.order_tools`, `discovery.discovery_tools`.
2. 등록: `server._local_tools` 가 모으고(`src/kiwoom_client/mcp/server.py:264-283`), `build_server` 가 toolset 으로 거른 뒤 `to_mcp()` 로 카탈로그(`CatalogEntry`)와 목록에 넣는다(`src/kiwoom_client/mcp/server.py:150-155`, `184`, `213-214`).
3. 호출: `call_catalog_tool` 이 이름으로 찾아 `await local.handler(api, arguments)` (`src/kiwoom_client/mcp/server.py:187-189`). `api` 는 서버의 `AsyncKiwoomAPI`(테스트·doctor 에서는 `None`). 메타 도구는 `call_listed_tool` 에서 `meta.handler(api, arguments)` 로 부른다(`src/kiwoom_client/mcp/server.py:222`).
4. 반환값은 서버가 마스킹·데모 표식·JSON 직렬화한다.

부수 효과: 이 모듈 자체는 없다.

## 의존 관계

- import: `mcp.types`.
- 이 모듈을 import 하는 곳: `src/kiwoom_client/mcp/server.py:34`, `discovery.py:26`, `helpers.py:17`, `order_preview.py:31`, `orders/tools.py:18`, `intents/__init__.py:26`, `intents/registry.py:22`, `intents/*.py`(chart, conditions, flow, lookup, movers, orders, portfolio, quotes, rebalance, watch). 테스트: `tests/test_mcp_smart_mode.py`.

## 함수·클래스별 상세

### `Handler` (`src/kiwoom_client/mcp/local_tools.py:21`)
네트워크가 필요 없는 도구는 `api` 를 무시해야 한다(주석).

### `LocalTool` (`local_tools.py:24-44`)
- frozen 이지만 `input_schema`·`example` 은 가변 dict 다. 모듈 수준 상수(예: `order_preview.INPUT_SCHEMA`)를 그대로 공유한다.
- `example`: intent 도구 설명에 보이는 예시이자 "모든 도구 호출" 테스트의 입력.

### `LocalTool.to_mcp` (`local_tools.py:37-44`)
`name`, `title`, `description`, `input_schema`, `annotations` 만 옮긴다.

## 동시성·오류 처리

데이터 컨테이너. 오류 경로는 `types.Tool` 의 pydantic 검증뿐이다.

## 리뷰 소견

1. [Low] `src/kiwoom_client/mcp/local_tools.py:7-8` — 모듈 docstring 이 "None of these may place an order. Order tools exist only as guarded REST tools, so the live-order guard stays the single gate for them." 라고 하지만 사실이 아니다. 고수준 주문 도구 `place_order`/`modify_order`/`cancel_order`(`src/kiwoom_client/mcp/orders/tools.py:128`)도 `LocalTool` 이며 실제 주문을 보낸다. 현재 구조는 (1) 실주문 가드가 이 도구들의 등록 여부를 정하고(`src/kiwoom_client/mcp/server.py:281-282`), (2) 전송은 `OrderGate.send` 를 거친다. 즉 "단일 게이트" 는 가드가 아니라 가드 + 주문 게이트의 2단이다. 안전 장치 자체는 맞게 동작하지만, 이 docstring 을 믿고 새 로컬 도구에 주문 경로를 넣거나 리뷰하면 잘못된 전제를 갖게 되므로 갱신이 필요하다.
2. [Info] `src/kiwoom_client/mcp/local_tools.py:28-29` — 공유 dict 스키마를 소비처가 변경하지 않는다는 전제에 기댄다. 현재 변경하는 코드는 없다(`with_max_rows_argument`·`with_token_argument` 는 사본을 만들고, 로컬 도구에는 적용되지 않는다).

## 관련 테스트

- `tests/test_mcp_smart_mode.py` — `test_new_local_tool_is_listed_automatically` 등 로컬 도구 목록·호출.
- `tests/test_mcp_live_order_regression.py` `test_every_local_tool_stays_off_order_endpoints` — 주문 도구가 아닌 로컬 도구가 주문 엔드포인트에 닿지 않는지.
- `tests/test_mcp_intents.py`, `tests/test_mcp_intent_*.py`, `tests/test_mcp_helpers.py` — 개별 로컬 도구.
- 공백: 특이 사항 없음.
