---
seo_title: "Kiwoom REST API Stock Lending & Borrowing TR fields — api.slb"
description: "Fields of 4 Kiwoom REST API Stock Lending & Borrowing TRs (ka10068, ka10069, ka20068, ...): field ID, English/Korean name, required, length, description and a Python call."
---

<!-- Generated file — do not edit by hand. `python scripts/gen_docs.py` rebuilds it from the TR catalog (kiwoom_client.spec) and scripts/reference_en/*.json. -->

# `api.slb` — Stock Lending & Borrowing

Request and response fields come from the TR catalog built from Kiwoom's official REST API spec ([source and license](https://github.com/younghwan91/kiwoom-client/blob/main/src/kiwoom_client/spec/SOURCE.md), Apache-2.0): field ID, Korean name, required, length and description. The **Name** column and the English descriptions are this project's own translation; a description still shown in Korean has no translation yet. When a meaning is unclear, the [Kiwoom REST API portal](https://openapi.kiwoom.com) is the reference (common coded values: `kiwoom_client.codes`). Pass every value as a string.

The common headers (`api-id`, `cont-yn`, `next-key`, `authorization`) are filled in by the library — for continuation use the method's `cont_yn` / `next_key` arguments or `request_all()`.

| api_id | Method | Name | Korean name |
|---|---|---|---|
| [`ka10068`](#ka10068) | `lending_trend()` | Lending Trend | 대차거래추이요청 |
| [`ka10069`](#ka10069) | `top10_lending()` | Top 10 Lending Stocks | 대차거래상위10종목요청 |
| [`ka20068`](#ka20068) | `lending_trend_by_stock()` | Lending Trend by Stock | 대차거래추이요청(종목별) |
| [`ka90012`](#ka90012) | `lending_details()` | Lending Details | 대차거래내역요청 |

<a id="ka10068"></a>

## `ka10068` · `lending_trend()` — Lending Trend

대차거래추이요청 · `POST /api/dostk/slb`

```python
api.slb.lending_trend(all_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `strt_dt` | Start date | 시작일자 |  | 8 | YYYYMMDD |
| `end_dt` | End date | 종료일자 |  | 8 | YYYYMMDD |
| `all_tp` | All type | 전체구분 | Y | 6 | 1: show all |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `dbrt_trde_trnsn` (list) | Securities lending trend | 대차거래추이 |  |   |
| `dbrt_trde_trnsn[].dt` | Date | 일자 | 8 | YYYYMMDD |
| `dbrt_trde_trnsn[].dbrt_trde_cntrcnt` | Securities lending executed shares | 대차거래체결주수 | 12 | Unit: 1 share |
| `dbrt_trde_trnsn[].dbrt_trde_rpy` | Securities lending repaid shares | 대차거래상환주수 | 18 | Unit: 1 share |
| `dbrt_trde_trnsn[].dbrt_trde_irds` | Securities lending change | 대차거래증감 | 60 | Unit: 1 share |
| `dbrt_trde_trnsn[].rmnd` | Balance shares | 잔고주수 | 18 | Unit: 1 share |
| `dbrt_trde_trnsn[].remn_amt` | Balance amount | 잔고금액 | 18 | Unit: KRW 1 million |

<a id="ka10069"></a>

## `ka10069` · `top10_lending()` — Top 10 Lending Stocks

대차거래상위10종목요청 · `POST /api/dostk/slb`

```python
api.slb.top10_lending(strt_dt=..., mrkt_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `strt_dt` | Start date | 시작일자 | Y | 8 | YYYYMMDD (4-digit year, 2-digit month, 2-digit day format) |
| `end_dt` | End date | 종료일자 |  | 8 | YYYYMMDD (4-digit year, 2-digit month, 2-digit day format) |
| `mrkt_tp` | Market type | 시장구분 | Y | 3 | 001: KOSPI, 101: KOSDAQ |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `dbrt_trde_cntrcnt_sum` | Securities lending executed shares total | 대차거래체결주수합 |  | Unit: 1 share |
| `dbrt_trde_rpy_sum` | Securities lending repaid shares total | 대차거래상환주수합 |  | Unit: 1 share |
| `rmnd_sum` | Total balance shares | 잔고주수합 |  | Unit: 1 share |
| `remn_amt_sum` | Balance amount total | 잔고금액합 |  | Unit: KRW 1 million |
| `dbrt_trde_cntrcnt_rt` | Securities lending executed shares ratio | 대차거래체결주수비율 |  | Provided multiplied by 100 with the decimal point removed, e.g. "2658" means 26.58%. |
| `dbrt_trde_rpy_rt` | Securities lending repaid shares ratio | 대차거래상환주수비율 |  | Provided multiplied by 100 with the decimal point removed, e.g. "2658" means 26.58%. |
| `rmnd_rt` | Balance shares ratio | 잔고주수비율 |  | Provided multiplied by 100 with the decimal point removed, e.g. "2658" means 26.58%. |
| `remn_amt_rt` | Balance amount ratio | 잔고금액비율 |  | Provided multiplied by 100 with the decimal point removed, e.g. "2658" means 26.58%. |
| `dbrt_trde_upper_10stk` (list) | Top 10 securities lending stocks | 대차거래상위10종목 |  |   |
| `dbrt_trde_upper_10stk[].stk_nm` | Stock name | 종목명 | 40 |   |
| `dbrt_trde_upper_10stk[].stk_cd` | Stock code | 종목코드 | 20 |   |
| `dbrt_trde_upper_10stk[].dbrt_trde_cntrcnt` | Securities lending executed shares | 대차거래체결주수 | 20 | Unit: 1 share |
| `dbrt_trde_upper_10stk[].dbrt_trde_rpy` | Securities lending repaid shares | 대차거래상환주수 | 20 | Unit: 1 share |
| `dbrt_trde_upper_10stk[].rmnd` | Balance shares | 잔고주수 | 20 | Unit: 1 share |
| `dbrt_trde_upper_10stk[].remn_amt` | Balance amount | 잔고금액 | 20 | Unit: KRW 1 million |

<a id="ka20068"></a>

## `ka20068` · `lending_trend_by_stock()` — Lending Trend by Stock

대차거래추이요청(종목별) · `POST /api/dostk/slb`

```python
api.slb.lending_trend_by_stock(stk_cd=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `strt_dt` | Start date | 시작일자 |  | 8 | YYYYMMDD |
| `end_dt` | End date | 종료일자 |  | 8 | YYYYMMDD |
| `all_tp` | All type | 전체구분 |  | 1 | 0: show only the stock entered in stock code |
| `stk_cd` | Stock code | 종목코드 | Y | 6 |   |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `dbrt_trde_trnsn` (list) | Securities lending trend | 대차거래추이 |  |   |
| `dbrt_trde_trnsn[].dt` | Date | 일자 | 20 | YYYYMMDD |
| `dbrt_trde_trnsn[].dbrt_trde_cntrcnt` | Securities lending executed shares | 대차거래체결주수 | 20 | Unit: 1 share |
| `dbrt_trde_trnsn[].dbrt_trde_rpy` | Securities lending repaid shares | 대차거래상환주수 | 20 | Unit: 1 share |
| `dbrt_trde_trnsn[].dbrt_trde_irds` | Securities lending change | 대차거래증감 | 20 | Unit: 1 share |
| `dbrt_trde_trnsn[].rmnd` | Balance shares | 잔고주수 | 20 | Unit: 1 share |
| `dbrt_trde_trnsn[].remn_amt` | Balance amount | 잔고금액 | 20 | Unit: KRW 1 million |

<a id="ka90012"></a>

## `ka90012` · `lending_details()` — Lending Details

대차거래내역요청 · `POST /api/dostk/slb`

```python
api.slb.lending_details(dt=..., mrkt_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `dt` | Date | 일자 | Y | 8 | YYYYMMDD |
| `mrkt_tp` | Market type | 시장구분 | Y | 3 | 001: KOSPI, 101: KOSDAQ |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `dbrt_trde_prps` (list) | Securities lending history | 대차거래내역 |  |   |
| `dbrt_trde_prps[].stk_nm` | Stock name | 종목명 | 40 |   |
| `dbrt_trde_prps[].stk_cd` | Stock code | 종목코드 | 20 |   |
| `dbrt_trde_prps[].dbrt_trde_cntrcnt` | Securities lending executed shares | 대차거래체결주수 | 20 | Unit: 1 share |
| `dbrt_trde_prps[].dbrt_trde_rpy` | Securities lending repaid shares | 대차거래상환주수 | 20 | Unit: 1 share |
| `dbrt_trde_prps[].rmnd` | Balance shares | 잔고주수 | 20 | Unit: 1 share |
| `dbrt_trde_prps[].remn_amt` | Balance amount | 잔고금액 | 20 | Unit: KRW 1 million |
