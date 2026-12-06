# `src/kiwoom_client/tick_size.py` — 코드 리뷰·데이터 흐름 명세

## 역할

KRX 호가가격단위(tick size) 규칙과 그 위의 틱 산술을 제공한다. 2023-01-25 개편 이후 코스피·코스닥·코넥스가 같은 가격대별 표를 쓴다는 전제다(`src/kiwoom_client/tick_size.py:1-27`).

| 가격 P (원) | 호가단위 |
|-------------|---------|
| P < 2,000 | 1 |
| 2,000 ≤ P < 5,000 | 5 |
| 5,000 ≤ P < 20,000 | 10 |
| 20,000 ≤ P < 50,000 | 50 |
| 50,000 ≤ P < 200,000 | 100 |
| 200,000 ≤ P < 500,000 | 500 |
| P ≥ 500,000 | 1,000 |

CLAUDE.md 기준으로 이 표의 **정본**이다. krx-quant-core 골든 테스트와 실매매 데몬(scalp-it 등)이 하한 버전 의존으로 그대로 받으므로, 경계 하나의 오프바이원이 곧 거부되거나 잘못된 가격의 주문이 된다(22-26행).

호출자: 최상위 재수출(`src/kiwoom_client/__init__.py:71-79`), 데모 백엔드(`demo/backend.py` — `tick_size`, `demo/market.py` — `round_to_tick`·`round_up_to_tick`, `demo/websocket.py` — `add_ticks`), MCP(`mcp/order_preview.py` — `round_to_tick`·`tick_size`, `mcp/intents/rebalance.py` — `is_on_tick`·`round_to_tick`·`round_up_to_tick`), 외부 소비자 레포.

## 공개 인터페이스

| name | kind | signature | returns | raises |
|------|------|-----------|---------|--------|
| `tick_size` | function | `tick_size(price: Decimal \| int \| float) -> Decimal` | 호가단위 | `ValueError`(≤0), `decimal.InvalidOperation`(NaN·숫자 아닌 문자열) |
| `round_to_tick` | function | `round_to_tick(price) -> Decimal` | 내림한 유효 호가 | `ValueError`(≤0) |
| `ticks_in` | function | `ticks_in(width, price) -> Decimal` | `|width| / tick_size(price)` (반올림 안 함) | `ValueError`(price ≤0) |
| `is_on_tick` | function | `is_on_tick(price) -> bool` | 양수이고 호가단위 배수면 True | `decimal.InvalidOperation`(NaN) |
| `round_up_to_tick` | function | `round_up_to_tick(price) -> Decimal` | 올림한 유효 호가(다음 밴드로 넘어갈 수 있음) | `ValueError`(≤0) |
| `add_ticks` | function | `add_ticks(price, ticks: int) -> Decimal` | `ticks` 호가 이동한 가격 | `TypeError`(ticks 가 int 아님·bool), `ValueError`(호가 아님·0원 이하로 이동) |
| `ticks_between` | function | `ticks_between(start, end) -> int` | 밴드를 가로지르는 부호 있는 틱 수 | `ValueError`(어느 쪽이든 호가 아님) |

`__all__`(33-41행)에 위 7개. 비공개: `_TICK_BANDS`, `_TOP_TICK`, `_to_decimal`, `_require_on_tick`, `_tick_index`, `_price_at_index`.

## 데이터 흐름

모든 함수는 입력을 `Decimal(str(x))` 로 바꿔 계산한다 — `float` 의 이진 오차(`0.1+0.2`) 없이 `str(float)` 의 가장 짧은 표현을 쓴다. 상태·부수효과(네트워크·파일·환경변수·로깅·시간)가 없다.

### 기본 세 함수 (56-99행)

- `tick_size`(56-74행): 양수 검사 후 `_TICK_BANDS`(45-52행, `(상한 미만, 단위)` 오름차순)를 훑어 `price < upper` 인 첫 단위, 없으면 `_TOP_TICK`(1000).
- `round_to_tick`(77-88행): `(price // tick) * tick` — 그 가격 밴드의 단위로 내림. 밴드 경계가 위아래 단위 모두의 배수라 내림 결과는 항상 유효 호가다.
- `ticks_in`(91-99행): 폭의 절댓값을 `price` 밴드의 단위로 나눈 정확한 몫(예: 2.2틱). 한 밴드 단위만 쓰므로 밴드를 가로지르는 거리에는 `ticks_between` 을 써야 한다.

