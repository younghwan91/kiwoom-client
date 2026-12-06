# `src/kiwoom_client/mcp/intents/rebalance.py` — 코드 리뷰·데이터 흐름 명세

## 역할

`rebalance_plan` intent 도구를 제공한다. 목표 비중에 맞추려면 종목별로 몇 주를 사고팔아야 하는지 계산한다. **주문은 보내지 않는다**(`src/kiwoom_client/mcp/intents/rebalance.py:1-11`). 네트워크 부분은 포트폴리오(`portfolio.fetch_portfolio`)와 최신 시세(`quotes.fetch_quotes`)를 읽고, 나머지는 순수 함수 `plan_rebalance`가 한다.

- 정수 주식 수
- KRX 호가 단위에 맞는 지정가(매수는 내림, 매도는 올림. `order_preview`와 같은 방향)
- 매도 먼저
- 매수는 매도로 확보하는 현금을 넘지 않게 줄임

모든 주문 행에는 `order_preview`에 넘길 `order_preview_args`가 붙는다. 에이전트가 계획을 보여 주고 사람이 확인한 뒤에야 주문 도구가 쓰인다. 그 주문 도구도 가드·게이트·확인 토큰을 거친다.

## 공개 인터페이스

| name | kind | signature | returns | raises |
|---|---|---|---|---|
| `CASH_KEYS` | 상수 | `frozenset({"cash", "현금", "krw"})` | — | — |
| `NOTE` | 상수 | 안내 문구 | — | — |
| `Position` | frozen dataclass | `Position(code, name, qty: int, sellable_qty: int, price: float)` | — | — |
| `Plan` | dataclass | `Plan(orders=[], holds=[], basis={}, summary={}, warnings=[])` | — | — |
| `normalize_weights` | 함수 | `(raw: dict) -> tuple[dict[str, float], float]` | (종목 → 비율, 명시 현금 비율) | `ValueError` |
| `plan_rebalance` | 함수 | `(positions, cash, targets, prices, names=None, *, cash_buffer=0, sell_unlisted=False, exchange="KRX") -> Plan` | 계획(순수) | `ValueError`, `ZeroDivisionError`(소견 1) |
| `rebalance_plan` | async 함수 | `(api, targets, *, cash_buffer=0, sell_unlisted=False, exchange="KRX") -> dict` | `{"sent": False, "note", "account", "basis", "summary", "orders", "holds", "warnings"}` | `ValueError`, 조회 예외 |
| `rebalance_tools` | 등록 팩토리 | `(_context) -> list[LocalTool]` | 도구 1개 | — |

## 데이터 흐름

### `rebalance_plan(api, targets, ...)` (`src/kiwoom_client/mcp/intents/rebalance.py:222-289`)
1. `normalize_weights(targets)`(`:230`). 명시 현금 비중은 버린다. 나머지는 어차피 현금으로 남는다.
2. `buffer = float(cash_buffer or 0)`. 음수면 `ValueError`(`:231-233`).
3. 목표 종목마다 `resolve_stock`(`:238-248`). `ValueError`는 모아 두고, 같은 코드로 해석된 중복도 오류로 모은다. 하나라도 있으면 `ValueError("목표 종목을 확인하세요: …")`(`:249-250`).
4. 코드 수가 `MAX_STOCKS`(20)를 넘으면 `ValueError`(`:251-252`).
5. `portfolio = await fetch_portfolio(api, exchange)`(`:254`). 보유 종목(최대 10페이지)·현금·계좌번호(마스킹).
6. `quotes = await fetch_quotes(api, codes)`(`:256`). ka10095 1회. 가격이 있는 것만 `prices`에 넣고, 이름을 갱신한다(`:257-258`).
7. 보유 행을 `Position`으로 바꾼다(`:259-268`). 수량은 `int`, 가격은 `float`(없으면 0).
8. `cash = totals.cash_d2`(D+2 추정예수금, `:269`).
9. `plan_rebalance(...)`(`:270-279`).
10. `{"sent": False, "note": NOTE, "account", "basis", "summary", "orders", "holds", "warnings"}`(`:280-289`).

