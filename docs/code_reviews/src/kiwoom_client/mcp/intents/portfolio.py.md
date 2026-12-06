# `src/kiwoom_client/mcp/intents/portfolio.py` — 코드 리뷰·데이터 흐름 명세

## 역할

`get_portfolio` intent 도구를 제공한다. 보유 종목별 수량·평균단가·현재가·평가금액·손익·수익률·비중과 현금·총자산을 한 번에 돌려준다(`src/kiwoom_client/mcp/intents/portfolio.py:1-12`). 서로 다른 TR 세 개를 동시에 조회한다(TR별 rate limiter라 서로 막지 않는다).

- kt00018 계좌평가잔고내역(합산): 보유 종목(연속조회)과 합계
- kt00001 예수금상세현황(추정조회): D+2 추정예수금(현금)과 주문가능금액
- ka00001 계좌번호조회: 계좌번호(마스킹해서 반환)

비중은 여기서 계산한다. `weight_pct`는 총자산(주식 평가 + D+2 현금) 대비, `stock_weight_pct`는 주식 평가 합계 대비다. `fetch_portfolio`는 `rebalance_plan`도 쓴다.

## 공개 인터페이스

| name | kind | signature | returns | raises |
|---|---|---|---|---|
| `HOLDINGS_KEY` | 상수 | `"acnt_evlt_remn_indv_tot"` | — | — |
| `SOURCES` | 상수 | TR 출처 라벨 3개 | — | — |
| `MAX_HOLDING_PAGES` | 상수 | `10` | — | — |
| `HOLDING_FIELDS` / `TOTAL_FIELDS` / `CASH_FIELDS` | 상수 | 출력 키 → (필드, 변환기) | — | — |
| `build_portfolio` | 함수 | `(balance, holdings, deposit, account_no=None) -> dict` | 포트폴리오(순수) | — |
| `fetch_portfolio` | async 함수 | `(api, exchange: str = "KRX") -> dict` | 포트폴리오 | 조회 예외 |
| `portfolio_tools` | 등록 팩토리 | `(_context) -> list[LocalTool]` | 도구 1개 | — |

## 데이터 흐름

### `fetch_portfolio(api, exchange)` (`src/kiwoom_client/mcp/intents/portfolio.py:103-118`)
1. `asyncio.gather`로 세 조회를 동시에 시작한다(`:113-117`).
   - `balance()`: `fetch_rows(api.account.evaluation_balance_detail, HOLDINGS_KEY, {"qry_tp": "1", "dmst_stex_tp": exchange}, want=10**9, max_pages=10)`. 사실상 "모든 페이지, 최대 10".
   - `api.account.deposit_detail(qry_tp="3")`
   - `api.account.account_number_inquiry()`
2. `build_portfolio(first_page, holdings, deposit, account.get("acctNo"))`(`:118`).

### `build_portfolio(balance, holdings, deposit, account_no)` (`:70-100`)
1. 보유 행을 `pick(record, HOLDING_FIELDS)`로 바꾸고, 코드가 있고 수량이 0보다 큰 행만 남긴다(`:77-78`).
2. `totals = pick(balance, TOTAL_FIELDS)`, `cash = pick(deposit, CASH_FIELDS)`(`:79-80`).
3. `stock_value = Σ row.value`(행 합계, `:81`). Kiwoom 합계 `tot_evlt_amt`가 없을 때만 `totals.stock_value`에 이 값을 넣는다(`:82-83`).
4. `total_assets = stock_value + (cash_d2 or 0)`(`:84-85`). **행 합계 기준**이다.
5. 행마다 `weight_pct = value / total_assets`, `stock_weight_pct = value / stock_value`(`_share`, 분모 ≤ 0이면 `None`, `:86-88`).
6. 평가금액 내림차순으로 정렬한다(`:89`).
7. `totals`에 현금 필드, `total_assets`, `cash_weight_pct`를 더한다(`:90-92`).
8. 출력: `{"account": mask_account(account_no), "sources", "unit": "krw", "totals", "holdings_count", "holdings"}`(`:93-100`).

부수 효과: 조회 TR 최대 12회(kt00018 ≤ 10, kt00001 1, ka00001 1).

## 의존 관계

