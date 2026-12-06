---
seo_title: "Kiwoom REST API US Account TR fields — api.us.account"
description: "Fields of 28 Kiwoom REST API US Account TRs (usa21670, usa21680, usa21690, ...): field ID, English/Korean name, required, length, description and a Python call."
---

<!-- Generated file — do not edit by hand. `python scripts/gen_docs.py` rebuilds it from the TR catalog (kiwoom_client.spec) and scripts/reference_en/*.json. -->

# `api.us.account` — US Account

Request and response fields come from the TR catalog built from Kiwoom's official REST API spec ([source and license](https://github.com/younghwan91/kiwoom-client/blob/main/src/kiwoom_client/spec/SOURCE.md), Apache-2.0): field ID, Korean name, required, length and description. The **Name** column and the English descriptions are this project's own translation; a description still shown in Korean has no translation yet. When a meaning is unclear, the [Kiwoom REST API portal](https://openapi.kiwoom.com) is the reference (common coded values: `kiwoom_client.codes`). Pass every value as a string.

The common headers (`api-id`, `cont-yn`, `next-key`, `authorization`) are filled in by the library — for continuation use the method's `cont_yn` / `next_key` arguments or `request_all()`.

> US stocks (`api.us.*`) are **not yet verified against the live server**. The MCP server does not expose US-stock endpoints as tools.

| api_id | Method | Name | Korean name |
|---|---|---|---|
| [`usa21670`](#usa21670) | `daily_account_return()` | US Daily Account Return | 미국주식 일별계좌수익률현황 |
| [`usa21680`](#usa21680) | `monthly_account_return()` | US Monthly Account Return | 미국주식 월별계좌수익률현황 |
| [`usa21690`](#usa21690) | `yearly_account_return()` | US Yearly Account Return | 미국주식 연도별계좌수익률현황 |
| [`usa21730`](#usa21730) | `daily_stock_return()` | US Daily Return by Stock | 미국주식 일별종목수익률현황 |
| [`usa21731`](#usa21731) | `monthly_stock_return()` | US Monthly Return by Stock | 미국주식 월별종목수익률현황 |
| [`usa21732`](#usa21732) | `yearly_stock_return()` | US Yearly Return by Stock | 미국주식 연도별종목수익률현황 |
| [`ust21050`](#ust21050) | `unfilled_orders()` | US Ledger Unfilled Orders | 미국주식 원장 미체결 |
| [`ust21070`](#ust21070) | `ledger_balance()` | US Ledger Balance | 미국주식 원장잔고확인 |
| [`ust21100`](#ust21100) | `transaction_history()` | US Transaction History | 미국주식 거래내역 |
| [`ust21110`](#ust21110) | `overseas_deposit()` | Overseas Stock Deposit | 해외주식 예수금 |
| [`ust21111`](#ust21111) | `krw_withdrawable_amount()` | KRW Withdrawable Amount (incl. KRW Collateral) | 원화출금가능 금액 조회(원화대용 포함) |
| [`ust21120`](#ust21120) | `deposit_valuation_by_currency()` | Deposit and Securities Valuation by Currency | 통화별 예수금 및 증권 평가금현황 |
| [`ust21121`](#ust21121) | `ledger_valuation()` | Overseas Securities Ledger Valuation | 해외증권 원장 평가금액현황 |
| [`ust21131`](#ust21131) | `valuation_on_date()` | Overseas Securities Valuation on a Date | 해외증권 특정일 평가금액 |
| [`ust21132`](#ust21132) | `deposit_valuation_by_currency_on_date()` | Deposit and Valuation by Currency on a Date | 특정일 통화별 예수금 및 증권 평가금 |
| [`ust21150`](#ust21150) | `daily_order_executions()` | US Daily Order Executions | 미국주식 일별 주문체결내역 |
| [`ust21160`](#ust21160) | `deposit_detail()` | US Deposit Detail | 미국주식 예수금 상세 |
| [`ust21170`](#ust21170) | `today_realized_pnl_by_stock()` | US Today Realized P&L by Stock | 미국주식 당일 종목별 실현손익 |
| [`ust21180`](#ust21180) | `orders_by_period()` | US Orders by Period | 미국주식 기간별 주문내역 |
| [`ust21510`](#ust21510) | `today_order_executions()` | US Today Order Executions | 미국주식 당일 주문체결 확인 |
| [`ust21530`](#ust21530) | `realized_pnl()` | US Realized P&L | 미국주식 실현손익 |
| [`ust21610`](#ust21610) | `today_trades()` | US Today Trades | 미국주식 당일매매 |
| [`ust21620`](#ust21620) | `today_trades_summary()` | US Today Trades Summary | 미국주식 당일매매정리 |
| [`ust21630`](#ust21630) | `today_realized_pnl()` | US Today Realized P&L | 미국주식 당일 실현손익 |
| [`ust21640`](#ust21640) | `daily_realized_pnl_by_stock()` | US Daily Realized P&L by Stock | 미국주식 일별 종목별 실현손익 |
| [`ust21650`](#ust21650) | `period_return()` | US Return by Period | 미국주식 기간별 수익률 현황 |
| [`ust21660`](#ust21660) | `daily_realized_pnl()` | US Daily Realized P&L | 미국주식 일별 실현손익 |
| [`ust21661`](#ust21661) | `monthly_realized_pnl()` | US Monthly Realized P&L | 미국주식 월별 실현손익 |

<a id="usa21670"></a>

## `usa21670` · `daily_account_return()` — US Daily Account Return

미국주식 일별계좌수익률현황 · `POST /api/us/acnt`

```python
api.us.account.daily_account_return(from_=..., to=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `from` | From date | from 일자 | Y |  | YYYYMMDD |
| `to` | To date | to 일자 | Y |  | YYYYMMDD |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].base_dt` | Base date | 기준일 |  |   |
| `result_list[].stk_evlta` | Stock valuation amount | 주식평가금 |  |   |
| `result_list[].pl_amt` | P/L amount | 손익금액 |  |   |
| `result_list[].dvid_amt` | Dividend amount | 배당금액 |  |   |
| `result_list[].cmsn_tax` | Commission and taxes | 수수료+세금 |  |   |
| `result_list[].acum_pl_amt` | Cumulative P/L | 누적손익 |  |   |
| `result_list[].pymn_amt` | Withdrawal amount | 출금금액 |  |   |
| `result_list[].dast` | Deposited assets | 예탁자산 |  |   |
| `result_list[].dly_amt` | Overdue amount | 연체금액 |  |   |
| `result_list[].sell_amt` | Sell amount | 매도금액 |  |   |
| `result_list[].buy_amt` | Buy amount | 매수금액 |  |   |
| `result_list[].prft_rt` | Return rate | 수익률 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `result_list[].frgn_stk_outq_amt` | Outbound transfer amount | 출고금액 |  |   |
| `result_list[].frgn_stk_inq_amt` | Inbound transfer amount | 입고금액 |  |   |
| `result_list[].ina_amt` | Deposit amount | 입금금액 |  |   |
| `result_list[].exrt` | Exchange rate | 환율 |  |   |

<a id="usa21680"></a>

## `usa21680` · `monthly_account_return()` — US Monthly Account Return

미국주식 월별계좌수익률현황 · `POST /api/us/acnt`

```python
api.us.account.monthly_account_return(from_=..., to=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `from` | From date | from 년월 | Y |  | YYYYMM |
| `to` | To date | to 년월 | Y |  | YYYYMM |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].base_dt` | Base date | 기준일 |  |   |
| `result_list[].stk_evlta` | Stock valuation amount | 주식평가금 |  |   |
| `result_list[].pl_amt` | P/L amount | 손익금액 |  |   |
| `result_list[].dvid_amt` | Dividend amount | 배당금액 |  |   |
| `result_list[].cmsn_tax` | Commission and taxes | 수수료+세금 |  |   |
| `result_list[].acum_pl_amt` | Cumulative P/L | 누적손익 |  |   |
| `result_list[].pymn_amt` | Withdrawal amount | 출금금액 |  |   |
| `result_list[].dast` | Deposited assets | 예탁자산 |  |   |
| `result_list[].dly_amt` | Overdue amount | 연체금액 |  |   |
| `result_list[].sell_amt` | Sell amount | 매도금액 |  |   |
| `result_list[].buy_amt` | Buy amount | 매수금액 |  |   |
| `result_list[].prft_rt` | Return rate | 수익률 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `result_list[].frgn_stk_outq_amt` | Outbound transfer amount | 출고금액 |  |   |
| `result_list[].frgn_stk_inq_amt` | Inbound transfer amount | 입고금액 |  |   |
| `result_list[].ina_amt` | Deposit amount | 입금금액 |  |   |
| `result_list[].exrt` | Exchange rate | 환율 |  |   |

<a id="usa21690"></a>

## `usa21690` · `yearly_account_return()` — US Yearly Account Return

미국주식 연도별계좌수익률현황 · `POST /api/us/acnt`

```python
api.us.account.yearly_account_return(from_=..., to=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `from` | From date | from 년도 | Y |  | YYYY |
| `to` | To date | to 년도 | Y |  | YYYY |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].base_dt` | Base date | 기준일 |  |   |
| `result_list[].stk_evlta` | Stock valuation amount | 주식평가금 |  |   |
| `result_list[].pl_amt` | P/L amount | 손익금액 |  |   |
| `result_list[].dvid_amt` | Dividend amount | 배당금액 |  |   |
| `result_list[].cmsn_tax` | Commission and taxes | 수수료+세금 |  |   |
| `result_list[].acum_pl_amt` | Cumulative P/L | 누적손익 |  |   |
| `result_list[].pymn_amt` | Withdrawal amount | 출금금액 |  |   |
| `result_list[].dast` | Deposited assets | 예탁자산 |  |   |
| `result_list[].dly_amt` | Overdue amount | 연체금액 |  |   |
| `result_list[].sell_amt` | Sell amount | 매도금액 |  |   |
| `result_list[].buy_amt` | Buy amount | 매수금액 |  |   |
| `result_list[].prft_rt` | Return rate | 수익률 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `result_list[].frgn_stk_outq_amt` | Outbound transfer amount | 출고금액 |  |   |
| `result_list[].frgn_stk_inq_amt` | Inbound transfer amount | 입고금액 |  |   |
| `result_list[].ina_amt` | Deposit amount | 입금금액 |  |   |
| `result_list[].exrt` | Exchange rate | 환율 |  |   |

<a id="usa21730"></a>

## `usa21730` · `daily_stock_return()` — US Daily Return by Stock

미국주식 일별종목수익률현황 · `POST /api/us/acnt`

```python
api.us.account.daily_stock_return(from_=..., to=..., stk_cd=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `from` | From date | from 일자 | Y |  | YYYYMMDD |
| `to` | To date | to 일자 | Y |  | YYYYMMDD |
| `stex_tp` | Exchange type | 거래소구분 |  |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `stk_cd` | Stock code | 종목코드 | Y |  |   |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].stk_cd` | Stock code | 종목코드 |  |   |
| `result_list[].stk_nm` | Stock name | 종목명 |  |   |
| `result_list[].frst_base_dt` | Initial base date | 최초기준일 |  |   |
| `result_list[].last_base_dt` | Last base date | 최종기준일 |  |   |
| `result_list[].pl_amt` | P/L amount | 매매수익 |  |   |
| `result_list[].prft_rt` | Return rate | 수익률 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `result_list[].frst_stk_evlta` | Initial stock valuation amount | 최초주식평가금 |  |   |
| `result_list[].last_stk_evlta` | Final stock valuation amount | 최종주식평가금 |  |   |
| `result_list[].frst_qty` | Initial quantity | 최초수량 |  |   |
| `result_list[].last_qty` | Final quantity | 최종수량 |  |   |
| `result_list[].buy_qty` | Buy quantity | 매수수량 |  | Unit: 1 share |
| `result_list[].sell_qty` | Sell quantity | 매도수량 |  | Unit: 1 share |
| `result_list[].buy_amt` | Buy amount | 매수금 |  | Unit: 1 share |
| `result_list[].sell_amt` | Sell amount | 매도금 |  | Unit: 1 share |
| `result_list[].frgn_stk_inq_amt` | Inbound transfer amount | 입고평가금 |  |   |
| `result_list[].frgn_stk_outq_amt` | Outbound transfer amount | 출고평가금 |  |   |
| `result_list[].cmsn_tax` | Commission and taxes | 수수료+세금 |  |   |
| `result_list[].dvid_amt` | Dividend amount | 배당금 |  |   |
| `result_list[].crnc_code` | Currency code | 통화코드 |  |   |

<a id="usa21731"></a>

## `usa21731` · `monthly_stock_return()` — US Monthly Return by Stock

미국주식 월별종목수익률현황 · `POST /api/us/acnt`

```python
api.us.account.monthly_stock_return(from_=..., to=..., stk_cd=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `from` | From date | from 년월 | Y |  | YYYYMM |
| `to` | To date | to 년월 | Y |  | YYYYMM |
| `stex_tp` | Exchange type | 거래소구분 |  |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `stk_cd` | Stock code | 종목코드 | Y |  |   |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].stk_cd` | Stock code | 종목코드 |  |   |
| `result_list[].stk_nm` | Stock name | 종목명 |  |   |
| `result_list[].frst_base_dt` | Initial base date | 최초기준일 |  |   |
| `result_list[].last_base_dt` | Last base date | 최종기준일 |  |   |
| `result_list[].pl_amt` | P/L amount | 매매수익 |  |   |
| `result_list[].prft_rt` | Return rate | 수익률 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `result_list[].frst_stk_evlta` | Initial stock valuation amount | 최초주식평가금 |  |   |
| `result_list[].last_stk_evlta` | Final stock valuation amount | 최종주식평가금 |  |   |
| `result_list[].frst_qty` | Initial quantity | 최초수량 |  |   |
| `result_list[].last_qty` | Final quantity | 최종수량 |  |   |
| `result_list[].buy_qty` | Buy quantity | 매수수량 |  | Unit: 1 share |
| `result_list[].sell_qty` | Sell quantity | 매도수량 |  | Unit: 1 share |
| `result_list[].buy_amt` | Buy amount | 매수금 |  | Unit: 1 share |
| `result_list[].sell_amt` | Sell amount | 매도금 |  | Unit: 1 share |
| `result_list[].frgn_stk_inq_amt` | Inbound transfer amount | 입고평가금 |  |   |
| `result_list[].frgn_stk_outq_amt` | Outbound transfer amount | 출고평가금 |  |   |
| `result_list[].cmsn_tax` | Commission and taxes | 수수료+세금 |  |   |
| `result_list[].dvid_amt` | Dividend amount | 배당금 |  |   |
| `result_list[].crnc_code` | Currency code | 통화코드 |  |   |

<a id="usa21732"></a>

## `usa21732` · `yearly_stock_return()` — US Yearly Return by Stock

미국주식 연도별종목수익률현황 · `POST /api/us/acnt`

```python
api.us.account.yearly_stock_return(from_=..., to=..., stk_cd=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `from` | From date | from 년도 | Y |  | YYYY |
| `to` | To date | to 년도 | Y |  | YYYY |
| `stex_tp` | Exchange type | 거래소구분 |  |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `stk_cd` | Stock code | 종목코드 | Y |  |   |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].stk_cd` | Stock code | 종목코드 |  |   |
| `result_list[].stk_nm` | Stock name | 종목명 |  |   |
| `result_list[].frst_base_dt` | Initial base date | 최초기준일 |  |   |
| `result_list[].last_base_dt` | Last base date | 최종기준일 |  |   |
| `result_list[].pl_amt` | P/L amount | 매매수익 |  |   |
| `result_list[].prft_rt` | Return rate | 수익률 |  |   |
| `result_list[].frst_stk_evlta` | Initial stock valuation amount | 최초주식평가금 |  |   |
| `result_list[].last_stk_evlta` | Final stock valuation amount | 최종주식평가금 |  |   |
| `result_list[].frst_qty` | Initial quantity | 최초수량 |  |   |
| `result_list[].last_qty` | Final quantity | 최종수량 |  |   |
| `result_list[].buy_qty` | Buy quantity | 매수수량 |  | Unit: 1 share |
| `result_list[].sell_qty` | Sell quantity | 매도수량 |  | Unit: 1 share |
| `result_list[].buy_amt` | Buy amount | 매수금 |  | Unit: 1 share |
| `result_list[].sell_amt` | Sell amount | 매도금 |  | Unit: 1 share |
| `result_list[].frgn_stk_inq_amt` | Inbound transfer amount | 입고평가금 |  |   |
| `result_list[].frgn_stk_outq_amt` | Outbound transfer amount | 출고평가금 |  |   |
| `result_list[].cmsn_tax` | Commission and taxes | 수수료+세금 |  |   |
| `result_list[].dvid_amt` | Dividend amount | 배당금 |  |   |
| `result_list[].crnc_code` | Currency code | 통화코드 |  |   |

<a id="ust21050"></a>

## `ust21050` · `unfilled_orders()` — US Ledger Unfilled Orders

미국주식 원장 미체결 · `POST /api/us/acnt`

```python
api.us.account.unfilled_orders()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `ord_dt` | Order date | 주문일자 |  | 8 | Queries today's date if omitted |
| `slby_tp` | Sell/buy type | 매도매수구분 |  | 1 | 0: all (default), 1: sell, 2: buy |
| `stex_tp` | Exchange type | 거래소구분 |  | 2 | All if omitted, ND:NASDAQ,NY:NYSE,NA:AMEX |
| `stk_cd` | Stock code | 종목코드 |  | 12 | All if omitted |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].ord_cntr_tp` | Order kind | 주문종류 | 2 | 10: original order, 11: modify order, 12: cancel order |
| `result_list[].ord_no` | Order number | 주문번호 | 9 |   |
| `result_list[].orig_ord_no` | Original order number | 원주문번호 | 9 | Output as '000000000' if there is no original order |
| `result_list[].stex_nm` | Exchange name | 거래소명 | 30 |   |
| `result_list[].crnc_code` | Currency code | 통화코드 | 3 | USD |
| `result_list[].stk_cd` | Stock code | 종목코드 | 12 |   |
| `result_list[].frgn_stk_nm` | Stock name | 종목명 | 50 |   |
| `result_list[].frgn_trde_tp` | Trade type | 매매구분 | 2 | 00: limit, 03: market, 11: Enhanced Limit Order, 12: Special Limit Order, 30: Limit On Close, 33: Market On Close, 34: Stop Limit, 35: Stop Market, 36: VWAP, 37: TWAP |
| `result_list[].frgn_trde_nm` | Trade type name | 매매구분명 | 40 | 00: limit, 03: market, 11: Enhanced Limit Order, 12: Special Limit Order, 30: Limit On Close, 33: Market On Close, 34: Stop Limit, 35: Stop Market, 36: VWAP, 37: TWAP |
| `result_list[].slby_tp` | Sell/buy type | 매도매수구분 | 1 | 1: sell, 2: buy |
| `result_list[].slby_tp_nm` | Sell/buy type name | 매도매수구분명 | 20 | 1: sell, 2: buy |
| `result_list[].ord_qty` | Order quantity | 주문수량 | 12 | Unit: 1 share, 12-digit number left-padded with 0 |
| `result_list[].ord_uv` | Order price | 주문단가 | 12 | Unit: USD, number formatted to 4 decimal places |
| `result_list[].stop_pric` | Stop price | STOP가격 | 12 | Unit: USD, number formatted to 4 decimal places |
| `result_list[].cntr_qty` | Executed quantity | 체결수량 | 12 | Unit: 1 share, 12-digit number left-padded with 0 |
| `result_list[].cntr_uv` | Execution unit price | 체결단가 | 12 | Unit: USD, number formatted to 4 decimal places |
| `result_list[].mdfy_qty` | Modification quantity | 정정수량 | 12 | Unit: 1 share, 12-digit number left-padded with 0 |
| `result_list[].mdfy_uv` | Modified price | 정정단가 | 12 | Unit: USD, number formatted to 4 decimal places |
| `result_list[].cncl_qty` | Cancel quantity | 취소수량 | 12 | Unit: 1 share, 12-digit number left-padded with 0 |
| `result_list[].ord_remnq` | Order remaining quantity | 주문잔량 | 12 | Unit: 1 share, 12-digit number left-padded with 0 |
| `result_list[].ord_time` | Order time | 주문시간 | 8 | HH:mm:ss |
| `result_list[].ord_resp_time` | Order response time | 주문응답시간 | 8 | HH:mm:ss |
| `result_list[].ord_stat` | Order status name | 주문상태명 | 25 |   |
| `result_list[].rsrv_tp` | Reserved order type | 예약주문구분 | 12 | 0: normal, 1: reserved |
| `result_list[].natn_nm` | Country name | 국가명 | 40 |   |

<a id="ust21070"></a>

## `ust21070` · `ledger_balance()` — US Ledger Balance

미국주식 원장잔고확인 · `POST /api/us/acnt`

```python
api.us.account.ledger_balance()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stex_tp` | Exchange type | 거래소구분 |  | 2 | ND:NASDAQ,NY:NYSE,NA:AMEX |
| `stk_cd` | Stock code | 종목코드 |  | 12 | All if omitted |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `crnc_code` | Currency code | 통화코드 | 3 | USD |
| `tot_evlt_amt` | Total valuation amount | 총평가금액 | 15 |   |
| `tot_prch_amt` | Total purchase amount | 총매입금액 | 15 |   |
| `tot_pl_amt` | Total P/L amount | 총손익금액 | 15 |   |
| `tot_pl_rt` | Total return rate | 총수익율 | 8 |   |
| `tdy_book_amt` | Today's realized P/L purchase amount | 당일실현손익매입금액 | 15 |   |
| `tdy_pl_amt` | Today's realized P/L | 당일실현손익 | 15 |   |
| `tdy_pl_rt` | Today's realized P/L rate (%) | 당일실현손익율(%) | 8 |   |
| `tot_evlt_amt_krw` | Total valuation amount (KRW) | 총평가금액(원) | 15 |   |
| `tot_prch_amt_krw` | Total purchase amount (KRW) | 총매입금액(원) | 15 |   |
| `tot_pl_amt_krw` | Total P/L amount (KRW) | 총손익금액(원) | 15 |   |
| `tdy_book_amt_krw` | Today's realized P/L purchase amount (KRW) | 당일실현손익매입금액(원) | 15 |   |
| `tdy_pl_amt_krw` | Today's realized P/L (KRW) | 당일실현손익(원) | 15 |   |
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].stex_nm` | Exchange name | 거래소명 | 30 |   |
| `result_list[].crnc_code` | Currency code | 통화코드 | 3 |   |
| `result_list[].stk_cd` | Stock code | 종목코드 | 12 |   |
| `result_list[].frgn_stk_nm` | Stock name | 종목명 | 50 |   |
| `result_list[].qty` | Quantity | 결제기준수량 | 12 |   |
| `result_list[].poss_qty` | Holding quantity | 보유수량 | 12 |   |
| `result_list[].sell_alowq` | Sellable quantity | 매도가능수량 | 12 |   |
| `result_list[].pred_cntr_sellq` | Previous-day sell quantity | 전일매도수량 | 12 |   |
| `result_list[].pred_cntr_buyq` | Previous-day buy quantity | 전일매수수량 | 12 |   |
| `result_list[].tdy_cntr_sellq` | Today's sell quantity | 금일매도수량 | 12 |   |
| `result_list[].tdy_cntr_buyq` | Today's buy quantity | 금일매수수량 | 12 |   |
| `result_list[].frgn_stk_book_uv` | Purchase unit price | 매입단가 | 12 |   |
| `result_list[].now_pric` | Current price | 현재가 | 12 |   |
| `result_list[].evlt_amt` | Valuation amount | 평가금액 | 12 |   |
| `result_list[].pl_amt` | P/L amount | 손익금액 | 12 |   |
| `result_list[].pl_rt` | P/L rate | 손익율(%) | 8 |   |
| `result_list[].evlt_amt_krw` | Valuation amount (KRW) | 평가금액(원) | 12 |   |
| `result_list[].pl_amt_krw` | P/L amount (KRW) | 손익금액(원) | 12 |   |
| `result_list[].natn_nm` | Country name | 국가명 | 40 |   |
| `result_list[].exch_rate` | Exchange rate | 환율 | 12 |   |
| `result_list[].frgn_stk_book_uv_krw` | Purchase unit price (KRW) | 매입단가(원) | 12 |   |
| `result_list[].now_pric_krw` | Current price (KRW) | 현재가(원) | 12 |   |
| `result_list[].frgn_stk_book_amt` | Purchase amount | 매입금액 | 12 |   |
| `result_list[].frgn_stk_book_amt_krw` | Purchase amount (KRW) | 매입금액(원) | 12 |   |

<a id="ust21100"></a>

## `ust21100` · `transaction_history()` — US Transaction History

미국주식 거래내역 · `POST /api/us/acnt`

```python
api.us.account.transaction_history()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `strt_dt` | Start date | 시작일자 |  | 8 | YYYYMMDD |
| `end_dt` | End date | 종료일자 |  | 8 | YYYYMMDD |
| `tp` | Type | 구분 |  | 1 | 0: all, 1: deposits/withdrawals, 2: stock inflow/outflow, 3: trades, 4: buy, 5: sell, F: currency exchange, M: deposits/withdrawals + currency exchange (channel only), G: currency exchange buy, H: currency exchange sell, I: currency exchange settlement deposit, J: currency exchange settlement withdrawal, 6: deposit, 7: withdrawal 8: dividend deposit K: currency exchange + currency exchange settlement deposits/withdrawals |
| `stex_tp` | Exchange type | 거래소구분 |  | 2 | ND:NASDAQ,NY:NYSE,NA:AMEX |
| `stk_cd` | Stock code | 종목코드 |  | 12 |   |
| `krw_repl_skip_yn` | KRW substitute deposit/withdrawal exclusion flag | 원화대용입출금제외여부 |  | 1 | Y: excluded,N: not excluded |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `acnt_print` | Account number (for display) | 계좌번호 | 62 | Account number for display |
| `sell_sum` | Total sell | 매도합계 | 15 |   |
| `buy_sum` | Buy total | 매수합계 | 15 |   |
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].deal_dt` | Transaction date | 거래일자 | 8 |   |
| `result_list[].deal_kind_nm` | Transaction kind name | 거래종류명 | 20 |   |
| `result_list[].rmrk_nm` | Remarks | 적요명 | 60 |   |
| `result_list[].deal_amt` | Transaction amount | 거래금액 | 15 |   |
| `result_list[].tax_tot_amt` | Income/resident tax | 소득/주민세 | 15 | Previously: total tax |
| `result_list[].exct_amt` | Settlement amount | 정산금액 | 15 |   |
| `result_list[].uncl_ocr` | Receivable occurrence | 미수(원/주) | 30 |   |
| `result_list[].fc_uncl_ocr` | Receivable (foreign currency) | 미수(외) | 15 |   |
| `result_list[].entra_remn` | Deposit balance | 예수금잔고 | 15 |   |
| `result_list[].deal_no` | Transaction number | 거래번호 | 9 |   |
| `result_list[].stk_nm` | Stock name | 종목명 | 40 |   |
| `result_list[].deal_qty` | Transaction quantity | 거래수량 | 30 |   |
| `result_list[].fc_deal_tax` | Transaction tax (foreign currency) | 거래세(외) | 15 |   |
| `result_list[].frgn_pay_txam` | Foreign tax paid (foreign currency) | 외국납부세액(외) | 15 |   |
| `result_list[].rpym_sum` | Total repayment | 변제합 | 15 |   |
| `result_list[].fc_rpym_sum` | Repayment total (foreign currency) | 변제합(외) | 30 |   |
| `result_list[].fc_entra` | Foreign currency deposit | 외화예수금잔고 | 15 |   |
| `result_list[].mdia_nm` | Media type name | 메체구분명 | 20 |   |
| `result_list[].orig_deal_no` | Original transaction number | 원거래번호 | 9 |   |
| `result_list[].stk_cd` | Stock code | 종목코드 | 12 |   |
| `result_list[].uv_exrt` | Trade unit price/exchange rate | 거래단가/환율 | 20 |   |
| `result_list[].fc_cmsn` | Commission (foreign currency) | 수수료(외) | 15 |   |
| `result_list[].fc_exct_amt` | Settlement amount (foreign currency) | 정산금액(외) | 15 |   |
| `result_list[].dly_sum` | Overdue total | 연체합 | 15 |   |
| `result_list[].fc_dly_sum` | Overdue total (foreign currency) | 연체합(외) | 15 |   |
| `result_list[].vlbl_nowrm` | Securities balance | 유가금잔 | 30 |   |
| `result_list[].stex_nm` | Exchange name | 거래소구분명 | 20 |   |
| `result_list[].fc_deal_amt` | Transaction amount (foreign currency) | 거래금액(외) | 15 |   |
| `result_list[].proc_time` | Processing time | 처리시간 | 111 |   |
| `result_list[].crnc_code` | Currency code | 통화코드 | 3 |   |

<a id="ust21110"></a>

## `ust21110` · `overseas_deposit()` — Overseas Stock Deposit

해외주식 예수금 · `POST /api/us/acnt`

```python
api.us.account.overseas_deposit()
```

**Request**

No request fields.

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `krw_entra` | KRW deposit | 원화예수금 | 15 |   |
| `ch_uncla` | Cash receivable | 현금미수금 | 15 |   |
| `etc_loana` | Other loans | 기타대여금 | 15 |   |
| `result_list` (list) | Result list | 결과리스트 |  | 50 |
| `result_list[].crnc_code` | Currency code | 통화코드 | 3 |   |
| `result_list[].crnc_nm` | Currency name | 통화명 | 20 |   |
| `result_list[].fc_entra` | Foreign currency deposit | 외화예수금 | 15 |   |
| `result_list[].fc_pymn_alowa` | Foreign currency withdrawable amount | 외화출금가능금액 | 15 |   |
| `result_list[].futr_repl_profa` | Futures substitute margin | 선물대용증거금 | 15 |   |
| `result_list[].fc_booka` | Foreign currency book amount | 외화장부금액 | 15 |   |
| `result_list[].fc_ord_alowa` | Foreign currency orderable amount | 외화주문가능금액 | 15 |   |
| `result_list[].futr_profa_booka` | Futures margin book amount | 선물증거금장부금액 | 15 |   |
| `result_list[].fc_ch_uncla` | Foreign currency cash receivable | 외화현금미수금 | 15 |   |
| `result_list[].fc_etc_loana` | Foreign currency other loans | 외화기타대여금 | 15 |   |

<a id="ust21111"></a>

## `ust21111` · `krw_withdrawable_amount()` — KRW Withdrawable Amount (incl. KRW Collateral)

원화출금가능 금액 조회(원화대용 포함) · `POST /api/us/acnt`

```python
api.us.account.krw_withdrawable_amount()
```

**Request**

No request fields.

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `rgst_abnd_tp` | KRW substitute registration/cancellation type | 원화대용등록해지구분 | 1 | KRW substitute agreement registration status 1: applied,2: terminated or not applied |
| `krw_pymn_alow_amt` | KRW withdrawable amount | 원화출금가능금액 | 15 | KRW withdrawable amount including KRW substitute |
| `krw_repl_abnd_amt` | KRW substitute releasable amount | 원화대용해지가능금액 | 15 |   |

<a id="ust21120"></a>

## `ust21120` · `deposit_valuation_by_currency()` — Deposit and Securities Valuation by Currency

통화별 예수금 및 증권 평가금현황 · `POST /api/us/acnt`

```python
api.us.account.deposit_valuation_by_currency()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `cmsn_incl_tp` | Commission inclusion type | 수수료포함구분 |  | 1 | 0: exclude, 1: include |
| `exrt_tp` | Exchange rate type | 환율구분 |  | 1 | 0: base exchange rate, 1: account exchange rate, 2: previous-day final exchange rate |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `won_entr` | KRW deposit | 예수금 | 12 | Unit: KRW, 12-digit number left-padded with 0 |
| `aset_evlt_amt` | Estimated KRW assets | 원화추정자산 | 12 | Unit: KRW, 12-digit number left-padded with 0 |
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].crnc_code` | Currency code | 통화코드 | 3 |   |
| `result_list[].fx_entr` | Foreign currency deposit | 외화예수금 | 12 | Includes the decimal point and 2 decimal places |
| `result_list[].evlt_amt` | Valuation amount | 해외증권평가금 | 15 | Includes the decimal point and 2 decimal places |
| `result_list[].crnc_rt` | Base exchange rate | 기준환율 | 12 | Includes the decimal point and 2 decimal places |
| `result_list[].chg_entr` | Currency exchange deposit | 환전예수금 | 12 | Unit: KRW, 12-digit number left-padded with 0 |
| `result_list[].chg_evlt_amt` | Currency exchange valuation amount | 환전평가금 | 12 | Unit: KRW, 12-digit number left-padded with 0 |
| `result_list[].evlt_amt_wght` | Valuation amount weight | 평가금액비중 | 7 | Number formatted to 2 decimal places |

<a id="ust21121"></a>

## `ust21121` · `ledger_valuation()` — Overseas Securities Ledger Valuation

해외증권 원장 평가금액현황 · `POST /api/us/acnt`

```python
api.us.account.ledger_valuation()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `cmsn_incl_tp` | Commission inclusion type | 수수료포함구분 |  | 1 | 0: exclude, 1: include |
| `exrt_tp` | Exchange rate type | 환율구분 |  | 1 | 0: base exchange rate, 1: account exchange rate, 2: previous-day final exchange rate |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].natn_nm` | Country name | 국가명 | 20 |   |
| `result_list[].stex_nm` | Exchange name | 거래소코드명 | 20 |   |
| `result_list[].crnc_code` | Currency code | 통화코드 | 3 |   |
| `result_list[].crnc_nm` | Currency name | 통화코드명 | 20 |   |
| `result_list[].evlt_amt` | Valuation amount | 평가금액 | 15 |   |
| `result_list[].chg_evlt_amt` | Currency exchange valuation amount | 환전평가금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `result_list[].pl_rt` | P/L rate | 평가수익율(%) | 12 | Unit: %, signed percentage formatted to 2 decimal places |
| `result_list[].pl_amt` | P/L amount | 평가손익 | 15 |   |
| `result_list[].chg_profit_amt` | Currency exchange valuation P/L | 환전평가손익 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `result_list[].evlt_amt_wght` | Valuation amount weight | 평가금액비중 | 7 | Number formatted to 2 decimal places |

<a id="ust21131"></a>

## `ust21131` · `valuation_on_date()` — Overseas Securities Valuation on a Date

해외증권 특정일 평가금액 · `POST /api/us/acnt`

```python
api.us.account.valuation_on_date(base_dt=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `base_dt` | Base date | 기준일자 | Y | 8 | YYYYMMDD |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].natn_nm` | Country name | 국가명 | 20 |   |
| `result_list[].stex_nm` | Exchange name | 거래소코드명 | 20 |   |
| `result_list[].crnc_code` | Currency code | 통화코드 | 3 |   |
| `result_list[].crnc_nm` | Currency name | 통화코드명 | 20 |   |
| `result_list[].evlt_amt` | Valuation amount | 평가금액 | 12 | Unit: USD, number formatted to 2 decimal places |
| `result_list[].chg_evlt_amt` | Currency exchange valuation amount | 환전평가금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `result_list[].pl_rt` | P/L rate | 평가수익율(%) | 12 | Unit: %, signed percentage formatted to 2 decimal places |
| `result_list[].pl_amt` | P/L amount | 평가손익 | 12 | Unit: USD, number formatted to 2 decimal places |
| `result_list[].chg_profit_amt` | Currency exchange valuation P/L | 환전평가손익 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `result_list[].evlt_amt_wght` | Valuation amount weight | 평가금액비중 | 7 | Number formatted to 2 decimal places |

<a id="ust21132"></a>

## `ust21132` · `deposit_valuation_by_currency_on_date()` — Deposit and Valuation by Currency on a Date

특정일 통화별 예수금 및 증권 평가금 · `POST /api/us/acnt`

```python
api.us.account.deposit_valuation_by_currency_on_date(base_dt=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `base_dt` | Base date | 기준일자 | Y | 8 | YYYYMMDD |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `won_entr` | KRW deposit | 예수금 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `tot_evlt_amt` | Total valuation amount | 총평가금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `book_amt` | Total purchase amount | 총매입금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `tot_pl` | Total P/L | 총손익금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `tot_pl_rt` | Total return rate | 총수익률 | 12 | Unit: %, signed percentage formatted to 2 decimal places |
| `aset_evlt_amt` | Estimated KRW assets | 원화추정자산 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].crnc_code` | Currency code | 통화코드 | 3 |   |
| `result_list[].fx_entr` | Foreign currency deposit | 외화예수금 | 12 | Includes the decimal point and 2 decimal places |
| `result_list[].evlt_amt` | Valuation amount | 해외증권평가금 | 12 | Includes the decimal point and 2 decimal places |
| `result_list[].crnc_rt` | Base exchange rate | 기준환율 | 12 | Includes the decimal point and 2 decimal places |
| `result_list[].chg_entr` | Currency exchange deposit | 환전예수금 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `result_list[].chg_evlt_amt` | Currency exchange valuation amount | 환전평가금 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `result_list[].evlt_amt_wght` | Valuation amount weight | 평가금액비중 | 7 | Number formatted to 2 decimal places |

<a id="ust21150"></a>

## `ust21150` · `daily_order_executions()` — US Daily Order Executions

미국주식 일별 주문체결내역 · `POST /api/us/acnt`

```python
api.us.account.daily_order_executions(query_tp=..., slby_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `ord_dt` | Order date | 주문일자 |  | 8 | Queries today's date if omitted |
| `query_tp` | Query type | 조회구분 | Y | 1 | 1: order sequence, 2: reverse order sequence, 3: unfilled order sequence, 4: unfilled reverse, 5: executed order sequence, 6: executed reverse |
| `slby_tp` | Sell/buy type | 매도수구분 | Y | 1 | 0: all, 1: sell, 2: buy |
| `stex_tp` | Exchange type | 거래소구분 |  | 2 | ND:NASDAQ,NY:NYSE,NA:AMEX |
| `stk_cd` | Stock code | 종목코드 |  | 12 | All if omitted |
| `oppo_trde_tp` | Forced liquidation type | 반대매매구분 |  | 1 | %: all, 0: normal, 1: forced liquidation |
| `fr_ord_no` | Start order number | 시작주문번호 |  | 9 |   |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].ord_no` | Order number | 주문번호 | 9 |   |
| `result_list[].crnc_code` | Currency code | 통화코드 | 3 |   |
| `result_list[].stk_cd` | Stock code | 종목코드 | 12 |   |
| `result_list[].isin_code` | International standard code | 국제표준코드 | 12 |   |
| `result_list[].frgn_trde_tp` | Trade type | 매매구분 | 40 |   |
| `result_list[].ord_qty` | Order quantity | 주문수량 | 12 | Unit: 1 share, 12-digit number left-padded with 0 |
| `result_list[].cntr_qty` | Executed quantity | 체결수량 | 12 | Unit: 1 share, 12-digit number left-padded with 0 |
| `result_list[].mdfy_qty` | Modification quantity | 정정수량 | 12 | Unit: 1 share, 12-digit number left-padded with 0 |
| `result_list[].cncl_qty` | Cancel quantity | 취소수량 | 12 | Unit: 1 share, 12-digit number left-padded with 0 |
| `result_list[].frgn_msg_code` | Overseas message code | 해외메세지코드 | 8 |   |
| `result_list[].rsrv_tp` | Reserved order type | 예약구분 | 12 |   |
| `result_list[].oppo_trde_tp_nm` | Forced liquidation type name | 반대매매구분명 | 20 |   |
| `result_list[].comm_ord_tp_nm` | Communication order type name | 통신주문구분명 | 20 |   |
| `result_list[].ord_time` | Order time | 주문시간 | 8 | HH:mm:ss |
| `result_list[].crnc_nm` | Currency name | 통화코드명 | 20 |   |
| `result_list[].stex_nm` | Exchange name | 거래소코드명 | 20 |   |
| `result_list[].frgn_stk_nm` | Stock name | 종목명 | 50 |   |
| `result_list[].slby_tp_nm` | Sell/buy type name | 매도매수구분명 | 4 |   |
| `result_list[].ord_uv` | Order price | 주문단가 | 12 | Unit: USD, number formatted to 4 decimal places |
| `result_list[].stop_pric` | Stop price | STOP가격 | 12 | Unit: USD, number formatted to 4 decimal places |
| `result_list[].cntr_uv` | Execution unit price | 체결단가 | 12 | Unit: USD, number formatted to 4 decimal places |
| `result_list[].mdfy_uv` | Modified price | 정정단가 | 12 | Unit: USD, number formatted to 4 decimal places |
| `result_list[].ord_remnq` | Order remaining quantity | 주문잔량 | 12 | Unit: 1 share, 12-digit number left-padded with 0 |
| `result_list[].ord_stat_nm` | Order status name | 주문상태명 | 25 |   |
| `result_list[].text1` | Rejection reason | 거부사유 | 80 |   |
| `result_list[].inpt_chnl_tp` | Input channel type name | 입력매체구분명 | 20 |   |
| `result_list[].ord_resp_time` | Order response time | 주문응답수신시간 | 8 | HH:mm:ss |
| `result_list[].cntr_time` | Execution time | 체결시간 | 8 |   |

<a id="ust21160"></a>

## `ust21160` · `deposit_detail()` — US Deposit Detail

미국주식 예수금 상세 · `POST /api/us/acnt`

```python
api.us.account.deposit_detail()
```

**Request**

No request fields.

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `won_entr` | KRW deposit | 원화 예수금 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `won_dfr_amt` | Receivable | 미수금 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `won_etc_loana` | Other loans | 기타 대여금 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `krw_ord_set_amt` | Overseas KRW order set amount | 해외원화주문설정금 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `usd_exch_rate` | Sell exchange rate (USD) | 매도환율(USD) | 12 | Number with thousands separators, formatted to 2 decimal places |
| `d0_setl_dt` | D0 domestic settlement date | D0 국내결제일자 | 8 | YYYYMMDD |
| `d0_won_conv_alow_ch` | D0 estimated KRW-converted withdrawable amount | D0 원화환산추정인출가능금 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `d0_usd_fx_entr` | D0 foreign currency deposit (USD) | D0 외화예수금(USD) | 15 |   |
| `d1_setl_dt` | D1 domestic settlement date | D1 국내결제일자 | 8 |   |
| `d1_won_conv_alow_ch` | D1 estimated KRW-converted withdrawable amount | D1 원화환산추정인출가능금 | 15 |   |
| `d1_usd_fx_entr` | D1 foreign currency deposit (USD) | D1 외화예수금(USD) | 15 |   |
| `d1_usd_exct_amt` | D1 overseas settlement amount (USD) | D1 해외정산금(USD) | 15 |   |
| `d1_usd_buy_excta` | D1 overseas buy settlement amount (USD) | D1 해외매수정산금(USD) | 15 |   |
| `d1_usd_sell_excta` | D1 overseas sell settlement amount (USD) | D1 해외매도정산금(USD) | 15 |   |
| `d2_setl_dt` | D2 domestic settlement date | D2 국내결제일자 | 8 | YYYYMMDD |
| `d2_won_conv_alow_ch` | D2 estimated KRW-converted withdrawable amount | D2 원화환산추정인출가능금 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `d2_usd_fx_entr` | D2 foreign currency deposit (USD) | D2 외화예수금(USD) | 15 |   |
| `d2_usd_exct_amt` | D2 overseas settlement amount (USD) | D2 해외정산금(USD) | 15 |   |
| `d2_usd_buy_excta` | D2 overseas buy settlement amount (USD) | D2 해외매수정산금(USD) | 15 |   |
| `d2_usd_sell_excta` | D2 overseas sell settlement amount (USD) | D2 해외매도정산금(USD) | 15 |   |
| `d3_setl_dt` | D3 domestic settlement date | D3 국내결제일자 | 8 | YYYYMMDD |
| `d3_won_conv_alow_ch` | D3 estimated KRW-converted withdrawable amount | D3 원화환산추정인출가능금 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `d3_usd_fx_entr` | D3 foreign currency deposit (USD) | D3 외화예수금(USD) | 15 |   |
| `d3_usd_exct_amt` | D3 overseas settlement amount (USD) | D3 해외정산금(USD) | 15 |   |
| `d3_usd_buy_excta` | D3 overseas buy settlement amount (USD) | D3 해외매수정산금(USD) | 15 |   |
| `d3_usd_sell_excta` | D3 overseas sell settlement amount (USD) | D3 해외매도정산금(USD) | 15 |   |
| `d4_setl_dt` | D4 domestic settlement date | D4 국내결제일자 | 8 | YYYYMMDD |
| `d4_won_conv_alow_ch` | D4 estimated KRW-converted withdrawable amount | D4 원화환산추정인출가능금 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `d4_usd_fx_entr` | D4 foreign currency deposit (USD) | D4 외화예수금(USD) | 15 |   |
| `d4_usd_exct_amt` | D4 overseas settlement amount (USD) | D4 해외정산금(USD) | 15 |   |
| `d4_usd_buy_excta` | D4 overseas buy settlement amount (USD) | D4 해외매수정산금(USD) | 15 |   |
| `d4_usd_sell_excta` | D4 overseas sell settlement amount (USD) | D4 해외매도정산금(USD) | 15 |   |

<a id="ust21170"></a>

## `ust21170` · `today_realized_pnl_by_stock()` — US Today Realized P&L by Stock

미국주식 당일 종목별 실현손익 · `POST /api/us/acnt`

```python
api.us.account.today_realized_pnl_by_stock(fc_krw_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `fc_krw_tp` | Foreign currency/KRW type | 외화원화구분 | Y | 1 | 0: foreign currency, 1: KRW |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `crnc_code` | Currency code | 통화코드 | 3 | All exchanges KRW |
| `tot_evlt_amt` | Total valuation amount | 총평가금액 | 15 | Number formatted to 4 decimal places |
| `tot_prch_amt` | Total purchase amount | 총매입금액 | 15 | Number formatted to 4 decimal places |
| `tot_pl_amt` | Total P/L amount | 총손익금액 | 15 | Number formatted to 4 decimal places |
| `tot_pl_rt` | Total return rate | 총수익율 | 8 | Unit: %, signed percentage formatted to 2 decimal places |
| `tdy_pl_amt` | Today's realized P/L | 당일실현손익 | 15 | Number formatted to 4 decimal places |
| `prsm_aseta_krw` | Estimated assets (KRW) | 추정자산(원) | 15 | Unit: KRW, 15-digit number left-padded with 0 |
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].stex_nm` | Exchange name | 거래소명 | 30 |   |
| `result_list[].crnc_code` | Currency code | 통화코드 | 3 |   |
| `result_list[].stk_cd` | Stock code | 종목코드 | 12 |   |
| `result_list[].frgn_stk_nm` | Stock name | 종목명 | 50 |   |
| `result_list[].tdy_pl_amt` | Today's realized P/L | 당일실현손익금액 | 15 | Number formatted to 4 decimal places |
| `result_list[].evlt_pl_amt` | Valuation P/L amount | 평가손익금액 | 15 | Number formatted to 4 decimal places |
| `result_list[].evlt_pl_rt` | Valuation return rate (%) | 평가수익율(%) | 8 | Unit: %, signed percentage formatted to 2 decimal places |
| `result_list[].prch_uv` | Purchase unit price | 매입단가 | 12 | Number formatted to 4 decimal places |
| `result_list[].poss_qty` | Holding quantity | 보유수량 | 12 | Unit: 1 share, 12-digit number left-padded with 0 |
| `result_list[].sell_alowq` | Sellable quantity | 매도가능수량 | 12 | Unit: 1 share, 12-digit number left-padded with 0 |
| `result_list[].now_pric` | Current price | 현재가 | 12 | Number formatted to 4 decimal places |
| `result_list[].prch_amt` | Purchase amount | 매입금액 | 15 | Number formatted to 4 decimal places |
| `result_list[].evlt_amt` | Valuation amount | 평가금액 | 15 | Number formatted to 4 decimal places |
| `result_list[].prch_exrt` | Purchase exchange rate | 매입환율 | 12 | Number formatted to 2 decimal places |
| `result_list[].sell_exrt` | Sell exchange rate | 매도환율 | 12 | Number formatted to 2 decimal places |
| `result_list[].krw_chg_dfrn_pl_amt` | FX gain/loss (KRW) | 환차손익(원) | 15 | Unit: KRW, 15-digit number left-padded with 0 |
| `result_list[].krw_chg_pl_amt` | Realized FX P/L (KRW) | 환실현손익(원) | 15 | Unit: KRW, 15-digit number left-padded with 0 |
| `result_list[].evlt_amt_cmsn` | Valuation amount commission | 평가금액수수료 | 12 | Number formatted to 4 decimal places |
| `result_list[].evlt_amt_tax` | Valuation amount tax | 평가금액세금 | 12 | Number formatted to 4 decimal places |
| `result_list[].natn_nm` | Country name | 국가명 | 40 |   |

<a id="ust21180"></a>

## `ust21180` · `orders_by_period()` — US Orders by Period

미국주식 기간별 주문내역 · `POST /api/us/acnt`

```python
api.us.account.orders_by_period(strt_dt=..., end_dt=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `strt_dt` | Start date | 시작주문일자 | Y | 8 | YYYYMMDD |
| `end_dt` | End date | 종료주문일자 | Y | 8 | YYYYMMDD |
| `slby_tp` | Sell/buy type | 매도수구분 |  | 1 | 0: all (default), 1: sell, 2: buy |
| `stex_tp` | Exchange type | 거래소구분 |  |  | ND:NASDAQ,NY:NYSE,NA:AMEX |
| `stk_cd` | Stock code | 종목코드 |  | 12 | All if omitted |
| `oppo_trde_tp` | Forced liquidation type | 반대매매구분 |  | 1 | %: all, 0: normal, 1: forced liquidation |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].ord_dt` | Order date | 주문일 | 8 | YYYYMMDD |
| `result_list[].ord_no` | Order number | 주문번호 | 9 |   |
| `result_list[].crnc_code` | Currency code | 해당통화코드 | 3 |   |
| `result_list[].stk_cd` | Stock code | 종목코드 | 12 |   |
| `result_list[].trde_tp` | Trade type | 매매구분 | 40 |   |
| `result_list[].ord_qty` | Order quantity | 주문수량 | 12 | Unit: 1 share, 12-digit number left-padded with 0 |
| `result_list[].cntr_qty` | Executed quantity | 체결수량 | 12 | Unit: 1 share, 12-digit number left-padded with 0 |
| `result_list[].mdfy_qty` | Modification quantity | 정정수량 | 12 | Unit: 1 share, 12-digit number left-padded with 0 |
| `result_list[].cncl_qty` | Cancel quantity | 취소수량 | 12 | Unit: 1 share, 12-digit number left-padded with 0 |
| `result_list[].rsrv_tp` | Reserved order type | 예약구분 | 12 |   |
| `result_list[].oppo_trde_tp_nm` | Forced liquidation type name | 반대매매구분명 | 20 |   |
| `result_list[].inpt_chnl_tp_nm` | Input channel name | 입력매체명 | 20 |   |
| `result_list[].ord_time` | Order time | 주문시간 | 8 | HH:mm:ss |
| `result_list[].crnc_nm` | Currency name | 통화명 | 20 |   |
| `result_list[].stex_nm` | Exchange name | 거래소명 | 20 |   |
| `result_list[].stk_nm` | Stock name | 종목명 | 50 |   |
| `result_list[].slby_tp_nm` | Sell/buy type name | 매도매수구분명 | 20 | "1: sell |
| `result_list[].ord_uv` | Order price | 주문단가 | 12 | Unit: USD, number formatted to 4 decimal places |
| `result_list[].stop_pric` | Stop price | STOP가격 | 12 | Unit: USD, number formatted to 4 decimal places |
| `result_list[].cntr_uv` | Execution unit price | 체결단가 | 12 | Unit: USD, number formatted to 4 decimal places |
| `result_list[].mdfy_uv` | Modified price | 정정단가 | 12 | Unit: USD, number formatted to 4 decimal places |
| `result_list[].ord_remnq` | Order remaining quantity | 주문잔량 | 12 | Unit: 1 share, 12-digit number left-padded with 0 |
| `result_list[].cntr_amt` | Execution amount | 체결금액 | 12 |   |
| `result_list[].comm_ord_tp_nm` | Communication order type name | 통신주문구분명 | 20 |   |

<a id="ust21510"></a>

## `ust21510` · `today_order_executions()` — US Today Order Executions

미국주식 당일 주문체결 확인 · `POST /api/us/acnt`

```python
api.us.account.today_order_executions()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `slby_tp` | Sell/buy type | 매도매수구분 |  | 1 | 0: all, 1: sell, 2: buy |
| `stex_tp` | Exchange type | 거래소구분 |  | 2 | When a stock code is entered |
| `stk_cd` | Stock code | 종목코드 |  | 12 | All if omitted |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 조회결과리스트 |  |   |
| `result_list[].ord_no` | Order number | 주문번호 | 9 |   |
| `result_list[].orig_ord_no` | Original order number | 원주문번호 | 9 |   |
| `result_list[].stex_nm` | Exchange name | 거래소명 | 30 |   |
| `result_list[].crnc_code` | Currency code | 통화코드 | 3 |   |
| `result_list[].stk_cd` | Stock code | 종목코드 | 12 |   |
| `result_list[].frgn_stk_nm` | Stock name | 종목명 | 50 |   |
| `result_list[].frgn_trde_tp` | Trade type | 매매구분 | 2 | 00: limit, 03: market, 11: Enhanced Limit Order, 12: Special Limit Order, 30: Limit On Close, 33: Market On Close, 34: Stop Limit, 35: Stop Market, 36: VWAP, 37: TWAP |
| `result_list[].frgn_trde_nm` | Trade type name | 매매구분명 | 30 |   |
| `result_list[].slby_tp` | Sell/buy type | 매도매수구분 | 1 | 1: sell, 2: buy |
| `result_list[].slby_tp_nm` | Sell/buy type name | 매도매수구분명 | 4 |   |
| `result_list[].ord_qty` | Order quantity | 주문수량 | 12 | Unit: 1 share, 12-digit number left-padded with 0 |
| `result_list[].ord_uv` | Order price | 주문단가 | 12 | Unit: USD, number formatted to 4 decimal places |
| `result_list[].stop_pric` | Stop price | STOP가격 | 12 | Unit: USD, number formatted to 4 decimal places |
| `result_list[].cntr_qty` | Executed quantity | 체결수량 | 12 | Unit: 1 share, 12-digit number left-padded with 0 |
| `result_list[].cntr_uv` | Execution unit price | 체결단가 | 12 | Unit: USD, number formatted to 4 decimal places |
| `result_list[].cnfm_qty` | Confirmed quantity | 확인수량 | 12 | Unit: 1 share, 12-digit number left-padded with 0 |
| `result_list[].ord_remnq` | Order remaining quantity | 주문잔량 | 12 | Unit: 1 share, 12-digit number left-padded with 0 |
| `result_list[].ord_time` | Order time | 주문시간 | 8 | HH:mm:ss |
| `result_list[].ord_resp_time` | Order response time | 주문응답시간 | 8 | HH:mm:ss |
| `result_list[].ord_stat` | Order status name | 주문상태명 | 25 |   |
| `result_list[].rsrv_tp` | Reserved order type | 예약주문구분 | 12 | 0: normal, 1: reserved |
| `result_list[].natn_nm` | Country name | 국가명 | 40 |   |
| `result_list[].cntr_time` | Execution time | 체결시간 | 8 |   |

<a id="ust21530"></a>

## `ust21530` · `realized_pnl()` — US Realized P&L

미국주식 실현손익 · `POST /api/us/acnt`

```python
api.us.account.realized_pnl()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `strt_dt` | Start date | 시작일자 |  | 8 | YYYYMMDD |
| `end_dt` | End date | 종료일자 |  | 8 | YYYYMMDD |
| `fc_krw_tp` | Foreign currency/KRW type | 외화원화구분 |  | 1 | 0: foreign currency, 1: KRW |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `tot_sell_amt` | Total sell amount | 총매도금액 | 15 |   |
| `tot_buy_amt` | Total buy amount | 총매수금액 | 15 |   |
| `tot_cmsn_tax` | Total commission and taxes | 총수수료제세금 | 15 |   |
| `tot_exct_amt` | Total settlement amount | 총정산금액 | 15 |   |
| `tot_pl_amt` | Total P/L amount | 총손익금액 | 15 |   |
| `tot_pl_rt` | Total return rate | 총실현수익률(%) | 12 |   |
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].sell_dt` | Sell date | 매도일자 | 8 |   |
| `result_list[].stk_cd` | Stock code | 종목코드 | 12 |   |
| `result_list[].frgn_stk_nm` | Stock name | 종목명 | 50 |   |
| `result_list[].sell_qty` | Sell quantity | 청산수량 | 12 |   |
| `result_list[].avg_buy_uv` | Average purchase price | 매입평균가 | 15 |   |
| `result_list[].buy_amt` | Buy amount | 매입금액 | 15 |   |
| `result_list[].avg_sell_uv` | Average sell price | 매도평균가 | 15 |   |
| `result_list[].sell_amt` | Sell amount | 매도금액 | 15 |   |
| `result_list[].cmsn_tax` | Commission and taxes | 수수료제세금 | 15 |   |
| `result_list[].pl_amt` | P/L amount | 손익금액 | 15 |   |
| `result_list[].pl_rt` | P/L rate | 실현수익률(%) | 12 |   |
| `result_list[].prch_exrt` | Purchase exchange rate | 매입환율 | 12 |   |
| `result_list[].sell_exrt` | Sell exchange rate | 매도환율 | 12 |   |
| `result_list[].krw_chg_dfrn_pl_amt` | FX gain/loss (KRW) | 환차손익(원) | 15 |   |
| `result_list[].krw_chg_pl_amt` | Realized FX P/L (KRW) | 환실현손익(원) | 15 |   |
| `result_list[].comm_ord_tp` | Communication type | 매체구분 | 2 |   |
| `result_list[].stex_nm` | Exchange name | 거래소명 | 30 |   |
| `result_list[].natn_nm` | Country name | 국가명 | 40 |   |

<a id="ust21610"></a>

## `ust21610` · `today_trades()` — US Today Trades

미국주식 당일매매 · `POST /api/us/acnt`

```python
api.us.account.today_trades(qry_tp=..., fc_krw_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `base_dt` | Base date | 기준일자 |  | 8 | YYYYMMDD |
| `qry_tp` | Query type | 조회구분 | Y | 1 | 0: same-day sells against same-day buys, 1: all same-day sells |
| `fc_krw_tp` | Foreign currency/KRW type | 외화원화구분 | Y | 1 | 0: foreign currency, 1: KRW |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `tot_sell_amt` | Total sell amount | 총매도금액 | 15 | Unit: USD, number formatted to 4 decimal places |
| `tot_buy_amt` | Total buy amount | 총매수금액 | 15 | Unit: USD, number formatted to 4 decimal places |
| `tot_cmsn_altx` | Total commission and taxes | 총수수료제세금 | 15 | Unit: USD, number formatted to 4 decimal places |
| `tot_exct_amt` | Total settlement amount | 총정산금액 | 15 | Unit: USD, number formatted to 4 decimal places |
| `tot_pl_amt` | Total P/L amount | 총실현손익 | 15 | Unit: USD, number formatted to 4 decimal places |
| `tot_pl_rt` | Total return rate | 총실현손익률 | 15 | Unit: %, signed percentage formatted to 2 decimal places |
| `exch_rate` | Exchange rate | 기준환율 | 15 | Number formatted to 2 decimal places |
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].stex_nm` | Exchange name | 거래소코드명 | 20 |   |
| `result_list[].stk_cd` | Stock code | 종목코드 | 12 |   |
| `result_list[].stk_nm` | Stock name | 종목명 | 50 |   |
| `result_list[].tdy_avg_buy_uv` | Today's average buy price | 금일매수평균가 | 15 | Unit: USD, number formatted to 4 decimal places |
| `result_list[].tdy_buyq` | Today's buy quantity | 금일매수수량 | 15 | Unit: 1 share, signed 15-digit number left-padded with 0 |
| `result_list[].tdy_buy_amt` | Today's purchase amount | 금일매입금액 | 15 | Unit: USD, number formatted to 4 decimal places |
| `result_list[].tdy_avg_sell_uv` | Today's average sell price | 금일매도평균가 | 15 | Unit: USD, number formatted to 4 decimal places |
| `result_list[].tdy_sellq` | Today's sell quantity | 금일매도수량 | 15 | Unit: 1 share, signed 15-digit number left-padded with 0 |
| `result_list[].tdy_sell_amt` | Today's sell amount | 금일매도금액 | 15 | Unit: USD, number formatted to 4 decimal places |
| `result_list[].cmsn_altx` | Commission and taxes | 수수료제세금 | 15 | Unit: USD, number formatted to 4 decimal places |
| `result_list[].pl_amt` | P/L amount | 실현손익 | 15 | Unit: USD, number formatted to 4 decimal places |
| `result_list[].pl_rt` | P/L rate | 실현손익률 | 15 | Unit: %, signed percentage formatted to 2 decimal places |
| `result_list[].bf_prch_uv` | Previous purchase price | 이전매입가 | 15 | Unit: USD, number formatted to 4 decimal places |
| `result_list[].exch_rate` | Exchange rate | 기준환율 | 15 | Number formatted to 2 decimal places |

<a id="ust21620"></a>

## `ust21620` · `today_trades_summary()` — US Today Trades Summary

미국주식 당일매매정리 · `POST /api/us/acnt`

```python
api.us.account.today_trades_summary(fc_krw_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stex_tp` | Exchange type | 거래소구분 |  | 2 | NA :AMEX, ND :NASDAQ, NY:NYSE |
| `stk_cd` | Stock code | 종목코드 |  | 12 | Default: all |
| `fc_krw_tp` | Foreign currency/KRW type | 외화원화구분 | Y | 1 | 0: foreign currency, 1: KRW |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].stex_nm` | Exchange name | 거래소코드명 | 20 |   |
| `result_list[].stk_cd` | Stock code | 종목코드 | 12 |   |
| `result_list[].stk_nm` | Stock name | 종목명 | 50 |   |
| `result_list[].slby_tp_nm` | Sell/buy type name | 매도수구분명 | 40 | '+' for buy,'-' for sell |
| `result_list[].crnc_code` | Currency code | 통화코드 | 3 |   |
| `result_list[].cntr_uv` | Execution unit price | 체결단가 | 12 |   |
| `result_list[].cntr_qty` | Executed quantity | 체결수량 | 12 |   |
| `result_list[].engg_amt` | Contract amount | 약정금액 | 15 |   |
| `result_list[].cmsn` | Commission | 수수료 | 15 |   |
| `result_list[].altx` | Taxes | 제세금 | 15 |   |
| `result_list[].exct_amt` | Settlement amount | 정산금액 | 15 |   |
| `result_list[].exch_rate` | Exchange rate | 환율 | 12 |   |
| `result_list[].natn_nm` | Country name | 국가명 | 40 |   |

<a id="ust21630"></a>

## `ust21630` · `today_realized_pnl()` — US Today Realized P&L

미국주식 당일 실현손익 · `POST /api/us/acnt`

```python
api.us.account.today_realized_pnl(fc_krw_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stex_tp` | Exchange type | 거래소구분 |  |  | ND:NASDAQ,NY:NYSE,NA:AMEX |
| `stk_cd` | Stock code | 종목코드 |  | 12 |   |
| `fc_krw_tp` | Foreign currency/KRW type | 외화원화구분 | Y | 1 | 0: foreign currency, 1: KRW |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `tot_tdy_pl_amt` | Total today's realized P/L | 총당일실현손익 | 15 |   |
| `tot_tdy_pl_amt_krw` | Total today's realized P/L (KRW) | 총당일실현손익(원) | 15 |   |
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].stex_nm` | Exchange name | 거래소코드명 | 20 |   |
| `result_list[].stk_cd` | Stock code | 종목코드 | 12 |   |
| `result_list[].stk_nm` | Stock name | 종목명 | 50 |   |
| `result_list[].crnc_code` | Currency code | 통화코드 | 3 |   |
| `result_list[].cntr_sellq` | Executed sell quantity | 체결매도수량 | 20 |   |
| `result_list[].avg_buy_uv` | Average purchase price | 매입평균가 | 12 |   |
| `result_list[].cntr_sella` | Executed sell price | 체결매도가 | 20 |   |
| `result_list[].tdy_pl_amt` | Today's realized P/L | 당일실현손익 | 15 |   |
| `result_list[].pl_rt` | P/L rate | 실현수익률 | 12 |   |
| `result_list[].cmsn` | Commission | 수수료 | 15 |   |
| `result_list[].altx` | Taxes | 제세금 | 15 |   |
| `result_list[].exch_rate` | Exchange rate | 환율 | 12 |   |
| `result_list[].natn_nm` | Country name | 국가명 | 40 |   |

<a id="ust21640"></a>

## `ust21640` · `daily_realized_pnl_by_stock()` — US Daily Realized P&L by Stock

미국주식 일별 종목별 실현손익 · `POST /api/us/acnt`

```python
api.us.account.daily_realized_pnl_by_stock(cntr_dt=..., fc_krw_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stex_tp` | Exchange type | 거래소구분 |  |  | ND:NASDAQ,NY:NYSE,NA:AMEX |
| `stk_cd` | Stock code | 종목코드 |  | 12 |   |
| `cntr_dt` | Execution date | 체결일자 | Y | 8 | YYYYMMDD |
| `fc_krw_tp` | Foreign currency/KRW type | 외화원화구분 | Y | 1 | 0: foreign currency, 1: KRW |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `tot_pl_amt` | Total P/L amount | 총실현손익 | 15 |   |
| `tot_pl_amt_krw` | Total P/L amount (KRW) | 총실현손익(원) | 15 |   |
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].stex_nm` | Exchange name | 거래소코드명 | 20 |   |
| `result_list[].stk_nm` | Stock name | 종목명 | 50 |   |
| `result_list[].crnc_code` | Currency code | 통화코드 | 3 |   |
| `result_list[].cntr_sellq` | Executed sell quantity | 체결매도수량 | 20 |   |
| `result_list[].avg_buy_uv` | Average purchase price | 매입평균가 | 12 |   |
| `result_list[].cntr_sella` | Executed sell price | 체결매도가 | 20 |   |
| `result_list[].pl_amt` | P/L amount | 실현손익 | 15 |   |
| `result_list[].pl_rt` | P/L rate | 실현수익률 | 12 |   |
| `result_list[].stk_cd` | Stock code | 종목코드 | 12 |   |
| `result_list[].cmsn` | Commission | 수수료 | 15 |   |
| `result_list[].altx` | Taxes | 제세금 | 15 |   |
| `result_list[].exch_rate` | Exchange rate | 환율 | 12 |   |
| `result_list[].natn_nm` | Country name | 국가명 | 40 |   |

<a id="ust21650"></a>

## `ust21650` · `period_return()` — US Return by Period

미국주식 기간별 수익률 현황 · `POST /api/us/acnt`

```python
api.us.account.period_return()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `fr_dt` | Start date | 조회시작일자 |  | 8 | YYYYMMDD |
| `to_dt` | End date | 조회종료일자 |  | 8 | YYYYMMDD |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `fr_entr` | Deposit at period start | 기간초예수금 | 12 | Unit: KRW, 12-digit number left-padded with 0 |
| `fr_dfr_amt` | Cash receivable at period start | 기간초현금미수금 | 12 | Unit: KRW, 12-digit number left-padded with 0 |
| `fr_etc_loana` | Other loans at period start | 기간초기타대여금 | 12 | Unit: KRW, 12-digit number left-padded with 0 |
| `fr_fc_entr` | Foreign currency deposit at period start | 기간초외화예수금 | 12 | Unit: KRW, 12-digit number left-padded with 0 |
| `fr_fc_dfr_amt` | Foreign currency receivable at period start | 기간초외화미수금 | 12 | Unit: KRW, 12-digit number left-padded with 0 |
| `fr_fc_etc_loana` | Foreign currency other loans at period start | 기간초외화기타대여금 | 12 | Unit: KRW, 12-digit number left-padded with 0 |
| `fr_frgn_stk_evltv` | Overseas securities valuation at period start | 기간초해외증권평가금 | 12 | Unit: KRW, 12-digit number left-padded with 0 |
| `fr_tot_evltv` | Total net assets at period start | 기간초순자산액계 | 12 | Unit: KRW, 12-digit number left-padded with 0 |
| `to_entr` | End-of-period deposit | 기간말예수금 | 12 | Unit: KRW, 12-digit number left-padded with 0 |
| `to_dfr_amt` | End-of-period cash receivable | 기간말현금미수금 | 12 | Unit: KRW, 12-digit number left-padded with 0 |
| `to_etc_loana` | End-of-period other loans | 기간말기타대여금 | 12 | Unit: KRW, 12-digit number left-padded with 0 |
| `to_fc_entr` | End-of-period foreign currency deposit | 기간말외화예수금 | 12 | Unit: KRW, 12-digit number left-padded with 0 |
| `to_fc_dfr_amt` | End-of-period foreign currency receivable | 기간말외화미수금 | 12 | Unit: KRW, 12-digit number left-padded with 0 |
| `to_fc_etc_loana` | End-of-period foreign currency other loans | 기간말외화기타대여금 | 12 | Unit: KRW, 12-digit number left-padded with 0 |
| `to_frgn_stk_evltv` | End-of-period overseas securities valuation | 기간말해외증권평가금 | 12 | Unit: KRW, 12-digit number left-padded with 0 |
| `to_tot_evltv` | End-of-period total net assets | 기간말순자산액계 | 12 | Unit: KRW, 12-digit number left-padded with 0 |
| `fc_rcpta` | Total foreign currency deposits in period | 기간내총외화입금 | 12 | Unit: KRW, 12-digit number left-padded with 0 |
| `fc_payma` | Total foreign currency withdrawals in period | 기간내총외화출금 | 12 | Unit: KRW, 12-digit number left-padded with 0 |
| `chg_rcpta` | Foreign currency sold in period | 기간내외화매도 | 12 | Unit: KRW, 12-digit number left-padded with 0 |
| `chg_payma` | Foreign currency bought in period | 기간내외화매수 | 12 | Unit: KRW, 12-digit number left-padded with 0 |
| `frgn_stk_inqa` | Overseas securities inbound in period | 기간내해외증권입고 | 12 | Unit: KRW, 12-digit number left-padded with 0 |
| `frgn_stk_outqa` | Overseas securities outbound in period | 기간내해외증권출고 | 12 | Unit: KRW, 12-digit number left-padded with 0 |
| `invt_bsamt` | Average invested principal | 투자원금평잔 | 12 | Unit: KRW, 12-digit number left-padded with 0 |
| `evlt_profit` | Valuation P/L | 평가손익 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `profit_rate` | Return rate | 수익율 | 12 | Unit: %, signed percentage formatted to 2 decimal places |
| `io_bsamt` | Average deposit/withdrawal balance in period | 기간내총입출금고평잔 | 12 | Unit: KRW, 12-digit number left-padded with 0 |
| `tern_rt` | Turnover rate | 회전율 | 12 | Unit: %, signed percentage formatted to 2 decimal places |

<a id="ust21660"></a>

## `ust21660` · `daily_realized_pnl()` — US Daily Realized P&L

미국주식 일별 실현손익 · `POST /api/us/acnt`

```python
api.us.account.daily_realized_pnl()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `strt_dt` | Start date | 시작일자 |  | 8 | YYYYMMDD |
| `end_dt` | End date | 종료일자 |  | 8 | YYYYMMDD |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `tot_buy_amt` | Total buy amount | 총매수금액 | 12 |   |
| `tot_sell_amt` | Total sell amount | 총매도금액 | 12 |   |
| `tot_pl_amt` | Total P/L amount | 총실현손익금액 | 12 |   |
| `tot_cmsn` | Total commission | 수수료합 | 12 |   |
| `tot_tax` | Total tax | 세금합 | 12 |   |
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].trde_dt` | Trade date | 매매일자 | 8 |   |
| `result_list[].buy_amt` | Buy amount | 매수금액 | 12 |   |
| `result_list[].sell_amt` | Sell amount | 매도금액 | 12 |   |
| `result_list[].pl_amt` | P/L amount | 실현손익금액 | 12 |   |
| `result_list[].cmsn` | Commission | 수수료 | 12 |   |
| `result_list[].tax` | Tax | 세금 | 12 |   |

<a id="ust21661"></a>

## `ust21661` · `monthly_realized_pnl()` — US Monthly Realized P&L

미국주식 월별 실현손익 · `POST /api/us/acnt`

```python
api.us.account.monthly_realized_pnl()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `strt_dt` | Start date | 시작일자 |  | 6 | YYYYMM |
| `end_dt` | End date | 종료일자 |  | 6 | YYYYMM |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `tot_buy_amt` | Total buy amount | 총매수금액 | 12 |   |
| `tot_sell_amt` | Total sell amount | 총매도금액 | 12 |   |
| `tot_pl_amt` | Total P/L amount | 총실현손익금액 | 12 |   |
| `tot_cmsn` | Total commission | 수수료합 | 12 |   |
| `tot_tax` | Total tax | 세금합 | 12 |   |
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].trde_dt` | Trade date | 매매일자 | 8 |   |
| `result_list[].buy_amt` | Buy amount | 매수금액 | 12 |   |
| `result_list[].sell_amt` | Sell amount | 매도금액 | 12 |   |
| `result_list[].pl_amt` | P/L amount | 실현손익금액 | 12 |   |
| `result_list[].cmsn` | Commission | 수수료 | 12 |   |
| `result_list[].tax` | Tax | 세금 | 12 |   |
