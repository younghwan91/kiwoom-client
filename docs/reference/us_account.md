---
seo_title: "키움 REST API 미국주식 계좌 TR 요청·응답 필드 — api.us.account"
description: "키움증권 REST API 미국주식 계좌 TR 28개(usa21670·usa21680·usa21690 등)의 요청·응답 필드 ID·한글명·필수·길이·설명과 kiwoom-client 파이썬 호출 예."
---

<!-- 자동 생성 파일 — 손으로 고치지 마세요. `python scripts/gen_docs.py` 가 TR 카탈로그(kiwoom_client.spec)로 다시 만듭니다. -->

# `api.us.account` — 미국주식 계좌 (US Account)

요청·응답 필드는 키움 공식 REST API 명세에서 만든 TR 카탈로그([출처·라이선스](https://github.com/younghwan91/kiwoom-client/blob/main/src/kiwoom_client/spec/SOURCE.md), Apache-2.0)에서 옮긴 필드 ID·한글명·필수·길이·설명입니다. 뜻이 애매하면 [키움 REST API 포털](https://openapi.kiwoom.com)이 기준입니다(자주 쓰는 코드값은 `kiwoom_client.codes`). 값은 모두 문자열로 넘깁니다.

공통 헤더(`api-id`·`cont-yn`·`next-key`·`authorization`)는 라이브러리가 채웁니다 — 연속조회는 메서드의 `cont_yn`·`next_key` 인자나 `request_all()` 을 쓰세요.

> 미국주식(`api.us.*`)은 **실서버 미검증**입니다 (not yet verified against the live server). MCP 서버는 미국주식 엔드포인트를 도구로 내놓지 않습니다.

| api_id | 메서드 | 이름 |
|---|---|---|
| [`usa21670`](#usa21670) | `daily_account_return()` | 미국주식 일별계좌수익률현황 |
| [`usa21680`](#usa21680) | `monthly_account_return()` | 미국주식 월별계좌수익률현황 |
| [`usa21690`](#usa21690) | `yearly_account_return()` | 미국주식 연도별계좌수익률현황 |
| [`usa21730`](#usa21730) | `daily_stock_return()` | 미국주식 일별종목수익률현황 |
| [`usa21731`](#usa21731) | `monthly_stock_return()` | 미국주식 월별종목수익률현황 |
| [`usa21732`](#usa21732) | `yearly_stock_return()` | 미국주식 연도별종목수익률현황 |
| [`ust21050`](#ust21050) | `unfilled_orders()` | 미국주식 원장 미체결 |
| [`ust21070`](#ust21070) | `ledger_balance()` | 미국주식 원장잔고확인 |
| [`ust21100`](#ust21100) | `transaction_history()` | 미국주식 거래내역 |
| [`ust21110`](#ust21110) | `overseas_deposit()` | 해외주식 예수금 |
| [`ust21111`](#ust21111) | `krw_withdrawable_amount()` | 원화출금가능 금액 조회(원화대용 포함) |
| [`ust21120`](#ust21120) | `deposit_valuation_by_currency()` | 통화별 예수금 및 증권 평가금현황 |
| [`ust21121`](#ust21121) | `ledger_valuation()` | 해외증권 원장 평가금액현황 |
| [`ust21131`](#ust21131) | `valuation_on_date()` | 해외증권 특정일 평가금액 |
| [`ust21132`](#ust21132) | `deposit_valuation_by_currency_on_date()` | 특정일 통화별 예수금 및 증권 평가금 |
| [`ust21150`](#ust21150) | `daily_order_executions()` | 미국주식 일별 주문체결내역 |
| [`ust21160`](#ust21160) | `deposit_detail()` | 미국주식 예수금 상세 |
| [`ust21170`](#ust21170) | `today_realized_pnl_by_stock()` | 미국주식 당일 종목별 실현손익 |
| [`ust21180`](#ust21180) | `orders_by_period()` | 미국주식 기간별 주문내역 |
| [`ust21510`](#ust21510) | `today_order_executions()` | 미국주식 당일 주문체결 확인 |
| [`ust21530`](#ust21530) | `realized_pnl()` | 미국주식 실현손익 |
| [`ust21610`](#ust21610) | `today_trades()` | 미국주식 당일매매 |
| [`ust21620`](#ust21620) | `today_trades_summary()` | 미국주식 당일매매정리 |
| [`ust21630`](#ust21630) | `today_realized_pnl()` | 미국주식 당일 실현손익 |
| [`ust21640`](#ust21640) | `daily_realized_pnl_by_stock()` | 미국주식 일별 종목별 실현손익 |
| [`ust21650`](#ust21650) | `period_return()` | 미국주식 기간별 수익률 현황 |
| [`ust21660`](#ust21660) | `daily_realized_pnl()` | 미국주식 일별 실현손익 |
| [`ust21661`](#ust21661) | `monthly_realized_pnl()` | 미국주식 월별 실현손익 |

<a id="usa21670"></a>

## `usa21670` · `daily_account_return()` — 미국주식 일별계좌수익률현황

미국주식 일별계좌수익률현황 (US Daily Account Return) · `POST /api/us/acnt`

```python
api.us.account.daily_account_return(to=..., **{"from": ...})
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `from` | from 일자 | Y |  | YYYYMMDD |
| `to` | to 일자 | Y |  | YYYYMMDD |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].base_dt` | 기준일 |  |   |
| `result_list[].stk_evlta` | 주식평가금 |  |   |
| `result_list[].pl_amt` | 손익금액 |  |   |
| `result_list[].dvid_amt` | 배당금액 |  |   |
| `result_list[].cmsn_tax` | 수수료+세금 |  |   |
| `result_list[].acum_pl_amt` | 누적손익 |  |   |
| `result_list[].pymn_amt` | 출금금액 |  |   |
| `result_list[].dast` | 예탁자산 |  |   |
| `result_list[].dly_amt` | 연체금액 |  |   |
| `result_list[].sell_amt` | 매도금액 |  |   |
| `result_list[].buy_amt` | 매수금액 |  |   |
| `result_list[].prft_rt` | 수익률 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].frgn_stk_outq_amt` | 출고금액 |  |   |
| `result_list[].frgn_stk_inq_amt` | 입고금액 |  |   |
| `result_list[].ina_amt` | 입금금액 |  |   |
| `result_list[].exrt` | 환율 |  |   |

<a id="usa21680"></a>

## `usa21680` · `monthly_account_return()` — 미국주식 월별계좌수익률현황

미국주식 월별계좌수익률현황 (US Monthly Account Return) · `POST /api/us/acnt`

```python
api.us.account.monthly_account_return(to=..., **{"from": ...})
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `from` | from 년월 | Y |  | YYYYMM |
| `to` | to 년월 | Y |  | YYYYMM |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].base_dt` | 기준일 |  |   |
| `result_list[].stk_evlta` | 주식평가금 |  |   |
| `result_list[].pl_amt` | 손익금액 |  |   |
| `result_list[].dvid_amt` | 배당금액 |  |   |
| `result_list[].cmsn_tax` | 수수료+세금 |  |   |
| `result_list[].acum_pl_amt` | 누적손익 |  |   |
| `result_list[].pymn_amt` | 출금금액 |  |   |
| `result_list[].dast` | 예탁자산 |  |   |
| `result_list[].dly_amt` | 연체금액 |  |   |
| `result_list[].sell_amt` | 매도금액 |  |   |
| `result_list[].buy_amt` | 매수금액 |  |   |
| `result_list[].prft_rt` | 수익률 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].frgn_stk_outq_amt` | 출고금액 |  |   |
| `result_list[].frgn_stk_inq_amt` | 입고금액 |  |   |
| `result_list[].ina_amt` | 입금금액 |  |   |
| `result_list[].exrt` | 환율 |  |   |

<a id="usa21690"></a>

## `usa21690` · `yearly_account_return()` — 미국주식 연도별계좌수익률현황

미국주식 연도별계좌수익률현황 (US Yearly Account Return) · `POST /api/us/acnt`

```python
api.us.account.yearly_account_return(to=..., **{"from": ...})
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `from` | from 년도 | Y |  | YYYY |
| `to` | to 년도 | Y |  | YYYY |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].base_dt` | 기준일 |  |   |
| `result_list[].stk_evlta` | 주식평가금 |  |   |
| `result_list[].pl_amt` | 손익금액 |  |   |
| `result_list[].dvid_amt` | 배당금액 |  |   |
| `result_list[].cmsn_tax` | 수수료+세금 |  |   |
| `result_list[].acum_pl_amt` | 누적손익 |  |   |
| `result_list[].pymn_amt` | 출금금액 |  |   |
| `result_list[].dast` | 예탁자산 |  |   |
| `result_list[].dly_amt` | 연체금액 |  |   |
| `result_list[].sell_amt` | 매도금액 |  |   |
| `result_list[].buy_amt` | 매수금액 |  |   |
| `result_list[].prft_rt` | 수익률 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].frgn_stk_outq_amt` | 출고금액 |  |   |
| `result_list[].frgn_stk_inq_amt` | 입고금액 |  |   |
| `result_list[].ina_amt` | 입금금액 |  |   |
| `result_list[].exrt` | 환율 |  |   |

<a id="usa21730"></a>

## `usa21730` · `daily_stock_return()` — 미국주식 일별종목수익률현황

미국주식 일별종목수익률현황 (US Daily Return by Stock) · `POST /api/us/acnt`

```python
api.us.account.daily_stock_return(to=..., stk_cd=..., **{"from": ...})
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `from` | from 일자 | Y |  | YYYYMMDD |
| `to` | to 일자 | Y |  | YYYYMMDD |
| `stex_tp` | 거래소구분 |  |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `stk_cd` | 종목코드 | Y |  |   |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].stk_cd` | 종목코드 |  |   |
| `result_list[].stk_nm` | 종목명 |  |   |
| `result_list[].frst_base_dt` | 최초기준일 |  |   |
| `result_list[].last_base_dt` | 최종기준일 |  |   |
| `result_list[].pl_amt` | 매매수익 |  |   |
| `result_list[].prft_rt` | 수익률 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].frst_stk_evlta` | 최초주식평가금 |  |   |
| `result_list[].last_stk_evlta` | 최종주식평가금 |  |   |
| `result_list[].frst_qty` | 최초수량 |  |   |
| `result_list[].last_qty` | 최종수량 |  |   |
| `result_list[].buy_qty` | 매수수량 |  | 단위: 1주 |
| `result_list[].sell_qty` | 매도수량 |  | 단위: 1주 |
| `result_list[].buy_amt` | 매수금 |  | 단위: 1주 |
| `result_list[].sell_amt` | 매도금 |  | 단위: 1주 |
| `result_list[].frgn_stk_inq_amt` | 입고평가금 |  |   |
| `result_list[].frgn_stk_outq_amt` | 출고평가금 |  |   |
| `result_list[].cmsn_tax` | 수수료+세금 |  |   |
| `result_list[].dvid_amt` | 배당금 |  |   |
| `result_list[].crnc_code` | 통화코드 |  |   |

<a id="usa21731"></a>

## `usa21731` · `monthly_stock_return()` — 미국주식 월별종목수익률현황

미국주식 월별종목수익률현황 (US Monthly Return by Stock) · `POST /api/us/acnt`

```python
api.us.account.monthly_stock_return(to=..., stk_cd=..., **{"from": ...})
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `from` | from 년월 | Y |  | YYYYMM |
| `to` | to 년월 | Y |  | YYYYMM |
| `stex_tp` | 거래소구분 |  |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `stk_cd` | 종목코드 | Y |  |   |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].stk_cd` | 종목코드 |  |   |
| `result_list[].stk_nm` | 종목명 |  |   |
| `result_list[].frst_base_dt` | 최초기준일 |  |   |
| `result_list[].last_base_dt` | 최종기준일 |  |   |
| `result_list[].pl_amt` | 매매수익 |  |   |
| `result_list[].prft_rt` | 수익률 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].frst_stk_evlta` | 최초주식평가금 |  |   |
| `result_list[].last_stk_evlta` | 최종주식평가금 |  |   |
| `result_list[].frst_qty` | 최초수량 |  |   |
| `result_list[].last_qty` | 최종수량 |  |   |
| `result_list[].buy_qty` | 매수수량 |  | 단위: 1주 |
| `result_list[].sell_qty` | 매도수량 |  | 단위: 1주 |
| `result_list[].buy_amt` | 매수금 |  | 단위: 1주 |
| `result_list[].sell_amt` | 매도금 |  | 단위: 1주 |
| `result_list[].frgn_stk_inq_amt` | 입고평가금 |  |   |
| `result_list[].frgn_stk_outq_amt` | 출고평가금 |  |   |
| `result_list[].cmsn_tax` | 수수료+세금 |  |   |
| `result_list[].dvid_amt` | 배당금 |  |   |
| `result_list[].crnc_code` | 통화코드 |  |   |

<a id="usa21732"></a>

## `usa21732` · `yearly_stock_return()` — 미국주식 연도별종목수익률현황

미국주식 연도별종목수익률현황 (US Yearly Return by Stock) · `POST /api/us/acnt`

```python
api.us.account.yearly_stock_return(to=..., stk_cd=..., **{"from": ...})
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `from` | from 년도 | Y |  | YYYY |
| `to` | to 년도 | Y |  | YYYY |
| `stex_tp` | 거래소구분 |  |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `stk_cd` | 종목코드 | Y |  |   |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].stk_cd` | 종목코드 |  |   |
| `result_list[].stk_nm` | 종목명 |  |   |
| `result_list[].frst_base_dt` | 최초기준일 |  |   |
| `result_list[].last_base_dt` | 최종기준일 |  |   |
| `result_list[].pl_amt` | 매매수익 |  |   |
| `result_list[].prft_rt` | 수익률 |  |   |
| `result_list[].frst_stk_evlta` | 최초주식평가금 |  |   |
| `result_list[].last_stk_evlta` | 최종주식평가금 |  |   |
| `result_list[].frst_qty` | 최초수량 |  |   |
| `result_list[].last_qty` | 최종수량 |  |   |
| `result_list[].buy_qty` | 매수수량 |  | 단위: 1주 |
| `result_list[].sell_qty` | 매도수량 |  | 단위: 1주 |
| `result_list[].buy_amt` | 매수금 |  | 단위: 1주 |
| `result_list[].sell_amt` | 매도금 |  | 단위: 1주 |
| `result_list[].frgn_stk_inq_amt` | 입고평가금 |  |   |
| `result_list[].frgn_stk_outq_amt` | 출고평가금 |  |   |
| `result_list[].cmsn_tax` | 수수료+세금 |  |   |
| `result_list[].dvid_amt` | 배당금 |  |   |
| `result_list[].crnc_code` | 통화코드 |  |   |

<a id="ust21050"></a>

## `ust21050` · `unfilled_orders()` — 미국주식 원장 미체결

미국주식 원장 미체결 (US Ledger Unfilled Orders) · `POST /api/us/acnt`

```python
api.us.account.unfilled_orders()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `ord_dt` | 주문일자 |  | 8 | 미입력시 오늘 날짜로 조회 |
| `slby_tp` | 매도매수구분 |  | 1 | 0:전체(기본값),1:매도,2:매수 |
| `stex_tp` | 거래소구분 |  | 2 | 미입력시 전체, ND:NASDAQ,NY:NYSE,NA:AMEX |
| `stk_cd` | 종목코드 |  | 12 | 미입력시 전체 |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].ord_cntr_tp` | 주문종류 | 2 | 10:원주문,11:정정주문,12:취소주문 |
| `result_list[].ord_no` | 주문번호 | 9 |   |
| `result_list[].orig_ord_no` | 원주문번호 | 9 | 원 주문이 없는 경우 '000000000'으로 출력 |
| `result_list[].stex_nm` | 거래소명 | 30 |   |
| `result_list[].crnc_code` | 통화코드 | 3 | USD |
| `result_list[].stk_cd` | 종목코드 | 12 |   |
| `result_list[].frgn_stk_nm` | 종목명 | 50 |   |
| `result_list[].frgn_trde_tp` | 매매구분 | 2 | 00:지정가,03:시장가,11:Enhanced Limit Order,12:Special Limit Order,30:Limit On Close,33:Market On Close,34:Stop Limit,35:Stop Market,36:VWAP,37:TWAP |
| `result_list[].frgn_trde_nm` | 매매구분명 | 40 | 00:지정가,03:시장가,11:Enhanced Limit Order,12:Special Limit Order,30:Limit On Close,33:Market On Close,34:Stop Limit,35:Stop Market,36:VWAP,37:TWAP |
| `result_list[].slby_tp` | 매도매수구분 | 1 | 1:매도,2:매수 |
| `result_list[].slby_tp_nm` | 매도매수구분명 | 20 | 1:매도,2:매수 |
| `result_list[].ord_qty` | 주문수량 | 12 | 단위: 1주, 좌측 0-padding 처리된 12자리 숫자 |
| `result_list[].ord_uv` | 주문단가 | 12 | 단위: USD, 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].stop_pric` | STOP가격 | 12 | 단위: USD, 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].cntr_qty` | 체결수량 | 12 | 단위: 1주, 좌측 0-padding 처리된 12자리 숫자 |
| `result_list[].cntr_uv` | 체결단가 | 12 | 단위: USD, 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].mdfy_qty` | 정정수량 | 12 | 단위: 1주, 좌측 0-padding 처리된 12자리 숫자 |
| `result_list[].mdfy_uv` | 정정단가 | 12 | 단위: USD, 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].cncl_qty` | 취소수량 | 12 | 단위: 1주, 좌측 0-padding 처리된 12자리 숫자 |
| `result_list[].ord_remnq` | 주문잔량 | 12 | 단위: 1주, 좌측 0-padding 처리된 12자리 숫자 |
| `result_list[].ord_time` | 주문시간 | 8 | HH:mm:ss |
| `result_list[].ord_resp_time` | 주문응답시간 | 8 | HH:mm:ss |
| `result_list[].ord_stat` | 주문상태명 | 25 |   |
| `result_list[].rsrv_tp` | 예약주문구분 | 12 | 0:일반,1:예약 |
| `result_list[].natn_nm` | 국가명 | 40 |   |

<a id="ust21070"></a>

## `ust21070` · `ledger_balance()` — 미국주식 원장잔고확인

미국주식 원장잔고확인 (US Ledger Balance) · `POST /api/us/acnt`

```python
api.us.account.ledger_balance()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `stex_tp` | 거래소구분 |  | 2 | ND:NASDAQ,NY:NYSE,NA:AMEX |
| `stk_cd` | 종목코드 |  | 12 | 미입력시 전체 |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `crnc_code` | 통화코드 | 3 | USD |
| `tot_evlt_amt` | 총평가금액 | 15 |   |
| `tot_prch_amt` | 총매입금액 | 15 |   |
| `tot_pl_amt` | 총손익금액 | 15 |   |
| `tot_pl_rt` | 총수익율 | 8 |   |
| `tdy_book_amt` | 당일실현손익매입금액 | 15 |   |
| `tdy_pl_amt` | 당일실현손익 | 15 |   |
| `tdy_pl_rt` | 당일실현손익율(%) | 8 |   |
| `tot_evlt_amt_krw` | 총평가금액(원) | 15 |   |
| `tot_prch_amt_krw` | 총매입금액(원) | 15 |   |
| `tot_pl_amt_krw` | 총손익금액(원) | 15 |   |
| `tdy_book_amt_krw` | 당일실현손익매입금액(원) | 15 |   |
| `tdy_pl_amt_krw` | 당일실현손익(원) | 15 |   |
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].stex_nm` | 거래소명 | 30 |   |
| `result_list[].crnc_code` | 통화코드 | 3 |   |
| `result_list[].stk_cd` | 종목코드 | 12 |   |
| `result_list[].frgn_stk_nm` | 종목명 | 50 |   |
| `result_list[].qty` | 결제기준수량 | 12 |   |
| `result_list[].poss_qty` | 보유수량 | 12 |   |
| `result_list[].sell_alowq` | 매도가능수량 | 12 |   |
| `result_list[].pred_cntr_sellq` | 전일매도수량 | 12 |   |
| `result_list[].pred_cntr_buyq` | 전일매수수량 | 12 |   |
| `result_list[].tdy_cntr_sellq` | 금일매도수량 | 12 |   |
| `result_list[].tdy_cntr_buyq` | 금일매수수량 | 12 |   |
| `result_list[].frgn_stk_book_uv` | 매입단가 | 12 |   |
| `result_list[].now_pric` | 현재가 | 12 |   |
| `result_list[].evlt_amt` | 평가금액 | 12 |   |
| `result_list[].pl_amt` | 손익금액 | 12 |   |
| `result_list[].pl_rt` | 손익율(%) | 8 |   |
| `result_list[].evlt_amt_krw` | 평가금액(원) | 12 |   |
| `result_list[].pl_amt_krw` | 손익금액(원) | 12 |   |
| `result_list[].natn_nm` | 국가명 | 40 |   |
| `result_list[].exch_rate` | 환율 | 12 |   |
| `result_list[].frgn_stk_book_uv_krw` | 매입단가(원) | 12 |   |
| `result_list[].now_pric_krw` | 현재가(원) | 12 |   |
| `result_list[].frgn_stk_book_amt` | 매입금액 | 12 |   |
| `result_list[].frgn_stk_book_amt_krw` | 매입금액(원) | 12 |   |

<a id="ust21100"></a>

## `ust21100` · `transaction_history()` — 미국주식 거래내역

미국주식 거래내역 (US Transaction History) · `POST /api/us/acnt`

```python
api.us.account.transaction_history()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `strt_dt` | 시작일자 |  | 8 | YYYYMMDD |
| `end_dt` | 종료일자 |  | 8 | YYYYMMDD |
| `tp` | 구분 |  | 1 | 0:전체,1:입출금,2:입출고,3:매매,4:매수,5:매도,F:환전, M:입출금+환전(매체전용), G:환전매수, H:환전매도, I:환전정산입금, J:환전정산출금, 6:입금, 7:출금 8:배당금입금 K:환전+환전정산입출금 |
| `stex_tp` | 거래소구분 |  | 2 | ND:NASDAQ,NY:NYSE,NA:AMEX |
| `stk_cd` | 종목코드 |  | 12 |   |
| `krw_repl_skip_yn` | 원화대용입출금제외여부 |  | 1 | Y:제외,N:비제외 |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `acnt_print` | 계좌번호 | 62 | 계좌번호 출력용 |
| `sell_sum` | 매도합계 | 15 |   |
| `buy_sum` | 매수합계 | 15 |   |
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].deal_dt` | 거래일자 | 8 |   |
| `result_list[].deal_kind_nm` | 거래종류명 | 20 |   |
| `result_list[].rmrk_nm` | 적요명 | 60 |   |
| `result_list[].deal_amt` | 거래금액 | 15 |   |
| `result_list[].tax_tot_amt` | 소득/주민세 | 15 | 기존:세금합 |
| `result_list[].exct_amt` | 정산금액 | 15 |   |
| `result_list[].uncl_ocr` | 미수(원/주) | 30 |   |
| `result_list[].fc_uncl_ocr` | 미수(외) | 15 |   |
| `result_list[].entra_remn` | 예수금잔고 | 15 |   |
| `result_list[].deal_no` | 거래번호 | 9 |   |
| `result_list[].stk_nm` | 종목명 | 40 |   |
| `result_list[].deal_qty` | 거래수량 | 30 |   |
| `result_list[].fc_deal_tax` | 거래세(외) | 15 |   |
| `result_list[].frgn_pay_txam` | 외국납부세액(외) | 15 |   |
| `result_list[].rpym_sum` | 변제합 | 15 |   |
| `result_list[].fc_rpym_sum` | 변제합(외) | 30 |   |
| `result_list[].fc_entra` | 외화예수금잔고 | 15 |   |
| `result_list[].mdia_nm` | 메체구분명 | 20 |   |
| `result_list[].orig_deal_no` | 원거래번호 | 9 |   |
| `result_list[].stk_cd` | 종목코드 | 12 |   |
| `result_list[].uv_exrt` | 거래단가/환율 | 20 |   |
| `result_list[].fc_cmsn` | 수수료(외) | 15 |   |
| `result_list[].fc_exct_amt` | 정산금액(외) | 15 |   |
| `result_list[].dly_sum` | 연체합 | 15 |   |
| `result_list[].fc_dly_sum` | 연체합(외) | 15 |   |
| `result_list[].vlbl_nowrm` | 유가금잔 | 30 |   |
| `result_list[].stex_nm` | 거래소구분명 | 20 |   |
| `result_list[].fc_deal_amt` | 거래금액(외) | 15 |   |
| `result_list[].proc_time` | 처리시간 | 111 |   |
| `result_list[].crnc_code` | 통화코드 | 3 |   |

<a id="ust21110"></a>

## `ust21110` · `overseas_deposit()` — 해외주식 예수금

해외주식 예수금 (Overseas Stock Deposit) · `POST /api/us/acnt`

```python
api.us.account.overseas_deposit()
```

**요청**

요청 필드 없음.

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `krw_entra` | 원화예수금 | 15 |   |
| `ch_uncla` | 현금미수금 | 15 |   |
| `etc_loana` | 기타대여금 | 15 |   |
| `result_list` (list) | 결과리스트 |  | 50 |
| `result_list[].crnc_code` | 통화코드 | 3 |   |
| `result_list[].crnc_nm` | 통화명 | 20 |   |
| `result_list[].fc_entra` | 외화예수금 | 15 |   |
| `result_list[].fc_pymn_alowa` | 외화출금가능금액 | 15 |   |
| `result_list[].futr_repl_profa` | 선물대용증거금 | 15 |   |
| `result_list[].fc_booka` | 외화장부금액 | 15 |   |
| `result_list[].fc_ord_alowa` | 외화주문가능금액 | 15 |   |
| `result_list[].futr_profa_booka` | 선물증거금장부금액 | 15 |   |
| `result_list[].fc_ch_uncla` | 외화현금미수금 | 15 |   |
| `result_list[].fc_etc_loana` | 외화기타대여금 | 15 |   |

<a id="ust21111"></a>

## `ust21111` · `krw_withdrawable_amount()` — 원화출금가능 금액 조회(원화대용 포함)

원화출금가능 금액 조회(원화대용 포함) (KRW Withdrawable Amount (incl. KRW Collateral)) · `POST /api/us/acnt`

```python
api.us.account.krw_withdrawable_amount()
```

**요청**

요청 필드 없음.

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `rgst_abnd_tp` | 원화대용등록해지구분 | 1 | 원화대용약정등록상태 1:신청,2:해지 또는 미신청 |
| `krw_pymn_alow_amt` | 원화출금가능금액 | 15 | 원화대용포함한 원화출금가능금액 |
| `krw_repl_abnd_amt` | 원화대용해지가능금액 | 15 |   |

<a id="ust21120"></a>

## `ust21120` · `deposit_valuation_by_currency()` — 통화별 예수금 및 증권 평가금현황

통화별 예수금 및 증권 평가금현황 (Deposit and Securities Valuation by Currency) · `POST /api/us/acnt`

```python
api.us.account.deposit_valuation_by_currency()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `cmsn_incl_tp` | 수수료포함구분 |  | 1 | 0:미포함,1:포함 |
| `exrt_tp` | 환율구분 |  | 1 | 0:기준환율,1:계좌적용환율,2:전일최종환율 |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `won_entr` | 예수금 | 12 | 단위: 원, 좌측 0-padding 처리된 12자리 숫자 |
| `aset_evlt_amt` | 원화추정자산 | 12 | 단위: 원, 좌측 0-padding 처리된 12자리 숫자 |
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].crnc_code` | 통화코드 | 3 |   |
| `result_list[].fx_entr` | 외화예수금 | 12 | 소수점 및 소수점 이하2자리 포함 |
| `result_list[].evlt_amt` | 해외증권평가금 | 15 | 소수점 및 소수점 이하2자리 포함 |
| `result_list[].crnc_rt` | 기준환율 | 12 | 소수점 및 소수점 이하2자리 포함 |
| `result_list[].chg_entr` | 환전예수금 | 12 | 단위: 원, 좌측 0-padding 처리된 12자리 숫자 |
| `result_list[].chg_evlt_amt` | 환전평가금 | 12 | 단위: 원, 좌측 0-padding 처리된 12자리 숫자 |
| `result_list[].evlt_amt_wght` | 평가금액비중 | 7 | 소수점 둘째 자리까지 포맷된 숫자 |

<a id="ust21121"></a>

## `ust21121` · `ledger_valuation()` — 해외증권 원장 평가금액현황

해외증권 원장 평가금액현황 (Overseas Securities Ledger Valuation) · `POST /api/us/acnt`

```python
api.us.account.ledger_valuation()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `cmsn_incl_tp` | 수수료포함구분 |  | 1 | 0:미포함,1:포함 |
| `exrt_tp` | 환율구분 |  | 1 | 0:기준환율,1:계좌적용환율,2:전일최종환율 |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].natn_nm` | 국가명 | 20 |   |
| `result_list[].stex_nm` | 거래소코드명 | 20 |   |
| `result_list[].crnc_code` | 통화코드 | 3 |   |
| `result_list[].crnc_nm` | 통화코드명 | 20 |   |
| `result_list[].evlt_amt` | 평가금액 | 15 |   |
| `result_list[].chg_evlt_amt` | 환전평가금액 | 12 | 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자 |
| `result_list[].pl_rt` | 평가수익율(%) | 12 | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].pl_amt` | 평가손익 | 15 |   |
| `result_list[].chg_profit_amt` | 환전평가손익 | 12 | 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자 |
| `result_list[].evlt_amt_wght` | 평가금액비중 | 7 | 소수점 둘째 자리까지 포맷된 숫자 |

<a id="ust21131"></a>

## `ust21131` · `valuation_on_date()` — 해외증권 특정일 평가금액

해외증권 특정일 평가금액 (Overseas Securities Valuation on a Date) · `POST /api/us/acnt`

```python
api.us.account.valuation_on_date(base_dt=...)
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `base_dt` | 기준일자 | Y | 8 | YYYYMMDD |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].natn_nm` | 국가명 | 20 |   |
| `result_list[].stex_nm` | 거래소코드명 | 20 |   |
| `result_list[].crnc_code` | 통화코드 | 3 |   |
| `result_list[].crnc_nm` | 통화코드명 | 20 |   |
| `result_list[].evlt_amt` | 평가금액 | 12 | 단위: USD, 소수점 둘째 자리까지 포맷된 숫자 |
| `result_list[].chg_evlt_amt` | 환전평가금액 | 12 | 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자 |
| `result_list[].pl_rt` | 평가수익율(%) | 12 | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].pl_amt` | 평가손익 | 12 | 단위: USD, 소수점 둘째 자리까지 포맷된 숫자 |
| `result_list[].chg_profit_amt` | 환전평가손익 | 12 | 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자 |
| `result_list[].evlt_amt_wght` | 평가금액비중 | 7 | 소수점 둘째 자리까지 포맷된 숫자 |

<a id="ust21132"></a>

## `ust21132` · `deposit_valuation_by_currency_on_date()` — 특정일 통화별 예수금 및 증권 평가금

특정일 통화별 예수금 및 증권 평가금 (Deposit and Valuation by Currency on a Date) · `POST /api/us/acnt`

```python
api.us.account.deposit_valuation_by_currency_on_date(base_dt=...)
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `base_dt` | 기준일자 | Y | 8 | YYYYMMDD |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `won_entr` | 예수금 | 12 | 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자 |
| `tot_evlt_amt` | 총평가금액 | 12 | 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자 |
| `book_amt` | 총매입금액 | 12 | 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자 |
| `tot_pl` | 총손익금액 | 12 | 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자 |
| `tot_pl_rt` | 총수익률 | 12 | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `aset_evlt_amt` | 원화추정자산 | 12 | 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자 |
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].crnc_code` | 통화코드 | 3 |   |
| `result_list[].fx_entr` | 외화예수금 | 12 | 소수점 및 소수점 이하2자리 포함 |
| `result_list[].evlt_amt` | 해외증권평가금 | 12 | 소수점 및 소수점 이하2자리 포함 |
| `result_list[].crnc_rt` | 기준환율 | 12 | 소수점 및 소수점 이하2자리 포함 |
| `result_list[].chg_entr` | 환전예수금 | 12 | 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자 |
| `result_list[].chg_evlt_amt` | 환전평가금 | 12 | 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자 |
| `result_list[].evlt_amt_wght` | 평가금액비중 | 7 | 소수점 둘째 자리까지 포맷된 숫자 |

<a id="ust21150"></a>

## `ust21150` · `daily_order_executions()` — 미국주식 일별 주문체결내역

미국주식 일별 주문체결내역 (US Daily Order Executions) · `POST /api/us/acnt`

```python
api.us.account.daily_order_executions(query_tp=..., slby_tp=...)
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `ord_dt` | 주문일자 |  | 8 | 미입력시 오늘 날짜로 조회 |
| `query_tp` | 조회구분 | Y | 1 | 1:주문순,2:주문역순,3:미체결주문순,4:미체결역순,5:체결주문순,6:체결역순 |
| `slby_tp` | 매도수구분 | Y | 1 | 0:전체,1:매도,2:매수 |
| `stex_tp` | 거래소구분 |  | 2 | ND:NASDAQ,NY:NYSE,NA:AMEX |
| `stk_cd` | 종목코드 |  | 12 | 미입력시 전체 |
| `oppo_trde_tp` | 반대매매구분 |  | 1 | %:전체,0:일반,1:반대매매 |
| `fr_ord_no` | 시작주문번호 |  | 9 |   |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].ord_no` | 주문번호 | 9 |   |
| `result_list[].crnc_code` | 통화코드 | 3 |   |
| `result_list[].stk_cd` | 종목코드 | 12 |   |
| `result_list[].isin_code` | 국제표준코드 | 12 |   |
| `result_list[].frgn_trde_tp` | 매매구분 | 40 |   |
| `result_list[].ord_qty` | 주문수량 | 12 | 단위: 1주, 좌측 0-padding 처리된 12자리 숫자 |
| `result_list[].cntr_qty` | 체결수량 | 12 | 단위: 1주, 좌측 0-padding 처리된 12자리 숫자 |
| `result_list[].mdfy_qty` | 정정수량 | 12 | 단위: 1주, 좌측 0-padding 처리된 12자리 숫자 |
| `result_list[].cncl_qty` | 취소수량 | 12 | 단위: 1주, 좌측 0-padding 처리된 12자리 숫자 |
| `result_list[].frgn_msg_code` | 해외메세지코드 | 8 |   |
| `result_list[].rsrv_tp` | 예약구분 | 12 |   |
| `result_list[].oppo_trde_tp_nm` | 반대매매구분명 | 20 |   |
| `result_list[].comm_ord_tp_nm` | 통신주문구분명 | 20 |   |
| `result_list[].ord_time` | 주문시간 | 8 | HH:mm:ss |
| `result_list[].crnc_nm` | 통화코드명 | 20 |   |
| `result_list[].stex_nm` | 거래소코드명 | 20 |   |
| `result_list[].frgn_stk_nm` | 종목명 | 50 |   |
| `result_list[].slby_tp_nm` | 매도매수구분명 | 4 |   |
| `result_list[].ord_uv` | 주문단가 | 12 | 단위: USD, 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].stop_pric` | STOP가격 | 12 | 단위: USD, 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].cntr_uv` | 체결단가 | 12 | 단위: USD, 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].mdfy_uv` | 정정단가 | 12 | 단위: USD, 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].ord_remnq` | 주문잔량 | 12 | 단위: 1주, 좌측 0-padding 처리된 12자리 숫자 |
| `result_list[].ord_stat_nm` | 주문상태명 | 25 |   |
| `result_list[].text1` | 거부사유 | 80 |   |
| `result_list[].inpt_chnl_tp` | 입력매체구분명 | 20 |   |
| `result_list[].ord_resp_time` | 주문응답수신시간 | 8 | HH:mm:ss |
| `result_list[].cntr_time` | 체결시간 | 8 |   |

<a id="ust21160"></a>

## `ust21160` · `deposit_detail()` — 미국주식 예수금 상세

미국주식 예수금 상세 (US Deposit Detail) · `POST /api/us/acnt`

```python
api.us.account.deposit_detail()
```

**요청**

요청 필드 없음.

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `won_entr` | 원화 예수금 | 15 | 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자 |
| `won_dfr_amt` | 미수금 | 15 | 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자 |
| `won_etc_loana` | 기타 대여금 | 15 | 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자 |
| `krw_ord_set_amt` | 해외원화주문설정금 | 12 | 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자 |
| `usd_exch_rate` | 매도환율(USD) | 12 | 세자릿수 콤마, 소수점 둘째 자리까지 포맷된 숫자 |
| `d0_setl_dt` | D0 국내결제일자 | 8 | YYYYMMDD |
| `d0_won_conv_alow_ch` | D0 원화환산추정인출가능금 | 15 | 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자 |
| `d0_usd_fx_entr` | D0 외화예수금(USD) | 15 |   |
| `d1_setl_dt` | D1 국내결제일자 | 8 |   |
| `d1_won_conv_alow_ch` | D1 원화환산추정인출가능금 | 15 |   |
| `d1_usd_fx_entr` | D1 외화예수금(USD) | 15 |   |
| `d1_usd_exct_amt` | D1 해외정산금(USD) | 15 |   |
| `d1_usd_buy_excta` | D1 해외매수정산금(USD) | 15 |   |
| `d1_usd_sell_excta` | D1 해외매도정산금(USD) | 15 |   |
| `d2_setl_dt` | D2 국내결제일자 | 8 | YYYYMMDD |
| `d2_won_conv_alow_ch` | D2 원화환산추정인출가능금 | 15 | 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자 |
| `d2_usd_fx_entr` | D2 외화예수금(USD) | 15 |   |
| `d2_usd_exct_amt` | D2 해외정산금(USD) | 15 |   |
| `d2_usd_buy_excta` | D2 해외매수정산금(USD) | 15 |   |
| `d2_usd_sell_excta` | D2 해외매도정산금(USD) | 15 |   |
| `d3_setl_dt` | D3 국내결제일자 | 8 | YYYYMMDD |
| `d3_won_conv_alow_ch` | D3 원화환산추정인출가능금 | 15 | 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자 |
| `d3_usd_fx_entr` | D3 외화예수금(USD) | 15 |   |
| `d3_usd_exct_amt` | D3 해외정산금(USD) | 15 |   |
| `d3_usd_buy_excta` | D3 해외매수정산금(USD) | 15 |   |
| `d3_usd_sell_excta` | D3 해외매도정산금(USD) | 15 |   |
| `d4_setl_dt` | D4 국내결제일자 | 8 | YYYYMMDD |
| `d4_won_conv_alow_ch` | D4 원화환산추정인출가능금 | 15 | 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자 |
| `d4_usd_fx_entr` | D4 외화예수금(USD) | 15 |   |
| `d4_usd_exct_amt` | D4 해외정산금(USD) | 15 |   |
| `d4_usd_buy_excta` | D4 해외매수정산금(USD) | 15 |   |
| `d4_usd_sell_excta` | D4 해외매도정산금(USD) | 15 |   |

<a id="ust21170"></a>

## `ust21170` · `today_realized_pnl_by_stock()` — 미국주식 당일 종목별 실현손익

미국주식 당일 종목별 실현손익 (US Today Realized P&L by Stock) · `POST /api/us/acnt`

```python
api.us.account.today_realized_pnl_by_stock(fc_krw_tp=...)
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `fc_krw_tp` | 외화원화구분 | Y | 1 | 0:외화,1:원화 |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `crnc_code` | 통화코드 | 3 | 거래소전체 KRW |
| `tot_evlt_amt` | 총평가금액 | 15 | 소수점 넷째 자리까지 포맷된 숫자 |
| `tot_prch_amt` | 총매입금액 | 15 | 소수점 넷째 자리까지 포맷된 숫자 |
| `tot_pl_amt` | 총손익금액 | 15 | 소수점 넷째 자리까지 포맷된 숫자 |
| `tot_pl_rt` | 총수익율 | 8 | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `tdy_pl_amt` | 당일실현손익 | 15 | 소수점 넷째 자리까지 포맷된 숫자 |
| `prsm_aseta_krw` | 추정자산(원) | 15 | 단위: 원, 좌측 0-padding 처리된 15자리 숫자 |
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].stex_nm` | 거래소명 | 30 |   |
| `result_list[].crnc_code` | 통화코드 | 3 |   |
| `result_list[].stk_cd` | 종목코드 | 12 |   |
| `result_list[].frgn_stk_nm` | 종목명 | 50 |   |
| `result_list[].tdy_pl_amt` | 당일실현손익금액 | 15 | 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].evlt_pl_amt` | 평가손익금액 | 15 | 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].evlt_pl_rt` | 평가수익율(%) | 8 | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].prch_uv` | 매입단가 | 12 | 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].poss_qty` | 보유수량 | 12 | 단위: 1주, 좌측 0-padding 처리된 12자리 숫자 |
| `result_list[].sell_alowq` | 매도가능수량 | 12 | 단위: 1주, 좌측 0-padding 처리된 12자리 숫자 |
| `result_list[].now_pric` | 현재가 | 12 | 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].prch_amt` | 매입금액 | 15 | 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].evlt_amt` | 평가금액 | 15 | 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].prch_exrt` | 매입환율 | 12 | 소수점 둘째 자리까지 포맷된 숫자 |
| `result_list[].sell_exrt` | 매도환율 | 12 | 소수점 둘째 자리까지 포맷된 숫자 |
| `result_list[].krw_chg_dfrn_pl_amt` | 환차손익(원) | 15 | 단위: 원, 좌측 0-padding 처리된 15자리 숫자 |
| `result_list[].krw_chg_pl_amt` | 환실현손익(원) | 15 | 단위: 원, 좌측 0-padding 처리된 15자리 숫자 |
| `result_list[].evlt_amt_cmsn` | 평가금액수수료 | 12 | 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].evlt_amt_tax` | 평가금액세금 | 12 | 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].natn_nm` | 국가명 | 40 |   |

<a id="ust21180"></a>

## `ust21180` · `orders_by_period()` — 미국주식 기간별 주문내역

미국주식 기간별 주문내역 (US Orders by Period) · `POST /api/us/acnt`

```python
api.us.account.orders_by_period(strt_dt=..., end_dt=...)
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `strt_dt` | 시작주문일자 | Y | 8 | YYYYMMDD |
| `end_dt` | 종료주문일자 | Y | 8 | YYYYMMDD |
| `slby_tp` | 매도수구분 |  | 1 | 0:전체(기본값),1:매도,2:매수 |
| `stex_tp` | 거래소구분 |  |  | ND:NASDAQ,NY:NYSE,NA:AMEX |
| `stk_cd` | 종목코드 |  | 12 | 미입력시 전체 |
| `oppo_trde_tp` | 반대매매구분 |  | 1 | %:전체,0:일반,1:반대매매 |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].ord_dt` | 주문일 | 8 | YYYYMMDD |
| `result_list[].ord_no` | 주문번호 | 9 |   |
| `result_list[].crnc_code` | 해당통화코드 | 3 |   |
| `result_list[].stk_cd` | 종목코드 | 12 |   |
| `result_list[].trde_tp` | 매매구분 | 40 |   |
| `result_list[].ord_qty` | 주문수량 | 12 | 단위: 1주, 좌측 0-padding 처리된 12자리 숫자 |
| `result_list[].cntr_qty` | 체결수량 | 12 | 단위: 1주, 좌측 0-padding 처리된 12자리 숫자 |
| `result_list[].mdfy_qty` | 정정수량 | 12 | 단위: 1주, 좌측 0-padding 처리된 12자리 숫자 |
| `result_list[].cncl_qty` | 취소수량 | 12 | 단위: 1주, 좌측 0-padding 처리된 12자리 숫자 |
| `result_list[].rsrv_tp` | 예약구분 | 12 |   |
| `result_list[].oppo_trde_tp_nm` | 반대매매구분명 | 20 |   |
| `result_list[].inpt_chnl_tp_nm` | 입력매체명 | 20 |   |
| `result_list[].ord_time` | 주문시간 | 8 | HH:mm:ss |
| `result_list[].crnc_nm` | 통화명 | 20 |   |
| `result_list[].stex_nm` | 거래소명 | 20 |   |
| `result_list[].stk_nm` | 종목명 | 50 |   |
| `result_list[].slby_tp_nm` | 매도매수구분명 | 20 | "1:매도 |
| `result_list[].ord_uv` | 주문단가 | 12 | 단위: USD, 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].stop_pric` | STOP가격 | 12 | 단위: USD, 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].cntr_uv` | 체결단가 | 12 | 단위: USD, 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].mdfy_uv` | 정정단가 | 12 | 단위: USD, 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].ord_remnq` | 주문잔량 | 12 | 단위: 1주, 좌측 0-padding 처리된 12자리 숫자 |
| `result_list[].cntr_amt` | 체결금액 | 12 |   |
| `result_list[].comm_ord_tp_nm` | 통신주문구분명 | 20 |   |

<a id="ust21510"></a>

## `ust21510` · `today_order_executions()` — 미국주식 당일 주문체결 확인

미국주식 당일 주문체결 확인 (US Today Order Executions) · `POST /api/us/acnt`

```python
api.us.account.today_order_executions()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `slby_tp` | 매도매수구분 |  | 1 | 0:전체,1:매도,2:매수 |
| `stex_tp` | 거래소구분 |  | 2 | 종목코드 입력시 |
| `stk_cd` | 종목코드 |  | 12 | 미입력시 전체 |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `result_list` (list) | 조회결과리스트 |  |   |
| `result_list[].ord_no` | 주문번호 | 9 |   |
| `result_list[].orig_ord_no` | 원주문번호 | 9 |   |
| `result_list[].stex_nm` | 거래소명 | 30 |   |
| `result_list[].crnc_code` | 통화코드 | 3 |   |
| `result_list[].stk_cd` | 종목코드 | 12 |   |
| `result_list[].frgn_stk_nm` | 종목명 | 50 |   |
| `result_list[].frgn_trde_tp` | 매매구분 | 2 | 00:지정가,03:시장가,11:Enhanced Limit Order,12:Special Limit Order,30:Limit On Close,33:Market On Close,34:Stop Limit,35:Stop Market,36:VWAP,37:TWAP |
| `result_list[].frgn_trde_nm` | 매매구분명 | 30 |   |
| `result_list[].slby_tp` | 매도매수구분 | 1 | 1:매도,2:매수 |
| `result_list[].slby_tp_nm` | 매도매수구분명 | 4 |   |
| `result_list[].ord_qty` | 주문수량 | 12 | 단위: 1주, 좌측 0-padding 처리된 12자리 숫자 |
| `result_list[].ord_uv` | 주문단가 | 12 | 단위: USD, 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].stop_pric` | STOP가격 | 12 | 단위: USD, 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].cntr_qty` | 체결수량 | 12 | 단위: 1주, 좌측 0-padding 처리된 12자리 숫자 |
| `result_list[].cntr_uv` | 체결단가 | 12 | 단위: USD, 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].cnfm_qty` | 확인수량 | 12 | 단위: 1주, 좌측 0-padding 처리된 12자리 숫자 |
| `result_list[].ord_remnq` | 주문잔량 | 12 | 단위: 1주, 좌측 0-padding 처리된 12자리 숫자 |
| `result_list[].ord_time` | 주문시간 | 8 | HH:mm:ss |
| `result_list[].ord_resp_time` | 주문응답시간 | 8 | HH:mm:ss |
| `result_list[].ord_stat` | 주문상태명 | 25 |   |
| `result_list[].rsrv_tp` | 예약주문구분 | 12 | 0:일반, 1:예약 |
| `result_list[].natn_nm` | 국가명 | 40 |   |
| `result_list[].cntr_time` | 체결시간 | 8 |   |

<a id="ust21530"></a>

## `ust21530` · `realized_pnl()` — 미국주식 실현손익

미국주식 실현손익 (US Realized P&L) · `POST /api/us/acnt`

```python
api.us.account.realized_pnl()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `strt_dt` | 시작일자 |  | 8 | YYYYMMDD |
| `end_dt` | 종료일자 |  | 8 | YYYYMMDD |
| `fc_krw_tp` | 외화원화구분 |  | 1 | 0:외화,1:원화 |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `tot_sell_amt` | 총매도금액 | 15 |   |
| `tot_buy_amt` | 총매수금액 | 15 |   |
| `tot_cmsn_tax` | 총수수료제세금 | 15 |   |
| `tot_exct_amt` | 총정산금액 | 15 |   |
| `tot_pl_amt` | 총손익금액 | 15 |   |
| `tot_pl_rt` | 총실현수익률(%) | 12 |   |
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].sell_dt` | 매도일자 | 8 |   |
| `result_list[].stk_cd` | 종목코드 | 12 |   |
| `result_list[].frgn_stk_nm` | 종목명 | 50 |   |
| `result_list[].sell_qty` | 청산수량 | 12 |   |
| `result_list[].avg_buy_uv` | 매입평균가 | 15 |   |
| `result_list[].buy_amt` | 매입금액 | 15 |   |
| `result_list[].avg_sell_uv` | 매도평균가 | 15 |   |
| `result_list[].sell_amt` | 매도금액 | 15 |   |
| `result_list[].cmsn_tax` | 수수료제세금 | 15 |   |
| `result_list[].pl_amt` | 손익금액 | 15 |   |
| `result_list[].pl_rt` | 실현수익률(%) | 12 |   |
| `result_list[].prch_exrt` | 매입환율 | 12 |   |
| `result_list[].sell_exrt` | 매도환율 | 12 |   |
| `result_list[].krw_chg_dfrn_pl_amt` | 환차손익(원) | 15 |   |
| `result_list[].krw_chg_pl_amt` | 환실현손익(원) | 15 |   |
| `result_list[].comm_ord_tp` | 매체구분 | 2 |   |
| `result_list[].stex_nm` | 거래소명 | 30 |   |
| `result_list[].natn_nm` | 국가명 | 40 |   |

<a id="ust21610"></a>

## `ust21610` · `today_trades()` — 미국주식 당일매매

미국주식 당일매매 (US Today Trades) · `POST /api/us/acnt`

```python
api.us.account.today_trades(qry_tp=..., fc_krw_tp=...)
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `base_dt` | 기준일자 |  | 8 | YYYYMMDD |
| `qry_tp` | 조회구분 | Y | 1 | 0:당일매수에대한당일매도,1:당일매도전체 |
| `fc_krw_tp` | 외화원화구분 | Y | 1 | 0:외화,1:원화 |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `tot_sell_amt` | 총매도금액 | 15 | 단위: USD, 소수점 넷째 자리까지 포맷된 숫자 |
| `tot_buy_amt` | 총매수금액 | 15 | 단위: USD, 소수점 넷째 자리까지 포맷된 숫자 |
| `tot_cmsn_altx` | 총수수료제세금 | 15 | 단위: USD, 소수점 넷째 자리까지 포맷된 숫자 |
| `tot_exct_amt` | 총정산금액 | 15 | 단위: USD, 소수점 넷째 자리까지 포맷된 숫자 |
| `tot_pl_amt` | 총실현손익 | 15 | 단위: USD, 소수점 넷째 자리까지 포맷된 숫자 |
| `tot_pl_rt` | 총실현손익률 | 15 | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `exch_rate` | 기준환율 | 15 | 소수점 둘째 자리까지 포맷된 숫자 |
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].stex_nm` | 거래소코드명 | 20 |   |
| `result_list[].stk_cd` | 종목코드 | 12 |   |
| `result_list[].stk_nm` | 종목명 | 50 |   |
| `result_list[].tdy_avg_buy_uv` | 금일매수평균가 | 15 | 단위: USD, 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].tdy_buyq` | 금일매수수량 | 15 | 단위: 1주, 좌측 0-padding 처리된 부호 포함 15자리 숫자 |
| `result_list[].tdy_buy_amt` | 금일매입금액 | 15 | 단위: USD, 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].tdy_avg_sell_uv` | 금일매도평균가 | 15 | 단위: USD, 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].tdy_sellq` | 금일매도수량 | 15 | 단위: 1주, 좌측 0-padding 처리된 부호 포함 15자리 숫자 |
| `result_list[].tdy_sell_amt` | 금일매도금액 | 15 | 단위: USD, 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].cmsn_altx` | 수수료제세금 | 15 | 단위: USD, 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].pl_amt` | 실현손익 | 15 | 단위: USD, 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].pl_rt` | 실현손익률 | 15 | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].bf_prch_uv` | 이전매입가 | 15 | 단위: USD, 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].exch_rate` | 기준환율 | 15 | 소수점 둘째 자리까지 포맷된 숫자 |

