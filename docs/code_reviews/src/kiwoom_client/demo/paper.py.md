# `src/kiwoom_client/demo/paper.py` — 코드 리뷰·데이터 흐름 명세

## 역할

데모 계좌(현금·보유주식)와 모의 주문 장부다. 모든 상태는 메모리에만 있다. 고정된 가상 포트폴리오(현금 1,000만 원, 5종목 보유)로 시작해 계좌 조회에 보여 줄 것이 있게 한다. 수수료(편도 0.015%)와 매도세(0.18%)는 데모용 가정이며 키움의 실제 요율이 아니다(`src/kiwoom_client/demo/paper.py:1-6`).

매칭 규칙: 가격은 데모 안에서 움직이지 않으므로(정적 현재가), 체결 가능한 주문(시장가·최유리류, 또는 현재가에 닿거나 넘는 지정가)은 현재가에 전량 체결되고, 그 밖의 지정가는 미체결로 남아 현금·주식을 예약한다. 미체결은 체결 가능한 가격으로 정정해야만 체결된다(`:154-161`).

## 공개 인터페이스

| name | kind | signature | returns | raises |
|------|------|-----------|---------|--------|
| `ACCOUNT_NO` | 상수 | `"DEMO00000001"` | — | — |
| `STARTING_CASH` | 상수 | `10_000_000` | — | — |
| `COMMISSION_RATE`, `SELL_TAX_RATE` | 상수 | `0.00015`, `0.0018` | — | — |
| `STARTING_HOLDINGS` | 상수 | `dict[str, tuple[int, int]]` 5종목 | — | — |
| `Holding` | dataclass | `Holding(qty: int, avg_price: int, reserved: int = 0)` + `sellable` | — | — |
| `PaperAccount` | dataclass | `PaperAccount(cash=STARTING_CASH, holdings=..., reserved_cash=0)` + `orderable_cash` | — | — |
| `commission` | 함수 | `commission(amount: float) -> int` | 버림한 수수료 | 없음 |
| `sell_tax` | 함수 | `sell_tax(amount: float) -> int` | 버림한 매도세 | 없음 |
| `MARKETABLE_TYPES` | 상수 | `frozenset` 10개 | — | — |
| `IMMEDIATE_TYPES` | 상수 | `frozenset` 8개 | — | — |
| `SUPPORTED_TYPES` | 상수 | `{"0"} ∪ MARKETABLE ∪ IMMEDIATE` (13개) | — | — |
| `TRADE_TYPE_NAMES` | 상수 | 4개 코드의 한글 이름 | — | — |
| `OrderRefused` | 예외 | `Exception` 하위 | — | — |
| `PaperOrder` | dataclass | 아래 상세 | — | — |
| `Fill` | dataclass | `Fill(qty: int, price: int)` | — | — |
| `PaperBook` | 클래스 | `PaperBook(account: PaperAccount)` | — | — |
| `PaperBook.find` | 메서드 | `find(number: str) -> PaperOrder \| None` | 주문 | 없음 |
| `PaperBook.place` | 메서드 | `place(*, side, code, qty, price, trade_type, current, stamp, exchange="KRX", kind="new", orig_no="0000000") -> PaperOrder` | 새 주문 | `OrderRefused` |
| `PaperBook.modify` | 메서드 | `modify(number, code, qty, price, current, stamp) -> PaperOrder` | 정정 주문 | `OrderRefused` |
| `PaperBook.cancel` | 메서드 | `cancel(number, code, qty, stamp) -> PaperOrder` | 취소 주문 기록 | `OrderRefused` |

## 데이터 흐름

입력은 백엔드 주문 핸들러(`src/kiwoom_client/demo/backend.py:737-790`)가 넘기는 정수화된 필드와 현재가(`market.price`), 시각 도장(`(YYYYMMDD, HHMMSS)`)이다. 이 모듈은 시세·시계를 직접 읽지 않는다.

### 신규 주문 (`PaperBook.place`, `src/kiwoom_client/demo/paper.py:177-228`)

