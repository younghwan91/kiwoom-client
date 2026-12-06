# `src/kiwoom_client/spec/responses.py` — 코드 리뷰·데이터 흐름 명세

## 역할

자주 쓰는 TR 의 응답 모양을 `TypedDict` 로 적어 둔 타입 전용 모듈이다. 엔드포인트 메서드의 반환 타입은 그대로 `dict[str, Any]` 이고(응답에 필드가 빠지거나 더해질 수 있으므로), 필요한 곳에서만 `typing.cast` 로 좁혀 IDE 자동완성과 mypy 검사를 받는다(`src/kiwoom_client/spec/responses.py:1-17`).

**자동 생성 파일**이다 — `scripts/build_response_types.py` 가 TR 카탈로그(`catalog.json`)로 만든다. 손으로 고치지 않는다(3행). 모든 키는 선택(`total=False`)이고 값은 키움이 보내는 그대로 문자열이며, `return_code` 만 `int` 다. 키 이름이 숫자로 시작하는 필드(`250hgst`, `20stk_ord_alow_amt` 등)가 있는 TR 은 함수형 `TypedDict(...)` 문법을 쓴다(15-16행).

호출자: 사용자 코드(`cast` 대상). 패키지 안에서 런타임에 import 하는 곳은 없다(Grep: docstring 예제만 걸림).

## 공개 인터페이스

`__all__`(721-739행)의 17개 타입. 모두 `total=False`.

| name | 문법 | TR | 메서드 | 정의 행 |
|------|------|----|--------|--------|
| `BasicStockInfoResponse` | 함수형 | ka10001 주식기본정보요청 | `api.stock_info.basic_stock_info()` | 24-76 |
| `StockQuoteResponse` | 클래스 | ka10004 주식호가요청 | `api.market.stock_quote()` | 79-223 |
| `StockMinuteChartItem` | 클래스 | ka10080 `stk_min_pole_chart_qry` 한 줄 | — | 226-244 |
| `StockMinuteChartResponse` | 클래스 | ka10080 주식분봉차트조회요청 | `api.chart.stock_minute_chart()` | 247-257 |
| `StockDailyChartItem` | 클래스 | ka10081 `stk_dt_pole_chart_qry` 한 줄 | — | 260-282 |
| `StockDailyChartResponse` | 클래스 | ka10081 주식일봉차트조회요청 | `api.chart.stock_daily_chart()` | 285-295 |
| `TopVolumeTodayItem` | 클래스 | ka10030 `tdy_trde_qty_upper` 한 줄 | — | 298-344 |
| `TopVolumeTodayResponse` | 클래스 | ka10030 당일거래량상위요청 | `api.ranking.top_volume_today()` | 347-355 |
| `DepositDetailItem` | 클래스 | kt00001 `stk_entr_prst` 한 줄 | — | 358-388 |
| `DepositDetailResponse` | 함수형 | kt00001 예수금상세현황요청 | `api.account.deposit_detail()` | 391-469 |
| `AccountEvaluationItem` | 클래스 | kt00004 `stk_acnt_evlt_prst` 한 줄 | — | 472-504 |
| `AccountEvaluationResponse` | 클래스 | kt00004 계좌평가현황요청 | `api.account.account_evaluation()` | 507-551 |
| `EvaluationBalanceDetailItem` | 클래스 | kt00018 `acnt_evlt_remn_indv_tot` 한 줄 | — | 554-602 |
| `EvaluationBalanceDetailResponse` | 클래스 | kt00018 계좌평가잔고내역요청 | `api.account.evaluation_balance_detail()` | 605-629 |
| `UnfilledOrdersItem` | 클래스 | ka10075 `oso` 한 줄 | — | 632-694 |
| `UnfilledOrdersResponse` | 클래스 | ka10075 미체결요청 | `api.account.unfilled_orders()` | 697-705 |
| `BuyOrderResponse` | 클래스 | kt10000 주식 매수주문 | `api.order.buy_order()` | 708-718 |