<a id="ust21620"></a>

## `ust21620` · `today_trades_summary()` — 미국주식 당일매매정리

미국주식 당일매매정리 (US Today Trades Summary) · `POST /api/us/acnt`

```python
api.us.account.today_trades_summary(fc_krw_tp=...)
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `stex_tp` | 거래소구분 |  | 2 | NA :AMEX, ND :NASDAQ, NY:NYSE |
| `stk_cd` | 종목코드 |  | 12 | 기본값 전체 |
| `fc_krw_tp` | 외화원화구분 | Y | 1 | 0:외화,1:원화 |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].stex_nm` | 거래소코드명 | 20 |   |
| `result_list[].stk_cd` | 종목코드 | 12 |   |
| `result_list[].stk_nm` | 종목명 | 50 |   |
| `result_list[].slby_tp_nm` | 매도수구분명 | 40 | 매수인경우'+',매도인경우'-' |
| `result_list[].crnc_code` | 통화코드 | 3 |   |
| `result_list[].cntr_uv` | 체결단가 | 12 |   |
| `result_list[].cntr_qty` | 체결수량 | 12 |   |
| `result_list[].engg_amt` | 약정금액 | 15 |   |
| `result_list[].cmsn` | 수수료 | 15 |   |
| `result_list[].altx` | 제세금 | 15 |   |
| `result_list[].exct_amt` | 정산금액 | 15 |   |
| `result_list[].exch_rate` | 환율 | 12 |   |
| `result_list[].natn_nm` | 국가명 | 40 |   |

