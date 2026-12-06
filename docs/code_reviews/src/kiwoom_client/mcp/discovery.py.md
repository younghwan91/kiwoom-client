# `src/kiwoom_client/mcp/discovery.py` — 코드 리뷰·데이터 흐름 명세

## 역할

~180개 TR 도구를 목록에 올리는 대신 메타 도구 3개(`search_tools`, `describe_tool`, `call_tool`)로 카탈로그를 탐색·실행하게 한다. smart(기본)·discovery 모드에서 쓰인다. 메타 도구는 서버가 이미 실주문 가드와 toolset 필터로 거른 카탈로그만 본다 — 가드가 뺀 주문 도구는 여기서도 "Unknown tool" 이다. `call_tool` 은 서버가 넘겨 준 `Caller`(`server.call_catalog_tool`)를 그대로 부르므로 주문 도구 호출도 같은 주문 게이트를 지난다.

## 공개 인터페이스

| name | kind | signature | returns | raises |
|---|---|---|---|---|
| `SEARCH_TOOLS`, `DESCRIBE_TOOL`, `CALL_TOOL` | 상수 | `str` | 메타 도구 이름 | — |
| `META_TOOL_NAMES` | 상수 | `frozenset[str]` | 위 3개 | — |
| `DEFAULT_LIMIT` / `MAX_LIMIT` | 상수 | `int` | 20 / 50 | — |
| `Caller` | 타입 별칭 | `Callable[[str, dict[str, Any]], Awaitable[Any]]` | — | — |
| `CatalogEntry` | frozen dataclass | `(tool: types.Tool, toolset: str)` | — | — |
| `search` | 함수 | `(entries: list[CatalogEntry], query: str = "", *, toolset: str \| None = None, limit: int = DEFAULT_LIMIT) -> dict[str, Any]` | toolset 요약 또는 검색 결과 | `ValueError`/`TypeError`(`int(limit)` 실패) |
| `describe` | 함수 | `(entries_by_name: Mapping[str, CatalogEntry], name: str) -> dict[str, Any]` | 도구 정의 JSON + `toolset` | `ValueError`(알 수 없는 이름) |
| `discovery_tools` | 함수 | `(entries: list[CatalogEntry], call: Caller) -> list[LocalTool]` | 메타 도구 3개 | — |

비공개: `_summary`, 클로저 `on_search`, `on_describe`, `on_call`.

## 데이터 흐름

1. 서버가 카탈로그(`list[CatalogEntry]`)를 만든 뒤 full 이 아니면 `discovery_tools(catalog, call_catalog_tool)` 를 호출한다(`src/kiwoom_client/mcp/server.py:206`).
2. `discovery_tools` (`src/kiwoom_client/mcp/discovery.py:107-208`):
   - `by_name` 사전, toolset 이름 목록(검색 스키마의 `enum`), `any_destructive`(카탈로그에 파괴적 도구가 하나라도 있는지)를 미리 계산한다(`discovery.py:109-114`).
   - `call_tool` 의 `destructive_hint` 가 `any_destructive` 를 따른다(`discovery.py:201`) — 주문 도구가 등록되지 않은 서버에서는 `call_tool` 도 비파괴로 표시된다.
3. `search_tools` 호출 → `on_search` → `search(...)` (`discovery.py:58-95`):
   - `limit` 을 `int` 로 바꿔 1~50 으로 자른다.
   - query·toolset 이 모두 없으면 toolset 별 개수 요약과 힌트를 돌린다.
   - 있으면 이름·제목·설명을 소문자로 합친 haystack 에 모든 단어가 들어 있는 항목만 남기고, 이름·제목에 걸린 단어 수 내림차순, 이름 오름차순으로 정렬해 앞의 `limit` 개를 돌린다(`total`, `truncated` 포함).
4. `describe_tool` → `describe` (`discovery.py:98-104`): `types.Tool.model_dump(by_alias=True, exclude_none=True, mode="json")` 에 `toolset` 을 더한다(camelCase 키 — `inputSchema`, `readOnlyHint`).
5. `call_tool` → `on_call` (`discovery.py:127-136`):
   - 메타 도구 이름이면 거부(재귀 방지), 카탈로그에 없으면 거부, `arguments` 가 dict 가 아니면 거부.
   - `await call(name, inner)` — 서버의 `call_catalog_tool`. 주문 TR 도구라면 여기서 `OrderGate.send_tr` 로 들어간다(`src/kiwoom_client/mcp/server.py:195-202`).

