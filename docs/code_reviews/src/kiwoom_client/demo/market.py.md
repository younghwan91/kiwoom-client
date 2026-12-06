# `src/kiwoom_client/demo/market.py` — 코드 리뷰·데이터 흐름 명세

## 역할

데모 모드의 합성 시장이다. 실제 종목명·코드 20개(`UNIVERSE`)에 지어낸 가격을 붙이고, 일봉 600영업일과 당일 1분봉 390개를 만든다. 모든 값은 `seed` 와 종목코드의 순수 함수라 같은 시드면 실행마다 같은 가격이 나온다. 날짜는 한국 시간 오늘(주말이면 직전 금요일)에서 거꾸로 센 영업일(월~금, 공휴일 무시)이라 차트는 항상 "오늘" 끝나고 가격은 고정된다(`src/kiwoom_client/demo/market.py:2-11`). 호가단위에 맞는 가격, 서로 맞물린 OHLC, 거래량, ±30% 가격제한폭만 흉내 낸다.

네트워크·파일·환경변수는 쓰지 않는다. 시간 의존은 `today_kst()`(`datetime.now(KST)`) 하나다.

## 공개 인터페이스

| name | kind | signature | returns | raises |
|------|------|-----------|---------|--------|
| `KST` | 상수 | `timezone(timedelta(hours=9))` | — | — |
| `HISTORY_DAYS` | 상수 | `600` | — | — |
| `SESSION_MINUTES` | 상수 | `390` | — | — |
| `LIMIT_RATE` | 상수 | `0.30` | — | — |
| `DEFAULT_SEED` | 상수 | `7` | — | — |
| `MARKET_NAMES` | 상수 | `{"0": "거래소", "10": "코스닥", "8": "ETF"}` | — | — |
| `DemoStock` | frozen dataclass | `DemoStock(code, name, market, close, shares, sector, volatility, margin_rate, per, pbr, roe)` | — | — |
| `UNIVERSE` | 상수 | `tuple[DemoStock, ...]` 20종목 | — | — |
| `BY_CODE` | 상수 | `dict[str, DemoStock]` | — | — |
| `today_kst` | 함수 | `today_kst() -> date` | 한국 날짜 | 없음 |
| `session_day` | 함수 | `session_day(today: date \| None = None) -> date` | 최근 영업일 | 없음 |
| `business_days` | 함수 | `business_days(end: date, count: int) -> list[date]` | 오래된 순 영업일 | 없음(`count<=0` 이면 `[]`) |
| `tick_price` | 함수 | `tick_price(value: float) -> int` | 호가단위로 내린 양의 가격 | 없음 |
| `Bar` | frozen dataclass | `Bar(time, open, high, low, close, volume, prev_close)` + `change`, `change_pct`, `value` 속성 | — | — |
| `Market` | dataclass | `Market(seed: int = 7, today: date \| None = None)` | — | — |
| `Market.session` | 속성 | — | `date` | 없음 |
| `Market.stock` | 메서드 | `stock(code: str) -> DemoStock \| None` | 종목 또는 None | 없음 |
| `Market.daily` | 메서드 | `daily(code: str) -> list[Bar]` | 601일 중 600봉(오래된 순) | `KeyError`(모르는 코드) |
| `Market.today_bar` | 메서드 | `today_bar(code: str) -> Bar` | 마지막 봉 | `KeyError` |
| `Market.price` | 메서드 | `price(code: str) -> int` | 오늘 종가 | `KeyError` |
| `Market.limits` | 메서드 | `limits(code: str) -> tuple[int, int]` | `(상한, 하한)` | `KeyError` |
| `Market.minutes` | 메서드 | `minutes(code: str) -> list[Bar]` | 당일 1분봉 390개 | `KeyError` |
| `aggregate` | 함수 | `aggregate(bars: list[Bar], key_len: int, *, group: str = "day") -> list[Bar]` | 묶은 봉 | `ZeroDivisionError`(`group="minute"` 이고 `key_len=0`) |

## 데이터 흐름

### 일봉 (`_daily_bars`, `src/kiwoom_client/demo/market.py:179-202`)

입력: `(seed, code, end)`. `lru_cache(maxsize=64)` 로 캐시된다.

1. `BY_CODE[code]` 로 종목을 찾는다(모르는 코드는 `KeyError`, `:181`).
2. `random.Random("kiwoom-client-demo:<seed>:<code>:daily")` 로 결정적 난수원을 만든다(`:175-176`, `:182`).
3. `end` 까지 601영업일을 구한다(`:183`).
4. 종목의 고정 종가 `stock.close` 에서 시작해 600번 거꾸로 걷는다. 수익률 `gauss(0.0004, volatility)` 를 아래로 `-0.25` 에서 잘라 `close / (1 + ret)` 로 전날 종가를 만든다(`:185-188`). 그 뒤 뒤집어 오래된 순으로 둔다. 거꾸로 걷기 때문에 "오늘" 종가는 항상 `stock.close` 다.
5. 모든 종가를 `tick_price` 로 호가단위에 내린다(`:190`).
6. 각 날마다 시가(전일 종가 × (1+gauss(0, vol/3))), 스프레드, 고가·저가(시가·종가를 감싸도록 `max`/`min`), 거래량(상장주식수×0.22% × lognormal × (1+0.6×|등락|/vol))을 만든다(`:193-201`).
7. `Bar(YYYYMMDD, open, high, low, close, volume, prev_close)` 튜플을 돌려준다.

