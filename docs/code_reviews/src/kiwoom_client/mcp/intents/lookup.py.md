# `src/kiwoom_client/mcp/intents/lookup.py` — 코드 리뷰·데이터 흐름 명세

## 역할

첫 세대 intent 도구 세 개를 제공한다(`src/kiwoom_client/mcp/intents/lookup.py:1-9`).

- `stock_search` — 종목명·코드로 종목코드 찾기(`AsyncKiwoomAPI.find_stock`, ka10099)
- `stock_snapshot` — 현재가·등락·밸류에이션을 한 번에(ka10001 주식기본정보)
- `account_summary` — 계좌 평가 합계와 보유 종목(kt00018 계좌평가잔고내역)

`mcp/helpers.py`에 있던 시절의 이름·입력·출력 키(Kiwoom 필드 id)를 그대로 유지한다. 더 새로운 intent 도구는 읽기 쉬운 키를 쓴다.

## 공개 인터페이스

| name | kind | signature | returns | raises |
|---|---|---|---|---|
| `DEFAULT_MARKETS` | 상수 | `NAME_MARKETS` = `("0", "10", "8")` | — | — |
| `stock_search` | async 함수 | `(api, query: str, *, markets: tuple[str, ...], limit: int) -> dict` | `{"query", "results": [...]}` | `ValueError`(빈 질의), `find_stock` 예외 |
| `stock_snapshot` | async 함수 | `(api, stk_cd: str) -> dict` | `{"source", ...ka10001 필드}` | `ValueError`(빈 코드), 조회 예외 |
| `account_summary` | async 함수 | `(api, dmst_stex_tp: str) -> dict` | `{"source", "totals", "holdings_count", "holdings"}` | 조회 예외 |
| `lookup_tools` | 등록 팩토리 | `(_context: IntentContext) -> list[LocalTool]` | 도구 3개 | — |

## 데이터 흐름

### `stock_search` 도구 (`on_search`, `src/kiwoom_client/mcp/intents/lookup.py:105-110`)
1. `markets = tuple(str(m) for m in arguments.get("markets") or DEFAULT_MARKETS)`.
2. `limit = max(1, min(int(arguments.get("limit", 10)), 50))`.
3. `stock_search(api, str(arguments.get("query", "")), ...)`(`:68-77`): strip 후 비면 `ValueError`. `api.find_stock(query, markets, limit)` 결과의 각 행에서 `_STOCK_FIELDS`(`code`, `name`, `marketName`, `upName`, `state`, `orderWarning`, `lastPrice`, `:46`)만 숫자 변환 없이 고른다.
4. 출력: `{"query": query, "results": [...]}`. 네트워크: 첫 호출 때 ka10099(시장별), 이후 캐시.

### `stock_snapshot` 도구 (`on_snapshot`, `:112-116`)
1. `stk_cd`가 있으면 그대로 쓰고, 없고 `stock`이 있으면 `resolve_stock`으로 해석한다.
2. `stock_snapshot(api, code)`(`:80-85`): 비면 `ValueError`. `api.stock_info.basic_stock_info(stk_cd=...)`(ka10001)의 응답에서 `_SNAPSHOT_FIELDS`(`:23-28`)를 고르고 `_convert`로 숫자화한다.
3. 출력: `{"source": "ka10001 주식기본정보요청", ...}`.

### `account_summary` 도구 (`on_account`, `:118-119`)
1. `account_summary(api, str(arguments.get("dmst_stex_tp", "KRX")))`(`:88-100`).
2. `api.account.evaluation_balance_detail(qry_tp="1", dmst_stex_tp=...)`(kt00018, **첫 페이지만**).
3. 보유 행은 `_HOLDING_FIELDS`(`:41-44`), 합계는 `_ACCOUNT_TOTAL_FIELDS`(`:36-39`)를 숫자 변환해 고른다.
4. 출력: `{"source", "totals", "holdings_count", "holdings"}`. 계좌번호 필드는 응답에 넣지 않는다.

### 변환 규칙 (`_convert`, `:52-57`)
- `_TEXT_FIELDS`(`:49`)면 원래 값 그대로.
- `_PRICE_FIELDS`(`:31-34`)면 `price`(방향 부호 제거), 그 밖은 `num`(부호 유지).
- 변환 결과가 `None`이고 원래 값이 비지 않은 문자열이면 **원래 문자열을 보존**한다(예: 상태 단어). 그래서 한 키의 타입이 숫자와 문자열 사이에서 바뀔 수 있다.

## 의존 관계

- 가져오는 것: `normalize.num`·`price`, `registry.IntentContext`·`read_only_tool`·`register`, `resolve.NAME_MARKETS`·`resolve_stock`, `local_tools.LocalTool`.
- 가져다 쓰는 곳(grep 확인):
  - `src/kiwoom_client/mcp/intents/__init__.py:17`(등록)
  - `src/kiwoom_client/mcp/helpers.py:9-15` — `DEFAULT_MARKETS`, `account_summary`, `lookup_tools`, `stock_search`, `stock_snapshot`(하위 호환 재수출)
  - 테스트: `tests/test_mcp_helpers.py`, `tests/test_mcp_intents.py`, `tests/test_mcp_smart_mode.py`, `tests/test_mcp_live_order_regression.py`, `tests/test_mcp_demo.py`, `tests/test_mcp_resources.py`

