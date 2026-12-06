---
seo_title: "Kiwoom REST API US Chart TR fields — api.us.chart"
description: "Fields of 7 Kiwoom REST API US Chart TRs (usa06010, usa06011, usa06012, ...): field ID, English/Korean name, required, length, description and a Python call."
---

<!-- Generated file — do not edit by hand. `python scripts/gen_docs.py` rebuilds it from the TR catalog (kiwoom_client.spec) and scripts/reference_en/*.json. -->

# `api.us.chart` — US Chart

Request and response fields come from the TR catalog built from Kiwoom's official REST API spec ([source and license](https://github.com/younghwan91/kiwoom-client/blob/main/src/kiwoom_client/spec/SOURCE.md), Apache-2.0): field ID, Korean name, required, length and description. The **Name** column and the English descriptions are this project's own translation; a description still shown in Korean has no translation yet. When a meaning is unclear, the [Kiwoom REST API portal](https://openapi.kiwoom.com) is the reference (common coded values: `kiwoom_client.codes`). Pass every value as a string.

The common headers (`api-id`, `cont-yn`, `next-key`, `authorization`) are filled in by the library — for continuation use the method's `cont_yn` / `next_key` arguments or `request_all()`.

> US stocks (`api.us.*`) are **not yet verified against the live server**. The MCP server does not expose US-stock endpoints as tools.

| api_id | Method | Name | Korean name |
|---|---|---|---|
| [`usa06010`](#usa06010) | `tick_chart()` | US Tick Chart | 미국주식 틱 차트 |
| [`usa06011`](#usa06011) | `minute_chart()` | US Minute Chart | 미국주식 분 차트 |
| [`usa06012`](#usa06012) | `daily_chart()` | US Daily Chart | 미국주식 일 차트 |
| [`usa06013`](#usa06013) | `weekly_chart()` | US Weekly Chart | 미국주식 주 차트 |
| [`usa06014`](#usa06014) | `monthly_chart()` | US Monthly Chart | 미국주식 월 차트 |
| [`usa06015`](#usa06015) | `yearly_chart()` | US Yearly Chart | 미국주식 년 차트 |
| [`usa06016`](#usa06016) | `quarterly_chart()` | US Quarterly Chart | 미국주식 분기 차트 |

<a id="usa06010"></a>

## `usa06010` · `tick_chart()` — US Tick Chart

미국주식 틱 차트 · `POST /api/us/chart`

```python
api.us.chart.tick_chart(stex_tp=..., stk_cd=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stex_tp` | Exchange type | 거래소구분 | Y |  |   |
| `stk_cd` | Stock code | 종목코드 | Y |  |   |
| `tic_scope` | Tick range | 틱범위 |  |  |   |
| `upd_stkpc_tp` | Adjusted price type | 수정주가구분 |  |  | 0: not applied, 1: applied |
| `exrt_appl_tp` | Exchange rate applied type | 환율적용구분 |  |  | 0: not applied, 1: applied |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].cur_prc` | Current price | 현재가(종가) |  |   |
| `result_list[].trde_qty` | Volume | 거래량 |  |   |
| `result_list[].open_pric` | Open price | 시가 |  |   |
| `result_list[].high_pric` | High price | 고가 |  |   |
| `result_list[].low_pric` | Low price | 저가 |  |   |
| `result_list[].cntr_tm` | Execution time | 체결시간 |  |   |
| `result_list[].bus_dt` | Business date | 영업일자 |  |   |
| `result_list[].upd_stkpc_tp` | Adjusted price type | 수정주가구분 |  |   |
| `result_list[].upd_rt` | Adjustment ratio | 수정비율 |  |   |

<a id="usa06011"></a>

## `usa06011` · `minute_chart()` — US Minute Chart

미국주식 분 차트 · `POST /api/us/chart`

```python
api.us.chart.minute_chart(stex_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stex_tp` | Exchange type | 거래소구분 | Y |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `stk_cd` | Stock code | 종목코드 |  |  |   |
| `strt_dt` | Start date | 시작일자 |  |  | YYYYMMDD |
| `tic_scope` | Tick range | XX분봉 |  |  |   |
| `upd_stkpc_tp` | Adjusted price type | 수정주가구분 |  |  | 0: not applied, 1: applied |
| `exrt_appl_tp` | Exchange rate applied type | 환율적용구분 |  |  | 0: not applied, 1: applied |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].cur_prc` | Current price | 현재가(종가) |  | Unit: USD, number formatted to 4 decimal places |
| `result_list[].trde_qty` | Volume | 거래량 |  |   |
| `result_list[].open_pric` | Open price | 시가 |  | Unit: USD, number formatted to 4 decimal places |
| `result_list[].high_pric` | High price | 고가 |  | Unit: USD, number formatted to 4 decimal places |
| `result_list[].low_pric` | Low price | 저가 |  | Unit: USD, number formatted to 4 decimal places |
| `result_list[].cntr_tm` | Execution time | 체결시간 |  | YYYYMMDDHHmmss |
| `result_list[].bus_dt` | Business date | 영업일자 |  | YYYYMMDD |
| `result_list[].upd_stkpc_tp` | Adjusted price type | 수정주가구분 |  |   |
| `result_list[].upd_rt` | Adjustment ratio | 수정비율 |  |   |

<a id="usa06012"></a>

## `usa06012` · `daily_chart()` — US Daily Chart

미국주식 일 차트 · `POST /api/us/chart`

```python
api.us.chart.daily_chart(stex_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stex_tp` | Exchange type | 거래소구분 | Y |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `stk_cd` | Stock code | 종목코드 |  |  |   |
| `strt_dt` | Start date | 시작일자 |  |  | YYYYMMDD |
| `upd_stkpc_tp` | Adjusted price type | 수정주가구분 |  |  | 0: not applied, 1: applied |
| `exrt_appl_tp` | Exchange rate applied type | 환율적용구분 |  |  | 0: not applied, 1: applied |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].cur_prc` | Current price | 현재가(종가) |  | Unit: USD, number formatted to 4 decimal places |
| `result_list[].pred_pre` | Change from previous day | 전일대비 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].flu_rt` | Change rate | 등락률 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `result_list[].acc_trde_qty` | Cumulative volume | 누적거래량 |  |   |
| `result_list[].acc_trde_prica` | Cumulative trading value | 누적거래대금 |  |   |
| `result_list[].open_pric` | Open price | 시가 |  | Unit: USD, number formatted to 4 decimal places |
| `result_list[].high_pric` | High price | 고가 |  | Unit: USD, number formatted to 4 decimal places |
| `result_list[].low_pric` | Low price | 저가 |  | Unit: USD, number formatted to 4 decimal places |
| `result_list[].dt` | Date | 일자 |  | YYYYMMDD |
| `result_list[].upd_stkpc_tp` | Adjusted price type | 수정주가구분 |  |   |
| `result_list[].upd_rt` | Adjustment ratio | 수정비율 |  |   |

<a id="usa06013"></a>

## `usa06013` · `weekly_chart()` — US Weekly Chart

미국주식 주 차트 · `POST /api/us/chart`

```python
api.us.chart.weekly_chart(stex_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stex_tp` | Exchange type | 거래소구분 | Y |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `stk_cd` | Stock code | 종목코드 |  |  |   |
| `strt_dt` | Start date | 시작일자 |  |  | YYYYMMDD |
| `upd_stkpc_tp` | Adjusted price type | 수정주가구분 |  |  | 0: not applied, 1: applied |
| `exrt_appl_tp` | Exchange rate applied type | 환율적용구분 |  |  | 0: not applied, 1: applied |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].cur_prc` | Current price | 현재가(종가) |  | Unit: USD, number formatted to 4 decimal places |
| `result_list[].acc_trde_qty` | Cumulative volume | 누적거래량 |  |   |
| `result_list[].acc_trde_prica` | Cumulative trading value | 누적거래대금 |  |   |
| `result_list[].open_pric` | Open price | 시가 |  | Unit: USD, number formatted to 4 decimal places |
| `result_list[].high_pric` | High price | 고가 |  | Unit: USD, number formatted to 4 decimal places |
| `result_list[].low_pric` | Low price | 저가 |  | Unit: USD, number formatted to 4 decimal places |
| `result_list[].dt` | Date | 일자 |  | YYYYMMDD |
| `result_list[].upd_stkpc_tp` | Adjusted price type | 수정주가구분 |  |   |
| `result_list[].upd_rt` | Adjustment ratio | 수정비율 |  |   |

<a id="usa06014"></a>

## `usa06014` · `monthly_chart()` — US Monthly Chart

미국주식 월 차트 · `POST /api/us/chart`

```python
api.us.chart.monthly_chart(stex_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stex_tp` | Exchange type | 거래소구분 | Y |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `stk_cd` | Stock code | 종목코드 |  |  |   |
| `strt_dt` | Start date | 시작일자 |  |  | YYYYMMDD |
| `upd_stkpc_tp` | Adjusted price type | 수정주가구분 |  |  | 0: not applied, 1: applied |
| `exrt_appl_tp` | Exchange rate applied type | 환율적용구분 |  |  | 0: not applied, 1: applied |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].cur_prc` | Current price | 현재가(종가) |  | Unit: USD, number formatted to 4 decimal places |
| `result_list[].acc_trde_qty` | Cumulative volume | 누적거래량 |  |   |
| `result_list[].acc_trde_prica` | Cumulative trading value | 누적거래대금 |  |   |
| `result_list[].open_pric` | Open price | 시가 |  | Unit: USD, number formatted to 4 decimal places |
| `result_list[].high_pric` | High price | 고가 |  | Unit: USD, number formatted to 4 decimal places |
| `result_list[].low_pric` | Low price | 저가 |  | Unit: USD, number formatted to 4 decimal places |
| `result_list[].dt` | Date | 일자 |  | YYYYMMDD |
| `result_list[].upd_stkpc_tp` | Adjusted price type | 수정주가구분 |  |   |
| `result_list[].upd_rt` | Adjustment ratio | 수정비율 |  |   |

<a id="usa06015"></a>

## `usa06015` · `yearly_chart()` — US Yearly Chart

미국주식 년 차트 · `POST /api/us/chart`

```python
api.us.chart.yearly_chart(stex_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stex_tp` | Exchange type | 거래소구분 | Y |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `stk_cd` | Stock code | 종목코드 |  |  |   |
| `strt_dt` | Start date | 시작일자 |  |  | YYYYMMDD |
| `upd_stkpc_tp` | Adjusted price type | 수정주가구분 |  |  | 0: not applied, 1: applied |
| `exrt_appl_tp` | Exchange rate applied type | 환율적용구분 |  |  | 0: not applied, 1: applied |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].cur_prc` | Current price | 현재가(종가) |  | Unit: USD, number formatted to 4 decimal places |
| `result_list[].acc_trde_qty` | Cumulative volume | 누적거래량 |  |   |
| `result_list[].acc_trde_prica` | Cumulative trading value | 누적거래대금 |  |   |
| `result_list[].open_pric` | Open price | 시가 |  | Unit: USD, number formatted to 4 decimal places |
| `result_list[].high_pric` | High price | 고가 |  | Unit: USD, number formatted to 4 decimal places |
| `result_list[].low_pric` | Low price | 저가 |  | Unit: USD, number formatted to 4 decimal places |
| `result_list[].dt` | Date | 일자 |  | YYYYMMDD |
| `result_list[].upd_stkpc_tp` | Adjusted price type | 수정주가구분 |  |   |
| `result_list[].upd_rt` | Adjustment ratio | 수정비율 |  |   |

<a id="usa06016"></a>

## `usa06016` · `quarterly_chart()` — US Quarterly Chart

미국주식 분기 차트 · `POST /api/us/chart`

```python
api.us.chart.quarterly_chart(stex_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stex_tp` | Exchange type | 거래소구분 | Y |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `stk_cd` | Stock code | 종목코드 |  |  |   |
| `strt_dt` | Start date | 시작일자 |  |  | YYYYMMDD |
| `upd_stkpc_tp` | Adjusted price type | 수정주가구분 |  |  | 0: not applied, 1: applied |
| `exrt_appl_tp` | Exchange rate applied type | 환율적용구분 |  |  | 0: not applied, 1: applied |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].cur_prc` | Current price | 현재가(종가) |  | Unit: USD, number formatted to 4 decimal places |
| `result_list[].acc_trde_qty` | Cumulative volume | 누적거래량 |  |   |
| `result_list[].acc_trde_prica` | Cumulative trading value | 누적거래대금 |  |   |
| `result_list[].open_pric` | Open price | 시가 |  | Unit: USD, number formatted to 4 decimal places |
| `result_list[].high_pric` | High price | 고가 |  | Unit: USD, number formatted to 4 decimal places |
| `result_list[].low_pric` | Low price | 저가 |  | Unit: USD, number formatted to 4 decimal places |
| `result_list[].dt` | Date | 일자 |  | YYYYMMDD |
| `result_list[].upd_stkpc_tp` | Adjusted price type | 수정주가구분 |  |   |
| `result_list[].upd_rt` | Adjustment ratio | 수정비율 |  |   |