### `plan_rebalance(...)` (`:98-219`)
1. `held`: 수량 > 0인 보유. `included`: 목표에 있거나 `sell_unlisted`면 전부. `untouched`: 나머지(`:120-122`).
2. 가격: 보유 행의 현재가를 기본으로 하고, 시세(`prices`)의 0이 아닌 값으로 덮는다(`:123-124`). 목표 종목에 가격이 없으면 `ValueError`(`:125-127`).
3. `investable = included 평가액 + cash - cash_buffer`. 0 이하면 `ValueError`(`:129-132`).
4. `plan.basis`: 투자 가능 금액, 리밸런싱 대상 평가액, 현금, 버퍼, 손대지 않는 평가액과 종목, 옵션(`:134-144`).
5. 목표와 included의 합집합(순서 유지)을 돈다(`:148-180`).
   - `target_qty = floor(weight * investable / price)`.
   - 행: 코드, 이름, 현재·목표 수량, 현재·목표 비중(투자 가능 금액 대비).
   - `delta < 0`(매도): 매도가능수량을 넘으면 줄이고 경고. 0이면 `holds`. 아니면 `action="sell"`, 가격은 `_limit_price(price, "sell")`(올림).
   - `delta > 0`(매수): `action="buy"`, 가격은 `_limit_price(price, "buy")`(내림).
   - 0이면 `holds`.
6. **현금 제약**(`:182-194`): `proceeds = Σ 매도 금액`, `budget = cash + proceeds - cash_buffer`, `spend = Σ 매수 금액`. 넘치면 경고를 남기고, 매수 금액이 큰 행부터 `ceil(excess / price)`주씩(행 수량 한도까지) 줄인다. 0주가 된 행은 뺀다.
7. 행마다 `amount`, `after_weight_pct`, `order_preview_args = {"action": "new", "side", "stock": code, "qty", "price", "trde_tp": "0", "dmst_stex_tp": exchange}`(`:196-208`).
8. `plan.orders = sells + buys`, 요약(매도·매수 금액, 예상 잔여 현금, 주문 수), 수수료·세금 미반영 경고(`:209-219`).

부수 효과: 조회만 한다(종목 해석, 포트폴리오 최대 12회, ka10095 1회). 주문 엔드포인트는 부르지 않는다.

## 의존 관계

- 가져오는 것: `math`, `decimal.Decimal`, `portfolio.fetch_portfolio`, `quotes`(`MAX_STOCKS`, `fetch_quotes`), `registry`, `resolve.resolve_stock`, `kiwoom_client.tick_size`(`is_on_tick`, `round_to_tick`, `round_up_to_tick`).
- 가져다 쓰는 곳(grep 확인): `src/kiwoom_client/mcp/intents/__init__.py:22`(등록), `tests/test_mcp_intent_rebalance.py:8`(`Position`, `normalize_weights`, `plan_rebalance`).
- 호가 단위 표의 정본은 `kiwoom_client.tick_size`다(CLAUDE.md에 따르면 krx-quant-core도 이 표를 쓴다).

## 함수·클래스별 상세

### `normalize_weights(raw)` (`:54-84`)
- dict가 아니거나 비면 `ValueError`.
- 값마다 `float(str(v).strip().rstrip("%"))`. 실패, 음수, NaN이면 `ValueError`. `inf`는 통과하지만 합계 검사에서 걸린다.
- 1을 넘는 값이 하나라도 있으면 **모두** 백분율로 본다(`:75`). 예: `{"A": 1, "B": 30}` → A 1%, B 30%.
- `CASH_KEYS`(casefold)는 현금 비중으로 따로 모은다. 종목이 없으면 `ValueError`. 종목과 현금 합이 1을 넘으면(허용 오차 1e-9) `ValueError`.
- 키는 strip한다. 공백만 다른 두 키는 뒤의 값이 이긴다.

### `_limit_price(price, side)` (`:87-91`)
이미 호가 단위면 그대로, 아니면 매수는 `round_to_tick`(내림), 매도는 `round_up_to_tick`(올림)이다. `Decimal(str(price))`로 float 오차를 피한다.

### `_pct(part, whole)` (`:94-95`)
`whole > 0`일 때만 백분율, 아니면 0.0이다.

### `plan_rebalance(...)` (`:98-219`)
위를 참고한다. 순수 함수라 테스트가 직접 부른다.

### `rebalance_plan(...)` (`:222-289`)
위를 참고한다.

### `_bool(value)` (`:292-295`)
문자열은 `"true"`, `"1"`, `"yes"`, `"y"`만 True다. 그 밖은 `bool(value)`.

### `rebalance_tools(_context)` (`:298-349`)
`dmst_stex_tp`를 대문자화하고 `KRX`/`NXT`가 아니면 `ValueError`. 스키마: `targets`(object, 값 number, 필수), `cash_buffer`(number), `sell_unlisted`(boolean), `dmst_stex_tp`(enum). toolset `account`. `read_only_tool`로 만들므로 `readOnlyHint=true`다. 실제로 주문을 보내지 않으니 맞다.