### 틱 산술 (102-221행)

핵심 아이디어(104-108행 주석): 모든 밴드 경계(2,000 / 5,000 / 20,000 / 50,000 / 200,000 / 500,000)가 양쪽 단위의 배수라, "n 번째 유효 호가" 가 구간별 선형인 색인이 된다.

- `_tick_index(price)`(152-161행): `(0, price]` 안 유효 호가 수. 밴드 `[lower, upper)` 마다 `(upper-lower)/tick` 개. `price <= upper` 조건이라 경계 가격(예: 2,000)은 아래 밴드의 마지막 색인(2,000)으로 계산된다 — 2,000 은 1원 밴드 단위로도, 5원 밴드 단위로도 유효하므로 어느 쪽이든 같은 값이다.
- `_price_at_index(index)`(164-174행): 역함수. `index <= count + size` 면 그 밴드 안.
- `add_ticks(price, ticks)`(177-201행): `ticks` 타입 검사(`bool` 거부) → `_require_on_tick` → `target = _tick_index(price) + ticks` → 1 미만이면 `ValueError` → `_price_at_index(target)`. 예: 1,999 +1 → 2,000, 2,000 −1 → 1,999(1,995 아님), 49,950 +2 → 50,100.
- `ticks_between(start, end)`(204-221행): 두 가격 모두 호가인지 확인 후 색인 차를 `int` 로. `add_ticks(start, ticks_between(start, end)) == end` 가 성립한다.
- `is_on_tick`(115-124행): 양수이고 `price % tick_size(price) == 0`.
- `round_up_to_tick`(127-139행): 내림값이 원래 값과 같으면 그대로, 아니면 내림값 + 단위. 1,999.5 → 2,000 처럼 다음 밴드 시작점으로 넘어갈 수 있고, 경계가 위 밴드 단위의 배수라 결과는 유효 호가다.
- `_require_on_tick`(142-149행): 양수 호가가 아니면 `ValueError`. 양수일 때는 한국어 안내(`round_to_tick()`/`round_up_to_tick()` 권유), 아니면 `"{name} must be positive"`.

## 의존 관계

- import: 표준 `decimal.Decimal` 뿐.
- 이 모듈을 import 하는 모듈: `src/kiwoom_client/__init__.py:71`, `src/kiwoom_client/demo/backend.py`, `src/kiwoom_client/demo/market.py`, `src/kiwoom_client/demo/websocket.py`, `src/kiwoom_client/mcp/order_preview.py`, `src/kiwoom_client/mcp/intents/rebalance.py`(Grep 확인).

## 함수·클래스별 상세

위 데이터 흐름에 함수별 동작과 행 범위를 적었다. 덧붙일 경계 사례:

- `tick_size(0.5)` → 1, `round_to_tick(0.5)` → `Decimal("0")`. 양수를 넣었는데 0 이 나오고, 0 은 이후 `tick_size` 에서 `ValueError` 다. 1원 미만 가격은 실제 주식에 없다.
- 반환 `Decimal` 의 지수: `round_to_tick`·`round_up_to_tick` 은 정수 나눗셈(`//`)을 거쳐 `float` 입력(`70150.0`)에서도 `Decimal("70100")` 처럼 지수 0 으로 나온다. 반면 `add_ticks(70100.0, 1)` 은 `_tick_index` 의 일반 나눗셈(`(price - lower) / tick`)이 입력의 소수 자리(지수 −1)를 물려받아 `Decimal("70200.0")` 을 돌려준다. 값 비교(`==`)는 같지만 `str()` 은 `"70200.0"` 이다(리뷰 소견 참고).
- `_tick_index`/`_price_at_index` 의 나눗셈은 모두 나누어떨어지는 정수 `Decimal` 이라 지수 표기(`6E+2`)가 나오지 않는다(Decimal 나눗셈은 정확할 때 이상적 지수 0 을 쓴다).
- `add_ticks` 는 `ticks` 에 `numpy.int64` 같은 비 `int` 정수를 주면 `TypeError` 다.

