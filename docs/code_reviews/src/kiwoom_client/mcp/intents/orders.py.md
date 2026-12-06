# `src/kiwoom_client/mcp/intents/orders.py` — 코드 리뷰·데이터 흐름 명세

## 역할

조회 전용 intent 도구 두 개를 제공한다(`src/kiwoom_client/mcp/intents/orders.py:1-12`).

- `get_orders` — 계좌의 미체결(open) 또는 체결(filled) 주문. 오늘은 ka10075(미체결)·ka10076(체결), 다른 날은 kt00007(계좌별주문체결내역상세)
- `get_buying_power` — 종목을 주면 kt00011(증거금율별주문가능수량), 없으면 kt00001(예수금상세현황, 추정조회)

주문을 보내지 않는다. 미체결 행에는 `order_preview`(action=cancel)에 그대로 넘길 `cancel_preview_args`를 붙인다. 취소 미리보기와 확인 토큰은 `order_preview`가 만들고, 실제 취소는 가드·게이트 뒤의 주문 도구만 할 수 있다.

이름이 비슷하지만 `src/kiwoom_client/mcp/orders/`(주문 안전 패키지)와는 별개다. 이 모듈의 팩토리 이름도 `order_tools`로 `orders/tools.py`의 `order_tools`와 같다.

## 공개 인터페이스

| name | kind | signature | returns | raises |
|---|---|---|---|---|
| `STATUSES` | 상수 | `("open", "filled")` | — | — |
| `DEFAULT_ROWS` / `MAX_ROWS` | 상수 | `50` / `200` | — | — |
| `get_orders` | async 함수 | `(api, *, status="open", date_value=None, stock=None, count=None) -> dict` | `{"status", "date", "source", "count", "orders"}` | `ValueError`, 종목 해석 예외, 조회 예외 |
| `get_buying_power` | async 함수 | `(api, *, stock=None, price_value=None) -> dict` | 계좌 또는 종목 기준 주문가능 정보 | `ValueError`(price ≤ 0 또는 비숫자), 종목 해석 예외, 조회 예외 |
| `order_tools` | 등록 팩토리 | `(_context) -> list[LocalTool]` | 도구 2개 | — |

## 데이터 흐름

### `get_orders` (`src/kiwoom_client/mcp/intents/orders.py:138-181`)

1. `status`를 소문자·strip하고 `STATUSES`에 없으면 `ValueError`(`:146-148`).
2. `want = row_count(count, default=50, maximum=200)`(`:149`).
3. `stock`이 있으면 `resolve_stock`으로 코드를 얻고, 없으면 `""`(`:150`).
4. `day = date_arg(date_value)`(`:151`).
5. **다른 날**(`day`가 있고 오늘 KST가 아님, `:152-163`): kt00007 `order_execution_detail`에 `ord_dt`, `qry_tp`(open `"3"` / filled `"4"`), `stk_bond_tp="1"`, `sell_tp="0"`, `stk_cd`(없으면 `""`), `fr_ord_no=""`, `dmst_stex_tp="%"`를 보낸다. 목록 키는 `acnt_ord_cntr_prps_dtl`, 필드는 `_HISTORY_FIELDS`.
6. **오늘**(`:164-171`): open이면 ka10075 `unfilled_orders`(`all_stk_tp` 종목 지정 시 `"1"`, `trde_tp="0"`, `stex_tp="0"`), filled면 ka10076 `filled_orders`(`qry_tp` 종목 지정 시 `"1"`, `sell_tp="0"`, `stex_tp="0"`). 종목이 있으면 `stk_cd`를 더한다.
7. `fetch_rows(method, key, params, want)`(`:172-173`).
8. 앞 `want`개를 `_order_row(r, fields, open_=status == "open")`로 바꾼다(`:174`).
9. `{"status", "date"(ISO 또는 None), "source", "count", "orders"}`(`:175-181`).

