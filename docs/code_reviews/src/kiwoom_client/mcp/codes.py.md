# `src/kiwoom_client/mcp/codes.py` — 코드 리뷰·데이터 흐름 명세

## 역할

MCP 도구들이 이해해야 하는 키움 주문 코드값 표다. 코드 자체는 `kiwoom_client.codes` 의 enum(`OrderType`, `StockListMarket`) 멤버이고, 짧은 한글 라벨과 "가격이 필요한 유형/가격 없는 유형" 분류는 이 패키지의 해석이다(TR 카탈로그의 `codes` 는 필드 설명에서 휴리스틱으로 뽑은 것이라 주문 경로가 기대지 않는다). 이 분류는 `order_preview` 의 가격 처리와 주문 게이트의 금액 한도 계산에 쓰이므로 **주문 경로의 판단 근거**다. 공식 가이드가 기준이다(모듈 docstring).

## 공개 인터페이스

| name | kind | signature | returns | raises |
|---|---|---|---|---|
| `TRADE_TYPES` | 상수 | `dict[str, str]` | 매매구분 `trde_tp` 코드 → 한글명(18개) | — |
| `STOCK_LIST_MARKETS` | 상수 | `dict[str, str]` | ka10099 시장구분 `mrkt_tp` 코드 → 한글명(16개) | — |
| `LIMIT_PRICE_TRADE_TYPES` | 상수 | `frozenset[str] = {"0", "5", "10", "20", "28", "62"}` | 단가(`ord_uv`)가 필요한 유형 | — |
| `NO_PRICE_TRADE_TYPES` | 상수 | `frozenset[str] = {"3", "13", "23", "6", "16", "26", "7", "61", "81"}` | 거래소가 가격을 정하는 유형(`ord_uv` 비움) | — |
| `EXCHANGES` | 상수 | `dict[str, str]` | `dmst_stex_tp` KRX/NXT/SOR → 이름 | — |

## 데이터 흐름

정적 데이터만 있다. 소비처:

1. `order_preview.preview_order` (`src/kiwoom_client/mcp/order_preview.py:203-237`):
   - `TRADE_TYPES` 로 라벨을 붙이고 없는 코드는 경고.
   - `price="market"` 인데 `trde_tp` 가 `NO_PRICE_TRADE_TYPES` 가 아니면 `ValueError`.
   - `NO_PRICE_TRADE_TYPES` 면 단가를 비우고 경고.
   - `LIMIT_PRICE_TRADE_TYPES` 인데 단가가 없으면 `ValueError`.
   - `EXCHANGES` 외 거래소는 경고(`order_preview.py:164-168`), 입력 스키마의 `enum`(`order_preview.py:89`).
2. `order_preview.preview_tr` — `NO_PRICE_TRADE_TYPES` 면 예상금액을 계산하지 않음(`order_preview.py:385-391`).
3. 주문 게이트 `order_facts` — 신규 주문이 `NO_PRICE_TRADE_TYPES` 면 `ord_uv` 를 무시하고 금액 한도를 상한가로 계산한다(`src/kiwoom_client/mcp/orders/gate.py:122-125`). 작은 `ord_uv` 로 금액 한도를 피하는 것을 막는 장치다.
4. `resources` — `kiwoom://codes/trade-types`, `kiwoom://codes/markets` 리소스(`src/kiwoom_client/mcp/resources.py:186-195`).

부수 효과: 없음.

## 의존 관계

- import: `kiwoom_client.codes`(`OrderType`, `StockListMarket`).
- 이 모듈을 import 하는 곳: `src/kiwoom_client/mcp/order_preview.py:25-30`, `src/kiwoom_client/mcp/orders/gate.py:22`, `src/kiwoom_client/mcp/resources.py:30`, `src/kiwoom_client/mcp/orders/tools.py`(`order_preview` 를 통해 `EXCHANGES`).

## 함수·클래스별 상세