<a id="ust21630"></a>

## `ust21630` · `today_realized_pnl()` — 미국주식 당일 실현손익

미국주식 당일 실현손익 (US Today Realized P&L) · `POST /api/us/acnt`

```python
api.us.account.today_realized_pnl(fc_krw_tp=...)
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `stex_tp` | 거래소구분 |  |  | ND:NASDAQ,NY:NYSE,NA:AMEX |
| `stk_cd` | 종목코드 |  | 12 |   |
| `fc_krw_tp` | 외화원화구분 | Y | 1 | 0:외화,1:원화 |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `tot_tdy_pl_amt` | 총당일실현손익 | 15 |   |
| `tot_tdy_pl_amt_krw` | 총당일실현손익(원) | 15 |   |
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].stex_nm` | 거래소코드명 | 20 |   |
| `result_list[].stk_cd` | 종목코드 | 12 |   |
| `result_list[].stk_nm` | 종목명 | 50 |   |
| `result_list[].crnc_code` | 통화코드 | 3 |   |
| `result_list[].cntr_sellq` | 체결매도수량 | 20 |   |
| `result_list[].avg_buy_uv` | 매입평균가 | 12 |   |
| `result_list[].cntr_sella` | 체결매도가 | 20 |   |
| `result_list[].tdy_pl_amt` | 당일실현손익 | 15 |   |
| `result_list[].pl_rt` | 실현수익률 | 12 |   |
| `result_list[].cmsn` | 수수료 | 15 |   |
| `result_list[].altx` | 제세금 | 15 |   |
| `result_list[].exch_rate` | 환율 | 12 |   |
| `result_list[].natn_nm` | 국가명 | 40 |   |