각 응답 타입은 `return_code: int`, `return_msg: str` 과 TR 의 최상위 응답 필드(`str`), 그리고 리스트 필드(`list[...Item]`)를 갖는다. 필드마다 한글 이름이 클래스형은 속성 docstring, 함수형은 줄 끝 주석으로 붙어 있다.

## 데이터 흐름

런타임 동작이 없다. import 시 `TypedDict` 클래스 17개가 만들어질 뿐이다(`from __future__ import annotations` 라 클래스형 annotation 은 문자열로 남는다). 네트워크·파일·환경변수·로깅·시간 의존 없음.

사용 흐름:

```
resp = cast(StockDailyChartResponse, api.chart.stock_daily_chart(stk_cd="005930"))
for bar in resp.get("stk_dt_pole_chart_qry", []):
    bar["cur_prc"]   # str — 숫자는 kiwoom_client.to_number() 로
```

`cast` 는 런타임 검사를 하지 않는다. 실제 응답이 다르면(필드 누락·추가) 정적 타입과 런타임 값이 어긋날 수 있고, 그것이 `total=False` 와 `.get()` 사용 권고의 이유다.

## 의존 관계

- import: `typing.TypedDict` 뿐.
- 이 모듈을 import 하는 패키지 모듈: 없다(Grep 확인 — `src/kiwoom_client/spec/responses.py` 자신의 docstring 예제만 걸린다).
- 생성 의존: `scripts/build_response_types.py` ← `src/kiwoom_client/spec/catalog.json`.

## 함수·클래스별 상세

함수가 없다. 타입별 내용은 위 표와 같고, 필드 목록은 카탈로그의 응답 필드를 그대로 옮긴 것이다. 눈여겨볼 점:

- `BasicStockInfoResponse`(24-76행): `250hgst`, `250lwst`, `250hgst_pric_dt` 등 숫자로 시작하는 키 때문에 함수형 문법.
- `DepositDetailResponse`(391-469행): `20stk_ord_alow_amt`, `30stk_...`, `40stk_...`, `100stk_...`, `50stk_...`, `60stk_...` 때문에 함수형 문법. 리스트 필드 `stk_entr_prst: list[DepositDetailItem]`.
- `StockQuoteResponse`(79-223행): 매도·매수 1-10차선 호가·잔량·잔량대비, 총잔량, 시간외 잔량.
- `UnfilledOrdersItem`(632-694행)에는 `acnt_no`(계좌번호) 필드가 있다 — 타입 정의일 뿐 값은 없다.

## 동시성·오류 처리

해당 없음.

## 리뷰 소견

- [Info] `src/kiwoom_client/spec/responses.py:1-17` — `BaseClient.request` 는 모든 응답에 `cont-yn`/`next-key` 를 넣는데(`src/kiwoom_client/base.py:399-402`) 이 TypedDict 들에는 없다. `total=False` 이고 `cast` 기반이라 타입 오류는 나지 않지만, 정적 타입만 보고는 이 두 키를 알 수 없다. 하이픈이 든 키라 함수형 문법으로만 넣을 수 있다.
- [Info] 자동 생성 파일이라 손수정이 금지돼 있고, `tests/test_response_types.py` 의 `test_responses_module_is_up_to_date` 가 생성기 출력과 이 파일이 같은지 확인한다. 카탈로그만 바꾸고 재생성을 잊으면 테스트가 잡는다.

그 밖에는 특이 사항 없음. 필드 목록이 실서버 응답과 맞는지는 카탈로그(공식 명세) 수준의 정확성에 달려 있고 이 리뷰에서 실응답과 대조하지 않았다.

## 관련 테스트

- `tests/test_response_types.py` — 모듈이 생성기 출력과 같음(최신), 선택한 TR 마다 응답 타입 존재, 리스트 필드가 항목 타입을 가리킴, 식별자가 아닌 키는 함수형 문법, mypy 가 타입을 읽음.
- 공백: 실응답(목·데모)을 `cast` 한 결과의 키가 TypedDict 와 맞는지 대조하는 테스트는 확인하지 못했다.
