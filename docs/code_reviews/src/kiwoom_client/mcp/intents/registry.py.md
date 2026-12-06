# `src/kiwoom_client/mcp/intents/registry.py` — 코드 리뷰·데이터 흐름 명세

## 역할

모든 intent 도구를 선언하는 단일 레지스트리다. 각 intent 모듈은 `@register`로 팩토리(`IntentContext → list[LocalTool]`)를 등록하고, 서버는 `build_intent_tools`로 완성된 목록을 받는다. `read_only_tool`은 조회 도구용 `LocalTool`을 일관된 어노테이션(`readOnlyHint=true`, `openWorldHint=true`)과 예시가 붙은 설명으로 만든다. intent 도구는 조회만 하며 주문을 내거나 정정·취소하지 않는다(`src/kiwoom_client/mcp/intents/registry.py:8-10`).

## 공개 인터페이스

| name | kind | signature | returns | raises |
|---|---|---|---|---|
| `IntentContext` | frozen dataclass | `IntentContext(session: Any = None)` | — | — |
| `Factory` | 타입 별칭 | `Callable[[IntentContext], list[LocalTool]]` | — | — |
| `register` | 데코레이터 | `(factory: Factory) -> Factory` | 같은 팩토리 | — |
| `build_intent_tools` | 함수 | `(context: IntentContext \| None = None) -> list[LocalTool]` | 등록 순서대로 이어 붙인 도구 목록 | `RuntimeError`(이름 중복), 팩토리 예외 |
| `read_only_tool` | 함수 | `(*, name, title, description, properties, toolset, handler, example, required=()) -> LocalTool` | 조회 도구 | `TypeError`(`example`이 JSON 직렬화 불가) |

## 데이터 흐름

1. **등록**: 모듈 import 시 `@register`가 모듈 전역 리스트 `_FACTORIES`(`:39`)에 팩토리를 append한다(`:42-46`).
2. **빌드**(`:49-61`): `context`가 없으면 기본 `IntentContext()`. 팩토리를 순서대로 불러 도구를 평탄화하고, 이름 목록에서 두 번 이상 나오는 이름을 모아 있으면 `RuntimeError("intent 도구 이름이 겹칩니다: …")`.
3. **도구 생성**(`read_only_tool`, `:64-95`):
   - 설명 끝에 `" 예: " + json.dumps(example, ensure_ascii=False)`를 붙인다(`:80`).
   - 입력 스키마는 `{"type": "object", "properties": properties}`이고, `required`가 있으면 `"required": list(required)`를 더한다(`:81-83`).
   - 어노테이션은 `ToolAnnotations(title, read_only_hint=True, destructive_hint=False, open_world_hint=True)`(`:89-91`).
   - `LocalTool(..., toolset=toolset, handler=handler, example=example)`. 테스트가 `example`로 모든 도구를 실제 호출한다(docstring `:77-78`).

출력: `LocalTool` 목록. 부수 효과: 전역 리스트 변경(등록 시).

## 의존 관계

- 가져오는 것: `json`, `dataclasses`, `mcp.types`, `kiwoom_client.mcp.local_tools`(`Handler`, `LocalTool`).
- 가져다 쓰는 곳(grep 확인):
  - `src/kiwoom_client/mcp/intents/__init__.py:25` — `IntentContext`, `build_intent_tools`
  - 모든 intent 모듈 — `IntentContext`, `read_only_tool`, `register`: `chart.py:15`, `conditions.py:18`, `flow.py:16`, `lookup.py:16`, `movers.py:21`, `orders.py:21`, `portfolio.py:22`, `quotes.py:15`, `rebalance.py:22`, `watch.py:20`
  - `src/kiwoom_client/mcp/helpers.py:16` — `IntentContext`
  - `tests/test_mcp_intents.py:9` — 모듈 자체(`_FACTORIES` monkeypatch)

## 함수·클래스별 상세

### `IntentContext` (`:25-34`)
팩토리가 핸들러에 `api` 말고 묶을 수 있는 것이다. 현재는 공유 WebSocket `session` 하나뿐이다. frozen이다.

### `register(factory)` (`:42-46`)
중복 등록을 검사하지 않는다. 같은 팩토리를 두 번 등록하면 빌드 단계에서 이름 중복으로 걸린다.

### `build_intent_tools(context=None)` (`:49-61`)
`names.count`를 쓰므로 O(n²)이지만, 도구가 십여 개라 무시할 만하다. 팩토리가 예외를 던지면 그대로 전파된다.

### `read_only_tool(...)` (`:64-95`)
- `additionalProperties`를 지정하지 않으므로 스키마 밖 인자를 거부하지 않는다. 핸들러가 `arguments.get(...)`으로 필요한 키만 읽으므로, 오타 난 인자는 조용히 무시되고 기본값이 쓰인다.
- `idempotent_hint`는 설정하지 않는다(MCP 기본값을 따름).

## 동시성·오류 처리

- `_FACTORIES`는 import 시점에만 바뀌고 이후 읽기 전용이다.
- 이름 중복은 서버 구성 단계의 `RuntimeError`로 빠르게 실패한다.

## 리뷰 소견

1. **[Info] 모듈 docstring 일부가 현재 구조와 다르다** — `src/kiwoom_client/mcp/intents/registry.py:8-10`. "order tools exist only as guarded REST tools"라고 하지만, 지금은 고수준 주문 도구(`place_order` 등, `src/kiwoom_client/mcp/orders/tools.py`)가 `LocalTool`로도 존재한다. 그 도구들도 opt-in 가드와 주문 게이트 뒤에 있으므로 안전성 주장 자체는 유효하다. "주문은 가드가 등록하는 도구(원시 TR과 `orders.tools`)로만, 모두 `OrderGate`를 거쳐서"로 고치면 정확해진다.
2. **[Low] intent 도구 스키마가 열려 있어 잘못된 인자가 조용히 무시된다** — `src/kiwoom_client/mcp/intents/registry.py:81`. 예를 들어 `get_chart`에 `cout: 100`(오타)을 넣으면 오류 없이 기본 60개가 돌아온다. 조회 도구라 위험은 없지만, `additionalProperties: false`를 두면 에이전트가 실수를 바로 알 수 있다. 다만 일부 MCP 클라이언트가 여분의 키를 붙이는 경우를 고려한 선택일 수도 있다.

## 관련 테스트

- `tests/test_mcp_intents.py` — `test_every_intent_tool_is_read_only`(어노테이션), `test_descriptions_carry_an_example`, `test_duplicate_names_are_rejected`(`_FACTORIES` monkeypatch로 `RuntimeError` 확인), `test_names_do_not_collide_with_rest_tools`, `test_tool_table_lists_every_intent_tool`.
- `tests/test_mcp_live_order_regression.py` — `test_every_local_tool_stays_off_order_endpoints`(`example`로 모든 로컬 도구를 호출).