## 동시성·오류 처리

불변 상수와 순수 함수라 스레드 안전하다. 예외는 위 표와 같다. NaN 입력(`float("nan")`)은 `Decimal("NaN")` 이 되고 `<=` 비교에서 `decimal.InvalidOperation` 이 난다 — `ValueError` 가 아니다(`InvalidOperation` 은 `ArithmeticError` 하위).

## 리뷰 소견

- [Low] `src/kiwoom_client/tick_size.py:1-27` — 이 표는 주식(코스피·코스닥·코넥스) 기준이다. ETF·ETN·ELW 는 별도 호가단위 규정을 쓰는 것으로 알려져 있는데(이 리뷰에서 KRX 원문을 대조하지는 않았다), 모듈 docstring 에 적용 범위 밖이라는 말이 없다. 주문 TR 은 종목 종류를 가리지 않으므로 ETF 주문 가격에 `round_to_tick` 을 쓰면 단위가 틀릴 수 있다. docstring 에 "주식 전용" 을 명시해 두면 소비자 레포의 오용을 막는다.
- [Low] `src/kiwoom_client/tick_size.py:158`, `src/kiwoom_client/tick_size.py:171` — `add_ticks` 에 소수 표기 입력(`70100.0`, 또는 `Decimal("70100.0")`)을 주면 `_tick_index`/`_price_at_index` 의 일반 나눗셈·곱셈이 입력 지수를 물려받아 결과 `str()` 이 `"70200.0"` 이 된다. `round_to_tick`·`round_up_to_tick` 은 `//` 덕에 지수 0 으로 정규화되므로 두 함수군의 출력 형식이 다르다. 키움 주문 필드(`ord_uv`)는 정수 문자열을 기대하므로 `str(add_ticks(price_float, n))` 를 그대로 넣으면 거부될 수 있다(실서버 동작은 확인하지 않았다). 반환 직전 `quantize(Decimal(1))` 로 정규화하면 일관된다. 소비자 골든 테스트 영향 확인이 필요하다.
- [Info] `src/kiwoom_client/tick_size.py:77-88` — `round_to_tick` 은 1원 미만 양수에서 0 을 돌려준다. docstring 의 "Must be positive" 를 만족하는 입력인데 결과는 유효 호가가 아니다. 실제 주가 범위 밖이라 Info.
- [Info] `src/kiwoom_client/tick_size.py:68-70` — NaN 은 `ValueError` 가 아닌 `decimal.InvalidOperation` 이다. 호출자가 `except ValueError` 만 하면 놓친다.

경계 처리(밴드 전환, 1,999↔2,000, 49,950→50,100)는 코드와 docstring 예제가 일치하고 `tests/test_tick_math.py` 가 단계별 순회와 대조해 검증한다. 결함을 찾지 못했다.

## 관련 테스트

- `tests/test_tick_size.py` — 밴드별 단위(경계 포함), 0·음수 거부, `round_to_tick`, `ticks_in` 이 반올림하지 않음과 `price` 인자의 밴드를 쓰는지.
- `tests/test_tick_math.py` — `is_on_tick`(유효·무효·비양수), `round_up_to_tick`(결과가 항상 호가이고 원값 이상), `add_ticks`(골든 값, 경계 주변을 한 틱씩 걷는 방법과 일치, 0원 이하 거부, `ticks` 타입, 호가 아닌 가격 거부), `ticks_between`(int 반환, `add_ticks` 의 역, 왕복), `ticks_in` 골든, 최상위 재수출.
- `tests/test_demo_backend.py`, `tests/test_demo_paper.py`, `tests/test_mcp_intent_rebalance.py` — 데모·MCP 에서 호가 맞춤.
- 공백: 소수 표기 입력 시 `add_ticks` 반환 형식(`"70200.0"`), NaN 입력, 1원 미만 입력에 대한 테스트는 없다.