### 분봉 (`_minute_bars`, `:205-233`)

1. 그날 일봉을 가져온다(`:207`).
2. 390개의 표준정규 걸음에서 평균을 빼고(브라운 다리), 시가에서 종가로 가는 직선 추세를 더해 경로를 만든다(`:210-216`). 마지막 점을 정확히 종가로 맞추고(`:217`), 일봉 고저 범위로 자른다(`:218-219`).
3. 장 시작·마감 30분은 거래량 가중치 1.6, 나머지 1.0(`:220-221`).
4. 분마다 시가·종가를 경로에서 가져와 호가단위로 내리고, 고가·저가에 흔들림을 더하되 일봉 고저를 넘지 않게 한다. 거래량은 최소 1(`:225-232`). 타임스탬프는 `YYYYMMDDHHMMSS`(09:00:00~15:29:00).

### `Market` 접근자 (`:139-172`)

`session` 은 매 호출 `session_day(self.today)` 를 다시 계산한다. `daily`/`minutes` 는 캐시된 튜플을 리스트로 복사해 돌려주므로 호출자가 리스트를 바꿔도 캐시는 안전하다. `limits` 는 전일 종가 × 1.3 을 호가단위로 내리고, × 0.7 을 호가단위로 올린다(최소 1).

### 묶음 (`aggregate`, `:236-267`)

연속한 봉을 키가 바뀔 때마다 새 그룹으로 나눈다. 키: `minute` → `i // key_len`, `week` → ISO (연도, 주), `month` → `YYYYMM`, 그 밖 → `YYYY`. 그룹마다 첫 시가·최고가·최저가·마지막 종가·거래량 합·첫 봉의 `prev_close` 로 새 `Bar` 를 만든다. `time` 은 그룹 첫 봉의 시각이다.

### 상태

모듈 전역 상태는 `UNIVERSE`/`BY_CODE`(불변)와 두 `lru_cache` 뿐이다. `Market` 은 `seed`·`today` 두 필드만 가진다.

## 의존 관계

- import(패키지): `kiwoom_client.tick_size.round_to_tick`, `round_up_to_tick`.
- 외부: 표준 `math`, `random`, `dataclasses`, `datetime`, `functools.lru_cache`.
- 이 모듈을 import 하는 곳(Grep): `src/kiwoom_client/demo/__init__.py:22`(`DEFAULT_SEED`, `UNIVERSE`, `DemoStock`), `src/kiwoom_client/demo/backend.py:28-38`(`BY_CODE`, `KST`, `MARKET_NAMES`, `UNIVERSE`, `Bar`, `DemoStock`, `Market`, `aggregate`, `business_days`)와 `:120`(`DEFAULT_SEED`), `src/kiwoom_client/demo/websocket.py:31`(`BY_CODE`, `KST`, `UNIVERSE`, `DemoStock`).

## 함수·클래스별 상세

### `DemoStock` (`:41-55`)

`market` 은 ka10099 `mrkt_tp` 값("0" 코스피, "10" 코스닥, "8" ETF). `close` 는 합성 종가, `shares` 는 상장주식수, `volatility` 는 일간 수익률 표준편차, `margin_rate` 는 종목증거금율(%). PER·PBR·ROE 는 표시용 숫자이고 0 이면 "없음"으로 취급된다(백엔드가 빈 문자열로 낸다).

### `UNIVERSE` / `BY_CODE` (`:59-82`)

코스피 16종목, 코스닥 3종목, ETF 1종목. 코드·이름은 실제, 그 밖의 숫자는 지어낸 값이라고 주석이 밝힌다(`:58`). `BY_CODE` 는 코드 → 종목.

### `today_kst()` (`:85-86`) / `session_day(today)` (`:89-94`) / `business_days(end, count)` (`:97-105`)

`session_day` 는 토·일을 금요일로 당긴다. `business_days` 는 `end` 에서 거꾸로 주말을 건너뛰며 `count` 개를 모아 뒤집는다. `end` 가 주말이어도 동작한다(그날은 건너뛴다).

### `tick_price(value)` (`:108-110`)

1 미만은 1 로 올린 뒤 `round_to_tick` 으로 호가단위에 내린다.

### `Bar` (`:113-136`)

