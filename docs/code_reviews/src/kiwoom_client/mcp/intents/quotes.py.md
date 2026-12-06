# `src/kiwoom_client/mcp/intents/quotes.py` — 코드 리뷰·데이터 흐름 명세

## 역할

`get_quotes` intent 도구를 제공한다. 여러 종목의 현재가·등락·거래량·시가총액을 한 번에 돌려준다(`src/kiwoom_client/mcp/intents/quotes.py:1-7`). ka10095(관심종목정보요청)는 `|`로 이은 코드를 최대 20개까지 한 번에 받으므로, 관심종목 목록 하나에 요청 한 번이면 된다. 이름을 먼저 해석하고, 해석하지 못한 이름이나 Kiwoom이 돌려주지 않은 코드는 그 종목만 `error` 항목이 되며 나머지는 정상으로 답한다. `fetch_quotes`와 `parse_stock_list`는 `rebalance`·`watch`가 재사용한다.

## 공개 인터페이스

| name | kind | signature | returns | raises |
|---|---|---|---|---|
| `MAX_STOCKS` | 상수 | `20` | — | — |
| `SOURCE` | 상수 | `"ka10095 관심종목정보요청"` | — | — |
| `QUOTE_FIELDS` | 상수 | `dict[str, tuple[str, Any]]` | — | — |
| `parse_stock_list` | 함수 | `(value: Any) -> list[str]` | 공백이 아닌 문자열 목록 | `TypeError`(반복 불가 값) |
| `fetch_quotes` | async 함수 | `(api, codes: Sequence[str]) -> dict[str, dict]` | 코드 → 시세 | `ValueError`(중복 제거 후 20개 초과), 조회 예외 |
| `get_quotes` | async 함수 | `(api, stocks: Any) -> dict` | `{"source", "requested", "failed", "quotes"}` | `ValueError`(빈 목록·20개 초과), 해석·조회 중 `ValueError`가 아닌 예외 |
| `quote_tools` | 등록 팩토리 | `(_context) -> list[LocalTool]` | 도구 1개 | — |

## 데이터 흐름

`get_quotes(api, stocks)` (`src/kiwoom_client/mcp/intents/quotes.py:70-98`):

1. `parse_stock_list(stocks)`(`:41-46`): `None` → `[]`. 문자열이면 쉼표로 나누고, 아니면 `list(value)`. 각 항목을 `str().strip()`하고 빈 것은 뺀다.
2. 비면 `ValueError`, 20개를 넘으면 `ValueError`(`:72-75`).
3. **순차 해석**(`:77-86`): 질의마다 `resolve_stock`. `ValueError`(`StockNotFound`·`AmbiguousStock` 포함)는 `(query, None, 메시지)`로 기록하고 계속한다. 첫 이름 해석이 종목 목록 캐시를 채우므로 일부러 순차로 한다(주석 `:77-78`).
4. `fetch_quotes(api, 해석된 코드들)`(`:88`, `:49-67`):
   - `dict.fromkeys`로 순서를 유지하며 중복을 없앤다. 비면 `{}`. 20개를 넘으면 `ValueError`.
   - `api.stock_info.watchlist_stock_info(stk_cd="005930|000660|...")` 한 번.
   - 응답 `atn_stk_infr`의 dict 행마다 `stock_code(row["stk_cd"])`를 키로 `{"code", **pick(row, QUOTE_FIELDS)}`를 만든다.
5. 결과 조립(`:89-96`): 입력 순서대로 해석 실패는 `{"query", "error"}`, 응답에 있으면 시세 행, 응답에 없으면 `{"query", "code", "error": "키움 응답에 이 종목이 없습니다"}`.
6. `failed` 개수와 함께 `{"source", "requested", "failed", "quotes"}`를 돌려준다(`:97-98`).

`QUOTE_FIELDS`(`:24-38`): `name`(텍스트), `price`·`open`·`high`·`low`·`base_price`·`upper_limit`·`lower_limit`·`volume`(`price`, 방향 부호 제거), `change`(`num`), `change_pct`(`pct`), `trade_value_million_krw`(`trde_prica`, 백만원), `market_cap_100m_krw`(`mac`, 억원).

