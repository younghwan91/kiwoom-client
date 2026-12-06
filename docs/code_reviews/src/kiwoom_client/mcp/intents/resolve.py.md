# `src/kiwoom_client/mcp/intents/resolve.py` — 코드 리뷰·데이터 흐름 명세

## 역할

intent 도구의 `stock` 인자(종목명 또는 종목코드)를 종목코드로 바꾼다(`src/kiwoom_client/mcp/intents/resolve.py:1-8`). 코드는 요청 없이 그대로 쓰고, 이름은 캐시된 ka10099 종목 목록(`AsyncKiwoomAPI.find_stock`)에서 찾는다. 정확한 이름이 우선이고, 부분 일치가 하나뿐이면 받아들이며, 여러 개가 맞으면 후보를 나열한 오류를 내서 에이전트가 사람에게 어느 종목인지 물을 수 있게 한다.

## 공개 인터페이스

| name | kind | signature | returns | raises |
|---|---|---|---|---|
| `NAME_MARKETS` | 상수 | `("0", "10", "8")` | — | — |
| `MAX_CANDIDATES` | 상수 | `8` | — | — |
| `StockNotFound` | 예외 클래스 | `class StockNotFound(ValueError)` | — | — |
| `AmbiguousStock` | 예외 클래스 | `AmbiguousStock(query: str, candidates: list[dict])`(`ValueError`) | — | — |
| `Stock` | frozen dataclass | `Stock(code: str, name: str \| None = None)` | — | — |
| `Stock.as_dict` | 메서드 | `() -> dict[str, Any]` | `{"code", "name"}` | — |
| `looks_like_code` | 함수 | `(value: str) -> bool` | KRX 단축코드 형식이면 True | — |
| `resolve_stock` | async 함수 | `(api: Any, stock: Any, *, markets: Sequence[str] = NAME_MARKETS) -> Stock` | `Stock` | `ValueError`(빈 인자), `StockNotFound`, `AmbiguousStock`, `find_stock`의 예외 |
| `STOCK_DESCRIPTION` | 상수 | `"종목명 또는 종목코드 (예: '삼성전자', '005930')"` | — | — |
| `stock_schema` | 함수 | `(description: str = STOCK_DESCRIPTION) -> dict[str, Any]` | `{"type": "string", "description": ...}` | — |

## 데이터 흐름

`resolve_stock(api, stock, markets)` (`src/kiwoom_client/mcp/intents/resolve.py:63-93`):

1. `query = str(stock or "").strip()`. 비면 `ValueError("stock(종목명 또는 종목코드)이 필요합니다")`(`:71-73`).
2. `code = stock_code(query.upper())`: 접두(`A`/`J`/`Q`, 7자)와 접미(`_NX` 등)를 뗀다. 결과가 `^[0-9][0-9A-Z]{5}$`(`:26`)에 맞으면 네트워크 요청 없이 `Stock(code)`(이름 `None`)를 돌려준다(`:74-76`).
3. 아니면 `hits = await api.find_stock(query, markets=tuple(markets), limit=None)`(`:78`). 첫 호출 때 시장별 ka10099 목록을 받아 `api` 객체에 캐시하고, 정확한 코드 → 정확한 이름 → 이름 접두 → 코드 접두 → 부분 문자열 순으로 정렬한 결과를 돌려준다(`src/kiwoom_client/__init__.py:561-572`).
4. 공백을 없애고 `casefold`한 이름이 질의와 같은 행을 `exact`로 모은다(`:79`, `_fold` `:55-56`). 정확히 하나면 그 종목을 돌려준다(`:80-81`).
5. `chosen = exact or hits`(`:82`). 하나면 그 종목(정확 일치가 없을 때 유일한 부분 일치), 없으면 `StockNotFound`, 여럿이면 앞의 `MAX_CANDIDATES`개를 `{"code", "name", "market"}`로 담아 `AmbiguousStock`(`:83-93`).

부수 효과: 첫 이름 해석 때 ka10099 조회(시장 수만큼)와 `api` 안의 캐시 갱신.

## 의존 관계

- 가져오는 것: `re`, `dataclasses`, `kiwoom_client.mcp.intents.normalize.stock_code`.
- 가져다 쓰는 곳(grep 확인): `chart.py:16`, `flow.py:17`, `lookup.py:17`(`NAME_MARKETS`도), `orders.py:22`, `quotes.py:16`, `rebalance.py:23`, `watch.py:21`, `tests/test_mcp_intents.py:20`.
- 같은 이름의 `resolve_stock`이 `src/kiwoom_client/mcp/order_preview.py:425-444`에도 있다. 그쪽은 주문용이라 **정확하고 유일한 이름만** 받고(`api.stock_code`), 부분 일치를 받아들이지 않는다. intent 쪽은 조회용이라 더 관대하다.

