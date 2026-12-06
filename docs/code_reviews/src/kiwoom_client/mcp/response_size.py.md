# `src/kiwoom_client/mcp/response_size.py` — 코드 리뷰·데이터 흐름 명세

## 역할

큰 리스트 응답(차트·순위·종목 리스트 수백 행)이 에이전트 컨텍스트를 채우지 않도록 opt-in 으로 행 수를 자른다. 도구 호출마다 `max_rows` 인자로, 또는 서버 기본값(`KIWOOM_MCP_MAX_ROWS` / `--max-rows`)으로 켠다. 둘 다 없으면 키움 응답을 그대로 돌린다. 잘랐을 때는 응답에 `_truncated` 를 붙여 부분 목록을 전체로 오인하지 않게 한다.

## 공개 인터페이스

| name | kind | signature | returns | raises |
|---|---|---|---|---|
| `ENV_VAR` | 상수 | `"KIWOOM_MCP_MAX_ROWS"` | — | — |
| `ARGUMENT` | 상수 | `"max_rows"` | — | — |
| `MARKER` | 상수 | `"_truncated"` | — | — |
| `ARGUMENT_SCHEMA` | 상수 | `dict` (`integer`, `minimum: 1`, 한글 설명) | — | — |
| `parse_max_rows` | 함수 | `(value: Any) -> int \| None` | `None`/빈 문자열 → `None`, 아니면 양의 정수 | `ValueError`(0, 음수, 정수 아님, bool) |
| `max_rows_from_env` | 함수 | `(env: Mapping[str, str] \| None = None) -> int \| None` | env 값 파싱 | `ValueError` |
| `limit_rows` | 함수 | `(result: Any, max_rows: int \| None) -> Any` | 잘린 얕은 사본 또는 원본 | — |
| `with_max_rows_argument` | 함수 | `(schema: dict[str, Any]) -> dict[str, Any]` | `max_rows` 속성이 더해진 스키마 사본 | — |

## 데이터 흐름

1. 서버 기본값: `cli.main` 이 `--max-rows`(`_max_rows_arg` → `parse_max_rows`) 또는 `max_rows_from_env()` 로 정하고(`src/kiwoom_client/mcp/cli.py:344-350`) `run_server` → `build_server(max_rows=...)` 로 넘긴다.
2. 스키마: 조회 TR 도구의 입력 스키마에 `with_max_rows_argument` 로 `max_rows` 를 더한다(`src/kiwoom_client/mcp/server.py:177`). 주문 TR 도구에는 더하지 않는다(대신 `confirm_token`).
3. 호출: `call_catalog_tool` 이 TR 도구 인자에서 `max_rows` 를 꺼내(`src/kiwoom_client/mcp/server.py:190-192`) 키움 요청 바디에 실리지 않게 하고, 호출별 값이 없으면 서버 기본값을 쓴다. 호출별 값은 `parse_max_rows` 로 검증되어 잘못되면 `ValueError` → 도구 오류.
4. 결과: `limit_rows(result, limit)` (`src/kiwoom_client/mcp/response_size.py:62-81`) — `limit` 이 `None` 이거나 결과가 dict 가 아니면 그대로. 최상위 값 중 길이가 `limit` 을 넘는 리스트만 앞에서 자르고, `_truncated = {key: {"total": 원래 길이, "returned": limit}}` 를 붙인 얕은 사본을 돌린다. 주문 TR 도구 결과에도 같은 함수가 적용된다(`src/kiwoom_client/mcp/server.py:202`) — 주문 응답에는 보통 긴 리스트가 없어 영향이 없다.
5. 로컬 도구(intent 도구 등)는 `call_catalog_tool` 의 로컬 분기에서 `max_rows` 를 꺼내지 않는다 — 필요하면 각 도구가 자체 인자로 처리한다.

부수 효과: 없음.

## 의존 관계

- import: 표준 `os` 만.
- 이 모듈을 import 하는 곳: `src/kiwoom_client/mcp/server.py:43-44`, `src/kiwoom_client/mcp/cli.py:39-40`, `src/kiwoom_client/mcp/doctor.py:31-32`.

## 함수·클래스별 상세

### `ARGUMENT_SCHEMA` (`response_size.py:28-35`)
모든 조회 도구에 반복되는 속성. 공유 dict 객체라 `with_max_rows_argument` 결과들이 같은 객체를 참조한다(변경하는 코드는 없다).

### `parse_max_rows` (`response_size.py:38-54`)
- `bool` 을 먼저 거부한다(`True` 가 `int` 1 로 통과하는 것을 막음).
- `int(str(value).strip())` 라서 `2.0`(float)이나 `"2.5"` 는 거부되고 `"  7 "` 은 7.

### `max_rows_from_env` (`response_size.py:57-59`)
미설정이면 `None`.

### `limit_rows` (`response_size.py:62-81`)
- 중첩된 리스트(최상위 dict 값 안의 dict 안의 리스트)는 자르지 않는다.
- 입력을 바꾸지 않는다.

### `with_max_rows_argument` (`response_size.py:84-88`)
`setdefault` 라서 스키마에 이미 `max_rows` 속성이 있으면 덮어쓰지 않는다.

## 동시성·오류 처리

순수 함수. 오류는 `parse_max_rows` 의 `ValueError` 하나.

## 리뷰 소견

1. [Info] `src/kiwoom_client/mcp/response_size.py:80` — 원래 응답에 `_truncated` 키가 있으면 덮어쓴다. 키움 응답에 그런 키는 없으므로 실제 영향은 없다.
2. [Info] `src/kiwoom_client/mcp/response_size.py:70-74` — 최상위 리스트만 자른다(docstring 명시). intent 도구처럼 결과를 한 단계 감싸는 도구에는 효과가 없다.

특이 사항 없음.

## 관련 테스트

- `tests/test_mcp_response_size.py` — `None` 통과, 긴 최상위 리스트 모두 자르고 표시, 자를 것 없으면 표시 없음, 비dict 통과, 양의 정수 외 거부, env, 스키마 사본, 기본 전체 반환, 호출별 `max_rows` 가 키움에 전송되지 않음, 서버 기본값·호출별 덮어쓰기, 잘못된 값의 도구 오류화, 조회 스키마에는 있고 주문 스키마에는 없음, `call_tool` 경유, CLI 플래그·env, 잘못된 플래그.
- 공백: 특이 사항 없음.