- `change`: `close - prev_close`.
- `change_pct`: 소수 둘째 자리로 반올림한 등락률. `prev_close` 가 0 이면 0.0.
- `value`: 거래대금 근사(거래량 × (고가+저가)/2), 원 단위.

### `Market` (`:139-172`)

위 "접근자" 참고. `stock(code)` 는 공백 제거·대문자화 후 왼쪽 `A` 를 벗기고 6자리로 자른다. `"A005930"`, `"005930_NX"` 모두 삼성전자로 풀린다. 빈 문자열은 None.

### `_rng(seed, *parts)` (`:175-176`)

문자열 시드의 `random.Random`. 파이썬의 문자열 시드는 버전 간에 안정적이다(`random.seed` 버전 2).

### `_daily_bars` (`:179-202`), `_minute_bars` (`:205-233`), `aggregate` (`:236-267`)

위 "데이터 흐름" 참고.

## 동시성·오류 처리

- `lru_cache` 는 스레드 안전하게 동작한다(같은 키를 두 스레드가 동시에 계산할 수는 있지만 결과가 같다). 반환값이 불변 튜플이라 공유해도 안전하다.
- 모르는 종목코드는 `_daily_bars` 의 `BY_CODE[code]` 에서 `KeyError` 가 된다. 백엔드는 이 경로에 들어가기 전 `_require_stock`/`market.stock` 으로 걸러 `DemoRefusal` 로 바꾼다.
- 예외를 잡는 코드는 없다. 모두 순수 계산이다.

## 리뷰 소견

1. [Info] `src/kiwoom_client/demo/market.py:236`, `:248-249` — `aggregate` 의 기본값 `group="day"` 는 어느 분기에도 걸리지 않아 마지막 `else`(연 단위 키)로 간다. 기본값으로 부르면 일봉이 아니라 연봉이 된다. 지금 호출자(`src/kiwoom_client/demo/backend.py:468`, `:482`)는 모두 `group` 을 명시하므로 실제 버그는 아니다. 기본값을 `"year"` 로 바꾸거나 `"day"` 이면 그대로 돌려주게 하면 오해가 없다.
2. [Info] `src/kiwoom_client/demo/market.py:155`, `:172` — `daily`/`minutes` 는 부를 때마다 600/390 봉 튜플을 리스트로 복사한다. 백엔드의 `_quote` 가 한 번에 `daily` 를 세 번 부르므로 핸들러가 많은 필드를 채울 때 복사가 수백 번 일어난다. 데모 규모에서는 무시할 만하다. 읽기만 하는 호출자를 위해 튜플을 그대로 돌려주는 접근자를 두면 줄어든다.
3. [Info] `src/kiwoom_client/demo/market.py:225-232` — 분봉 거래량의 합은 일봉 거래량과 같지 않다(lognormal 잡음). 분봉 경로가 일봉 고가·저가에 닿는다는 보장도 없다. 문서가 밝힌 대로 "그럴듯함" 수준이며, 분봉을 다시 묶어 일봉과 비교하는 사용자에게만 보이는 차이다.
4. [Info] `src/kiwoom_client/demo/market.py:186-188` — 수익률은 아래로만 `-0.25` 에서 잘린다. 위쪽은 자르지 않아 이론상 하루 +30% 를 넘을 수 있지만, 최대 변동성 0.034 에서 9σ 를 넘는 사건이라 실제로는 나오지 않는다. 시가(`:195`)도 가격제한폭 검사를 받지 않는다.
5. [Info] `src/kiwoom_client/demo/market.py:179`, `:205` — 캐시 크기 64 는 20종목 × (시드·날짜 조합 3개 정도)를 담는다. 오래 도는 데모 서버에서 날짜가 바뀌면 키가 바뀌어 새로 계산되고 오래된 것은 밀려난다. 문제 없음.

## 관련 테스트

- `tests/test_demo_backend.py`: 시드 결정성(`test_same_seed_same_data_other_seed_other_data`), 영업일·최신순·페이징(`test_daily_chart_is_business_days_newest_first_and_pages`), 주말→금요일(`test_weekend_maps_to_the_previous_friday`), 분봉 커버리지·묶음(`test_minute_chart_covers_the_session_and_aggregates`)으로 이 모듈을 간접 검증한다.
- `tests/test_demo_paper.py`, `tests/test_demo_websocket.py`: `backend.market.price`·`limits` 를 기준값으로 쓴다.
- 일봉의 OHLC 일관성(저가 ≤ 시가·종가 ≤ 고가)과 호가단위 적합성(`is_on_tick`)은 `tests/test_demo_backend.py:117-131` 이 삼성전자 600봉으로 확인한다. 현재가가 상하한가 사이이고 호가단위에 맞는지는 `:97-104` 가 본다.
- 빈틈: 분봉의 OHLC·호가단위, 다른 종목(특히 호가단위 경계를 오가는 가격대), `aggregate` 의 주 단위 연말 경계(ISO 주)를 직접 확인하는 테스트는 없다.
