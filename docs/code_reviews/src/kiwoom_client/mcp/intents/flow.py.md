# `src/kiwoom_client/mcp/intents/flow.py` — 코드 리뷰·데이터 흐름 명세

## 역할

`investor_flow` intent 도구를 제공한다. 종목 하나의 일별 투자자별 순매수(개인·외국인·기관과 금융투자·투신·연기금 등 세부)를 돌려준다(`src/kiwoom_client/mcp/intents/flow.py:1-7`). ka10059(종목별투자자기관별요청)를 순매수(`trde_tp=0`)로 부르고, 하루 한 행씩 `days`개까지 연속조회한다. `unit="amount"`는 백만원(`amt_qty_tp=1`), `unit="quantity"`는 주(`amt_qty_tp=2`, `unit_tp=1` 단주)다.

## 공개 인터페이스

| name | kind | signature | returns | raises |
|---|---|---|---|---|
| `SOURCE` | 상수 | `"ka10059 종목별투자자기관별요청 (순매수)"` | — | — |
| `KEY` | 상수 | `"stk_invsr_orgn"` | — | — |
| `UNITS` | 상수 | `{"amount": ("1", "million_krw"), "quantity": ("2", "shares")}` | — | — |
| `INVESTORS` | 상수 | 출력 키 → 필드 id(10개) | — | — |
| `DEFAULT_DAYS` / `MAX_DAYS` | 상수 | `20` / `250` | — | — |
| `summarize_flow` | 함수 | `(rows: list[dict]) -> dict` | 투자자별 합계·순매수일·순매도일(순수) | — |
| `investor_flow` | async 함수 | `(api, stock, *, days=None, unit="amount", end_date=None) -> dict` | `{"stock", "unit", "source", "summary", "rows"}` | `ValueError`, `StockNotFound`/`AmbiguousStock`, 조회 예외 |
| `flow_tools` | 등록 팩토리 | `(_context) -> list[LocalTool]` | 도구 1개 | — |

## 데이터 흐름

`investor_flow(...)` (`src/kiwoom_client/mcp/intents/flow.py:68-95`):

1. `unit`을 소문자·strip하고 `UNITS`에 없으면 `ValueError`(`:71-73`).
2. `want = row_count(days, default=20, maximum=250)`(`:74`).
3. `resolve_stock`(`:75`).
4. 파라미터(`:77-83`): `dt`(`end_date` 또는 오늘 KST), `stk_cd`, `amt_qty_tp`, `trde_tp="0"`(순매수), `unit_tp="1"`.
5. `fetch_rows(api.stock_info.investor_institution_by_stock, "stk_invsr_orgn", params, want)`(`:84-86`).
6. `dt`가 있는 레코드만 `pick(r, _ROW_FIELDS)`로 바꾼다(`:87`). `_ROW_FIELDS`(`:40-45`): `date`(ISO), `close`(방향 부호 제거), `change`(부호 유지), 투자자 10개(부호 유지 `num`).
7. 날짜 오름차순으로 정렬하고 마지막 `want`개(최근)만 남긴다(`:88`).
8. `summarize_flow(rows)`와 함께 `{"stock", "unit", "source", "summary", "rows"}`를 돌려준다(`:89-95`).

`summarize_flow(rows)` (`:51-65`): `days`, `from`/`to`(첫·마지막 행 날짜), 그리고 투자자 그룹마다 숫자 값이 하나라도 있으면 `{"net_total", "buy_days"(>0), "sell_days"(<0)}`.

부수 효과: 이름 해석(첫 회), ka10059 최대 10회.

## 의존 관계

- 가져오는 것: `common`(`date_arg`, `fetch_rows`, `today_kst`), `limits`, `normalize`(`date`, `num`, `pick`, `price`), `registry`, `resolve`(`resolve_stock`, `stock_schema`).
- 가져다 쓰는 곳(grep 확인): `src/kiwoom_client/mcp/intents/__init__.py:16`(등록), `tests/test_mcp_intent_flow.py:10`(`_ROW_FIELDS`, `KEY`, `summarize_flow`).

## 함수·클래스별 상세

### `INVESTORS` (`:27-38`)
`individual`(`ind_invsr`), `foreign`(`frgnr_invsr`), `institution`(`orgn`), `financial_investment`(`fnnc_invt`), `investment_trust`(`invtrt`), `pension`(`penfnd_etc`), `private_fund`(`samo_fund`), `insurance`(`insrnc`), `bank`(`bank`), `other_corporation`(`etc_corp`).

### `summarize_flow(rows)` (`:51-65`)
순수 함수다. `isinstance(..., (int, float))`로 숫자만 센다(`bool`도 `int`의 하위 클래스라 통과하지만, `num`이 bool을 만들지 않으므로 생기지 않는다). 값이 0인 날은 매수일에도 매도일에도 들지 않는다.

### `investor_flow(...)` (`:68-95`)
위를 참고한다. 정렬 키 `r.get("date") or ""`는 ISO 날짜라 문자열 정렬이 곧 시간 정렬이다.

### `flow_tools(_context)` (`:98-138`)
toolset `stock_info`, `stock` 필수. `days`는 `count_schema(20, 250)`에 설명만 "거래일 수"로 바꾼 것, `unit`은 enum, `end_date`는 문자열이다.

## 동시성·오류 처리

상태가 없다. 페이지는 순차로 요청한다. 인자 오류는 `ValueError`, 조회 오류는 그대로 전파된다.

## 리뷰 소견

1. **[Info] `unit_tp="1"`(단주)을 금액 단위에도 보낸다** — `src/kiwoom_client/mcp/intents/flow.py:82`. 모듈 docstring은 수량 단위에서의 의미만 설명한다. 금액 조회에서는 Kiwoom이 이 필드를 무시하는 것으로 보이지만, 저장소 안에서는 확인할 수 없다. 테스트 `test_quantity_unit`이 수량 경로를 고정한다.
2. **[Info] `days`가 거래일 기준이라는 점은 TR 응답 행 수에 의존한다** — 휴장일은 행이 없으므로 "20일"은 20거래일이다. 설명(`"거래일 수"`)과 일치한다.

특이 사항 없음(위 Info 외).

## 관련 테스트

- `tests/test_mcp_intent_flow.py` — `test_fields_exist_in_the_catalog`(필드 id가 카탈로그에 있음), `test_summary_counts_days`, `test_pages_and_orders_rows`(연속조회 헤더, 오름차순 정렬), `test_quantity_unit`, `test_bad_unit`.
- 빈틈: `end_date` 지정, `days` 상한 절단을 직접 고정하는 테스트는 이름으로 확인하지 못했다.