`_order_row`(`:119-135`):
- `pick(record, fields)` 뒤 `side`를 `io_tp_nm`(주문구분명)의 "매수"/"매도"로 정한다(`_side`, `:103-109`).
- open이고 `order_no`·`code`가 있고 `open_qty > 0`이면 `cancel_preview_args = {"action": "cancel", "stock": code, "order_no": order_no, "qty": "all"}`를 붙인다. 거래소는 `_cancel_exchange`(`:112-116`)가 SOR(`sor_yn == "Y"`)이나 `stex_tp_txt`의 `KRX`/`NXT`로 정하고, 모르면 넣지 않는다(미리보기 기본 KRX).

### `get_buying_power` (`:197-249`)

- **종목 없음**(`:200-212`): `api.account.deposit_detail(qry_tp="3")`(kt00001 추정조회). `_ACCOUNT_CASH_FIELDS`(예수금, D+1·D+2 추정예수금, 주문가능금액, 출금가능금액, 현금미수 합계)와 `{rate}stk_ord_alow_amt`(20/30/40/100% 종목 증거금률별 주문가능금액)를 돌려준다.
- **종목 있음**(`:214-249`):
  1. `resolve_stock` → `params = {"stk_cd": code}`.
  2. `price_value`가 있으면 `num`으로 읽어 양수가 아니면 `ValueError`, 맞으면 `uv = str(int(amount))`(소수 절사, `:216-220`).
  3. `api.account.orderable_qty_by_margin(**params)`(kt00011).
  4. `by_rate`: `_MARGIN_RATES`(20, 30, 40, 50, 60, 100)마다 `profa_{rate}ord_alowq`가 있으면 `{"amount", "qty"}`(`:222-229`).
  5. `applied = pct(aplc_rt)`, 정수면 `applied_key`로 `orderable = by_rate[applied_key]`(`:230-240`).
  6. 출력: `stock`, `price`, `source`, `unit`, `applied_margin_rate_pct`, `stock_margin_rate_pct`, `account_margin_rate_pct`, `orderable`, `cash_only`(`min_ord_alow_amt`/`min_ord_alowq`), `deposit`, `orderable_cash`, `by_margin_rate`.

부수 효과: 조회 TR 호출만 한다(ka10075/ka10076/kt00007/kt00001/kt00011, 종목 해석용 ka10099). 주문 엔드포인트는 부르지 않는다.

## 의존 관계

- 가져오는 것: `common`(`date_arg`, `fetch_rows`, `today_kst`), `limits`, `normalize`(`date`, `num`, `pct`, `pick`, `price`, `stock_code`, `text`), `registry`, `resolve`(`resolve_stock`, `stock_schema`).
- 가져다 쓰는 곳(grep 확인): `src/kiwoom_client/mcp/intents/__init__.py:19`(등록), `tests/test_mcp_intent_orders.py:10`(모듈 전체).
- 연계: `cancel_preview_args`는 `src/kiwoom_client/mcp/order_preview.py`의 입력 스키마(`action`, `stock`, `order_no`, `qty`, `dmst_stex_tp`)를 따른다.

## 함수·클래스별 상세

### `_order_no(value)` (`:30-33`)
`"0000000"`처럼 0으로만 된 원주문번호는 `None`으로 바꾼다.

### `_OPEN_FIELDS` / `_FILLED_FIELDS` / `_HISTORY_FIELDS` (`:36-89`)
TR별 응답 필드 → 공통 출력 키 매핑이다. 수량·가격은 `price`(부호 제거), 수수료·세금은 `num`이다. 오늘 체결의 시각은 `ord_tm`, 미체결은 `tm`이다.

### `_TODAY` (`:92-95`), `_HISTORY` (`:96-100`)
(메서드, 출처, 목록 키[, 필드]) 튜플이다.

### `_side(kind)` (`:103-109`), `_cancel_exchange(record)` (`:112-116`), `_order_row(...)` (`:119-135`)
위 "데이터 흐름"을 참고한다. "매수취소"처럼 두 단어가 다 들어간 라벨은 "매수"가 먼저 걸린다.