## 함수·클래스별 상세

### 필드 상수 (`:20-49`)
`_SNAPSHOT_FIELDS`는 시세·시고저·상하한가·시가총액(`mac`)·상장주식(`flo_stk`)·외인소진율·PER/PBR/EPS/ROE/BPS·250일/연중 고저를 담는다. `_PRICE_FIELDS`에는 kt00018의 `pur_pric`도 들어 있다.

### `_convert(key, value)` (`:52-57`), `_pick(record, fields, *, numbers)` (`:60-65`)
`_pick`은 `fields` 순서대로 존재하는 키만 고르고, `numbers=True`면 `_convert`를 적용한다.

### `stock_search` / `stock_snapshot` / `account_summary` (`:68-100`)
위 "데이터 흐름"을 참고한다. 세 함수는 `helpers.py`를 통해 공개 API로도 노출된다.

### `lookup_tools(_context)` (`:103-178`)
`@register` 팩토리다. 도구 세 개를 `read_only_tool`로 만든다.
- `stock_search`: toolset `stock_info`, `query` 필수, `markets` 배열(기본 `["0","10","8"]`), `limit` 1~50.
- `stock_snapshot`: toolset `stock_info`, `stk_cd`/`stock` 중 하나(스키마상 둘 다 선택).
- `account_summary`: toolset `account`, `dmst_stex_tp` enum `KRX`/`NXT`.

## 동시성·오류 처리

- 상태가 없다. 각 도구는 조회 1회(검색은 캐시 미스 때 시장 수만큼)만 한다.
- `on_snapshot`에서 `stk_cd`와 `stock`이 모두 비면 `stock_snapshot`이 `ValueError`를 낸다(테스트 `test_neither_argument_is_an_error`).
- 조회 오류(`KiwoomAPIError`)는 그대로 전파되어 도구 오류가 된다.

## 리뷰 소견

1. **[Low] `limit`이 `null`이거나 숫자가 아니면 파이썬 원본 예외가 난다** — `src/kiwoom_client/mcp/intents/lookup.py:107`. `int(None)`은 `TypeError`, `int("abc")`는 영문 `ValueError`다. 다른 intent 도구는 `row_count`로 한국어 메시지를 준다. `row_count(arguments.get("limit"), default=10, maximum=50)`로 바꾸면 일관된다.
2. **[Low] `markets`에 배열 대신 문자열을 넣으면 글자 단위로 쪼개진다** — `src/kiwoom_client/mcp/intents/lookup.py:106`. `"10"`을 넣으면 `("1", "0")`이 되어, 코스닥이 아니라 시장 `1`과 `0`(코스피)으로 검색한다. 스키마는 배열을 요구하지만 서버가 강제하지 않는다. `quotes.parse_stock_list`처럼 문자열을 쉼표로 나누는 처리를 두면 안전하다.
3. **[Low] `query`가 `null`이면 `"None"`을 검색한다** — `src/kiwoom_client/mcp/intents/lookup.py:109`. `str(arguments.get("query", ""))`는 키가 있고 값이 `None`일 때 `"None"`이 된다. 결과는 빈 목록이나 엉뚱한 일치다. `str(arguments.get("query") or "")`가 의도에 맞다.
4. **[Info] `account_summary`는 잔고 첫 페이지만 본다** — `src/kiwoom_client/mcp/intents/lookup.py:89`. 보유 종목이 많은 계좌에서 `holdings_count`가 실제보다 작을 수 있다. 새 도구 `get_portfolio`는 `fetch_rows`로 최대 10페이지를 따라간다(`portfolio.py:104-111`).
5. **[Info] `_convert`가 같은 키를 숫자 또는 문자열로 돌려줄 수 있다** — `src/kiwoom_client/mcp/intents/lookup.py:57`. 하위 호환을 위한 선택이다. 소비자는 타입을 확인해야 한다.

## 관련 테스트

- `tests/test_mcp_intents.py` — `test_stock_name_resolves_and_prices_lose_direction_sign`, `test_ambiguous_name_is_a_tool_error`, `test_neither_argument_is_an_error`.
- `tests/test_mcp_helpers.py` — `helpers.py` 재수출 경로로 검증한다: `test_all_helpers_are_read_only`, `test_helpers_follow_their_toolsets`, `test_exact_name_ranks_first_and_list_is_cached`, `test_code_and_spaces`, `test_follows_continuation`, `test_empty_query_is_an_error`, `test_snapshot_picks_and_normalises`, `test_account_summary_sends_a_lookup_only`.
- `tests/test_mcp_smart_mode.py`, `tests/test_mcp_resources.py` — 스마트 모드 목록, 리소스 문서의 도구 이름.
- `tests/test_mcp_live_order_regression.py` — 예시 인자 호출이 주문 엔드포인트에 닿지 않음.
- 빈틈: `limit`/`markets` 비정상 입력(소견 1-3)을 다루는 테스트는 찾지 못했다.