<a id="ust21640"></a>

## `ust21640` · `daily_realized_pnl_by_stock()` — 미국주식 일별 종목별 실현손익

미국주식 일별 종목별 실현손익 (US Daily Realized P&L by Stock) · `POST /api/us/acnt`

```python
api.us.account.daily_realized_pnl_by_stock(cntr_dt=..., fc_krw_tp=...)
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `stex_tp` | 거래소구분 |  |  | ND:NASDAQ,NY:NYSE,NA:AMEX |
| `stk_cd` | 종목코드 |  | 12 |   |
| `cntr_dt` | 체결일자 | Y | 8 | YYYYMMDD |
| `fc_krw_tp` | 외화원화구분 | Y | 1 | 0:외화,1:원화 |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `tot_pl_amt` | 총실현손익 | 15 |   |
| `tot_pl_amt_krw` | 총실현손익(원) | 15 |   |
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].stex_nm` | 거래소코드명 | 20 |   |
| `result_list[].stk_nm` | 종목명 | 50 |   |
| `result_list[].crnc_code` | 통화코드 | 3 |   |
| `result_list[].cntr_sellq` | 체결매도수량 | 20 |   |
| `result_list[].avg_buy_uv` | 매입평균가 | 12 |   |
| `result_list[].cntr_sella` | 체결매도가 | 20 |   |
| `result_list[].pl_amt` | 실현손익 | 15 |   |
| `result_list[].pl_rt` | 실현수익률 | 12 |   |
| `result_list[].stk_cd` | 종목코드 | 12 |   |
| `result_list[].cmsn` | 수수료 | 15 |   |
| `result_list[].altx` | 제세금 | 15 |   |
| `result_list[].exch_rate` | 환율 | 12 |   |
| `result_list[].natn_nm` | 국가명 | 40 |   |

