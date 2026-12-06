# `src/kiwoom_client/mcp/annotations.py` — 코드 리뷰·데이터 흐름 명세

## 역할

REST·condition_search 도구의 MCP annotations(`title`, `readOnlyHint`, `destructiveHint`, `idempotentHint`, `openWorldHint`)와 제목을 만든다. Claude Code·Claude Desktop 같은 클라이언트는 이 힌트로 자동 승인 여부·확인 프롬프트를 정한다. 힌트는 실주문 가드와 같은 `RestToolSpec.guarded` 플래그에서 파생되므로 "주문 도구" 판정이 둘 사이에 어긋날 수 없다. 힌트는 힌트일 뿐 가드를 대신하지 않는다(모듈 docstring).

로컬 도구(`order_preview`, intent 도구, 고수준 주문 도구, 메타 도구)는 각자 annotations 를 직접 정의하며 이 모듈을 거치지 않는다.

## 공개 인터페이스

| name | kind | signature | returns | raises |
|---|---|---|---|---|
| `LIVE_ORDER_TITLE_PREFIX` | 상수 | `str = "[주문] "` | — | — |
| `tool_title` | 함수 | `(spec: RestToolSpec) -> str` | 설명 첫 줄(없으면 도구 이름), 주문 도구는 `[주문] ` 접두 | — |
| `tool_annotations` | 함수 | `(spec: RestToolSpec) -> types.ToolAnnotations` | 힌트 묶음 | — |

비공개: `_SUBSCRIPTION_TOOLS = {"condition_search_realtime", "condition_search_cancel"}`.

## 데이터 흐름

`build_server` 가 카탈로그를 만들 때 TR·condition_search 스펙마다 `title=tool_title(spec)`, `annotations=tool_annotations(spec)` 를 넣는다(`src/kiwoom_client/mcp/server.py:172`, `179`).

`tool_annotations` (`src/kiwoom_client/mcp/annotations.py:37-65`):

1. `guarded`(주문 도구): `read_only=False`, `destructive=True`, `idempotent=False`, `open_world=True`.
2. condition_search 의 realtime/cancel: `read_only=False`, `destructive=False`, `idempotent=True`, `open_world=True`.
3. 그 밖(조회): `read_only=True`, `open_world=True`.

이 힌트는 이후 세 곳에서 다시 읽힌다: `discovery._summary`/`resources.tool_index` 의 `read_only` 필드, `discovery_tools` 의 `call_tool` `destructive_hint`(카탈로그에 파괴적 도구가 하나라도 있는지, `src/kiwoom_client/mcp/discovery.py:111-114`).

부수 효과: 없음.

## 의존 관계

- import: `mcp.types`, `.tools.RestToolSpec`.
- 이 모듈을 import 하는 곳: `src/kiwoom_client/mcp/server.py:26`. 테스트: `tests/test_mcp_annotations.py`.

## 함수·클래스별 상세

### `tool_title` (`annotations.py:28-34`)
설명을 strip 한 뒤 첫 줄. REST 도구의 설명 첫 줄은 docstring 첫 줄이다(`src/kiwoom_client/mcp/schema.py:124`, `130`). 설명이 비면 `tool_name`. guarded 면 접두.

### `tool_annotations` (`annotations.py:37-65`)
위 흐름 참고. 제목을 annotations 의 `title` 에도 넣는다.

## 동시성·오류 처리

순수 함수, 오류 경로 없음.

## 리뷰 소견

1. [Low] `src/kiwoom_client/mcp/annotations.py:25`, `src/kiwoom_client/mcp/annotations.py:57` — 구독 상태를 바꾸는 도구 판정이 메서드 이름 기준이라 `condition_search_condition_search` 는 읽기 전용(`read_only_hint=True`)으로 표시된다. 그러나 이 도구는 `search_type` 인자를 받고(`src/kiwoom_client/mcp/server.py:311`, `350`), `"1"` 이면 `condition_search_realtime` 과 똑같이 실시간 조건검색을 등록한다(`src/kiwoom_client/domestic/condition_search.py:49`, `72-77`). 클라이언트가 읽기 전용 힌트로 자동 승인하는 도구가 서버 측 구독 상태를 바꿀 수 있다. 주문과 무관하고 비파괴적이라 영향은 작다. 스키마에서 `search_type` 을 빼거나 `"0"` 으로 고정하는 방법이 있다.
2. [Info] `src/kiwoom_client/mcp/annotations.py:46` — 모든 REST 도구가 `open_world_hint=True` 다. 데모 모드(외부 연결 없음)에서도 같다. 힌트의 의미상 허용 범위다.

## 관련 테스트

- `tests/test_mcp_annotations.py` — 모든 주문 도구가 파괴적·비읽기전용, 모든 조회 도구가 읽기 전용, 제목이 docstring 첫 줄, 주문 제목 접두, 목록 도구 전부 제목·annotations 보유, 목록의 주문 도구 파괴적, condition_search 힌트, camelCase 직렬화.
- `tests/test_mcp_discovery.py` `test_call_tool_annotation_reflects_whether_orders_are_reachable`.
- 공백: `condition_search_condition_search` 의 `search_type="1"` 경로(소견 1)를 고려한 테스트가 없다.