1. 검사(`:192-215`): `trade_type` 이 `SUPPORTED_TYPES` 에 없으면 거절, `qty <= 0` 거절.
2. 체결 판정(`:198-201`): `marketable = trade_type in MARKETABLE_TYPES`. 체결 가능하거나 `price is None` 이면 `limit = current`. `crosses` 는 체결 가능 유형이거나, 매수면 `limit >= current`, 매도면 `limit <= current`. 체결가는 `crosses` 면 현재가(가격 개선), 아니면 지정가.
3. 잔고 검사: 매수는 `qty × 체결가 + 수수료` 가 `orderable_cash` 를 넘으면 거절(`:202-208`), 매도는 `qty > sellable` 이면 거절(`:209-215`).
4. 모든 검사를 통과한 뒤에야 `PaperOrder` 를 만들어 `self.orders` 에 붙인다(`:216-222`). 따라서 거절은 상태를 바꾸지 않는다.
5. 처리(`:223-227`):
   - `crosses` 면 `_book(account, order, Fill(qty, current))` 로 즉시 전량 체결.
   - 아니고 IOC/FOK(`IMMEDIATE_TYPES`)면 아무것도 하지 않는다(체결 0, 미체결 0 → 상태 "확인", 사실상 즉시 취소).
   - 그 밖이면 `open_qty = qty` 로 두고 `_reserve` 로 예약.

### 체결 반영 (`_book`, `:127-151`)

- 매수: `cash -= 금액 + 수수료`. 보유가 없으면 새 `Holding(qty, 체결가)`, 있으면 가중평균으로 평단을 갱신(수수료 제외, `round`).
- 매도: `cash += 금액 - 수수료 - 세금`, `order.tax` 누적, 보유 수량 차감, 0 이하가 되면 보유 항목 삭제.
- 공통: 주문의 `filled_price`(체결 평균가), `filled_qty`, `fee` 갱신.

### 예약과 해제

- `_reserve` (`:230-236`): 매수는 `open_qty × 지정가 + 수수료` 를 주문의 `reserved_cash` 와 계좌의 `reserved_cash` 에 같이 더한다. 매도는 보유의 `reserved` 에 `open_qty` 를 더한다. `orderable_cash = max(cash - reserved_cash, 0)`, `sellable = qty - reserved` 가 그만큼 줄어든다.
- `_release(order, qty)` (`:238-248`): 매수는 주문 예약금 중 `qty / open_qty` 비율만큼(반올림) 주문과 계좌에서 같이 뺀다. 마지막 해제(`qty == open_qty`)에서는 비율이 1 이라 주문 예약금 전액이 빠지므로, 주문별 장부와 계좌 합계는 반올림 오차 없이 맞는다. 매도는 보유의 `reserved` 를 줄인다. 그 뒤 `open_qty -= qty`.
- `_reserve_more(order, qty)` (`:279-286`): 정정 실패 시 되돌리기용. `qty × 지정가 + 수수료` 를 다시 예약한다.

### 정정 (`modify`, `:260-277`)

1. `_open` (`:250-258`)으로 원주문을 찾는다. 없거나 취소 기록이거나, 종목이 다르거나, 미체결이 0 이면 거절.
2. `qty` 가 0 이면 남은 미체결 전량. 미체결보다 많으면 거절.
3. 원주문에서 `qty` 만큼 해제한 뒤, 같은 방향·종목·거래소로 `trade_type="0"`, `kind="modify"`, `orig_no=원주문번호` 인 새 주문을 `place` 한다. 새 가격이 체결 가능하면 즉시 체결, 아니면 새 주문이 미체결로 예약한다.
4. `place` 가 `OrderRefused` 를 던지면 원주문의 `open_qty` 를 되돌리고 `_reserve_more` 로 예약도 되돌린 뒤 다시 던진다(`:274-277`).

### 취소 (`cancel`, `:288-301`)

`_open` → `qty` 0 이면 전량 → 미체결 초과면 거절 → `_release` → 같은 가격·유형의 `kind="cancel"` 기록 주문을 새 번호로 추가한다. 취소 기록은 `open_qty`·`filled_qty` 가 0 이라 미체결·체결 조회에는 안 나오고, 주문체결내역(kt00007)에만 나온다.

### 상태

- `PaperAccount`: `cash`, `holdings`(종목 → `Holding`), `reserved_cash`.
- `PaperBook`: `orders`(시간순 목록), `_next_no`(1부터 증가, 7자리 0채움 주문번호).
- 부수효과는 이 두 객체의 변경뿐이다. 파일·네트워크·시계 접근은 없다.

## 의존 관계