<a id="ust21650"></a>

## `ust21650` · `period_return()` — 미국주식 기간별 수익률 현황

미국주식 기간별 수익률 현황 (US Return by Period) · `POST /api/us/acnt`

```python
api.us.account.period_return()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `fr_dt` | 조회시작일자 |  | 8 | YYYYMMDD |
| `to_dt` | 조회종료일자 |  | 8 | YYYYMMDD |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `fr_entr` | 기간초예수금 | 12 | 단위: 원, 좌측 0-padding 처리된 12자리 숫자 |
| `fr_dfr_amt` | 기간초현금미수금 | 12 | 단위: 원, 좌측 0-padding 처리된 12자리 숫자 |
| `fr_etc_loana` | 기간초기타대여금 | 12 | 단위: 원, 좌측 0-padding 처리된 12자리 숫자 |
| `fr_fc_entr` | 기간초외화예수금 | 12 | 단위: 원, 좌측 0-padding 처리된 12자리 숫자 |
| `fr_fc_dfr_amt` | 기간초외화미수금 | 12 | 단위: 원, 좌측 0-padding 처리된 12자리 숫자 |
| `fr_fc_etc_loana` | 기간초외화기타대여금 | 12 | 단위: 원, 좌측 0-padding 처리된 12자리 숫자 |
| `fr_frgn_stk_evltv` | 기간초해외증권평가금 | 12 | 단위: 원, 좌측 0-padding 처리된 12자리 숫자 |
| `fr_tot_evltv` | 기간초순자산액계 | 12 | 단위: 원, 좌측 0-padding 처리된 12자리 숫자 |
| `to_entr` | 기간말예수금 | 12 | 단위: 원, 좌측 0-padding 처리된 12자리 숫자 |
| `to_dfr_amt` | 기간말현금미수금 | 12 | 단위: 원, 좌측 0-padding 처리된 12자리 숫자 |
| `to_etc_loana` | 기간말기타대여금 | 12 | 단위: 원, 좌측 0-padding 처리된 12자리 숫자 |
| `to_fc_entr` | 기간말외화예수금 | 12 | 단위: 원, 좌측 0-padding 처리된 12자리 숫자 |
| `to_fc_dfr_amt` | 기간말외화미수금 | 12 | 단위: 원, 좌측 0-padding 처리된 12자리 숫자 |
| `to_fc_etc_loana` | 기간말외화기타대여금 | 12 | 단위: 원, 좌측 0-padding 처리된 12자리 숫자 |
| `to_frgn_stk_evltv` | 기간말해외증권평가금 | 12 | 단위: 원, 좌측 0-padding 처리된 12자리 숫자 |
| `to_tot_evltv` | 기간말순자산액계 | 12 | 단위: 원, 좌측 0-padding 처리된 12자리 숫자 |
| `fc_rcpta` | 기간내총외화입금 | 12 | 단위: 원, 좌측 0-padding 처리된 12자리 숫자 |
| `fc_payma` | 기간내총외화출금 | 12 | 단위: 원, 좌측 0-padding 처리된 12자리 숫자 |
| `chg_rcpta` | 기간내외화매도 | 12 | 단위: 원, 좌측 0-padding 처리된 12자리 숫자 |
| `chg_payma` | 기간내외화매수 | 12 | 단위: 원, 좌측 0-padding 처리된 12자리 숫자 |
| `frgn_stk_inqa` | 기간내해외증권입고 | 12 | 단위: 원, 좌측 0-padding 처리된 12자리 숫자 |
| `frgn_stk_outqa` | 기간내해외증권출고 | 12 | 단위: 원, 좌측 0-padding 처리된 12자리 숫자 |
| `invt_bsamt` | 투자원금평잔 | 12 | 단위: 원, 좌측 0-padding 처리된 12자리 숫자 |
| `evlt_profit` | 평가손익 | 12 | 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자 |
| `profit_rate` | 수익율 | 12 | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `io_bsamt` | 기간내총입출금고평잔 | 12 | 단위: 원, 좌측 0-padding 처리된 12자리 숫자 |
| `tern_rt` | 회전율 | 12 | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |

<a id="ust21660"></a>

## `ust21660` · `daily_realized_pnl()` — 미국주식 일별 실현손익

미국주식 일별 실현손익 (US Daily Realized P&L) · `POST /api/us/acnt`

```python
api.us.account.daily_realized_pnl()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `strt_dt` | 시작일자 |  | 8 | YYYYMMDD |
| `end_dt` | 종료일자 |  | 8 | YYYYMMDD |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `tot_buy_amt` | 총매수금액 | 12 |   |
| `tot_sell_amt` | 총매도금액 | 12 |   |
| `tot_pl_amt` | 총실현손익금액 | 12 |   |
| `tot_cmsn` | 수수료합 | 12 |   |
| `tot_tax` | 세금합 | 12 |   |
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].trde_dt` | 매매일자 | 8 |   |
| `result_list[].buy_amt` | 매수금액 | 12 |   |
| `result_list[].sell_amt` | 매도금액 | 12 |   |
| `result_list[].pl_amt` | 실현손익금액 | 12 |   |
| `result_list[].cmsn` | 수수료 | 12 |   |
| `result_list[].tax` | 세금 | 12 |   |

<a id="ust21661"></a>

## `ust21661` · `monthly_realized_pnl()` — 미국주식 월별 실현손익

미국주식 월별 실현손익 (US Monthly Realized P&L) · `POST /api/us/acnt`

```python
api.us.account.monthly_realized_pnl()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `strt_dt` | 시작일자 |  | 6 | YYYYMM |
| `end_dt` | 종료일자 |  | 6 | YYYYMM |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `tot_buy_amt` | 총매수금액 | 12 |   |
| `tot_sell_amt` | 총매도금액 | 12 |   |
| `tot_pl_amt` | 총실현손익금액 | 12 |   |
| `tot_cmsn` | 수수료합 | 12 |   |
| `tot_tax` | 세금합 | 12 |   |
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].trde_dt` | 매매일자 | 8 |   |
| `result_list[].buy_amt` | 매수금액 | 12 |   |
| `result_list[].sell_amt` | 매도금액 | 12 |   |
| `result_list[].pl_amt` | 실현손익금액 | 12 |   |
| `result_list[].cmsn` | 수수료 | 12 |   |
| `result_list[].tax` | 세금 | 12 |   |