## 함수·클래스별 상세

### `NAME_MARKETS` (`:20`), `MAX_CANDIDATES` (`:23`), `_CODE` (`:26`)
이름 검색 시장(코스피 0, 코스닥 10, ETF 8), 모호성 오류에 나열할 후보 수, KRX 단축코드 정규식(숫자로 시작하고 숫자·대문자 6자)이다.

### `StockNotFound` (`:29-30`), `AmbiguousStock` (`:33-43`)
둘 다 `ValueError` 하위다. `AmbiguousStock`은 `query`와 `candidates`를 속성으로 들고, 메시지에 `이름(코드)` 목록을 넣는다. `quotes.get_quotes`와 `rebalance_plan`은 `ValueError`를 잡아 종목별 오류로 바꾼다.

### `Stock` (`:46-52`)
코드로 바로 해석하면 `name`이 `None`이다. `as_dict()`는 응답의 `"stock"` 필드에 쓴다.

### `_fold(value)` (`:55-56`)
모든 공백을 지우고 `casefold`한다. 예: `"삼성 전자"` == `"삼성전자"`.

### `looks_like_code(value)` (`:59-60`)
strip·대문자화한 뒤 정규식으로 판별한다.

### `resolve_stock(...)` (`:63-93`)
위 "데이터 흐름"을 참고한다.

### `stock_schema(description)` (`:99-100`)
문자열 스키마를 만든다. 도구마다 설명만 바꿔 쓴다(`orders.py:281`, `:298`).

## 동시성·오류 처리

- 상태는 `api`의 종목 목록 캐시뿐이며, 그 동시성은 클라이언트가 책임진다. `quotes.get_quotes`는 여러 이름을 **순차적으로** 해석해 첫 해석이 캐시를 채우게 한다(`quotes.py:77-78` 주석).
- `find_stock`이 던지는 `KiwoomAPIError`/`httpx.HTTPError`는 `ValueError`가 아니므로, 종목별 오류로 바꾸는 호출자(`get_quotes`, `rebalance_plan`)에서도 호출 전체를 실패시킨다.

## 리뷰 소견

1. **[Low] 숫자로 시작하는 6자 이름은 코드로 오인된다** — `src/kiwoom_client/mcp/intents/resolve.py:74-76`. `_CODE`가 `[0-9][0-9A-Z]{5}`라서, 대문자화했을 때 이 형식에 맞는 질의는 이름 검색 없이 코드로 쓰인다. 한글 이름은 해당하지 않고, 영문 이름의 ETF 등에서도 드문 경우다. 잘못 해석돼도 조회 도구라 "응답에 종목이 없음" 정도로 끝난다.
2. **[Info] 부분 일치를 하나만 있으면 받아들인다** — `src/kiwoom_client/mcp/intents/resolve.py:82-84`. 조회 도구에는 편리하지만, `rebalance_plan`이 이 해석으로 만든 코드를 `order_preview_args`에 넣는다(`rebalance.py:200-208`). 그래도 `stock`에 **코드**를 넣으므로, 이후 주문 단계에서 종목이 바뀌지는 않는다. 사용자는 미리보기에서 종목을 다시 확인하게 된다.
3. **[Info] `api`가 `None`일 때의 처리 없음** — `src/kiwoom_client/mcp/intents/resolve.py:78`. 서버를 `api=None`으로 만들고 이름으로 부르면 `AttributeError`가 난다. 주문 쪽 `resolve_stock`은 명시적 `ValueError`를 낸다(`src/kiwoom_client/mcp/order_preview.py:436-439`). intent 도구는 원래 `api` 없이 쓰지 않는다.

## 관련 테스트

- `tests/test_mcp_intents.py` — `test_code_needs_no_request`, `test_exact_name_beats_prefix`, `test_single_partial_match_is_accepted`, `test_ambiguous_name_lists_candidates`, `test_unknown_name`, `test_blank`, `test_ambiguous_name_is_a_tool_error`.
- 빈틈: 접두·접미가 붙은 코드 입력(`"A005930"`, `"005930_NX"`)을 해석 경로로 직접 다루는 테스트는 `normalize` 쪽(`test_stock_code_strips_prefix_and_suffix`)에만 있다.