### `get_orders` / `get_buying_power` (`:138-249`)
위를 참고한다.

### `order_tools(_context)` (`:252-305`)
- `get_orders`: toolset `account`. `status` enum, `date` 문자열, `stock`, `count`(50/200). 필수 인자가 없다.
- `get_buying_power`: toolset `account`. `stock`, `price`(number). 필수 인자가 없다.

## 동시성·오류 처리

상태가 없다. 인자 오류는 `ValueError`이고 조회 오류는 전파된다. 연속조회는 `fetch_rows`(최대 10페이지)를 쓴다.

## 리뷰 소견

1. **[Low] 지난 날짜의 미체결 주문에도 `cancel_preview_args`를 붙인다** — `src/kiwoom_client/mcp/intents/orders.py:152-163`, `:174`. `status="open"`이면 kt00007 경로에서도 `open_=True`라, `ord_remnq`(잔량)가 남은 과거 주문에 취소 인자가 생긴다. 국내 주식 주문은 당일 유효라 지난 주문은 취소할 수 없다. 에이전트가 이 인자로 `order_preview`를 부르면 토큰까지는 받을 수 있고, 실제 취소는 Kiwoom이 거절한다. 사용자 확인과 게이트를 거치므로 위험은 작지만, 오해를 부르는 안내다. 과거 날짜 조회에서는 붙이지 않는 편이 맞다.
2. **[Info] `stex_tp_txt`가 한글 라벨이면 거래소가 빠진다** — `src/kiwoom_client/mcp/intents/orders.py:115-116`. `"KRX"`/`"NXT"`가 아니면 `dmst_stex_tp`를 넣지 않고, 미리보기 기본값 KRX가 쓰인다. NXT 주문을 KRX로 취소 요청하면 Kiwoom이 거절할 수 있다. 실서버 응답 값은 이 저장소에서 확인할 수 없다.
3. **[Info] kt00007 `qry_tp` 코드(`"3"` 미체결, `"4"` 체결)는 카탈로그에 값 설명이 없다** — `src/kiwoom_client/mcp/intents/orders.py:156`. 테스트 `test_another_day_uses_kt00007`이 요청 모양만 고정한다.
4. **[Info] `price` 절사** — `src/kiwoom_client/mcp/intents/orders.py:220`. `70000.9`는 `70000`이 된다. 호가 단위 보정은 하지 않는다(조회용이라 문제없다).
5. **[Info] 팩토리 이름이 주문 안전 패키지의 함수와 같다** — `src/kiwoom_client/mcp/intents/orders.py:253`의 `order_tools`와 `src/kiwoom_client/mcp/orders/tools.py:128`의 `order_tools`. import 경로가 달라 충돌은 없지만, grep이나 리뷰에서 혼동하기 쉽다. 이 쪽을 `order_lookup_tools`처럼 바꾸면 "intent 도구는 주문하지 않는다"는 경계가 이름에도 드러난다.

## 관련 테스트

- `tests/test_mcp_intent_orders.py` — `test_fields_exist_in_the_catalog`, `test_buying_power_fields_exist_in_the_catalog`, `test_open_orders_today`, `test_cancel_args_work_in_order_preview`(취소 인자가 `order_preview`에서 통함), `test_filled_today_for_one_stock`, `test_another_day_uses_kt00007`, `test_bad_status`, `test_buying_power_for_a_stock`, `test_buying_power_for_the_account`, `test_buying_power_bad_price`.
- `tests/test_mcp_demo.py` — 데모 서버의 `get_orders`.
- `tests/test_mcp_live_order_regression.py` — 예시 인자 호출이 주문 엔드포인트에 닿지 않음.
- 빈틈: 과거 날짜 미체결의 취소 인자(소견 1), SOR 주문의 `_cancel_exchange`를 다루는 테스트는 찾지 못했다.
