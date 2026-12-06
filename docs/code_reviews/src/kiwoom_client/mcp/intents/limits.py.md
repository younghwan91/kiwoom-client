# `src/kiwoom_client/mcp/intents/limits.py` — 코드 리뷰·데이터 흐름 명세

## 역할

intent 도구 응답의 행 수 기본값과 상한을 정한다. intent 도구가 돌려주는 모든 목록에 상한을 두어 호출 한 번이 에이전트 컨텍스트를 넘치게 하지 않게 한다(`src/kiwoom_client/mcp/intents/limits.py:1-6`). 도구는 `count` 류 인자를 `row_count`로 읽어 `[1, maximum]` 범위로 자르고, `count_schema`로 같은 범위를 JSON 스키마에 밝힌다.

## 공개 인터페이스

| name | kind | signature | returns | raises |
|---|---|---|---|---|
| `DEFAULT_ROWS` | 상수 | `20` | — | — |
| `MAX_ROWS` | 상수 | `500` | — | — |
| `row_count` | 함수 | `(value: Any, *, default: int = DEFAULT_ROWS, maximum: int = MAX_ROWS) -> int` | `[1, maximum]` 안의 정수 | `ValueError`(정수가 아님, bool) |
| `count_schema` | 함수 | `(default: int = DEFAULT_ROWS, maximum: int = MAX_ROWS) -> dict[str, Any]` | `{"type": "integer", "minimum": 1, "maximum", "default", "description"}` | — |

## 데이터 흐름

`row_count(value, default, maximum)` (`src/kiwoom_client/mcp/intents/limits.py:19-33`):

1. `None`이거나 공백 문자열이면 `default`(`:25-26`). `default`는 범위로 자르지 않는다.
2. `bool`이면 `ValueError`(`:27-28`). `True`가 1로 읽히는 것을 막는다.
3. `int(str(value).strip())`. 실패하면 원래 값을 담은 `ValueError`(`:29-32`). `str()`을 거치므로 `10.0`(float)은 `"10.0"`이 되어 거부되고, `"10"`과 `10`은 받는다.
4. `max(1, min(number, maximum))`(`:33`). 0과 음수는 1, 상한을 넘는 값은 `maximum`으로 조용히 잘린다.

`count_schema`(`:36-44`)는 같은 기본값·상한으로 스키마 조각을 만든다. 설명은 `"돌려줄 행 수 (기본 N, 최대 M)"`.

부수 효과: 없다(순수 함수).

## 의존 관계

- 가져오는 것: 없음(`typing.Any`만).
- 가져다 쓰는 곳(grep 확인): `src/kiwoom_client/mcp/intents/chart.py:14`, `conditions.py:16`, `flow.py:14`, `movers.py:19`, `orders.py:19`(모두 `count_schema`, `row_count`), `tests/test_mcp_intents.py:10`(`row_count`).
- 도구별 실제 값: chart 60/500, conditions 50/300, flow 20/250(`days`), movers 20/100, orders 50/200. `MAX_ROWS`(500)는 "단일 목록의 하드 상한"이라는 주석(`:15`)과 달리 각 모듈이 자기 값을 넘기며, 모두 500 이하다.

## 함수·클래스별 상세

### `row_count(...)` (`:19-33`)
위 "데이터 흐름"을 참고한다. 경계: `"  "` → default, `"abc"` → `ValueError`, `"-5"` → 1, `"1e3"` → `ValueError`(int 파싱 불가), `" 7 "` → 7.

### `count_schema(...)` (`:36-44`)
`flow.py`는 이 결과에 `description`만 덮어써서 쓴다(`flow.py:121`).

## 동시성·오류 처리

순수 함수라 해당 없음. 오류는 모두 `ValueError`이고, 서버가 도구 오류로 돌려준다.

## 리뷰 소견

1. **[Info] 범위를 벗어난 값은 오류 없이 잘린다** — `src/kiwoom_client/mcp/intents/limits.py:33`. 스키마는 `minimum: 1`/`maximum`을 밝히지만, 서버는 클라이언트 측 검증을 강제하지 않으므로 `count=10000`도 오류 없이 상한으로 바뀐다. 응답 `count` 필드로 실제 개수를 알 수 있어 문제는 아니다. 의도된 관대함이다.
2. **[Info] float 정수값(`10.0`)을 거부한다** — `:30`. JSON 숫자 `10.0`을 보내는 클라이언트는 드물지만, 그럴 때 오류 메시지가 "정수여야 합니다"로 명확하다.

특이 사항 없음(위 Info 외).

## 관련 테스트

- `tests/test_mcp_intents.py` — `test_row_count_clamps`.
- 도구별 `count` 처리는 `tests/test_mcp_intent_chart.py`(`test_bad_arguments_are_tool_errors`), `tests/test_mcp_intent_conditions.py`(`test_count_stops_paging`)가 간접적으로 다룬다.