부수 효과: 이름 해석용 ka10099(첫 회), ka10095 1회.

## 의존 관계

- 가져오는 것: `normalize`(`num`, `pct`, `pick`, `price`, `stock_code`, `text`), `registry`, `resolve.resolve_stock`, `local_tools.LocalTool`.
- 가져다 쓰는 곳(grep 확인):
  - `src/kiwoom_client/mcp/intents/rebalance.py:21` — `MAX_STOCKS`, `fetch_quotes`
  - `src/kiwoom_client/mcp/intents/watch.py:19` — `parse_stock_list`
  - `src/kiwoom_client/mcp/intents/__init__.py:21`(등록)
  - `tests/test_mcp_intent_quotes.py:9` — `MAX_STOCKS`, `parse_stock_list`

## 함수·클래스별 상세

### `parse_stock_list(value)` (`:41-46`)
- dict를 넘기면 키 목록이 된다. 정수 하나(`5`)를 넘기면 `list(5)`에서 `TypeError`가 난다. 스키마는 문자열 배열이다.
- 문자열 안의 쉼표만 구분자로 본다. 공백이나 `|`는 아니다.

### `fetch_quotes(api, codes)` (`:49-67`)
- Kiwoom이 돌려준 코드가 접두·접미를 달고 와도 `stock_code`로 맞춘다.
- 요청한 적 없는 코드가 응답에 섞여 있어도 결과 dict에 들어간다. 호출자는 요청한 코드로만 조회하므로 노출되지 않는다.

### `get_quotes(api, stocks)` (`:70-98`)
같은 종목이 이름과 코드로 두 번 들어오면, 두 행이 같은 시세 dict 객체를 공유한다(`quotes[code]`). 응답을 JSON으로 직렬화하므로 문제없다.

### `quote_tools(_context)` (`:101-129`)
`get_quotes` 도구 하나. `stocks`는 필수 문자열 배열(`maxItems` 20), toolset `stock_info`.

## 동시성·오류 처리

- 이름 해석을 순차로 해서 캐시 경쟁을 피한다.
- 종목별 오류는 `ValueError`로 국한된다. 조회 오류(`KiwoomAPIError`, 네트워크)는 호출 전체를 실패시킨다.
- 상태가 없다.

## 리뷰 소견

1. **[Low] 20개 상한 검사가 이름 해석 전에 한 번, 후에 한 번 있다** — `src/kiwoom_client/mcp/intents/quotes.py:74-75`, `:57-58`. 첫 검사가 원본 질의 수를 보므로, 중복(같은 종목을 이름·코드로)이 섞여 있으면 21개 질의가 20개 이하 코드로 줄어도 거부된다. 의도된 보수적 처리라면 문제없다.
2. **[Info] `parse_stock_list`의 입력 관대함** — `src/kiwoom_client/mcp/intents/quotes.py:45`. 쉼표로 이은 문자열도 받는 것은 클라이언트 편의를 위한 선택이다. dict나 숫자는 오류 메시지가 직관적이지 않다(`TypeError`).
3. **[Info] 응답 단위가 키 이름에 들어 있다** — `trade_value_million_krw`, `market_cap_100m_krw`(`:30-31`). Kiwoom 명세의 단위(백만원, 억원)를 키로 밝혀 에이전트의 단위 오해를 줄인다. 좋은 관행이다.

## 관련 테스트

- `tests/test_mcp_intent_quotes.py` — `test_parse_stock_list`, `test_one_request_for_all_and_partial_failure`(요청 1회, 부분 실패), `test_too_many_stocks_is_an_error`, `test_empty_is_an_error`.
- `tests/test_mcp_intent_rebalance.py` — `fetch_quotes`를 리밸런싱 경로에서 간접 검증한다.
- 빈틈: 중복 종목 입력, 응답의 접두 코드(`A005930`) 처리를 직접 다루는 테스트는 찾지 못했다.