### `TRADE_TYPES` (`src/kiwoom_client/mcp/codes.py:16-35`)
`OrderType` 18개 멤버 전부. 키는 enum 의 `.value` 라 오타 위험이 없다.

### `STOCK_LIST_MARKETS` (`codes.py:38-55`)
`StockListMarket` 16개 멤버 전부.

### `LIMIT_PRICE_TRADE_TYPES` (`codes.py:58`)
보통(0), 조건부지정가(5), 보통 IOC(10), 보통 FOK(20), 스톱지정가(28), 시간외단일가(62). 문자열 리터럴로 적혀 있다(enum 참조 아님).

### `NO_PRICE_TRADE_TYPES` (`codes.py:61-63`)
시장가(3) 계열 3개, 최유리(6) 계열 3개, 최우선지정가(7), 장시작전시간외(61), 장마감후시간외(81).

### `EXCHANGES` (`codes.py:66-70`)
KRX/NXT/SOR.

## 동시성·오류 처리

불변 데이터(단, `dict` 는 가변 객체이므로 소비처가 바꾸지 않는다는 전제). 오류 경로 없음.

## 리뷰 소견

1. [Low] `src/kiwoom_client/mcp/codes.py:58-63` — 중간가 계열 `"29"`, `"30"`, `"31"`(`OrderType.MID_PRICE*`, `TRADE_TYPES` 에는 있음)이 두 분류 어디에도 없다. 결과: `order_preview` 는 이 유형에 단가를 요구하지도 지우지도 않고(단가가 오면 호가 보정 후 그대로 싣는다), 게이트의 `order_facts` 는 `ord_uv` 를 금액 한도 계산에 그대로 쓴다(`src/kiwoom_client/mcp/orders/gate.py:122-126`). 중간가 주문이 키움에서 `ord_uv` 를 무시하는 유형이라면, 시장가류와 같은 "작은 `ord_uv` 로 금액 한도(`KIWOOM_MCP_MAX_ORDER_AMOUNT`)를 낮게 보이게 하는" 경로가 된다. 중간가의 단가 의미는 이 코드와 카탈로그로는 확인할 수 없으므로 공식 가이드로 판정해 한쪽 집합에 넣거나, 불명확한 유형은 금액 한도를 상한가로 보수적으로 계산하는 편이 안전하다. `tests/test_mcp_resources.py` `test_price_classes_only_use_known_codes_and_do_not_overlap` 는 "알려진 코드만·중복 없음" 만 보고 "모든 코드가 분류됨" 은 보지 않는다.
2. [Low] `src/kiwoom_client/mcp/codes.py:58` — 스톱지정가(`"28"`)를 단순 지정가로 분류한다. 이 유형은 조건단가 `cond_uv` 도 필요한데(`src/kiwoom_client/codes.py:106-107`), `order_preview` 의 신규 주문 파라미터에는 `cond_uv` 가 없다. 자세한 내용은 `order_preview.py` 리뷰 소견 2.
3. [Info] `src/kiwoom_client/mcp/codes.py:58-63` — 분류 집합은 enum 이 아니라 문자열 리터럴이다. enum 값이 바뀌면 표(`TRADE_TYPES`)와 분류가 어긋날 수 있으나 위 테스트가 "알려진 코드만" 을 검사해 일부를 잡는다.

## 관련 테스트

- `tests/test_mcp_resources.py` — `test_trade_types_match_the_enum`, `test_stock_list_markets_match_the_enum`, `test_price_classes_only_use_known_codes_and_do_not_overlap`, `test_code_tables`.
- `tests/test_mcp_order_preview.py`(시장가·지정가 분류 사용), `tests/test_mcp_order_limits.py`(가격 없는 유형의 상한가 기준 한도).
- `tests/test_codes.py` 는 `kiwoom_client.codes`(enum 쪽)를 검사한다.
- 공백: 모든 `TRADE_TYPES` 코드가 두 분류 중 하나에 속하는지(또는 의도적으로 제외됐는지) 검사하는 테스트가 없다(소견 1).