- 가져오는 것: `asyncio`, `common.fetch_rows`, `normalize`(`mask_account`, `num`, `pct`, `pick`, `price`, `stock_code`, `text`), `registry`.
- 가져다 쓰는 곳(grep 확인):
  - `src/kiwoom_client/mcp/intents/rebalance.py:20` — `fetch_portfolio`
  - `src/kiwoom_client/mcp/intents/__init__.py:20`(등록)
  - `tests/test_mcp_intent_portfolio.py:10`, `tests/test_mcp_intent_rebalance.py:7`(`HOLDINGS_KEY`)

## 함수·클래스별 상세

### `HOLDING_FIELDS` (`:35-46`)
`code`(접두 제거), `name`, `qty`(`rmnd_qty`), `sellable_qty`(`trde_able_qty`), `avg_price`(`pur_pric`), `price`(`cur_prc`), `purchase_amount`, `value`(`evlt_amt`), `pnl`(`evltv_prft`), `return_pct`(`prft_rt`). 수량은 `num`(부호 유지)이다.

### `TOTAL_FIELDS` (`:48-55`), `CASH_FIELDS` (`:57-61`)
합계: 매입·평가·손익·수익률·추정예탁자산·대출금. 현금: `cash_d2`(`d2_entra`), `deposit`(`entr`), `orderable_cash`(`ord_alow_amt`).

### `_share(part, whole)` (`:64-67`)
둘 다 숫자이고 `whole > 0`일 때만 소수 둘째 자리 백분율이다.

### `build_portfolio(...)` (`:70-100`)
순수 함수다. 위를 참고한다.

### `fetch_portfolio(...)` (`:103-118`)
`account`가 `None`이면 `{}`로 대체한다. 응답에 `acctNo`가 없으면 `account`는 `None`이다.

### `portfolio_tools(_context)` (`:121-146`)
`dmst_stex_tp`를 대문자화하고 `KRX`/`NXT`가 아니면 `ValueError`. toolset `account`.

## 동시성·오류 처리

- `asyncio.gather`는 `return_exceptions` 없이 쓴다. 하나가 실패하면 첫 예외가 전파되고, 나머지 코루틴은 취소되지 않고 끝까지 돈다(결과는 버린다). 조회라 부작용은 없다.
- 계좌번호는 이 모듈에서 한 번(`mask_account`), 서버 응답 공통 처리에서 또 한 번 가려진다.

## 리뷰 소견

1. **[Low] `totals.stock_value`와 `total_assets`의 기준이 다를 수 있다** — `src/kiwoom_client/mcp/intents/portfolio.py:81-85`. `totals.stock_value`는 Kiwoom 합계(`tot_evlt_amt`)를 우선하는데, `total_assets`와 모든 비중은 행 합계로 계산한다. 잔고가 10페이지를 넘어 잘리거나 수량 0 행이 빠지면 두 값이 어긋나 응답 안에서 숫자가 맞지 않는다. 잘린 경우를 응답에 표시하거나(`common.fetch_rows` 소견), 한 기준으로 통일하는 편이 낫다.
2. **[Info] 현금은 D+2 추정예수금 기준이다** — `src/kiwoom_client/mcp/intents/portfolio.py:84-85`. 미수가 있으면 `cash_d2`가 음수가 되어 `total_assets`가 주식 평가보다 작아질 수 있다. `_share`는 분모가 양수일 때만 계산하므로 오류는 없다.
3. **[Info] `mask_account`가 두 곳에 있다** — `src/kiwoom_client/mcp/intents/portfolio.py:20`은 `intents.normalize.mask_account`를 쓴다. 정본은 `src/kiwoom_client/mcp/masking.py`다(normalize 문서 소견 2).

## 관련 테스트

- `tests/test_mcp_intent_portfolio.py` — `test_fields_exist_in_the_catalog`, `test_build_portfolio_weights`, `test_get_portfolio_masks_account_and_pages`(연속조회와 마스킹), `test_bad_exchange`.
- `tests/test_mcp_intent_rebalance.py`, `tests/test_demo_mock_session.py`, `tests/test_mcp_demo.py` — 리밸런싱과 데모 경로에서 간접 사용.
- 빈틈: 10페이지 상한 도달, `gather` 중 하나가 실패하는 경우를 다루는 테스트는 찾지 못했다.