- import: 표준 `dataclasses` 만. 패키지 내부 import 없음.
- 이 모듈을 import 하는 곳(Grep): `src/kiwoom_client/demo/backend.py:39-48`(`ACCOUNT_NO`, `TRADE_TYPE_NAMES`, `OrderRefused`, `PaperAccount`, `PaperBook`, `PaperOrder`, `commission`, `sell_tax`). 테스트에서는 `tests/test_demo_paper.py` 가 `STARTING_CASH`, `STARTING_HOLDINGS` 를 쓴다.

## 함수·클래스별 상세

### 상수 (`:12-73`)

- `STARTING_HOLDINGS` (`:23-29`): 삼성전자 50주@66,800, SK하이닉스 10@171,000, NAVER 15@201,000, 카카오 40@41,200, 에코프로 20@79,500.
- `MARKETABLE_TYPES` (`:67`): 3 시장가, 13 시장가 IOC, 23 시장가 FOK, 6 최유리지정가, 16 최유리 IOC, 26 최유리 FOK, 7 최우선지정가, 29 중간가, 30 중간가 IOC, 31 중간가 FOK.
- `IMMEDIATE_TYPES` (`:69`): 10 보통 IOC, 13, 16, 20 보통 FOK, 23, 26, 30, 31.
- `SUPPORTED_TYPES` (`:71`): 위 둘과 `"0"`(보통). 스톱지정가(28), 시간외(61/62/81), 조건부지정가(5)는 받지 않는다.
- `TRADE_TYPE_NAMES` (`:73`): 0 보통, 3 시장가, 6 최유리지정가, 7 최우선지정가만 이름이 있다.

### `Holding` (`:32-41`)

`sellable = qty - reserved`.

### `PaperAccount` (`:44-55`)

`holdings` 는 `default_factory` 로 계좌마다 새 dict·새 `Holding` 을 만든다. 백엔드끼리 계좌가 섞이지 않는다(`tests/test_demo_paper.py:110`).

### `commission(amount)` (`:58-59`) / `sell_tax(amount)` (`:62-63`)

`int()` 버림. 음수 금액이면 0 쪽으로 버린다.

### `OrderRefused` (`:76-77`)

백엔드 `_dispatch` 가 잡아 `return_code: 2` 로 바꾼다(`src/kiwoom_client/demo/backend.py:222-223`).

### `PaperOrder` (`:80-118`)

필드: `no`, `code`, `side`("buy"/"sell"), `qty`, `price`(지정가, 체결 가능 유형이면 현재가), `trade_type`, `time`, `date`, `kind`("new"/"modify"/"cancel"), `orig_no`, `exchange`, `filled_qty`, `filled_price`, `open_qty`, `fee`, `tax`, `reserved_cash`.

- `label` (`:103-110`): 키움식 주문구분. 신규 `+매수`/`-매도`, 정정 `+매수정정`/`-매도정정`, 취소 `매수취소`/`매도취소`.
- `status` (`:112-118`): 취소 기록 → "확인", 미체결 있음 → "접수", 체결 있음 → "체결", 그 밖(IOC 미체결 소멸, 전량 정정된 원주문 등) → "확인".

### `Fill` (`:121-124`)

체결 한 건(수량, 가격).

### `_book(account, order, fill)` (`:127-151`)

위 "체결 반영" 참고.

### `PaperBook` (`:154-301`)

- `__init__` (`:163-166`), `_number` (`:168-171`): 주문번호 생성.
- `find` (`:173-175`): 앞쪽 0 을 무시하고 번호를 비교한다. `"12"` 와 `"0000012"` 가 같은 주문을 찾는다. 빈 문자열은 어떤 주문과도 맞지 않는다(번호가 1부터라 `lstrip("0")` 결과가 비지 않는다).
- `place`, `_reserve`, `_release`, `_open`, `modify`, `_reserve_more`, `cancel`: 위 "데이터 흐름" 참고.

## 동시성·오류 처리

- 클래스 자체에는 락이 없다. 호출자인 `DemoBackend.handle` 이 `threading.Lock` 안에서만 부르므로(`src/kiwoom_client/demo/backend.py:204-206`) 직렬화된다. 이 클래스를 백엔드 밖에서 여러 스레드로 직접 쓰면 보호되지 않는다.
- `place` 는 "검사 후 변경" 순서라 거절 시 상태가 바뀌지 않는다. `modify` 는 해제 후 `place` 가 실패하면 되돌린다. `cancel` 은 `_open`·수량 검사 뒤에만 변경한다.
- 체결은 전량·즉시뿐이라 부분 체결 상태가 생기지 않는다. 따라서 `_release` 의 `open_qty` 분모는 `_open` 검사 덕분에 항상 양수다.