부수 효과: 이 모듈 자체는 없다. `call_tool` 이 위임한 도구의 부수 효과(네트워크·주문·감사 로그)만 있다.

## 의존 관계

- import: `mcp.types`, `kiwoom_client.mcp.local_tools.LocalTool`.
- 이 모듈을 import 하는 곳: `src/kiwoom_client/mcp/server.py:31`(`CatalogEntry`, `discovery_tools`), `src/kiwoom_client/mcp/resources.py:31`(`CatalogEntry`).

## 함수·클래스별 상세

### `CatalogEntry` (`discovery.py:40-45`)
서버가 노출할 수 있는 도구 하나와 그 toolset. 메타 도구 자신은 카탈로그에 들어가지 않는다.

### `_summary` (`discovery.py:48-55`)
검색 결과 항목: `name`, `title`, `toolset`, `read_only`(annotations 의 `read_only_hint`).

### `search` (`discovery.py:58-95`)
- `toolset` 이 카탈로그에 없는 값이면 빈 결과(`total: 0`)를 돌린다. 오류는 아니다.
- 정렬 키는 `(-hits, name)` 이고 이름이 유일하므로 `CatalogEntry` 끼리 비교되는 일은 없다.
- 부분 문자열 일치라 "주문" 같은 단어는 설명에 "주문"이 들어간 조회 도구도 맞는다.

### `describe` (`discovery.py:98-104`)
알 수 없는 이름은 `ValueError` → 서버가 `is_error` 로 돌린다.

### `discovery_tools` (`discovery.py:107-208`)
- `search_tools`: `read_only_hint=True`, `open_world_hint=False`, toolset `"discovery"`.
- `describe_tool`: 같은 힌트, `name` 필수.
- `call_tool`: `read_only_hint=False`, `destructive_hint=any_destructive`, `idempotent_hint=False`, `open_world_hint=True`.
- 세 도구 모두 toolset `"discovery"` 이지만 `build_server` 는 메타 도구를 toolset 필터 대상에 넣지 않는다(필터는 카탈로그에 이미 적용됨).

## 동시성·오류 처리

상태는 생성 시점의 불변 사전뿐이라 동시 호출에 안전하다. 오류는 `ValueError` 로 나와 서버의 `is_error` 경로를 탄다.

## 리뷰 소견

1. [Low] `src/kiwoom_client/mcp/discovery.py:70`, `src/kiwoom_client/mcp/discovery.py:121` — `limit` 에 `null` 이 오면 `arguments.get("limit", DEFAULT_LIMIT)` 이 `None` 을 돌려 `int(None)` 이 `TypeError` 를 낸다. 서버의 `on_call_tool` 은 `ValueError` 만 잡으므로(`src/kiwoom_client/mcp/server.py:234`) `is_error` 결과가 아니라 JSON-RPC 오류가 된다. `"abc"` 같은 문자열은 `ValueError` 라 정상적으로 도구 오류가 된다.
2. [Info] `src/kiwoom_client/mcp/discovery.py:120` — `toolset` 값은 스키마의 `enum` 으로만 안내되고 핸들러에서는 검증하지 않는다. 틀린 값은 오류 대신 빈 결과가 된다.

주문 안전 관점: `call_tool` 은 이름을 `by_name`(가드·필터 이후 카탈로그)에서만 해석하므로 가드가 뺀 도구에 닿을 수 없다. 특이 사항 없음.

## 관련 테스트

- `tests/test_mcp_discovery.py` — env/플래그, 기본(full) 목록, discovery 목록, 카탈로그 도구 직접 호출 불가, toolset 요약, 한글 docstring 검색, toolset·limit, describe 스키마·annotations, `call_tool` annotation 이 주문 도달 가능성을 반영, REST·로컬 도구 실행, 메타 재귀 금지, opt-in 없을 때 주문 도구 unknown·검색 불가, toolset 필터 적용, 설정 스니펫.
- `tests/test_mcp_smart_mode.py` — smart 모드에서 `call_tool` 경유 TR 실행.
- `tests/test_mcp_live_order_regression.py` — `test_not_listed_indexed_or_searchable`, `test_not_callable_by_any_route`.
- 공백: `limit=None`(소견 1)과 잘못된 `toolset` 문자열 동작을 검사하는 테스트가 없다.