## 동시성·오류 처리

- 상태가 없다. 조회는 순차적이다(종목 해석 → 포트폴리오 → 시세).
- 입력 오류는 모두 `ValueError`다. 종목 해석 오류는 모아서 한 번에 알린다.
- 계획에는 수수료·세금이 빠져 있고, 체결가가 현재가와 다를 수 있다는 경고가 항상 붙는다.

## 리뷰 소견

1. **[Low] `sell_unlisted=true`이고 현재가가 없는 보유 종목이 있으면 `ZeroDivisionError`가 난다** — `src/kiwoom_client/mcp/intents/rebalance.py:153`. 목표에 없는 보유 종목은 시세를 조회하지 않으므로(`:256`은 목표 코드만) 가격이 보유 행의 `cur_prc`뿐이다. 그 값이 없으면 `Position.price = 0.0`(`:265`)이 되는데, `missing` 검사(`:125`)는 **목표** 종목만 보므로 걸러지지 않고, `weight * investable / side_price`가 0으로 나누기가 된다. 조회 도구라 잘못된 주문은 생기지 않고 호출이 영문 오류로 실패한다. `missing`을 `included` 전체로 넓히면 한국어 오류가 된다.
2. **[Low] `cash_buffer`의 비숫자·NaN 입력** — `src/kiwoom_client/mcp/intents/rebalance.py:231`. `"abc"`는 영문 `ValueError`(`could not convert string to float`)가 되고, `"nan"`은 음수 검사를 지나 `round(nan)`(`:136`)에서 `ValueError`가 난다. 모두 실패로 끝나 잘못된 계획은 나오지 않지만, 메시지가 사용자 친화적이지 않다. `math.isfinite` 검사를 더하면 된다.
3. **[Info] 비중 해석이 혼합 입력에서 놀라울 수 있다** — `src/kiwoom_client/mcp/intents/rebalance.py:75`. `{"삼성전자": 1, "SK하이닉스": 30}`은 1%와 30%로 읽힌다. docstring에 명시돼 있다. 응답의 `target_weight_pct`로 확인할 수 있다.
4. **[Info] 계획이 낙관적인 가격을 쓴다** — 매도는 올림, 매수는 내림 지정가(`:174`, `:177`)라 바로 체결되지 않을 수 있다. 현금 제약(`:182-194`)도 이 가격으로 계산한다. 경고 문구(`:216-218`)가 이를 알린다.
5. **[Info] 시세는 KRX 기준, 잔고는 선택한 거래소 기준이다** — `src/kiwoom_client/mcp/intents/rebalance.py:254-256`. `dmst_stex_tp=NXT`여도 ka10095 시세는 거래소 구분이 없다. NXT 가격이 다른 시간대에 쓰면 계획 가격이 어긋날 수 있다.
6. **[Info] 주문 경로와의 경계가 지켜진다** — 이 모듈은 주문 TR을 부르지 않고, `order_preview_args`의 `stock`에 해석된 **코드**를 넣는다(`:203`). 이후 미리보기·확인 토큰·게이트를 모두 거쳐야 하므로 이 도구가 가드를 약하게 만들지 않는다. `tests/test_mcp_live_order_regression.py`가 예시 인자 호출에서 주문 요청이 0건임을 확인한다.

## 관련 테스트

- `tests/test_mcp_intent_rebalance.py` — 비중(`test_fractions_and_percents`, `test_cash_key`, `test_rejects`), 계획(`test_sell_down_and_buy_new_with_whole_shares`, `test_off_tick_prices_round_buy_down_and_sell_up`, `test_holdings_outside_targets_are_left_alone`, `test_sell_unlisted_sells_them`, `test_sell_is_capped_at_sellable_and_buys_are_trimmed_to_cash`, `test_cash_buffer_is_kept`, `test_nothing_to_invest_and_unknown_price`), 도구(`test_tool_plans_without_sending_and_previews_accept_the_args`, `test_unresolvable_target_is_an_error`).
- `tests/test_demo_mock_session.py`, `tests/test_mcp_live_order_regression.py` — 데모와 회귀 경로.
- 빈틈: 가격 없는 비목표 보유 + `sell_unlisted`(소견 1), `cash_buffer` NaN(소견 2)을 다루는 테스트는 찾지 못했다.