## 리뷰 소견

1. [Low] `src/kiwoom_client/demo/paper.py:264-267`, `:290-293` — 정정·취소 수량이 음수인 경우를 막지 않는다. 백엔드의 `_int` 는 `"-5"` 를 -5 로 넘기고(`src/kiwoom_client/demo/backend.py:875-880`), `qty or original.open_qty` 는 -5 를 그대로 두며, `qty > open_qty` 검사도 통과한다. `cancel` 에서는 `_release(original, -5)` 가 `open_qty` 를 5 늘리고(`:248`) 매수면 예약금도 늘린 뒤(`:241-243`), 수량 -5 인 취소 기록을 남긴다. 결과적으로 원주문에 실제로 낸 적 없는 미체결 5주와 그만큼의 예약이 생긴다. `modify` 에서는 `place` 가 `qty <= 0` 으로 거절해 되돌림 경로로 가지만, 해제 비율 반올림과 `_reserve_more` 의 금액이 정확히 같지 않아 그 주문의 예약금이 1원 안팎 어긋날 수 있다(그 주문을 끝까지 해제하면 계좌 합계는 다시 맞는다). 신규 주문(`place`)은 `qty <= 0` 을 막고 있으니, `modify`/`cancel` 에도 `qty < 0` 거절을 더하면 된다. 데모 전용이고 잘못된 입력에서만 생기는 문제라 Low.
2. [Info] `src/kiwoom_client/demo/paper.py:67` — `"7"`(최우선지정가)과 `"29"`(중간가)는 실제로는 상대 호가에 바로 닿는 주문이 아닌데, 데모는 시장가처럼 현재가에 즉시 체결한다. 클래스 docstring(`:157`)이 "market/best-price kinds" 를 체결 가능으로 정의하므로 의도된 단순화다.
3. [Info] `src/kiwoom_client/demo/paper.py:69`, `src/kiwoom_client/demo/backend.py:743-744` — `"10"`/`"20"`(보통 IOC/FOK)은 지정가인데 단가 검사를 백엔드가 `"0"` 에만 걸어, 단가가 없으면 `:199` 에서 `limit = current` 가 되어 체결된다. 원인과 권고는 `backend.py.md` 소견 1 에 적었다.
4. [Info] `src/kiwoom_client/demo/paper.py:73` — `TRADE_TYPE_NAMES` 에 없는 코드(10, 13, 20 …)는 조회 행에 숫자 코드가 그대로 나간다(`src/kiwoom_client/demo/backend.py:818`, `:847`).
5. [Info] `src/kiwoom_client/demo/paper.py:139` — 평단은 수수료를 빼고 계산한다. 키움의 매입단가 표시 방식과 다를 수 있지만 데모 가정으로 문서화돼 있다(`:4-5`).
6. 확인한 것: `_release`/`_reserve_more` 의 반올림이 계좌 `reserved_cash` 를 새게 하는지 따져 보았다. 계좌 합계는 항상 주문별 `reserved_cash` 변화량만큼만 움직이고, 마지막 해제는 주문 잔액 전부를 빼므로 정상 입력에서는 누수가 없다.

## 관련 테스트

- `tests/test_demo_paper.py`: 시장가 매수의 현재가 체결과 현금·보유 변화, 지정가 미체결의 현금 예약과 취소 후 원복(`STARTING_CASH` 로 돌아옴), 매도 지정가 → 체결 가능 가격으로 정정 시 체결·미체결 소멸, 거절 6종(주문가능금액·매도가능수량·호가단위·하한가·원주문번호·신용주문)의 상태 불변, 백엔드별 계좌 분리.
- `tests/test_demo_backend.py::test_account_balance_adds_up`: 잔고 합계 일관성.
- `tests/test_mcp_demo.py`: MCP 주문 도구가 데모 장부 위에서 도는 경로.
- 빈틈: IOC/FOK 의 미체결 소멸, 부분 정정(`mdfy_qty < open_qty`), 정정 실패 시 예약 되돌림, 음수 수량(소견 1), 매수 정정에서 예약금이 정확히 원복되는지를 직접 확인하는 테스트가 없다.
