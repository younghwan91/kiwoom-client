---
seo_title: "Kiwoom REST API Account TR fields — api.account"
description: "Fields of 33 Kiwoom REST API Account TRs (ka00001, ka01690, ka10072, ...): field ID, English/Korean name, required, length, description and a Python call."
---

<!-- Generated file — do not edit by hand. `python scripts/gen_docs.py` rebuilds it from the TR catalog (kiwoom_client.spec) and scripts/reference_en/*.json. -->

# `api.account` — Account

Request and response fields come from the TR catalog built from Kiwoom's official REST API spec ([source and license](https://github.com/younghwan91/kiwoom-client/blob/main/src/kiwoom_client/spec/SOURCE.md), Apache-2.0): field ID, Korean name, required, length and description. The **Name** column and the English descriptions are this project's own translation; a description still shown in Korean has no translation yet. When a meaning is unclear, the [Kiwoom REST API portal](https://openapi.kiwoom.com) is the reference (common coded values: `kiwoom_client.codes`). Pass every value as a string.

The common headers (`api-id`, `cont-yn`, `next-key`, `authorization`) are filled in by the library — for continuation use the method's `cont_yn` / `next_key` arguments or `request_all()`.

| api_id | Method | Name | Korean name |
|---|---|---|---|
| [`ka00001`](#ka00001) | `account_number_inquiry()` | Account Number Inquiry | 계좌번호조회 |
| [`ka01690`](#ka01690) | `daily_balance_return_rate()` | Daily Balance Return Rate | 일별잔고수익률 |
| [`ka10072`](#ka10072) | `realized_profit_by_date()` | Realized Profit by Date per Stock | 일자별종목별실현손익요청_일자 |
| [`ka10073`](#ka10073) | `realized_profit_by_period()` | Realized Profit by Period per Stock | 일자별종목별실현손익요청_기간 |
| [`ka10074`](#ka10074) | `daily_realized_profit()` | Daily Realized Profit | 일자별실현손익요청 |
| [`ka10075`](#ka10075) | `unfilled_orders()` | Unfilled Orders | 미체결요청 |
| [`ka10076`](#ka10076) | `filled_orders()` | Filled Orders History | 체결요청 |
| [`ka10077`](#ka10077) | `today_realized_profit_detail()` | Today Realized Profit Detail | 당일실현손익상세요청 |
| [`ka10085`](#ka10085) | `account_return_rate()` | Account Return Rate | 계좌수익률요청 |
| [`ka10088`](#ka10088) | `unfilled_split_order_detail()` | Unfilled Split Order Detail | 미체결 분할주문 상세 |
| [`ka10170`](#ka10170) | `today_trading_journal()` | Today Trading Journal | 당일매매일지요청 |
| [`kt00001`](#kt00001) | `deposit_detail()` | Deposit Detail Status | 예수금상세현황요청 |
| [`kt00002`](#kt00002) | `daily_estimated_deposit()` | Daily Estimated Deposit Asset Status | 일별추정예탁자산현황요청 |
| [`kt00003`](#kt00003) | `estimated_asset()` | Estimated Asset Inquiry | 추정자산조회요청 |
| [`kt00004`](#kt00004) | `account_evaluation()` | Account Evaluation Status | 계좌평가현황요청 |
| [`kt00005`](#kt00005) | `filled_position()` | Filled Position Balance | 체결잔고요청 |
| [`kt00007`](#kt00007) | `order_execution_detail()` | Account Order Execution Detail | 계좌별주문체결내역상세요청 |
| [`kt00008`](#kt00008) | `next_day_settlement()` | Next Day Settlement Schedule | 계좌별익일결제예정내역요청 |
| [`kt00009`](#kt00009) | `order_execution_status()` | Account Order Execution Status | 계좌별주문체결현황요청 |
| [`kt00010`](#kt00010) | `withdrawable_amount()` | Withdrawable Order Amount | 주문인출가능금액요청 |
| [`kt00011`](#kt00011) | `orderable_qty_by_margin()` | Orderable Quantity by Margin Rate | 증거금율별주문가능수량조회요청 |
| [`kt00012`](#kt00012) | `orderable_qty_by_credit()` | Orderable Quantity by Credit Margin Rate | 신용보증금율별주문가능수량조회요청 |
| [`kt00013`](#kt00013) | `margin_detail()` | Margin Detail Inquiry | 증거금세부내역조회요청 |
| [`kt00015`](#kt00015) | `comprehensive_transaction_history()` | Comprehensive Transaction History | 위탁종합거래내역요청 |
| [`kt00016`](#kt00016) | `daily_return_detail()` | Daily Account Return Rate Detail | 일별계좌수익률상세현황요청 |
| [`kt00017`](#kt00017) | `today_account_status()` | Today Account Status by Account | 계좌별당일현황요청 |
| [`kt00018`](#kt00018) | `evaluation_balance_detail()` | Account Evaluation Balance Detail | 계좌평가잔고내역요청 |
| [`kt50020`](#kt50020) | `gold_spot_balance()` | Gold Spot Balance | 금현물 잔고확인 |
| [`kt50021`](#kt50021) | `gold_spot_deposit()` | Gold Spot Deposit | 금현물 예수금 |
| [`kt50030`](#kt50030) | `gold_spot_order_execution_all()` | Gold Spot All Order Execution | 금현물 주문체결전체조회 |
| [`kt50031`](#kt50031) | `gold_spot_order_execution()` | Gold Spot Order Execution | 금현물 주문체결조회 |
| [`kt50032`](#kt50032) | `gold_spot_transaction_history()` | Gold Spot Transaction History | 금현물 거래내역조회 |
| [`kt50075`](#kt50075) | `gold_spot_unfilled_orders()` | Gold Spot Unfilled Orders | 금현물 미체결조회 |

<a id="ka00001"></a>

## `ka00001` · `account_number_inquiry()` — Account Number Inquiry

계좌번호조회 · `POST /api/dostk/acnt`

```python
api.account.account_number_inquiry()
```

**Request**

No request fields.

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `acctNo` | Account number | 계좌번호 | 20 | A 10-digit number is returned. The last 2 digits are values the company uses to classify accounts. |

<a id="ka01690"></a>

## `ka01690` · `daily_balance_return_rate()` — Daily Balance Return Rate

일별잔고수익률 · `POST /api/dostk/acnt`

```python
api.account.daily_balance_return_rate(qry_dt=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `qry_dt` | Query date | 조회일자 | Y | 8 | YYYYMMDD |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `dt` | Date | 일자 | 20 | YYYYMMDD |
| `tot_buy_amt` | Total buy amount | 총 매입가 | 20 | Unit : KRW |
| `tot_evlt_amt` | Total valuation amount | 총 평가금액 | 20 | Unit : KRW |
| `tot_evltv_prft` | Total valuation P/L | 총 평가손익 | 20 | Unit : KRW |
| `tot_prft_rt` | Total return rate | 수익률 | 20 | Unit: %, percentage formatted to 2 decimal places |
| `dbst_bal` | Deposit | 예수금 | 20 | Unit : KRW |
| `day_stk_asst` | Estimated assets | 추정자산 | 20 | Unit : KRW |
| `buy_wght` | Cash/buy weight | 현금비중 | 20 | Unit: %, percentage formatted to 2 decimal places |
| `day_bal_rt` (list) | Daily balance return rate | 일별잔고수익률 |  |   |
| `day_bal_rt[].cur_prc` | Current price | 현재가 | 20 | Unit : KRW |
| `day_bal_rt[].stk_cd` | Stock code | 종목코드 | 20 |   |
| `day_bal_rt[].stk_nm` | Stock name | 종목명 | 20 |   |
| `day_bal_rt[].rmnd_qty` | Holding quantity | 보유 수량 | 20 | Unit : 1 share |
| `day_bal_rt[].buy_uv` | Purchase unit price | 매입 단가 | 20 | Unit : KRW |
| `day_bal_rt[].buy_wght` | Cash/buy weight | 매수비중 | 20 | Unit: %, percentage formatted to 1 decimal place |
| `day_bal_rt[].evltv_prft` | Valuation P/L | 평가손익 | 20 | Unit : KRW |
| `day_bal_rt[].prft_rt` | Return rate | 수익률 | 20 | Unit: %, percentage formatted to 2 decimal places |
| `day_bal_rt[].evlt_amt` | Valuation amount | 평가금액 | 20 | Unit : KRW |
| `day_bal_rt[].evlt_wght` | Valuation weight | 평가비중 | 20 | Unit: %, percentage formatted to 1 decimal place |

<a id="ka10072"></a>

## `ka10072` · `realized_profit_by_date()` — Realized Profit by Date per Stock

일자별종목별실현손익요청_일자 · `POST /api/dostk/acnt`

```python
api.account.realized_profit_by_date(strt_dt=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stk_cd` | Stock code | 종목코드 |  | 6 | 6-digit stock code |
| `strt_dt` | Start date | 시작일자 | Y | 8 | YYYYMMDD |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `dt_stk_div_rlzt_pl` (list) | Realized P/L by date and stock | 일자별종목별실현손익 |  |   |
| `dt_stk_div_rlzt_pl[].stk_nm` | Stock name | 종목명 | 40 |   |
| `dt_stk_div_rlzt_pl[].cntr_qty` | Executed quantity | 체결량 | 20 | Unit: 1 share |
| `dt_stk_div_rlzt_pl[].buy_uv` | Purchase unit price | 매입단가 | 20 | Unit: KRW |
| `dt_stk_div_rlzt_pl[].cntr_pric` | Execution price | 체결가 | 20 | Unit: KRW |
| `dt_stk_div_rlzt_pl[].tdy_sel_pl` | Today's sell P/L | 당일매도손익 | 20 | Unit: KRW |
| `dt_stk_div_rlzt_pl[].pl_rt` | P/L rate | 손익율 | 20 | Unit: %, percentage formatted to 2 decimal places |
| `dt_stk_div_rlzt_pl[].stk_cd` | Stock code | 종목코드 | 20 | 6-digit stock code |
| `dt_stk_div_rlzt_pl[].tdy_trde_cmsn` | Today's trading commission | 당일매매수수료 | 20 | Unit: KRW |
| `dt_stk_div_rlzt_pl[].tdy_trde_tax` | Today's trading tax | 당일매매세금 | 20 | Unit: KRW |
| `dt_stk_div_rlzt_pl[].wthd_alowa` | Withdrawable amount | 인출가능금액 | 20 | Unit: KRW |
| `dt_stk_div_rlzt_pl[].loan_dt` | Loan date | 대출일 | 20 | YYYYMMDD |
| `dt_stk_div_rlzt_pl[].crd_tp` | Credit type | 신용구분 | 20 |   |
| `dt_stk_div_rlzt_pl[].stk_cd_1` | Stock code 1 | 종목코드1 | 20 |   |
| `dt_stk_div_rlzt_pl[].tdy_sel_pl_1` | Today's sell P/L 1 | 당일매도손익1 | 20 |   |

<a id="ka10073"></a>

## `ka10073` · `realized_profit_by_period()` — Realized Profit by Period per Stock

일자별종목별실현손익요청_기간 · `POST /api/dostk/acnt`

```python
api.account.realized_profit_by_period(strt_dt=..., end_dt=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stk_cd` | Stock code | 종목코드 |  | 6 | 6-digit stock code |
| `strt_dt` | Start date | 시작일자 | Y | 8 | YYYYMMDD |
| `end_dt` | End date | 종료일자 | Y | 8 | YYYYMMDD |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `dt_stk_rlzt_pl` (list) | Realized P/L by date and stock | 일자별종목별실현손익 |  |   |
| `dt_stk_rlzt_pl[].dt` | Date | 일자 | 20 | YYYYMMDD |
| `dt_stk_rlzt_pl[].tdy_htssel_cmsn` | Today's HTS sell commission | 당일hts매도수수료 | 20 | Unit: KRW |
| `dt_stk_rlzt_pl[].stk_nm` | Stock name | 종목명 | 40 |   |
| `dt_stk_rlzt_pl[].cntr_qty` | Executed quantity | 체결량 | 20 | Unit: 1 share |
| `dt_stk_rlzt_pl[].buy_uv` | Purchase unit price | 매입단가 | 20 | Unit: KRW |
| `dt_stk_rlzt_pl[].cntr_pric` | Execution price | 체결가 | 20 | Unit: KRW |
| `dt_stk_rlzt_pl[].tdy_sel_pl` | Today's sell P/L | 당일매도손익 | 20 | Unit: KRW |
| `dt_stk_rlzt_pl[].pl_rt` | P/L rate | 손익율 | 20 | Unit: %, percentage formatted to 2 decimal places |
| `dt_stk_rlzt_pl[].stk_cd` | Stock code | 종목코드 | 20 | 6-digit stock code |
| `dt_stk_rlzt_pl[].tdy_trde_cmsn` | Today's trading commission | 당일매매수수료 | 20 | Unit: KRW |
| `dt_stk_rlzt_pl[].tdy_trde_tax` | Today's trading tax | 당일매매세금 | 20 | Unit: KRW |
| `dt_stk_rlzt_pl[].wthd_alowa` | Withdrawable amount | 인출가능금액 | 20 | Unit: KRW |
| `dt_stk_rlzt_pl[].loan_dt` | Loan date | 대출일 | 20 | YYYYMMDD |
| `dt_stk_rlzt_pl[].crd_tp` | Credit type | 신용구분 | 20 |   |

<a id="ka10074"></a>

## `ka10074` · `daily_realized_profit()` — Daily Realized Profit

일자별실현손익요청 · `POST /api/dostk/acnt`

```python
api.account.daily_realized_profit(strt_dt=..., end_dt=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `strt_dt` | Start date | 시작일자 | Y | 8 | YYYYMMDD |
| `end_dt` | End date | 종료일자 | Y | 8 | YYYYMMDD |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `tot_buy_amt` | Total buy amount | 총매수금액 |  | Unit: KRW |
| `tot_sell_amt` | Total sell amount | 총매도금액 |  | Unit: KRW |
| `rlzt_pl` | Realized P/L | 실현손익 |  | Unit: KRW |
| `trde_cmsn` | Trading commission | 매매수수료 |  | Unit: KRW |
| `trde_tax` | Transaction tax | 매매세금 |  | Unit: KRW |
| `dt_rlzt_pl` (list) | Realized P/L by date | 일자별실현손익 |  |   |
| `dt_rlzt_pl[].dt` | Date | 일자 | 20 | YYYYMMDD |
| `dt_rlzt_pl[].buy_amt` | Buy amount | 매수금액 | 20 | Unit: KRW |
| `dt_rlzt_pl[].sell_amt` | Sell amount | 매도금액 | 20 | Unit: KRW |
| `dt_rlzt_pl[].tdy_sel_pl` | Today's sell P/L | 당일매도손익 | 20 | Unit: KRW |
| `dt_rlzt_pl[].tdy_trde_cmsn` | Today's trading commission | 당일매매수수료 | 20 | Unit: KRW |
| `dt_rlzt_pl[].tdy_trde_tax` | Today's trading tax | 당일매매세금 | 20 | Unit: KRW |

<a id="ka10075"></a>

## `ka10075` · `unfilled_orders()` — Unfilled Orders

미체결요청 · `POST /api/dostk/acnt`

```python
api.account.unfilled_orders(all_stk_tp=..., trde_tp=..., stex_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `all_stk_tp` | All stocks type | 전체종목구분 | Y | 1 | 0: all, 1: stock |
| `trde_tp` | Trade type | 매매구분 | Y | 1 | 0: all, 1: sell, 2: buy |
| `stk_cd` | Stock code | 종목코드 |  | 6 | 6-digit stock code |
| `stex_tp` | Exchange type | 거래소구분 | Y | 1 | 0: integrated, 1: KRX, 2: NXT |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `oso` (list) | Unfilled | 미체결 |  |   |
| `oso[].acnt_no` | Account number | 계좌번호 | 20 | Unique 10-digit account number |
| `oso[].ord_no` | Order number | 주문번호 | 20 | Unique 7-digit order number (numeric) |
| `oso[].mang_empno` | Managing employee number | 관리사번 | 20 |   |
| `oso[].stk_cd` | Stock code | 종목코드 | 20 |   |
| `oso[].tsk_tp` | Task type | 업무구분 | 20 |   |
| `oso[].ord_stt` | Order status | 주문상태 | 20 |   |
| `oso[].stk_nm` | Stock name | 종목명 | 40 |   |
| `oso[].ord_qty` | Order quantity | 주문수량 | 20 | Unit: 1 share |
| `oso[].ord_pric` | Order price | 주문가격 | 20 | Unit: KRW |
| `oso[].oso_qty` | Unfilled quantity | 미체결수량 | 20 | Unit: 1 share |
| `oso[].cntr_tot_amt` | Cumulative execution amount | 체결누계금액 | 20 | Unit: KRW |
| `oso[].orig_ord_no` | Original order number | 원주문번호 | 20 | Output as '0000000' if there is no original order |
| `oso[].io_tp_nm` | Order type | 주문구분 | 20 |   |
| `oso[].trde_tp` | Trade type | 매매구분 | 20 |   |
| `oso[].tm` | Time | 시간 | 20 | Order time, HHmmss |
| `oso[].cntr_no` | Execution number | 체결번호 | 20 |   |
| `oso[].cntr_pric` | Execution price | 체결가 | 20 | Unit: KRW |
| `oso[].cntr_qty` | Executed quantity | 체결량 | 20 | Unit: 1 share |
| `oso[].cur_prc` | Current price | 현재가 | 20 |   |
| `oso[].sel_bid` | Ask price | 매도호가 | 20 | Unit: KRW, current best ask price |
| `oso[].buy_bid` | Bid price | 매수호가 | 20 | Unit: KRW, current best bid price |
| `oso[].unit_cntr_pric` | Unit execution price | 단위체결가 | 20 | Unit: KRW |
| `oso[].unit_cntr_qty` | Unit executed quantity | 단위체결량 | 20 | Unit: 1 share |
| `oso[].tdy_trde_cmsn` | Today's trading commission | 당일매매수수료 | 20 | Unit: KRW |
| `oso[].tdy_trde_tax` | Today's trading tax | 당일매매세금 | 20 | Unit: KRW |
| `oso[].ind_invsr` | Individual investors | 개인투자자 | 20 |   |
| `oso[].stex_tp` | Exchange type | 거래소구분 | 20 | 0: integrated, 1: KRX, 2: NXT |
| `oso[].stex_tp_txt` | Exchange type text | 거래소구분텍스트 | 20 | Integrated,KRX,NXT |
| `oso[].sor_yn` | SOR flag | SOR 여부값 | 20 | Y,N |
| `oso[].stop_pric` | Stop price | 스톱가 | 20 | Stop price for stop-limit order |

<a id="ka10076"></a>

## `ka10076` · `filled_orders()` — Filled Orders History

체결요청 · `POST /api/dostk/acnt`

```python
api.account.filled_orders(qry_tp=..., sell_tp=..., stex_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stk_cd` | Stock code | 종목코드 |  | 6 | 6-digit stock code |
| `qry_tp` | Query type | 조회구분 | Y | 1 | 0: all, 1: stock |
| `sell_tp` | Sell/buy type | 매도수구분 | Y | 1 | 0: all, 1: sell, 2: buy |
| `ord_no` | Order number | 주문번호 |  | 10 | Returns executions that occurred earlier than the order number entered as the search reference value. |
| `stex_tp` | Exchange type | 거래소구분 | Y | 1 | 0: integrated, 1: KRX, 2: NXT |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `cntr` (list) | Execution | 체결 |  |   |
| `cntr[].ord_no` | Order number | 주문번호 | 20 | 7-digit order number |
| `cntr[].stk_nm` | Stock name | 종목명 | 40 |   |
| `cntr[].io_tp_nm` | Order type | 주문구분 | 20 |   |
| `cntr[].ord_pric` | Order price | 주문가격 | 20 | Unit: KRW |
| `cntr[].ord_qty` | Order quantity | 주문수량 | 20 | Unit: 1 share |
| `cntr[].cntr_pric` | Execution price | 체결가 | 20 | Unit: KRW |
| `cntr[].cntr_qty` | Executed quantity | 체결량 | 20 | Unit: 1 share |
| `cntr[].oso_qty` | Unfilled quantity | 미체결수량 | 20 | Unit: 1 share |
| `cntr[].tdy_trde_cmsn` | Today's trading commission | 당일매매수수료 | 20 | Unit: KRW |
| `cntr[].tdy_trde_tax` | Today's trading tax | 당일매매세금 | 20 | Unit: KRW |
| `cntr[].ord_stt` | Order status | 주문상태 | 20 |   |
| `cntr[].trde_tp` | Trade type | 매매구분 | 20 |   |
| `cntr[].orig_ord_no` | Original order number | 원주문번호 | 20 | Output as '0000000' if there is no original order |
| `cntr[].ord_tm` | Order time | 주문시간 | 20 | HHmmss |
| `cntr[].stk_cd` | Stock code | 종목코드 | 20 | 6-digit stock code |
| `cntr[].stex_tp` | Exchange type | 거래소구분 | 20 | 0: integrated, 1: KRX, 2: NXT |
| `cntr[].stex_tp_txt` | Exchange type text | 거래소구분텍스트 | 20 | Integrated,KRX,NXT |
| `cntr[].sor_yn` | SOR flag | SOR 여부값 | 20 | Y,N |
| `cntr[].stop_pric` | Stop price | 스톱가 | 20 | Stop price for stop-limit order |

<a id="ka10077"></a>

## `ka10077` · `today_realized_profit_detail()` — Today Realized Profit Detail

당일실현손익상세요청 · `POST /api/dostk/acnt`

```python
api.account.today_realized_profit_detail(stk_cd=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stk_cd` | Stock code | 종목코드 | Y | 6 | 6-digit stock code |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `tdy_rlzt_pl` | Today's realized P/L | 당일실현손익 |  | Unit: KRW |
| `tdy_rlzt_pl_dtl` (list) | Today's realized P/L details | 당일실현손익상세 |  |   |
| `tdy_rlzt_pl_dtl[].stk_nm` | Stock name | 종목명 | 40 |   |
| `tdy_rlzt_pl_dtl[].cntr_qty` | Executed quantity | 체결량 | 20 | Unit: 1 share |
| `tdy_rlzt_pl_dtl[].buy_uv` | Purchase unit price | 매입단가 | 20 | Unit: KRW |
| `tdy_rlzt_pl_dtl[].cntr_pric` | Execution price | 체결가 | 20 | Unit: KRW |
| `tdy_rlzt_pl_dtl[].tdy_sel_pl` | Today's sell P/L | 당일매도손익 | 20 | Unit: KRW |
| `tdy_rlzt_pl_dtl[].pl_rt` | P/L rate | 손익율 | 20 | Unit: %, percentage formatted to 2 decimal places |
| `tdy_rlzt_pl_dtl[].tdy_trde_cmsn` | Today's trading commission | 당일매매수수료 | 20 | Unit: KRW |
| `tdy_rlzt_pl_dtl[].tdy_trde_tax` | Today's trading tax | 당일매매세금 | 20 | Unit: KRW |
| `tdy_rlzt_pl_dtl[].stk_cd` | Stock code | 종목코드 | 20 |   |

<a id="ka10085"></a>

## `ka10085` · `account_return_rate()` — Account Return Rate

계좌수익률요청 · `POST /api/dostk/acnt`

```python
api.account.account_return_rate(stex_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stex_tp` | Exchange type | 거래소구분 | Y | 1 | 0: integrated, 1: KRX, 2: NXT |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `acnt_prft_rt` (list) | Account return rate | 계좌수익률 |  |   |
| `acnt_prft_rt[].dt` | Date | 일자 | 20 | YYYYMMDD |
| `acnt_prft_rt[].stk_cd` | Stock code | 종목코드 | 20 |   |
| `acnt_prft_rt[].stk_nm` | Stock name | 종목명 | 40 |   |
| `acnt_prft_rt[].cur_prc` | Current price | 현재가 | 20 | Unit: KRW |
| `acnt_prft_rt[].pur_pric` | Purchase price | 매입가 | 20 | Unit: KRW |
| `acnt_prft_rt[].pur_amt` | Purchase amount | 매입금액 | 20 | Unit: KRW |
| `acnt_prft_rt[].rmnd_qty` | Holding quantity | 보유수량 | 20 | Unit: 1 share |
| `acnt_prft_rt[].tdy_sel_pl` | Today's sell P/L | 당일매도손익 | 20 | Unit: KRW |
| `acnt_prft_rt[].tdy_trde_cmsn` | Today's trading commission | 당일매매수수료 | 20 | Unit: KRW |
| `acnt_prft_rt[].tdy_trde_tax` | Today's trading tax | 당일매매세금 | 20 | Unit: KRW |
| `acnt_prft_rt[].crd_tp` | Credit type | 신용구분 | 20 |   |
| `acnt_prft_rt[].loan_dt` | Loan date | 대출일 | 20 | YYYYMMDD, output as '00000000' if there is no loan date |
| `acnt_prft_rt[].setl_remn` | Settlement balance | 결제잔고 | 20 | Unit: KRW |
| `acnt_prft_rt[].clrn_alow_qty` | Liquidatable quantity | 청산가능수량 | 20 | Unit: 1 share |
| `acnt_prft_rt[].crd_amt` | Credit amount | 신용금액 | 20 | Unit: KRW |
| `acnt_prft_rt[].crd_int` | Credit interest | 신용이자 | 20 | Unit: KRW |
| `acnt_prft_rt[].expr_dt` | Expiry date | 만기일 | 20 | YYYYMMDD, output as '00000000' if there is no maturity date |

<a id="ka10088"></a>

## `ka10088` · `unfilled_split_order_detail()` — Unfilled Split Order Detail

미체결 분할주문 상세 · `POST /api/dostk/acnt`

```python
api.account.unfilled_split_order_detail(ord_no=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `ord_no` | Order number | 주문번호 | Y | 20 | 7-digit order number |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `osop` (list) | Unfilled split order list | 미체결분할주문리스트 |  |   |
| `osop[].stk_cd` | Stock code | 종목코드 | 20 |   |
| `osop[].stk_nm` | Stock name | 종목명 | 40 |   |
| `osop[].ord_no` | Order number | 주문번호 | 20 | 7-digit order number |
| `osop[].ord_qty` | Order quantity | 주문수량 | 20 | Unit: 1 share |
| `osop[].ord_pric` | Order price | 주문가격 | 20 | Unit: KRW |
| `osop[].osop_qty` | Unfilled quantity | 미체결수량 | 20 | Unit: 1 share |
| `osop[].io_tp_nm` | Order type | 주문구분 | 20 |   |
| `osop[].trde_tp` | Trade type | 매매구분 | 20 |   |
| `osop[].sell_tp` | Sell/buy type | 매도/수 구분 | 20 |   |
| `osop[].cntr_qty` | Executed quantity | 체결량 | 20 | Unit: 1 share |
| `osop[].ord_stt` | Order status | 주문상태 | 20 |   |
| `osop[].cur_prc` | Current price | 현재가 | 20 | Unit: KRW |
| `osop[].stex_tp` | Exchange type | 거래소구분 | 20 | 0: integrated, 1: KRX, 2: NXT |
| `osop[].stex_tp_txt` | Exchange type text | 거래소구분텍스트 | 20 | Integrated,KRX,NXT |

<a id="ka10170"></a>

## `ka10170` · `today_trading_journal()` — Today Trading Journal

당일매매일지요청 · `POST /api/dostk/acnt`

```python
api.account.today_trading_journal(ottks_tp=..., ch_crd_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `base_dt` | Base date | 기준일자 |  | 8 | YYYYMMDD (today's data if left blank, available for up to the last 2 months) |
| `ottks_tp` | Odd-lot type | 단주구분 | Y | 1 | 1: same-day sells against same-day buys, 2: all same-day sells |
| `ch_crd_tp` | Cash/credit type | 현금신용구분 | Y | 1 | 0: all, 1: cash trades only, 2: credit trades only |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `tot_sell_amt` | Total sell amount | 총매도금액 |  | Unit: KRW |
| `tot_buy_amt` | Total buy amount | 총매수금액 |  | Unit: KRW |
| `tot_cmsn_tax` | Total commission and taxes | 총수수료_세금 |  | Unit: KRW |
| `tot_exct_amt` | Total settlement amount | 총정산금액 |  | Unit: KRW |
| `tot_pl_amt` | Total P/L amount | 총손익금액 |  | Unit: KRW |
| `tot_prft_rt` | Total return rate | 총수익률 |  | Unit: %, percentage formatted to 2 decimal places |
| `tdy_trde_diary` (list) | Today's trading journal | 당일매매일지 |  |   |
| `tdy_trde_diary[].stk_nm` | Stock name | 종목명 | 40 |   |
| `tdy_trde_diary[].buy_avg_pric` | Average buy price | 매수평균가 |  | Unit: KRW |
| `tdy_trde_diary[].buy_qty` | Buy quantity | 매수수량 |  | Unit: 1 share |
| `tdy_trde_diary[].sel_avg_pric` | Average sell price | 매도평균가 |  | Unit: KRW |
| `tdy_trde_diary[].sell_qty` | Sell quantity | 매도수량 |  | Unit: 1 share |
| `tdy_trde_diary[].cmsn_alm_tax` | Commission and taxes | 수수료_제세금 |  | Unit: KRW |
| `tdy_trde_diary[].pl_amt` | P/L amount | 손익금액 |  | Unit: KRW |
| `tdy_trde_diary[].sell_amt` | Sell amount | 매도금액 |  | Unit: KRW |
| `tdy_trde_diary[].buy_amt` | Buy amount | 매수금액 |  | Unit: KRW |
| `tdy_trde_diary[].prft_rt` | Return rate | 수익률 |  | Unit: %, percentage formatted to 2 decimal places |
| `tdy_trde_diary[].stk_cd` | Stock code | 종목코드 | 6 |   |

<a id="kt00001"></a>

## `kt00001` · `deposit_detail()` — Deposit Detail Status

예수금상세현황요청 · `POST /api/dostk/acnt`

```python
api.account.deposit_detail(qry_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `qry_tp` | Query type | 조회구분 | Y | 1 | 3: estimated query, 2: regular query |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `entr` | Deposit | 예수금 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `profa_ch` | Margin cash | 주식증거금현금 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `bncr_profa_ch` | Beneficiary certificate margin cash | 수익증권증거금현금 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `nxdy_bncr_sell_exct` | Next-day beneficiary certificate sale settlement amount | 익일수익증권매도정산대금 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `fc_stk_krw_repl_set_amt` | Overseas stock KRW substitute set amount | 해외주식원화대용설정금 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `crd_grnta_ch` | Credit deposit cash | 신용보증금현금 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `crd_grnt_ch` | Credit collateral cash | 신용담보금현금 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `add_grnt_ch` | Additional collateral cash | 추가담보금현금 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `etc_profa` | Other margin | 기타증거금 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `uncl_stk_amt` | Receivable secured amount | 미수확보금 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `shrts_prica` | Short selling value | 공매도대금 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `crd_set_grnta` | Credit setting valuation amount | 신용설정평가금 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `chck_ina_amt` | Check deposit amount | 수표입금액 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `etc_chck_ina_amt` | Other check deposit amount | 기타수표입금액 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `crd_grnt_ruse` | Credit collateral reuse | 신용담보재사용 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `knx_asset_evltv` | KONEX basic deposit | 코넥스기본예탁금 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `elwdpst_evlta` | ELW deposit valuation amount | ELW예탁평가금 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `crd_ls_rght_frcs_amt` | Credit stock loan expected rights amount | 신용대주권리예정금액 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `lvlh_join_amt` | Livelihood account subscription amount | 생계형가입금액 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `lvlh_trns_alowa` | Livelihood account depositable amount | 생계형입금가능금액 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `repl_amt` | Substitute amount | 대용금평가금액(합계) | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `remn_repl_evlta` | Balance substitute valuation amount | 잔고대용평가금액 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `trst_remn_repl_evlta` | Brokerage substitute balance valuation | 위탁대용잔고평가금액 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `bncr_remn_repl_evlta` | Beneficiary certificate substitute valuation amount | 수익증권대용평가금액 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `profa_repl` | Consignment margin substitute | 위탁증거금대용 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `crd_grnta_repl` | Credit deposit substitute | 신용보증금대용 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `crd_grnt_repl` | Credit collateral substitute | 신용담보금대용 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `add_grnt_repl` | Additional collateral substitute | 추가담보금대용 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `rght_repl_amt` | Rights substitute amount | 권리대용금 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `pymn_alow_amt` | Withdrawable amount | 출금가능금액 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `wrap_pymn_alow_amt` | Wrap withdrawable amount | 랩출금가능금액 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `ord_alow_amt` | Orderable amount | 주문가능금액 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `bncr_buy_alowa` | Beneficiary certificate buyable amount | 수익증권매수가능금액 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `20stk_ord_alow_amt` | 20% stock orderable amount | 20%종목주문가능금액 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `30stk_ord_alow_amt` | 30% stock orderable amount | 30%종목주문가능금액 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `40stk_ord_alow_amt` | 40% stock orderable amount | 40%종목주문가능금액 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `100stk_ord_alow_amt` | 100% stock orderable amount | 100%종목주문가능금액 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `ch_uncla` | Cash receivable | 현금미수금 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `ch_uncla_dlfe` | Cash receivable late fee | 현금미수연체료 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `ch_uncla_tot` | Cash receivable total | 현금미수금합계 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `crd_int_npay` | Credit interest unpaid | 신용이자미납 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `int_npay_amt_dlfe` | Credit interest unpaid overdue fee | 신용이자미납연체료 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `int_npay_amt_tot` | Credit interest unpaid total | 신용이자미납합계 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `etc_loana` | Other loans | 기타대여금 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `etc_loana_dlfe` | Other loans overdue fee | 기타대여금연체료 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `etc_loan_tot` | Other loans total | 기타대여금합계 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `nrpy_loan` | Unrepaid margin loan | 미상환융자금 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `loan_sum` | Margin loan total | 융자금합계 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `ls_sum` | Stock loan total | 대주금합계 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `crd_grnt_rt` | Credit collateral ratio | 신용담보비율 | 15 | Unit: %, percentage formatted to 2 decimal places |
| `mdstrm_usfe` | Interim usage fee | 중도이용료 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `min_ord_alow_yn` | Minimum orderable amount | 최소주문가능금액 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `loan_remn_evlt_amt` | Total loan valuation amount | 대출총평가금액 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `dpst_grntl_remn` | Deposit-collateralized loan balance | 예탁담보대출잔고 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `sell_grntl_remn` | Sell collateral loan balance | 매도담보대출잔고 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `d1_entra` | D+1 estimated deposit | d+1추정예수금 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `d1_slby_exct_amt` | D+1 sell/buy settlement amount | d+1매도매수정산금 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `d1_buy_exct_amt` | D+1 buy settlement amount | d+1매수정산금 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `d1_out_rep_mor` | D+1 receivable repayment required amount | d+1미수변제소요금 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `d1_sel_exct_amt` | D+1 sell settlement amount | d+1매도정산금 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `d1_pymn_alow_amt` | D+1 withdrawable amount | d+1출금가능금액 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `d2_entra` | D+2 estimated deposit | d+2추정예수금 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `d2_slby_exct_amt` | D+2 sell/buy settlement amount | d+2매도매수정산금 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `d2_buy_exct_amt` | D+2 buy settlement amount | d+2매수정산금 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `d2_out_rep_mor` | D+2 receivable repayment required amount | d+2미수변제소요금 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `d2_sel_exct_amt` | D+2 sell settlement amount | d+2매도정산금 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `d2_pymn_alow_amt` | D+2 withdrawable amount | d+2출금가능금액 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `50stk_ord_alow_amt` | 50% stock orderable amount | 50%종목주문가능금액 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `60stk_ord_alow_amt` | 60% stock orderable amount | 60%종목주문가능금액 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `stk_entr_prst` (list) | Deposit by stock | 종목별예수금 |  |   |
| `stk_entr_prst[].crnc_cd` | Currency code | 통화코드 | 3 | 3-letter currency code |
| `stk_entr_prst[].fx_entr` | Foreign currency deposit | 외화예수금 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `stk_entr_prst[].fc_krw_repl_evlta` | KRW substitute valuation amount | 원화대용평가금 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `stk_entr_prst[].fc_trst_profa` | Overseas stock margin | 해외주식증거금 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `stk_entr_prst[].pymn_alow_amt` | Withdrawable amount | 출금가능금액 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `stk_entr_prst[].pymn_alow_amt_entr` | Withdrawable amount (deposit) | 출금가능금액(예수금) | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `stk_entr_prst[].ord_alow_amt_entr` | Orderable amount (deposit) | 주문가능금액(예수금) | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `stk_entr_prst[].fc_uncla` | Foreign currency receivable (total) | 외화미수(합계) | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `stk_entr_prst[].fc_ch_uncla` | Foreign currency cash receivable | 외화현금미수금 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `stk_entr_prst[].dly_amt` | Overdue amount | 연체료 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `stk_entr_prst[].d1_fx_entr` | D+1 foreign currency deposit | d+1외화예수금 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `stk_entr_prst[].d2_fx_entr` | D+2 foreign currency deposit | d+2외화예수금 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `stk_entr_prst[].d3_fx_entr` | D+3 foreign currency deposit | d+3외화예수금 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `stk_entr_prst[].d4_fx_entr` | D+4 foreign currency deposit | d+4외화예수금 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |

<a id="kt00002"></a>

## `kt00002` · `daily_estimated_deposit()` — Daily Estimated Deposit Asset Status

일별추정예탁자산현황요청 · `POST /api/dostk/acnt`

```python
api.account.daily_estimated_deposit(start_dt=..., end_dt=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `start_dt` | Query start date | 시작조회기간 | Y | 8 | YYYYMMDD |
| `end_dt` | End date | 종료조회기간 | Y | 8 | YYYYMMDD |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `daly_prsm_dpst_aset_amt_prst` (list) | Daily estimated deposited assets status | 일별추정예탁자산현황 |  |   |
| `daly_prsm_dpst_aset_amt_prst[].dt` | Date | 일자 | 8 | YYYYMMDD |
| `daly_prsm_dpst_aset_amt_prst[].entr` | Deposit | 예수금 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `daly_prsm_dpst_aset_amt_prst[].grnt_use_amt` | Collateralized loan amount | 담보대출금 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `daly_prsm_dpst_aset_amt_prst[].crd_loan` | Credit margin loan | 신용융자금 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `daly_prsm_dpst_aset_amt_prst[].ls_grnt` | Stock loan collateral | 대주담보금 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `daly_prsm_dpst_aset_amt_prst[].repl_amt` | Substitute amount | 대용금 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `daly_prsm_dpst_aset_amt_prst[].prsm_dpst_aset_amt` | Estimated deposited assets | 추정예탁자산 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `daly_prsm_dpst_aset_amt_prst[].prsm_dpst_aset_amt_bncr_skip` | Estimated deposited assets excluding beneficiary certificates | 추정예탁자산수익증권제외 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |

<a id="kt00003"></a>

## `kt00003` · `estimated_asset()` — Estimated Asset Inquiry

추정자산조회요청 · `POST /api/dostk/acnt`

```python
api.account.estimated_asset(qry_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `qry_tp` | Query type | 상장폐지조회구분 | Y | 1 | 0: all, 1: exclude delisted stocks |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `prsm_dpst_aset_amt` | Estimated deposited assets | 추정예탁자산 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |

<a id="kt00004"></a>

## `kt00004` · `account_evaluation()` — Account Evaluation Status

계좌평가현황요청 · `POST /api/dostk/acnt`

```python
api.account.account_evaluation(qry_tp=..., dmst_stex_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `qry_tp` | Query type | 상장폐지조회구분 | Y | 1 | 0: all, 1: exclude delisted stocks |
| `dmst_stex_tp` | Domestic exchange type | 국내거래소구분 | Y | 6 | KRX: Korea Exchange,NXT: Nextrade |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `acnt_nm` | Account name | 계좌명 | 30 |   |
| `brch_nm` | Branch name | 지점명 | 30 |   |
| `entr` | Deposit | 예수금 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `d2_entra` | D+2 estimated deposit | D+2추정예수금 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `tot_est_amt` | Balance valuation amount | 유가잔고평가액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `aset_evlt_amt` | Estimated KRW assets | 예탁자산평가액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `tot_pur_amt` | Total purchase amount | 총매입금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `prsm_dpst_aset_amt` | Estimated deposited assets | 추정예탁자산 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `tot_grnt_sella` | Sell collateral loan | 매도담보대출금 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `tdy_lspft_amt` | Today's investment principal | 당일투자원금 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `invt_bsamt` | Average invested principal | 당월투자원금 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `lspft_amt` | Cumulative investment principal | 누적투자원금 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `tdy_lspft` | Today's investment P/L | 당일투자손익 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `lspft2` | Current-month investment P/L | 당월투자손익 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `lspft` | Cumulative investment P/L | 누적투자손익 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `tdy_lspft_rt` | Today's P/L rate | 당일손익율 | 12 | Unit: %, percentage formatted to 2 decimal places |
| `lspft_ratio` | Current-month P/L rate | 당월손익율 | 12 | Unit: %, percentage formatted to 2 decimal places |
| `lspft_rt` | Cumulative P/L rate | 누적손익율 | 12 | Unit: %, percentage formatted to 2 decimal places |
| `stk_acnt_evlt_prst` (list) | Account valuation status by stock | 종목별계좌평가현황 |  |   |
| `stk_acnt_evlt_prst[].stk_cd` | Stock code | 종목코드 | 12 | 1-character prefix + 6-digit stock code, prefix (A: stock / J: ELW / Q: ETN) |
| `stk_acnt_evlt_prst[].stk_nm` | Stock name | 종목명 | 30 |   |
| `stk_acnt_evlt_prst[].rmnd_qty` | Holding quantity | 보유수량 | 12 | Unit: 1 share, signed 12-digit number left-padded with 0 |
| `stk_acnt_evlt_prst[].avg_prc` | Average unit price | 평균단가 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `stk_acnt_evlt_prst[].cur_prc` | Current price | 현재가 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `stk_acnt_evlt_prst[].evlt_amt` | Valuation amount | 평가금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `stk_acnt_evlt_prst[].pl_amt` | P/L amount | 손익금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `stk_acnt_evlt_prst[].pl_rt` | P/L rate | 손익율 | 12 | Unit: %, percentage formatted to 4 decimal places |
| `stk_acnt_evlt_prst[].loan_dt` | Loan date | 대출일 | 10 | YYYYMMDD |
| `stk_acnt_evlt_prst[].pur_amt` | Purchase amount | 매입금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `stk_acnt_evlt_prst[].setl_remn` | Settlement balance | 결제잔고 | 12 | Unit: 1 share, signed 12-digit number left-padded with 0 |
| `stk_acnt_evlt_prst[].pred_buyq` | Previous-day buy quantity | 전일매수수량 | 12 | Unit: 1 share, signed 12-digit number left-padded with 0 |
| `stk_acnt_evlt_prst[].pred_sellq` | Previous-day sell quantity | 전일매도수량 | 12 | Unit: 1 share, signed 12-digit number left-padded with 0 |
| `stk_acnt_evlt_prst[].tdy_buyq` | Today's buy quantity | 금일매수수량 | 12 | Unit: 1 share, signed 12-digit number left-padded with 0 |
| `stk_acnt_evlt_prst[].tdy_sellq` | Today's sell quantity | 금일매도수량 | 12 | Unit: 1 share, signed 12-digit number left-padded with 0 |

<a id="kt00005"></a>

## `kt00005` · `filled_position()` — Filled Position Balance

체결잔고요청 · `POST /api/dostk/acnt`

```python
api.account.filled_position(dmst_stex_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `dmst_stex_tp` | Domestic exchange type | 국내거래소구분 | Y | 6 | KRX: Korea Exchange,NXT: Nextrade |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `entr` | Deposit | 예수금 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `entr_d1` | Deposit D+1 | 예수금D+1 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `entr_d2` | Deposit D+2 | 예수금D+2 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `pymn_alow_amt` | Withdrawable amount | 출금가능금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `uncl_stk_amt` | Receivable secured amount | 미수확보금 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `repl_amt` | Substitute amount | 대용금 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `rght_repl_amt` | Rights substitute amount | 권리대용금 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `ord_alowa` | Orderable cash | 주문가능현금 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `ch_uncla` | Cash receivable | 현금미수금 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `crd_int_npay_gold` | Unpaid credit interest | 신용이자미납금 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `etc_loana` | Other loans | 기타대여금 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `nrpy_loan` | Unrepaid margin loan | 미상환융자금 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `profa_ch` | Margin cash | 증거금현금 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `repl_profa` | Margin substitute | 증거금대용 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `stk_buy_tot_amt` | Total stock buy amount | 주식매수총액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `evlt_amt_tot` | Total valuation amount | 평가금액합계 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `tot_pl_tot` | Total P/L sum | 총손익합계 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `tot_pl_rt` | Total return rate | 총손익률 | 12 | Unit: %, percentage formatted to 4 decimal places |
| `tot_re_buy_alowa` | Total rebuyable amount | 총재매수가능금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `20ord_alow_amt` | 20% orderable amount | 20%주문가능금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `30ord_alow_amt` | 30% orderable amount | 30%주문가능금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `40ord_alow_amt` | 40% orderable amount | 40%주문가능금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `50ord_alow_amt` | 50% orderable amount | 50%주문가능금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `60ord_alow_amt` | 60% orderable amount | 60%주문가능금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `100ord_alow_amt` | 100% orderable amount | 100%주문가능금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `crd_loan_tot` | Credit margin loan total | 신용융자합계 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `crd_loan_ls_tot` | Credit margin loan and stock loan total | 신용융자대주합계 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `crd_grnt_rt` | Credit collateral ratio | 신용담보비율 | 12 | Unit: %, percentage formatted to 2 decimal places |
| `dpst_grnt_use_amt_amt` | Deposit-collateralized loan amount | 예탁담보대출금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `grnt_loan_amt` | Sell-collateralized loan amount | 매도담보대출금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `stk_cntr_remn` (list) | Execution balance by stock | 종목별체결잔고 |  |   |
| `stk_cntr_remn[].crd_tp` | Credit type | 신용구분 | 2 |   |
| `stk_cntr_remn[].loan_dt` | Loan date | 대출일 | 8 | YYYMMDD |
| `stk_cntr_remn[].expr_dt` | Expiry date | 만기일 | 8 | YYYMMDD |
| `stk_cntr_remn[].stk_cd` | Stock code | 종목번호 | 12 | 1-character prefix + 6-digit stock code, prefix (A: stock / J: ELW / Q: ETN) |
| `stk_cntr_remn[].stk_nm` | Stock name | 종목명 | 30 |   |
| `stk_cntr_remn[].setl_remn` | Settlement balance | 결제잔고 | 12 | Unit: 1 share, signed 12-digit number left-padded with 0 |
| `stk_cntr_remn[].cur_qty` | Current balance quantity | 현재잔고 | 12 | Unit: 1 share, signed 12-digit number left-padded with 0 |
| `stk_cntr_remn[].cur_prc` | Current price | 현재가 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `stk_cntr_remn[].buy_uv` | Purchase unit price | 매입단가 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `stk_cntr_remn[].pur_amt` | Purchase amount | 매입금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `stk_cntr_remn[].evlt_amt` | Valuation amount | 평가금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `stk_cntr_remn[].evltv_prft` | Valuation P/L | 평가손익 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `stk_cntr_remn[].pl_rt` | P/L rate | 손익률 | 12 | Unit: %, percentage formatted to 4 decimal places |

<a id="kt00007"></a>

## `kt00007` · `order_execution_detail()` — Account Order Execution Detail

계좌별주문체결내역상세요청 · `POST /api/dostk/acnt`

```python
api.account.order_execution_detail(qry_tp=..., stk_bond_tp=..., sell_tp=..., dmst_stex_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `ord_dt` | Order date | 주문일자 |  | 8 | YYYYMMDD |
| `qry_tp` | Query type | 조회구분 | Y | 1 | 1: order sequence, 2: reverse order, 3: unfilled, 4: execution history only |
| `stk_bond_tp` | Stock/bond type | 주식채권구분 | Y | 1 | 0: all, 1: stocks, 2: bonds |
| `sell_tp` | Sell/buy type | 매도수구분 | Y | 1 | 0: all, 1: sell, 2: buy |
| `stk_cd` | Stock code | 종목코드 |  | 12 | Set to empty ('') to query all stocks |
| `fr_ord_no` | Start order number | 시작주문번호 |  | 7 | When a start order number is entered, earlier orders are not queried; set to empty ('') to query all |
| `dmst_stex_tp` | Domestic exchange type | 국내거래소구분 | Y | 6 | %: (all), KRX: Korea Exchange, NXT: Nextrade, SOR: smart order routing |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `acnt_ord_cntr_prps_dtl` (list) | Order execution details by account | 계좌별주문체결내역상세 |  |   |
| `acnt_ord_cntr_prps_dtl[].ord_no` | Order number | 주문번호 | 7 | Unique 7-digit order number |
| `acnt_ord_cntr_prps_dtl[].stk_cd` | Stock code | 종목번호 | 12 | 1-character prefix + 6-digit stock code, prefix (A: stock / J: ELW / Q: ETN) |
| `acnt_ord_cntr_prps_dtl[].trde_tp` | Trade type | 매매구분 | 20 |   |
| `acnt_ord_cntr_prps_dtl[].crd_tp` | Credit type | 신용구분 | 20 |   |
| `acnt_ord_cntr_prps_dtl[].ord_qty` | Order quantity | 주문수량 | 10 | Unit: 1 share, signed 10-digit number left-padded with 0 |
| `acnt_ord_cntr_prps_dtl[].ord_uv` | Order price | 주문단가 | 10 | Unit: KRW, signed 10-digit number left-padded with 0 |
| `acnt_ord_cntr_prps_dtl[].cnfm_qty` | Confirmed quantity | 확인수량 | 10 | Unit: 1 share, signed 10-digit number left-padded with 0 |
| `acnt_ord_cntr_prps_dtl[].acpt_tp` | Acceptance type | 접수구분 | 20 |   |
| `acnt_ord_cntr_prps_dtl[].rsrv_tp` | Reserved order type | 반대여부 | 20 |   |
| `acnt_ord_cntr_prps_dtl[].ord_tm` | Order time | 주문시간 | 8 | HH:mm:ss |
| `acnt_ord_cntr_prps_dtl[].ori_ord` | Original order | 원주문 | 7 |   |
| `acnt_ord_cntr_prps_dtl[].stk_nm` | Stock name | 종목명 | 40 |   |
| `acnt_ord_cntr_prps_dtl[].io_tp_nm` | Order type | 주문구분 | 20 |   |
| `acnt_ord_cntr_prps_dtl[].loan_dt` | Loan date | 대출일 | 8 | YYYYMMDD |
| `acnt_ord_cntr_prps_dtl[].cntr_qty` | Executed quantity | 체결수량 | 10 | Unit: 1 share, signed 10-digit number left-padded with 0 |
| `acnt_ord_cntr_prps_dtl[].cntr_uv` | Execution unit price | 체결단가 | 10 | Unit: KRW, signed 10-digit number left-padded with 0 |
| `acnt_ord_cntr_prps_dtl[].ord_remnq` | Order remaining quantity | 주문잔량 | 10 | Unit: 1 share, signed 10-digit number left-padded with 0 |
| `acnt_ord_cntr_prps_dtl[].comm_ord_tp` | Communication type | 통신구분 | 20 |   |
| `acnt_ord_cntr_prps_dtl[].mdfy_cncl` | Modify/cancel | 정정취소 | 20 |   |
| `acnt_ord_cntr_prps_dtl[].cnfm_tm` | Confirmation time | 확인시간 | 8 | HH:mm:ss |
| `acnt_ord_cntr_prps_dtl[].dmst_stex_tp` | Domestic exchange type | 국내거래소구분 | 8 |   |
| `acnt_ord_cntr_prps_dtl[].cond_uv` | Stop price | 스톱가 | 10 | Unit: KRW, signed 10-digit number left-padded with 0 |

<a id="kt00008"></a>

## `kt00008` · `next_day_settlement()` — Next Day Settlement Schedule

계좌별익일결제예정내역요청 · `POST /api/dostk/acnt`

```python
api.account.next_day_settlement()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `strt_dcd_seq` | Start settlement number | 시작결제번호 |  | 7 |   |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `trde_dt` | Trade date | 매매일자 | 8 | YYYYMMDD |
| `setl_dt` | Settlement date | 결제일자 | 8 | YYYYMMDD |
| `sell_amt_sum` | Total sell settlement | 매도정산합 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `buy_amt_sum` | Buy settlement total | 매수정산합 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `acnt_nxdy_setl_frcs_prps_array` (list) | Next-day settlement schedule by account (array) | 계좌별익일결제예정내역배열 |  |   |
| `acnt_nxdy_setl_frcs_prps_array[].seq` | Sequence number | 일련번호 | 7 | 7-digit number |
| `acnt_nxdy_setl_frcs_prps_array[].stk_cd` | Stock code | 종목번호 | 12 | 1-character prefix + 6-digit stock code, prefix (A: stock / J: ELW / Q: ETN) |
| `acnt_nxdy_setl_frcs_prps_array[].loan_dt` | Loan date | 대출일 | 8 |   |
| `acnt_nxdy_setl_frcs_prps_array[].qty` | Quantity | 수량 | 12 | Unit: 1 share, signed 12-digit number left-padded with 0 |
| `acnt_nxdy_setl_frcs_prps_array[].engg_amt` | Contract amount | 약정금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `acnt_nxdy_setl_frcs_prps_array[].cmsn` | Commission | 수수료 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `acnt_nxdy_setl_frcs_prps_array[].incm_tax` | Income tax | 소득세 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `acnt_nxdy_setl_frcs_prps_array[].rstx` | Special rural development tax | 농특세 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `acnt_nxdy_setl_frcs_prps_array[].stk_nm` | Stock name | 종목명 | 40 |   |
| `acnt_nxdy_setl_frcs_prps_array[].sell_tp` | Sell/buy type | 매도수구분 | 10 |   |
| `acnt_nxdy_setl_frcs_prps_array[].unp` | Unit price | 단가 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `acnt_nxdy_setl_frcs_prps_array[].exct_amt` | Settlement amount | 정산금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `acnt_nxdy_setl_frcs_prps_array[].trde_tax` | Transaction tax | 거래세 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `acnt_nxdy_setl_frcs_prps_array[].resi_tax` | Resident tax | 주민세 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `acnt_nxdy_setl_frcs_prps_array[].crd_tp` | Credit type | 신용구분 | 20 |   |

<a id="kt00009"></a>

## `kt00009` · `order_execution_status()` — Account Order Execution Status

계좌별주문체결현황요청 · `POST /api/dostk/acnt`

```python
api.account.order_execution_status(stk_bond_tp=..., mrkt_tp=..., sell_tp=..., qry_tp=..., dmst_stex_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `ord_dt` | Order date | 주문일자 |  | 8 | YYYYMMDD |
| `stk_bond_tp` | Stock/bond type | 주식채권구분 | Y | 1 | 0: all, 1: stocks, 2: bonds |
| `mrkt_tp` | Market type | 시장구분 | Y | 1 | 0: all, 1: KOSPI, 2: KOSDAQ, 3: OTCBB, 4: ECN |
| `sell_tp` | Sell/buy type | 매도수구분 | Y | 1 | 0: all, 1: sell, 2: buy |
| `qry_tp` | Query type | 조회구분 | Y | 1 | 0: all, 1: executed |
| `stk_cd` | Stock code | 종목코드 |  | 12 | Stock code to query in the message |
| `fr_ord_no` | Start order number | 시작주문번호 |  | 7 | Orders before the start order number are not queried and are not included in the contract amount |
| `dmst_stex_tp` | Domestic exchange type | 국내거래소구분 | Y | 6 | %: (all), KRX: Korea Exchange, NXT: Nextrade, SOR: smart order routing |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `sell_grntl_engg_amt` | Sell contract amount | 매도약정금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `buy_engg_amt` | Buy contract amount | 매수약정금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `engg_amt` | Contract amount | 약정금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `acnt_ord_cntr_prst_array` (list) | Order execution status by account (array) | 계좌별주문체결현황배열 |  |   |
| `acnt_ord_cntr_prst_array[].stk_bond_tp` | Stock/bond type | 주식채권구분 | 1 |   |
| `acnt_ord_cntr_prst_array[].ord_no` | Order number | 주문번호 | 7 | Unique 7-digit order number |
| `acnt_ord_cntr_prst_array[].stk_cd` | Stock code | 종목번호 | 12 | 1-character prefix + 6-digit stock code, prefix (A: stock / J: ELW / Q: ETN) |
| `acnt_ord_cntr_prst_array[].trde_tp` | Trade type | 매매구분 | 15 |   |
| `acnt_ord_cntr_prst_array[].io_tp_nm` | Order type | 주문유형구분 | 20 |   |
| `acnt_ord_cntr_prst_array[].ord_qty` | Order quantity | 주문수량 | 10 | Unit: 1 share, signed 10-digit number left-padded with 0 |
| `acnt_ord_cntr_prst_array[].ord_uv` | Order price | 주문단가 | 10 | Unit: KRW, signed 10-digit number left-padded with 0 |
| `acnt_ord_cntr_prst_array[].cnfm_qty` | Confirmed quantity | 확인수량 | 10 | Unit: 1 share, signed 10-digit number left-padded with 0 |
| `acnt_ord_cntr_prst_array[].rsrv_oppo` | Reserved/opposite | 예약/반대 | 4 |   |
| `acnt_ord_cntr_prst_array[].cntr_no` | Execution number | 체결번호 | 7 | 7-digit execution number |
| `acnt_ord_cntr_prst_array[].acpt_tp` | Acceptance type | 접수구분 | 8 |   |
| `acnt_ord_cntr_prst_array[].orig_ord_no` | Original order number | 원주문번호 | 7 | Output as '0000000' if there is no original order |
| `acnt_ord_cntr_prst_array[].stk_nm` | Stock name | 종목명 | 20 |   |
| `acnt_ord_cntr_prst_array[].setl_tp` | Settlement type | 결제구분 | 8 |   |
| `acnt_ord_cntr_prst_array[].crd_deal_tp` | Credit trade type | 신용거래구분 | 20 |   |
| `acnt_ord_cntr_prst_array[].cntr_qty` | Executed quantity | 체결수량 | 10 | Unit: 1 share, signed 10-digit number left-padded with 0 |
| `acnt_ord_cntr_prst_array[].cntr_uv` | Execution unit price | 체결단가 | 10 | Unit: KRW, signed 10-digit number left-padded with 0 |
| `acnt_ord_cntr_prst_array[].comm_ord_tp` | Communication type | 통신구분 | 8 |   |
| `acnt_ord_cntr_prst_array[].mdfy_cncl_tp` | Modify/cancel type | 정정/취소구분 | 12 |   |
| `acnt_ord_cntr_prst_array[].cntr_tm` | Execution time | 체결시간 | 8 | HH:mm:ss |
| `acnt_ord_cntr_prst_array[].dmst_stex_tp` | Domestic exchange type | 국내거래소구분 | 6 |   |
| `acnt_ord_cntr_prst_array[].cond_uv` | Stop price | 스톱가 | 10 | Unit: KRW, signed 10-digit number left-padded with 0 |

<a id="kt00010"></a>

## `kt00010` · `withdrawable_amount()` — Withdrawable Order Amount

주문인출가능금액요청 · `POST /api/dostk/acnt`

```python
api.account.withdrawable_amount(stk_cd=..., trde_tp=..., uv=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `io_amt` | Deposit/withdrawal amount | 입출금액 |  | 12 | Unit: KRW |
| `stk_cd` | Stock code | 종목번호 | Y | 12 | Enter stock code |
| `trde_tp` | Trade type | 매매구분 | Y | 1 | 1: sell, 2: buy |
| `trde_qty` | Volume | 매매수량 |  | 10 | Unit: 1 share |
| `uv` | Buy price | 매수가격 | Y | 10 | Unit: KRW |
| `exp_buy_unp` | Expected buy unit price | 예상매수단가 |  | 10 | Unit: KRW |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `profa_20ord_alow_amt` | 20% margin orderable amount | 증거금20%주문가능금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `profa_20ord_alowq` | 20% margin orderable quantity | 증거금20%주문가능수량 | 10 | Unit: 1 share, signed 10-digit number left-padded with 0 |
| `profa_30ord_alow_amt` | 30% margin orderable amount | 증거금30%주문가능금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `profa_30ord_alowq` | 30% margin orderable quantity | 증거금30%주문가능수량 | 10 | Unit: 1 share, signed 10-digit number left-padded with 0 |
| `profa_40ord_alow_amt` | 40% margin orderable amount | 증거금40%주문가능금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `profa_40ord_alowq` | 40% margin orderable quantity | 증거금40%주문가능수량 | 10 | Unit: 1 share, signed 10-digit number left-padded with 0 |
| `profa_50ord_alow_amt` | 50% margin orderable amount | 증거금50%주문가능금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `profa_50ord_alowq` | 50% margin orderable quantity | 증거금50%주문가능수량 | 10 | Unit: 1 share, signed 10-digit number left-padded with 0 |
| `profa_60ord_alow_amt` | 60% margin orderable amount | 증거금60%주문가능금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `profa_60ord_alowq` | 60% margin orderable quantity | 증거금60%주문가능수량 | 10 | Unit: 1 share, signed 10-digit number left-padded with 0 |
| `profa_rdex_60ord_alow_amt` | Margin-reduced 60% orderable amount | 증거금감면60%주문가능금 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `profa_rdex_60ord_alowq` | Margin-reduced 60% orderable quantity | 증거금감면60%주문가능수 | 10 | Unit: 1 share, signed 10-digit number left-padded with 0 |
| `profa_100ord_alow_amt` | 100% margin orderable amount | 증거금100%주문가능금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `profa_100ord_alowq` | 100% margin orderable quantity | 증거금100%주문가능수량 | 10 | Unit: 1 share, signed 10-digit number left-padded with 0 |
| `pred_reu_alowa` | Previous-day reusable amount | 전일재사용가능금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `tdy_reu_alowa` | Today's reusable amount | 금일재사용가능금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `entr` | Deposit | 예수금 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `repl_amt` | Substitute amount | 대용금 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `uncla` | Receivable | 미수금 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `ord_pos_repl` | Orderable substitute | 주문가능대용 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `ord_alowa` | Orderable cash | 주문가능현금 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `wthd_alowa` | Withdrawable amount | 인출가능금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `nxdy_wthd_alowa` | Next-day withdrawable amount | 익일인출가능금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `pur_amt` | Purchase amount | 매입금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `cmsn` | Commission | 수수료 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `pur_exct_amt` | Purchase settlement amount | 매입정산금 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `d2entra` | D+2 estimated deposit | D2추정예수금 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `profa_rdex_aplc_tp` | Margin reduction applied type | 증거금감면적용구분 | 1 | 0: normal, 1: 60% reduction |

<a id="kt00011"></a>

## `kt00011` · `orderable_qty_by_margin()` — Orderable Quantity by Margin Rate

증거금율별주문가능수량조회요청 · `POST /api/dostk/acnt`

```python
api.account.orderable_qty_by_margin(stk_cd=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stk_cd` | Stock code | 종목번호 | Y | 12 | Enter stock code |
| `uv` | Buy price | 매수가격 |  | 10 | Unit: KRW |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `stk_profa_rt` | Stock margin rate | 종목증거금율 | 15 | Percentage value including % |
| `profa_rt` | Account margin rate | 계좌증거금율 | 15 | Percentage value including % |
| `aplc_rt` | Applied margin rate | 적용증거금율 | 15 | Percentage value including % |
| `profa_20ord_alow_amt` | 20% margin orderable amount | 증거금20%주문가능금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `profa_20ord_alowq` | 20% margin orderable quantity | 증거금20%주문가능수량 | 12 | Unit: 1 share, signed 12-digit number left-padded with 0 |
| `profa_20pred_reu_amt` | 20% margin previous-day reuse amount | 증거금20%전일재사용금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `profa_20tdy_reu_amt` | 20% margin same-day reuse amount | 증거금20%금일재사용금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `profa_30ord_alow_amt` | 30% margin orderable amount | 증거금30%주문가능금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `profa_30ord_alowq` | 30% margin orderable quantity | 증거금30%주문가능수량 | 12 | Unit: 1 share, signed 12-digit number left-padded with 0 |
| `profa_30pred_reu_amt` | 30% margin previous-day reuse amount | 증거금30%전일재사용금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `profa_30tdy_reu_amt` | 30% margin same-day reuse amount | 증거금30%금일재사용금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `profa_40ord_alow_amt` | 40% margin orderable amount | 증거금40%주문가능금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `profa_40ord_alowq` | 40% margin orderable quantity | 증거금40%주문가능수량 | 12 | Unit: 1 share, signed 12-digit number left-padded with 0 |
| `profa_40pred_reu_amt` | 40% margin previous-day reuse amount | 증거금40전일재사용금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `profa_40tdy_reu_amt` | 40% margin same-day reuse amount | 증거금40%금일재사용금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `profa_50ord_alow_amt` | 50% margin orderable amount | 증거금50%주문가능금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `profa_50ord_alowq` | 50% margin orderable quantity | 증거금50%주문가능수량 | 12 | Unit: 1 share, signed 12-digit number left-padded with 0 |
| `profa_50pred_reu_amt` | 50% margin previous-day reuse amount | 증거금50%전일재사용금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `profa_50tdy_reu_amt` | 50% margin same-day reuse amount | 증거금50%금일재사용금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `profa_60ord_alow_amt` | 60% margin orderable amount | 증거금60%주문가능금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `profa_60ord_alowq` | 60% margin orderable quantity | 증거금60%주문가능수량 | 12 | Unit: 1 share, signed 12-digit number left-padded with 0 |
| `profa_60pred_reu_amt` | 60% margin previous-day reuse amount | 증거금60%전일재사용금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `profa_60tdy_reu_amt` | 60% margin same-day reuse amount | 증거금60%금일재사용금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `profa_100ord_alow_amt` | 100% margin orderable amount | 증거금100%주문가능금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `profa_100ord_alowq` | 100% margin orderable quantity | 증거금100%주문가능수량 | 12 | Unit: 1 share, signed 12-digit number left-padded with 0 |
| `profa_100pred_reu_amt` | 100% margin previous-day reuse amount | 증거금100%전일재사용금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `profa_100tdy_reu_amt` | 100% margin same-day reuse amount | 증거금100%금일재사용금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `min_ord_alow_amt` | No-uncollected orderable amount | 미수불가주문가능금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `min_ord_alowq` | No-uncollected orderable quantity | 미수불가주문가능수량 | 12 | Unit: 1 share, signed 12-digit number left-padded with 0 |
| `min_pred_reu_amt` | No-uncollected previous-day reuse amount | 미수불가전일재사용금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `min_tdy_reu_amt` | No-uncollected same-day reuse amount | 미수불가금일재사용금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `entr` | Deposit | 예수금 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `repl_amt` | Substitute amount | 대용금 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `uncla` | Receivable | 미수금 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `ord_pos_repl` | Orderable substitute | 주문가능대용 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `ord_alowa` | Orderable cash | 주문가능현금 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |

<a id="kt00012"></a>

## `kt00012` · `orderable_qty_by_credit()` — Orderable Quantity by Credit Margin Rate

신용보증금율별주문가능수량조회요청 · `POST /api/dostk/acnt`

```python
api.account.orderable_qty_by_credit(stk_cd=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stk_cd` | Stock code | 종목번호 | Y | 12 | Enter stock code |
| `uv` | Buy price | 매수가격 |  | 10 | Unit: KRW |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `stk_assr_rt` | Stock deposit rate | 종목보증금율 | 1 |   |
| `stk_assr_rt_nm` | Stock deposit rate name | 종목보증금율명 | 4 |   |
| `assr_30ord_alow_amt` | Guarantee deposit 30% orderable amount | 보증금30%주문가능금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `assr_30ord_alowq` | Guarantee deposit 30% orderable quantity | 보증금30%주문가능수량 | 12 | Unit: 1 share, signed 12-digit number left-padded with 0 |
| `assr_30pred_reu_amt` | Guarantee deposit 30% previous-day reuse amount | 보증금30%전일재사용금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `assr_30tdy_reu_amt` | Guarantee deposit 30% today reuse amount | 보증금30%금일재사용금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `assr_40ord_alow_amt` | Guarantee deposit 40% orderable amount | 보증금40%주문가능금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `assr_40ord_alowq` | Guarantee deposit 40% orderable quantity | 보증금40%주문가능수량 | 12 | Unit: 1 share, signed 12-digit number left-padded with 0 |
| `assr_40pred_reu_amt` | Guarantee deposit 40% previous-day reuse amount | 보증금40%전일재사용금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `assr_40tdy_reu_amt` | Guarantee deposit 40% today reuse amount | 보증금40%금일재사용금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `assr_50ord_alow_amt` | Guarantee deposit 50% orderable amount | 보증금50%주문가능금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `assr_50ord_alowq` | Guarantee deposit 50% orderable quantity | 보증금50%주문가능수량 | 12 | Unit: 1 share, signed 12-digit number left-padded with 0 |
| `assr_50pred_reu_amt` | Guarantee deposit 50% previous-day reuse amount | 보증금50%전일재사용금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `assr_50tdy_reu_amt` | Guarantee deposit 50% today reuse amount | 보증금50%금일재사용금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `assr_60ord_alow_amt` | Guarantee deposit 60% orderable amount | 보증금60%주문가능금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `assr_60ord_alowq` | Guarantee deposit 60% orderable quantity | 보증금60%주문가능수량 | 12 | Unit: 1 share, signed 12-digit number left-padded with 0 |
| `assr_60pred_reu_amt` | Guarantee deposit 60% previous-day reuse amount | 보증금60%전일재사용금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `assr_60tdy_reu_amt` | Guarantee deposit 60% today reuse amount | 보증금60%금일재사용금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `entr` | Deposit | 예수금 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `repl_amt` | Substitute amount | 대용금 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `uncla` | Receivable | 미수금 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `ord_pos_repl` | Orderable substitute | 주문가능대용 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `ord_alowa` | Orderable cash | 주문가능현금 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `out_alowa` | Uncollected-allowed amount | 미수가능금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `out_pos_qty` | Uncollected-allowed quantity | 미수가능수량 | 12 | Unit: 1 share, signed 12-digit number left-padded with 0 |
| `min_amt` | No-uncollected amount | 미수불가금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `min_qty` | No-uncollected quantity | 미수불가수량 | 12 | Unit: 1 share, signed 12-digit number left-padded with 0 |

<a id="kt00013"></a>

## `kt00013` · `margin_detail()` — Margin Detail Inquiry

증거금세부내역조회요청 · `POST /api/dostk/acnt`

```python
api.account.margin_detail()
```

**Request**

No request fields.

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `tdy_reu_objt_amt` | Today's reuse target amount | 금일재사용대상금액 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `tdy_reu_use_amt` | Today's reuse used amount | 금일재사용사용금액 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `tdy_reu_alowa` | Today's reusable amount | 금일재사용가능금액 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `tdy_reu_lmtt_amt` | Today's reuse limit amount | 금일재사용제한금액 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `tdy_reu_alowa_fin` | Today's reusable amount (final) | 금일재사용가능금액최종 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `pred_reu_objt_amt` | Previous-day reuse eligible amount | 전일재사용대상금액 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `pred_reu_use_amt` | Previous-day reuse used amount | 전일재사용사용금액 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `pred_reu_alowa` | Previous-day reusable amount | 전일재사용가능금액 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `pred_reu_lmtt_amt` | Previous-day reuse restricted amount | 전일재사용제한금액 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `pred_reu_alowa_fin` | Previous-day reusable amount (final) | 전일재사용가능금액최종 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `ch_amt` | Cash amount | 현금금액 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `ch_profa` | Cash margin | 현금증거금 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `use_pos_ch` | Available cash | 사용가능현금 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `ch_use_lmtt_amt` | Cash use restricted amount | 현금사용제한금액 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `use_pos_ch_fin` | Available cash (final) | 사용가능현금최종 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `repl_amt_amt` | Substitute amount | 대용금액 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `repl_profa` | Margin substitute | 대용증거금 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `use_pos_repl` | Available substitute | 사용가능대용 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `repl_use_lmtt_amt` | Substitute use restricted amount | 대용사용제한금액 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `use_pos_repl_fin` | Available substitute (final) | 사용가능대용최종 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `crd_grnta_ch` | Credit deposit cash | 신용보증금현금 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `crd_grnta_repl` | Credit deposit substitute | 신용보증금대용 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `crd_grnt_ch` | Credit collateral cash | 신용담보금현금 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `crd_grnt_repl` | Credit collateral substitute | 신용담보금대용 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `uncla` | Receivable | 미수금 | 12 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `ls_grnt_reu_gold` | Stock loan collateral reuse amount | 대주담보금재사용금 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `20ord_alow_amt` | 20% orderable amount | 20%주문가능금액 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `30ord_alow_amt` | 30% orderable amount | 30%주문가능금액 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `40ord_alow_amt` | 40% orderable amount | 40%주문가능금액 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `50ord_alow_amt` | 50% orderable amount | 50%주문가능금액 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `60ord_alow_amt` | 60% orderable amount | 60%주문가능금액 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `100ord_alow_amt` | 100% orderable amount | 100%주문가능금액 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `tdy_crd_rpya_loss_amt` | Today's credit repayment loss | 금일신용상환손실금액 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `pred_crd_rpya_loss_amt` | Previous-day credit repayment loss amount | 전일신용상환손실금액 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `tdy_ls_rpya_loss_repl_profa` | Today's stock loan repayment loss substitute margin | 금일대주상환손실대용증거금 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `pred_ls_rpya_loss_repl_profa` | Previous-day stock loan repayment loss substitute margin | 전일대주상환손실대용증거금 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `evlt_repl_amt_spg_use_skip` | Valuation substitute amount (excluding spot use) | 평가대용금(현물사용제외) | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `evlt_repl_rt` | Valuation substitute ratio | 평가대용비율 | 15 | Unit: %, percentage formatted to 7 decimal places |
| `crd_repl_profa` | Credit substitute margin | 신용대용증거금 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `ch_ord_repl_profa` | Cash order substitute margin | 현금주문대용증거금 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `crd_ord_repl_profa` | Credit order substitute margin | 신용주문대용증거금 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `crd_repl_conv_gold` | Credit substitute converted amount | 신용대용환산금 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `repl_alowa` | Substitutable amount (cash restricted) | 대용가능금액(현금제한) | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `repl_alowa_2` | Substitutable amount 2 (credit restricted) | 대용가능금액2(신용제한) | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `ch_repl_lck_gold` | Cash substitute shortfall | 현금대용부족금 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `crd_repl_lck_gold` | Credit substitute shortfall | 신용대용부족금 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `ch_ord_alow_repla` | Cash orderable substitute amount | 현금주문가능대용금 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `crd_ord_alow_repla` | Credit orderable substitute amount | 신용주문가능대용금 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `d2vexct_entr` | D+2 provisional settlement deposit | D2가정산예수금 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `d2ch_ord_alow_amt` | D+2 cash orderable amount | D2현금주문가능금액 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |

<a id="kt00015"></a>

## `kt00015` · `comprehensive_transaction_history()` — Comprehensive Transaction History

위탁종합거래내역요청 · `POST /api/dostk/acnt`

```python
api.account.comprehensive_transaction_history(strt_dt=..., end_dt=..., tp=..., gds_tp=..., dmst_stex_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `strt_dt` | Start date | 시작일자 | Y | 8 | YYYYMMDD |
| `end_dt` | End date | 종료일자 | Y | 8 | YYYYMMDD |
| `tp` | Type | 구분 | Y | 1 | 0: all, 1: deposits/withdrawals, 2: stock inflow/outflow, 3: trades, 4: buy, 5: sell, 6: deposit, 7: withdrawal, A: deposit from deposited-securities collateral loan, B: deposit from sale-proceeds collateral loan, C: cash repayment (margin loan, collateral repayment), F: currency exchange, M: deposits/withdrawals + currency exchange, G: foreign currency buy, H: foreign currency sell, I: currency exchange settlement deposit, J: currency exchange settlement withdrawal |
| `stk_cd` | Stock code | 종목코드 |  | 12 | Enter stock code |
| `crnc_cd` | Currency code | 통화코드 |  | 3 | 3-letter currency code |
| `gds_tp` | Product type | 상품구분 | Y | 1 | 0: all, 1: domestic stocks, 2: beneficiary certificates, 3: overseas stocks, 4: financial products |
| `frgn_stex_code` | Overseas exchange code | 해외거래소코드 |  | 10 |   |
| `dmst_stex_tp` | Domestic exchange type | 국내거래소구분 | Y | 6 | %: (all), KRX: Korea Exchange, NXT: Nextrade |
| `qry_sort_tp` | Query sort type | 조회정렬구분 |  | 1 | 1: most recent trades first, 2: oldest trades first (oldest first if omitted) |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `trst_ovrl_trde_prps_array` (list) | Brokerage comprehensive transaction history list | 위탁종합거래내역배열 |  |   |
| `trst_ovrl_trde_prps_array[].trde_dt` | Trade date | 거래일자 | 8 | YYYYMMDD |
| `trst_ovrl_trde_prps_array[].trde_no` | Transaction number | 거래번호 | 9 | 9-digit transaction number |
| `trst_ovrl_trde_prps_array[].rmrk_nm` | Remarks | 적요명 | 60 |   |
| `trst_ovrl_trde_prps_array[].crd_deal_tp_nm` | Credit trade type name | 신용거래구분명 | 20 |   |
| `trst_ovrl_trde_prps_array[].exct_amt` | Settlement amount | 정산금액 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `trst_ovrl_trde_prps_array[].loan_amt_rpya` | Loan repayment | 대출금상환 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `trst_ovrl_trde_prps_array[].fc_trde_amt` | Trading amount (foreign currency) | 거래금액(외) | 15 |   |
| `trst_ovrl_trde_prps_array[].fc_exct_amt` | Settlement amount (foreign currency) | 정산금액(외) | 15 |   |
| `trst_ovrl_trde_prps_array[].entra_remn` | Deposit balance | 예수금잔고 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `trst_ovrl_trde_prps_array[].crnc_cd` | Currency code | 통화코드 | 3 |   |
| `trst_ovrl_trde_prps_array[].trde_ocr_tp` | Transaction kind type | 거래종류구분 | 2 | 1: deposits/withdrawals, 2: fund, 3: ELS, 4: bonds, 5: overseas bonds, 6: foreign currency RP, 7: foreign currency issued notes |
| `trst_ovrl_trde_prps_array[].trde_kind_nm` | Transaction kind name | 거래종류명 | 20 | Korean name of the trade occurrence type (trde_ocr_tp) |
| `trst_ovrl_trde_prps_array[].stk_nm` | Stock name | 종목명 | 40 |   |
| `trst_ovrl_trde_prps_array[].trde_amt` | Trading amount | 거래금액 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `trst_ovrl_trde_prps_array[].trde_agri_tax` | Transaction and special rural development tax | 거래및농특세 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `trst_ovrl_trde_prps_array[].rpy_diffa` | Repayment difference | 상환차금 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `trst_ovrl_trde_prps_array[].fc_trde_tax` | Transaction tax (foreign currency) | 거래세(외) | 15 |   |
| `trst_ovrl_trde_prps_array[].dly_sum` | Overdue total | 연체합 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `trst_ovrl_trde_prps_array[].fc_entra` | Foreign currency deposit | 외화예수금잔고 | 15 |   |
| `trst_ovrl_trde_prps_array[].mdia_tp_nm` | Media type name | 매체구분명 | 20 |   |
| `trst_ovrl_trde_prps_array[].io_tp` | Deposit/withdrawal type | 입출구분 | 1 |   |
| `trst_ovrl_trde_prps_array[].io_tp_nm` | Order type | 입출구분명 | 10 |   |
| `trst_ovrl_trde_prps_array[].orig_deal_no` | Original transaction number | 원거래번호 | 9 | Output as '000000000' if there is no original transaction |
| `trst_ovrl_trde_prps_array[].stk_cd` | Stock code | 종목코드 | 12 | 1-character prefix + 6-digit stock code, prefix (A: stock / J: ELW / Q: ETN) |
| `trst_ovrl_trde_prps_array[].trde_qty_jwa_cnt` | Trade quantity/units | 거래수량/좌수 | 30 |   |
| `trst_ovrl_trde_prps_array[].cmsn` | Commission | 수수료 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `trst_ovrl_trde_prps_array[].int_ls_usfe` | Interest/stock loan fee | 이자/대주이용 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `trst_ovrl_trde_prps_array[].fc_cmsn` | Commission (foreign currency) | 수수료(외) | 15 |   |
| `trst_ovrl_trde_prps_array[].fc_dly_sum` | Overdue total (foreign currency) | 연체합(외) | 15 |   |
| `trst_ovrl_trde_prps_array[].vlbl_nowrm` | Securities balance | 유가금잔 | 30 |   |
| `trst_ovrl_trde_prps_array[].proc_tm` | Processing time | 처리시간 | 111 | HH:mm:ss |
| `trst_ovrl_trde_prps_array[].isin_cd` | ISIN code | ISIN코드 | 12 |   |
| `trst_ovrl_trde_prps_array[].stex_cd` | Exchange code | 거래소코드 | 10 |   |
| `trst_ovrl_trde_prps_array[].stex_nm` | Exchange name | 거래소명 | 20 |   |
| `trst_ovrl_trde_prps_array[].trde_unit` | Trade unit price/exchange rate | 거래단가/환율 | 20 |   |
| `trst_ovrl_trde_prps_array[].incm_resi_tax` | Income/resident tax | 소득/주민세 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `trst_ovrl_trde_prps_array[].loan_dt` | Loan date | 대출일 | 8 | YYYYMMDD |
| `trst_ovrl_trde_prps_array[].uncl_ocr` | Receivable occurrence | 미수(원/주) | 30 |   |
| `trst_ovrl_trde_prps_array[].rpym_sum` | Total repayment | 변제합 | 30 |   |
| `trst_ovrl_trde_prps_array[].cntr_dt` | Execution date | 체결일 | 8 | YYYYMMDD |
| `trst_ovrl_trde_prps_array[].rcpy_no` | Cash transaction number | 출납번호 | 20 |   |
| `trst_ovrl_trde_prps_array[].prcsr` | Processor | 처리자 | 20 |   |
| `trst_ovrl_trde_prps_array[].proc_brch` | Processing branch | 처리점 | 20 |   |
| `trst_ovrl_trde_prps_array[].trde_stle` | Trade form | 매매형태 | 40 |   |
| `trst_ovrl_trde_prps_array[].txon_base_pric` | Taxation base price | 과세기준가 | 15 |   |
| `trst_ovrl_trde_prps_array[].tax_sum_cmsn` | Total tax and commission | 세금수수료합 | 15 |   |
| `trst_ovrl_trde_prps_array[].frgn_pay_txam` | Foreign tax paid (foreign currency) | 외국납부세액(외) | 15 |   |
| `trst_ovrl_trde_prps_array[].fc_uncl_ocr` | Receivable (foreign currency) | 미수(외) | 15 |   |
| `trst_ovrl_trde_prps_array[].rpym_sum_fr` | Total repayment (foreign) | 변제합(외) | 30 |   |
| `trst_ovrl_trde_prps_array[].rcpmnyer` | Depositor | 입금자 | 20 |   |
| `trst_ovrl_trde_prps_array[].trde_prtc_tp` | Transaction history type | 거래내역구분 | 2 |   |

<a id="kt00016"></a>

## `kt00016` · `daily_return_detail()` — Daily Account Return Rate Detail

일별계좌수익률상세현황요청 · `POST /api/dostk/acnt`

```python
api.account.daily_return_detail(fr_dt=..., to_dt=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `fr_dt` | Start date | 평가시작일 | Y | 8 | YYYYMMDD |
| `to_dt` | End date | 평가종료일 | Y | 8 | YYYYMMDD |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `mang_empno` | Managing employee number | 관리사원번호 | 8 |   |
| `mngr_nm` | Manager name | 관리자명 | 8 |   |
| `dept_nm` | Managing branch | 관리자지점 | 30 |   |
| `entr_fr` | Deposit at start | 예수금_초 | 30 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `entr_to` | Deposit at end | 예수금_말 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `scrt_evlt_amt_fr` | Securities valuation amount (start) | 유가증권평가금액_초 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `scrt_evlt_amt_to` | Securities valuation amount (end) | 유가증권평가금액_말 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `ls_grnt_fr` | Stock loan collateral (beginning) | 대주담보금_초 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `ls_grnt_to` | Stock loan collateral (end) | 대주담보금_말 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `crd_loan_fr` | Credit margin loan (beginning) | 신용융자금_초 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `crd_loan_to` | Credit margin loan (end) | 신용융자금_말 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `ch_uncla_fr` | Cash receivable (beginning) | 현금미수금_초 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `ch_uncla_to` | Cash receivable (end) | 현금미수금_말 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `krw_asgna_fr` | KRW substitute amount at start | 원화대용금_초 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `krw_asgna_to` | KRW substitute amount at end | 원화대용금_말 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `ls_evlta_fr` | Stock loan valuation (beginning) | 대주평가금_초 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `ls_evlta_to` | Stock loan valuation (end) | 대주평가금_말 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `rght_evlta_fr` | Rights valuation (beginning) | 권리평가금_초 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `rght_evlta_to` | Rights valuation (end) | 권리평가금_말 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `loan_amt_fr` | Loan amount at start | 대출금_초 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `loan_amt_to` | Loan amount at end | 대출금_말 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `etc_loana_fr` | Other loans at start | 기타대여금_초 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `etc_loana_to` | Other loans at end | 기타대여금_말 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `crd_int_npay_gold_fr` | Unpaid credit interest (beginning) | 신용이자미납금_초 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `crd_int_npay_gold_to` | Unpaid credit interest (end) | 신용이자미납금_말 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `crd_int_fr` | Credit interest (beginning) | 신용이자_초 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `crd_int_to` | Credit interest (end) | 신용이자_말 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `tot_amt_fr` | Total net assets (start) | 순자산액계_초 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `tot_amt_to` | Total net assets (end) | 순자산액계_말 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `invt_bsamt` | Average invested principal | 투자원금평잔 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `evltv_prft` | Valuation P/L | 평가손익 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `prft_rt` | Return rate | 수익률 | 12 | Unit: %, percentage formatted to 2 decimal places |
| `tern_rt` | Turnover rate | 회전율 | 12 | Unit: %, percentage formatted to 2 decimal places |
| `termin_tot_trns` | Total deposits in period | 기간내총입금 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `termin_tot_pymn` | Total withdrawals in period | 기간내총출금 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `termin_tot_inq` | Total securities received in period | 기간내총입고 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `termin_tot_outq` | Total securities delivered in period | 기간내총출고 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `futr_repl_sella` | Futures substitute sell amount | 선물대용매도금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `trst_repl_sella` | Brokerage substitute sell amount | 위탁대용매도금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |

<a id="kt00017"></a>

## `kt00017` · `today_account_status()` — Today Account Status by Account

계좌별당일현황요청 · `POST /api/dostk/acnt`

```python
api.account.today_account_status()
```

**Request**

No request fields.

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `d2_entra` | D+2 estimated deposit | D+2추정예수금 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `crd_int_npay_gold` | Unpaid credit interest | 신용이자미납금 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `etc_loana` | Other loans | 기타대여금 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `gnrl_stk_evlt_amt_d2` | General stock valuation amount D+2 | 일반주식평가금액D+2 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `dpst_grnt_use_amt_d2` | Deposit-collateralized loan D+2 | 예탁담보대출금D+2 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `crd_stk_evlt_amt_d2` | Deposited collateral stock valuation D+2 | 예탁담보주식평가금액D+2 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `crd_loan_d2` | Credit margin loan D+2 | 신용융자금D+2 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `crd_loan_evlta_d2` | Credit margin loan valuation D+2 | 신용융자평가금D+2 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `crd_ls_grnt_d2` | Credit stock loan collateral D+2 | 신용대주담보금D+2 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `crd_ls_evlta_d2` | Credit stock loan valuation D+2 | 신용대주평가금D+2 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `ina_amt` | Deposit amount | 입금금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `outa` | Withdrawal amount | 출금금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `inq_amt` | Inbound transfer amount | 입고금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `outq_amt` | Stock outgoing amount | 출고금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `sell_amt` | Sell amount | 매도금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `buy_amt` | Buy amount | 매수금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `cmsn` | Commission | 수수료 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `tax` | Tax | 세금 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `stk_pur_cptal_loan_amt` | Stock purchase loan amount | 주식매입자금대출금 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `rp_evlt_amt` | RP valuation amount | RP평가금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `bd_evlt_amt` | Bond valuation amount | 채권평가금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `elsevlt_amt` | ELS valuation amount | ELS평가금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `crd_int_amt` | Credit interest amount | 신용이자금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `sel_prica_grnt_loan_int_amt_amt` | Sell proceeds collateral loan interest | 매도대금담보대출이자금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `dvida_amt` | Dividend amount | 배당금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |

<a id="kt00018"></a>

## `kt00018` · `evaluation_balance_detail()` — Account Evaluation Balance Detail

계좌평가잔고내역요청 · `POST /api/dostk/acnt`

```python
api.account.evaluation_balance_detail(qry_tp=..., dmst_stex_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `qry_tp` | Query type | 조회구분 | Y | 1 | 1: combined, 2: individual |
| `dmst_stex_tp` | Domestic exchange type | 국내거래소구분 | Y | 6 | KRX: Korea Exchange,NXT: Nextrade |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `tot_pur_amt` | Total purchase amount | 총매입금액 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `tot_evlt_amt` | Total valuation amount | 총평가금액 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `tot_evlt_pl` | Total valuation P/L | 총평가손익금액 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `tot_prft_rt` | Total return rate | 총수익률(%) | 12 | Unit: %, percentage formatted to 2 decimal places |
| `prsm_dpst_aset_amt` | Estimated deposited assets | 추정예탁자산 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `tot_loan_amt` | Total loan amount | 총대출금 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `tot_crd_loan_amt` | Total margin loan amount | 총융자금액 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `tot_crd_ls_amt` | Total stock loan amount | 총대주금액 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `acnt_evlt_remn_indv_tot` (list) | Account valuation balance individual total | 계좌평가잔고개별합산 |  |   |
| `acnt_evlt_remn_indv_tot[].stk_cd` | Stock code | 종목번호 | 12 | 1-character prefix + 6-digit stock code, prefix (A: stock / J: ELW / Q: ETN) |
| `acnt_evlt_remn_indv_tot[].stk_nm` | Stock name | 종목명 | 40 |   |
| `acnt_evlt_remn_indv_tot[].evltv_prft` | Valuation P/L | 평가손익 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `acnt_evlt_remn_indv_tot[].prft_rt` | Return rate | 수익률(%) | 12 | Unit: %, percentage formatted to 2 decimal places |
| `acnt_evlt_remn_indv_tot[].pur_pric` | Purchase price | 매입가 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `acnt_evlt_remn_indv_tot[].pred_close_pric` | Previous-day close price | 전일종가 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `acnt_evlt_remn_indv_tot[].rmnd_qty` | Holding quantity | 보유수량 | 15 | Unit: 1 share, signed 15-digit number left-padded with 0 |
| `acnt_evlt_remn_indv_tot[].trde_able_qty` | Tradable quantity | 매매가능수량 | 15 | Unit: 1 share, signed 15-digit number left-padded with 0 |
| `acnt_evlt_remn_indv_tot[].cur_prc` | Current price | 현재가 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `acnt_evlt_remn_indv_tot[].pred_buyq` | Previous-day buy quantity | 전일매수수량 | 15 | Unit: 1 share, signed 15-digit number left-padded with 0 |
| `acnt_evlt_remn_indv_tot[].pred_sellq` | Previous-day sell quantity | 전일매도수량 | 15 | Unit: 1 share, signed 15-digit number left-padded with 0 |
| `acnt_evlt_remn_indv_tot[].tdy_buyq` | Today's buy quantity | 금일매수수량 | 15 | Unit: 1 share, signed 15-digit number left-padded with 0 |
| `acnt_evlt_remn_indv_tot[].tdy_sellq` | Today's sell quantity | 금일매도수량 | 15 | Unit: 1 share, signed 15-digit number left-padded with 0 |
| `acnt_evlt_remn_indv_tot[].pur_amt` | Purchase amount | 매입금액 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `acnt_evlt_remn_indv_tot[].pur_cmsn` | Purchase commission | 매입수수료 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `acnt_evlt_remn_indv_tot[].evlt_amt` | Valuation amount | 평가금액 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `acnt_evlt_remn_indv_tot[].sell_cmsn` | Valuation commission | 평가수수료 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `acnt_evlt_remn_indv_tot[].tax` | Tax | 세금 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `acnt_evlt_remn_indv_tot[].sum_cmsn` | Total commission | 수수료합 | 15 | Purchase fee + valuation fee |
| `acnt_evlt_remn_indv_tot[].poss_rt` | Holding weight (%) | 보유비중(%) | 12 | Unit: %, percentage formatted to 2 decimal places |
| `acnt_evlt_remn_indv_tot[].crd_tp` | Credit type | 신용구분 | 2 |   |
| `acnt_evlt_remn_indv_tot[].crd_tp_nm` | Credit type name | 신용구분명 | 4 |   |
| `acnt_evlt_remn_indv_tot[].crd_loan_dt` | Loan date | 대출일 | 8 | YYYYMMDD |

<a id="kt50020"></a>

## `kt50020` · `gold_spot_balance()` — Gold Spot Balance

금현물 잔고확인 · `POST /api/dostk/acnt`

```python
api.account.gold_spot_balance()
```

**Request**

No request fields.

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `tot_entr` | Deposit | 예수금 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `net_entr` | Estimated deposit | 추정예수금 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `tot_est_amt` | Balance valuation amount | 잔고평가액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `net_amt` | Deposited asset valuation | 예탁자산평가액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `tot_book_amt2` | Total purchase amount | 총매입금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `tot_dep_amt` | Estimated deposited assets | 추정예탁자산 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `paym_alowa` | Withdrawable amount | 출금가능금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `pl_amt` | P/L amount | 실현손익 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `gold_acnt_evlt_prst` (list) | Gold spot account valuation status | 금현물계좌평가현황 |  |   |
| `gold_acnt_evlt_prst[].stk_cd` | Stock code | 종목코드 | 30 | Gold item code |
| `gold_acnt_evlt_prst[].stk_nm` | Stock name | 종목명 | 12 | Gold item code description |
| `gold_acnt_evlt_prst[].real_qty` | Holding quantity | 보유수량 | 12 | Unit: 1 share, signed 12-digit number left-padded with 0 |
| `gold_acnt_evlt_prst[].avg_prc` | Average unit price | 평균단가 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `gold_acnt_evlt_prst[].cur_prc` | Current price | 현재가 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `gold_acnt_evlt_prst[].est_amt` | Valuation amount | 평가금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `gold_acnt_evlt_prst[].est_lspft` | P/L amount | 손익금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `gold_acnt_evlt_prst[].est_ratio` | P/L rate | 손익율 | 12 | Unit: %, percentage formatted to 4 decimal places |
| `gold_acnt_evlt_prst[].cmsn` | Commission | 수수료 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `gold_acnt_evlt_prst[].vlad_tax` | Value-added tax | 부가가치세 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `gold_acnt_evlt_prst[].book_amt2` | Purchase amount | 매입금액 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `gold_acnt_evlt_prst[].pl_prch_prc` | Break-even purchase price | 손익분기매입가 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `gold_acnt_evlt_prst[].qty` | Quantity | 결제잔고 | 12 | Unit: 1 share, signed 12-digit number left-padded with 0 |
| `gold_acnt_evlt_prst[].buy_qty` | Buy quantity | 매수수량 | 12 | Unit: 1 share, signed 12-digit number left-padded with 0 |
| `gold_acnt_evlt_prst[].sell_qty` | Sell quantity | 매도수량 | 12 | Unit: 1 share, signed 12-digit number left-padded with 0 |
| `gold_acnt_evlt_prst[].able_qty` | Available quantity | 가능수량 | 12 | Unit: 1 share, signed 12-digit number left-padded with 0 |

<a id="kt50021"></a>

## `kt50021` · `gold_spot_deposit()` — Gold Spot Deposit

금현물 예수금 · `POST /api/dostk/acnt`

```python
api.account.gold_spot_deposit()
```

**Request**

No request fields.

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `entra` | Deposit | 예수금 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `profa_ch` | Margin cash | 증거금현금 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `chck_ina_amt` | Check deposit amount | 수표입금액 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `etc_loan` | Other loans | 기타대여금 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `etc_loan_dlfe` | Other loans overdue fee | 기타대여금연체료 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `etc_loan_tot` | Other loans total | 기타대여금합계 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `prsm_entra` | Estimated deposit | 추정예수금 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `buy_exct_amt` | Buy settlement amount | 매수정산금 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `sell_exct_amt` | Sell settlement amount | 매도정산금 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `sell_buy_exct_amt` | Sell/buy settlement amount | 매도매수정산금 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `dly_amt` | Overdue amount | 미수변제소요금 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `prsm_pymn_alow_amt` | Estimated withdrawable amount | 추정출금가능금액 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `pymn_alow_amt` | Withdrawable amount | 출금가능금액 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `ord_alow_amt` | Orderable amount | 주문가능금액 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |

<a id="kt50030"></a>

## `kt50030` · `gold_spot_order_execution_all()` — Gold Spot All Order Execution

금현물 주문체결전체조회 · `POST /api/dostk/acnt`

```python
api.account.gold_spot_order_execution_all(ord_dt=..., mrkt_deal_tp=..., stk_bond_tp=..., slby_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `ord_dt` | Order date | 주문일자 | Y | 8 | YYYYMMDD |
| `qry_tp` | Query type | 조회구분 |  | 1 | 1: order sequence, 2: reverse order |
| `mrkt_deal_tp` | Market type | 시장구분 | Y | 1 | 5: KRX spot gold, fixed to 5 |
| `stk_bond_tp` | Stock/bond type | 주식채권구분 | Y | 1 | 0: all, 1: stocks, 2: bonds |
| `slby_tp` | Sell/buy type | 매도수구분 | Y | 1 | 0: all, 1: sell, 2: buy |
| `stk_cd` | Stock code | 종목코드 |  | 12 | M04020000: gold 99.99_1kg, M04020100: mini gold 99.99_100g, set to empty ('') to query all |
| `fr_ord_no` | Start order number | 시작주문번호 |  | 7 | When a start order number is entered, earlier orders are not queried; set to empty ('') to query all |
| `dmst_stex_tp` | Domestic exchange type | 국내거래소구분 |  | 6 | %: (all), KRX, NXT, SOR |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `acnt_ord_cntr_prst` (list) | Order execution status by account | 계좌별주문체결현황 |  |   |
| `acnt_ord_cntr_prst[].stk_bond_tp` | Stock/bond type | 주식채권구분 | 1 |   |
| `acnt_ord_cntr_prst[].ord_no` | Order number | 주문번호 | 7 | 7-digit order number |
| `acnt_ord_cntr_prst[].stk_cd` | Stock code | 상품코드 | 12 | 9-digit gold item code |
| `acnt_ord_cntr_prst[].trde_tp` | Trade type | 매매구분 | 12 |   |
| `acnt_ord_cntr_prst[].io_tp_nm` | Order type | 주문유형구분 | 20 |   |
| `acnt_ord_cntr_prst[].ord_qty` | Order quantity | 주문수량 | 10 | Unit: 1 share, signed 10-digit number left-padded with 0 |
| `acnt_ord_cntr_prst[].ord_uv` | Order price | 주문단가 | 10 | Unit: KRW, signed 10-digit number left-padded with 0 |
| `acnt_ord_cntr_prst[].cnfm_qty` | Confirmed quantity | 확인수량 | 10 | Unit: 1 share, signed 10-digit number left-padded with 0 |
| `acnt_ord_cntr_prst[].data_send_end_tp` | Receipt type | 접수구분 | 12 |   |
| `acnt_ord_cntr_prst[].mrkt_deal_tp` | Market type | 시장구분 | 1 |   |
| `acnt_ord_cntr_prst[].rsrv_tp` | Reserved order type | 예약/반대여부 | 4 |   |
| `acnt_ord_cntr_prst[].orig_ord_no` | Original order number | 원주문번호 | 7 | Output as '0000000' if there is no original order |
| `acnt_ord_cntr_prst[].stk_nm` | Stock name | 종목명 | 40 |   |
| `acnt_ord_cntr_prst[].dcd_tp_nm` | Settlement type | 결제구분 | 4 |   |
| `acnt_ord_cntr_prst[].crd_deal_tp` | Credit trade type | 신용거래구분 | 20 |   |
| `acnt_ord_cntr_prst[].cntr_qty` | Executed quantity | 체결수량 | 10 | Unit: 1 share, signed 10-digit number left-padded with 0 |
| `acnt_ord_cntr_prst[].cntr_uv` | Execution unit price | 체결단가 | 10 | Unit: KRW, signed 10-digit number left-padded with 0 |
| `acnt_ord_cntr_prst[].ord_remnq` | Order remaining quantity | 미체결수량 | 10 | Unit: 1 share, signed 10-digit number left-padded with 0 |
| `acnt_ord_cntr_prst[].comm_ord_tp` | Communication type | 통신구분 | 10 |   |
| `acnt_ord_cntr_prst[].mdfy_cncl_tp` | Modify/cancel type | 정정취소구분 | 20 |   |
| `acnt_ord_cntr_prst[].dmst_stex_tp` | Domestic exchange type | 국내거래소구분 | 6 |   |
| `acnt_ord_cntr_prst[].cond_uv` | Stop price | 스톱가 | 10 | Unit: KRW, signed 10-digit number left-padded with 0 |

<a id="kt50031"></a>

## `kt50031` · `gold_spot_order_execution()` — Gold Spot Order Execution

금현물 주문체결조회 · `POST /api/dostk/acnt`

```python
api.account.gold_spot_order_execution(qry_tp=..., stk_bond_tp=..., sell_tp=..., dmst_stex_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `ord_dt` | Order date | 주문일자 |  | 8 | YYYYMMDD |
| `qry_tp` | Query type | 조회구분 | Y | 1 | 1: order sequence, 2: reverse order, 3: unfilled, 4: execution history only |
| `stk_bond_tp` | Stock/bond type | 주식채권구분 | Y | 1 | 0: all, 1: stocks, 2: bonds |
| `sell_tp` | Sell/buy type | 매도수구분 | Y | 1 | 0: all, 1: sell, 2: buy |
| `stk_cd` | Stock code | 종목코드 |  | 12 | M04020000: gold 99.99_1kg, M04020100: mini gold 99.99_100g, set to empty ('') to query all |
| `fr_ord_no` | Start order number | 시작주문번호 |  | 7 | When a start order number is entered, earlier orders are not queried; set to empty ('') to query all |
| `dmst_stex_tp` | Domestic exchange type | 국내거래소구분 | Y | 6 | %: (all), KRX: Korea Exchange, NXT: Nextrade, SOR: smart order routing |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `acnt_ord_cntr_prps_dtl` (list) | Order execution details by account | 계좌별주문체결내역상세 |  |   |
| `acnt_ord_cntr_prps_dtl[].ord_no` | Order number | 주문번호 | 7 | 7-digit order number |
| `acnt_ord_cntr_prps_dtl[].stk_cd` | Stock code | 종목번호 | 12 | 9-digit gold item code |
| `acnt_ord_cntr_prps_dtl[].trde_tp` | Trade type | 매매구분 | 20 |   |
| `acnt_ord_cntr_prps_dtl[].crd_tp` | Credit type | 신용구분 | 20 |   |
| `acnt_ord_cntr_prps_dtl[].ord_qty` | Order quantity | 주문수량 | 10 | Unit: 1 share, signed 10-digit number left-padded with 0 |
| `acnt_ord_cntr_prps_dtl[].ord_uv` | Order price | 주문단가 | 10 | Unit: KRW, signed 10-digit number left-padded with 0 |
| `acnt_ord_cntr_prps_dtl[].cnfm_qty` | Confirmed quantity | 확인수량 | 10 | Unit: 1 share, signed 10-digit number left-padded with 0 |
| `acnt_ord_cntr_prps_dtl[].acpt_tp` | Acceptance type | 접수구분 | 20 |   |
| `acnt_ord_cntr_prps_dtl[].rsrv_tp` | Reserved order type | 반대여부 | 20 |   |
| `acnt_ord_cntr_prps_dtl[].ord_tm` | Order time | 주문시간 | 8 | HH:mm:ss |
| `acnt_ord_cntr_prps_dtl[].ori_ord` | Original order | 원주문 | 7 | Output as '0000000' if there is no original order |
| `acnt_ord_cntr_prps_dtl[].stk_nm` | Stock name | 종목명 | 40 |   |
| `acnt_ord_cntr_prps_dtl[].io_tp_nm` | Order type | 주문구분 | 20 |   |
| `acnt_ord_cntr_prps_dtl[].loan_dt` | Loan date | 대출일 | 8 | YYYYMMDD |
| `acnt_ord_cntr_prps_dtl[].cntr_qty` | Executed quantity | 체결수량 | 10 | Unit: 1 share, signed 10-digit number left-padded with 0 |
| `acnt_ord_cntr_prps_dtl[].cntr_uv` | Execution unit price | 체결단가 | 10 | Unit: KRW, signed 10-digit number left-padded with 0 |
| `acnt_ord_cntr_prps_dtl[].ord_remnq` | Order remaining quantity | 주문잔량 | 10 | Unit: 1 share, signed 10-digit number left-padded with 0 |
| `acnt_ord_cntr_prps_dtl[].comm_ord_tp` | Communication type | 통신구분 | 20 |   |
| `acnt_ord_cntr_prps_dtl[].mdfy_cncl` | Modify/cancel | 정정취소 | 20 |   |
| `acnt_ord_cntr_prps_dtl[].cnfm_tm` | Confirmation time | 확인시간 | 8 | HH:mm:ss |
| `acnt_ord_cntr_prps_dtl[].dmst_stex_tp` | Domestic exchange type | 국내거래소구분 | 8 |   |
| `acnt_ord_cntr_prps_dtl[].cond_uv` | Stop price | 스톱가 | 10 | Unit: KRW, signed 10-digit number left-padded with 0 |

<a id="kt50032"></a>

## `kt50032` · `gold_spot_transaction_history()` — Gold Spot Transaction History

금현물 거래내역조회 · `POST /api/dostk/acnt`

```python
api.account.gold_spot_transaction_history()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `strt_dt` | Start date | 시작일자 |  | 8 | YYYYMMDD |
| `end_dt` | End date | 종료일자 |  | 8 | YYYYMMDD |
| `tp` | Type | 구분 |  | 1 | 0: all, 1: deposits/withdrawals, 2: stock outflow, 3: trades, 4: buy, 5: sell, 6: deposit, 7: withdrawal |
| `stk_cd` | Stock code | 종목코드 |  | 12 | M04020000: gold 99.99_1kg, M04020100: mini gold 99.99_100g, set to empty ('') to query all |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `acnt_print` | Account number (for display) | 계좌번호 | 62 | Account number for display |
| `gold_trde_hist` (list) | Gold spot transaction history | 금현물거래내역 |  |   |
| `gold_trde_hist[].deal_dt` | Transaction date | 거래일자 | 8 | YYYYMMDD |
| `gold_trde_hist[].deal_no` | Transaction number | 거래번호 | 9 | 9-digit transaction number |
| `gold_trde_hist[].rmrk_nm` | Remarks | 적요명 | 60 |   |
| `gold_trde_hist[].deal_qty` | Transaction quantity | 거래수량 | 15 | Unit: 1 share, signed 15-digit number left-padded with 0 |
| `gold_trde_hist[].gold_spot_vat` | Gold spot VAT | 금현물부가가치세 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `gold_trde_hist[].exct_amt` | Settlement amount | 정산금액 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `gold_trde_hist[].dly_sum` | Overdue total | 연체합 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `gold_trde_hist[].entra_remn` | Deposit balance | 예수금잔고 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `gold_trde_hist[].mdia_nm` | Media type name | 메체구분명 | 20 |   |
| `gold_trde_hist[].orig_deal_no` | Original transaction number | 원거래번호 | 7 | Output as '0000000' if there is no original order |
| `gold_trde_hist[].stk_nm` | Stock name | 종목명 | 40 |   |
| `gold_trde_hist[].uv_exrt` | Trade unit price/exchange rate | 거래단가 | 15 |   |
| `gold_trde_hist[].cmsn` | Commission | 수수료 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `gold_trde_hist[].uncl_ocr` | Receivable occurrence | 미수(원/g) | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `gold_trde_hist[].rpym_sum` | Total repayment | 변제합 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `gold_trde_hist[].spot_remn` | Cash stock balance | 현물잔고 | 15 | Unit: 1 share, signed 15-digit number left-padded with 0 |
| `gold_trde_hist[].proc_time` | Processing time | 처리시간 | 8 | HH:mm:ss |
| `gold_trde_hist[].rcpy_no` | Cash transaction number | 출납번호 | 9 | 9-digit deposit/withdrawal number |
| `gold_trde_hist[].stk_cd` | Stock code | 종목코드 | 12 | Gold item code |
| `gold_trde_hist[].deal_amt` | Transaction amount | 거래금액 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `gold_trde_hist[].tax_tot_amt` | Income/resident tax | 소득/주민세 | 15 | Unit: KRW, signed 15-digit number left-padded with 0 |
| `gold_trde_hist[].cntr_dt` | Execution date | 체결일 | 8 | YYYYMMDD |
| `gold_trde_hist[].proc_brch_nm` | Processing branch | 처리점 | 20 |   |
| `gold_trde_hist[].prcsr` | Processor | 처리자 | 20 |   |

<a id="kt50075"></a>

## `kt50075` · `gold_spot_unfilled_orders()` — Gold Spot Unfilled Orders

금현물 미체결조회 · `POST /api/dostk/acnt`

```python
api.account.gold_spot_unfilled_orders(ord_dt=..., mrkt_deal_tp=..., stk_bond_tp=..., sell_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `ord_dt` | Order date | 주문일자 | Y | 8 | YYYYMMDD |
| `qry_tp` | Query type | 조회구분 |  | 1 | 1: order sequence, 2: reverse order |
| `mrkt_deal_tp` | Market type | 시장구분 | Y | 1 | 5: KRW spot gold, fixed to 5 |
| `stk_bond_tp` | Stock/bond type | 주식채권구분 | Y | 1 | 0: all, 1: stocks, 2: bonds |
| `sell_tp` | Sell/buy type | 매도수구분 | Y | 1 | 0: all, 1: sell, 2: buy |
| `stk_cd` | Stock code | 종목코드 |  | 12 | M04020000: gold 99.99_1kg, M04020100: mini gold 99.99_100g, set to empty ('') to query all |
| `fr_ord_no` | Start order number | 시작주문번호 |  | 7 | When a start order number is entered, earlier orders are not queried; set to empty ('') to query all |
| `dmst_stex_tp` | Domestic exchange type | 국내거래소구분 |  | 6 | %: (all), KRX, NXT, SOR |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `acnt_ord_oso_prst` (list) | Unfilled order status by account | 계좌별주문미체결현황 |  |   |
| `acnt_ord_oso_prst[].stk_bond_tp` | Stock/bond type | 주식채권구분 | 1 |   |
| `acnt_ord_oso_prst[].ord_no` | Order number | 주문번호 | 7 | 7-digit order number |
| `acnt_ord_oso_prst[].stk_cd` | Stock code | 상품코드 | 12 | 9-digit gold item code |
| `acnt_ord_oso_prst[].trde_tp` | Trade type | 매매구분 | 12 |   |
| `acnt_ord_oso_prst[].io_tp_nm` | Order type | 주문유형구분 | 20 |   |
| `acnt_ord_oso_prst[].ord_qty` | Order quantity | 주문수량 | 10 | Unit: 1 share, signed 10-digit number left-padded with 0 |
| `acnt_ord_oso_prst[].ord_uv` | Order price | 주문단가 | 10 | Unit: 1 share, signed 10-digit number left-padded with 0 |
| `acnt_ord_oso_prst[].cnfm_qty` | Confirmed quantity | 확인수량 | 10 | Unit: 1 share, signed 10-digit number left-padded with 0 |
| `acnt_ord_oso_prst[].data_send_end_tp` | Receipt type | 접수구분 | 12 |   |
| `acnt_ord_oso_prst[].mrkt_deal_tp` | Market type | 시장구분 | 1 |   |
| `acnt_ord_oso_prst[].rsrv_tp` | Reserved order type | 예약/반대여부 | 4 |   |
| `acnt_ord_oso_prst[].orig_ord_no` | Original order number | 원주문번호 | 7 | Output as '0000000' if there is no original order |
| `acnt_ord_oso_prst[].stk_nm` | Stock name | 종목명 | 40 |   |
| `acnt_ord_oso_prst[].dcd_tp_nm` | Settlement type | 결제구분 | 4 |   |
| `acnt_ord_oso_prst[].crd_deal_tp` | Credit trade type | 신용거래구분 | 20 |   |
| `acnt_ord_oso_prst[].cntr_qty` | Executed quantity | 체결수량 | 10 | Unit: 1 share, signed 10-digit number left-padded with 0 |
| `acnt_ord_oso_prst[].cntr_uv` | Execution unit price | 체결단가 | 10 | Unit: KRW, signed 10-digit number left-padded with 0 |
| `acnt_ord_oso_prst[].ord_remnq` | Order remaining quantity | 미체결수량 | 10 | Unit: 1 share, signed 10-digit number left-padded with 0 |
| `acnt_ord_oso_prst[].comm_ord_tp` | Communication type | 통신구분 | 10 |   |
| `acnt_ord_oso_prst[].mdfy_cncl_tp` | Modify/cancel type | 정정취소구분 | 20 |   |
| `acnt_ord_oso_prst[].dmst_stex_tp` | Domestic exchange type | 국내거래소구분 | 6 |   |
| `acnt_ord_oso_prst[].cond_uv` | Stop price | 스톱가 | 10 | Unit: KRW, signed 10-digit number left-padded with 0 |
