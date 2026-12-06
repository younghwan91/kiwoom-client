# `src/kiwoom_client/mcp/intents/__init__.py` — 코드 리뷰·데이터 흐름 명세

## 역할

"intent 도구" 패키지의 입구다. intent 도구는 사람이 묻는 한 가지("내 잔고", "삼성전자 일봉")에 api_id나 Kiwoom 필드명 없이 한 번의 호출로 답하는 조회 전용 MCP 도구다. 패키지를 import하면 하위 intent 모듈 10개가 import되면서 각자의 팩토리가 `registry`에 등록되고(`src/kiwoom_client/mcp/intents/__init__.py:13-24`), `intent_tools(session)`이 완성된 `LocalTool` 목록을 돌려준다(`:31-33`).

## 공개 인터페이스

| name | kind | signature | returns | raises |
|---|---|---|---|---|
| `IntentContext` | 재수출 dataclass | `IntentContext(session: Any = None)` | — | — |
| `intent_tools` | 함수 | `(session: Any = None) -> list[LocalTool]` | 등록 순서대로 모든 intent 도구 | `RuntimeError`(도구 이름 중복, `registry.build_intent_tools`) |
| `__all__` | 상수 | `["IntentContext", "intent_tools"]` | — | — |

## 데이터 흐름

1. **import 시점**(`:13-24`): `chart`, `conditions`, `flow`, `lookup`, `movers`, `orders`, `portfolio`, `quotes`, `rebalance`, `watch`를 이 순서로 import한다. 각 모듈의 `@register` 팩토리가 `registry._FACTORIES`에 붙는다. 하위 모듈이 다른 등록 모듈을 import하는 경우는 `rebalance` → `portfolio`·`quotes`, `watch` → `quotes`뿐이고, 둘 다 나열상 앞선 모듈이라 현재 등록 순서는 이 나열 순서와 같다. 하위 모듈(예: `intents.lookup`)을 직접 import해도 파이썬이 이 `__init__`을 먼저 실행하므로 순서는 바뀌지 않는다.
2. **호출 시점**(`:31-33`): `intent_tools(session)` → `build_intent_tools(IntentContext(session=session))` → 팩토리마다 `factory(context)`를 불러 도구 목록을 이어 붙이고 이름 중복을 검사한다.
3. 출력: `LocalTool` 목록. 서버의 `_local_tools`가 `order_preview`(및 opt-in 시 고수준 주문 도구) 뒤에 붙인다(`src/kiwoom_client/mcp/server.py:280-283`).

부수 효과: import 시점의 전역 등록(`registry._FACTORIES` 변경). 네트워크 호출은 없다.

## 의존 관계

- 가져오는 것: 하위 intent 모듈 10개(등록용, `noqa: F401`), `registry.IntentContext`·`build_intent_tools`, `kiwoom_client.mcp.local_tools.LocalTool`.
- 가져다 쓰는 곳(grep 확인):
  - `src/kiwoom_client/mcp/server.py:33` — `intent_tools`
  - `tests/test_mcp_intents.py:8-9`, `tests/test_mcp_live_order_regression.py:22`
  - 간접: `src/kiwoom_client/mcp/orders/checks.py:31`(`intents.normalize`)와 `src/kiwoom_client/mcp/helpers.py:9`, `:16`(`intents.lookup`, `intents.registry`)가 하위 모듈을 import하면, 파이썬은 먼저 이 `__init__`을 실행하므로 모든 intent 모듈이 등록된다.

## 함수·클래스별 상세

### `intent_tools(session=None)` (`:31-33`)
`session`은 서버가 공유하는 WebSocket 세션(`ConditionSearchSession`)이다. 조건검색(`condition_search_run`)과 실시간 감시(`watch`)만 쓴다. `None`이면 두 도구는 목록에는 나오지만 호출할 때 "WebSocket 세션이 없어" `ValueError`를 낸다. 호출할 때마다 새 `LocalTool` 객체를 만든다.

## 동시성·오류 처리

- 등록은 import 시점에 한 번 일어나고, 파이썬 import 잠금이 보호한다.
- 이름 중복은 `RuntimeError`로 서버 구성 단계에서 바로 드러난다(`src/kiwoom_client/mcp/intents/registry.py:57-60`).

## 리뷰 소견

1. **[Info] 등록 순서가 암묵적인 import 순서에 기댄다** — `src/kiwoom_client/mcp/intents/__init__.py:13-24`. registry docstring은 "등록 순서 = 목록 순서"라고 한다. 지금은 나열 순서와 같지만, 앞쪽 모듈(예: `chart`)이 뒤쪽 등록 모듈(예: `quotes`)을 import하게 바뀌면 순서가 조용히 달라진다. 목록 순서가 중요하다면(스마트 모드에서 에이전트가 보는 순서) 팩토리에 명시적 순서 값을 두는 편이 안전하다. 동작 오류는 아니다.
2. **[Info] 모듈 재로딩에 취약하다** — `importlib.reload`로 하위 모듈을 다시 불러오면 같은 팩토리가 두 번 등록되어 `build_intent_tools`가 `RuntimeError`를 낸다. 일반 실행 경로에서는 생기지 않는다.

## 관련 테스트

- `tests/test_mcp_intents.py` — `test_every_intent_tool_is_read_only`, `test_names_do_not_collide_with_rest_tools`, `test_descriptions_carry_an_example`, `test_duplicate_names_are_rejected`, `test_server_lists_intent_tools`, `test_tool_table_lists_every_intent_tool`.
- `tests/test_mcp_live_order_regression.py` — `test_every_local_tool_stays_off_order_endpoints`: 모든 intent 도구를 예시 인자로 불러도 주문 엔드포인트에 요청이 가지 않는다.
