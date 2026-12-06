---
seo_title: "Kiwoom REST API Short Selling TR fields — api.short_selling"
description: "Fields of 1 Kiwoom REST API Short Selling TRs (ka10014): field ID, English/Korean name, required, length, description and a Python call."
---

<!-- Generated file — do not edit by hand. `python scripts/gen_docs.py` rebuilds it from the TR catalog (kiwoom_client.spec) and scripts/reference_en/*.json. -->

# `api.short_selling` — Short Selling

Request and response fields come from the TR catalog built from Kiwoom's official REST API spec ([source and license](https://github.com/younghwan91/kiwoom-client/blob/main/src/kiwoom_client/spec/SOURCE.md), Apache-2.0): field ID, Korean name, required, length and description. The **Name** column and the English descriptions are this project's own translation; a description still shown in Korean has no translation yet. When a meaning is unclear, the [Kiwoom REST API portal](https://openapi.kiwoom.com) is the reference (common coded values: `kiwoom_client.codes`). Pass every value as a string.

The common headers (`api-id`, `cont-yn`, `next-key`, `authorization`) are filled in by the library — for continuation use the method's `cont_yn` / `next_key` arguments or `request_all()`.

| api_id | Method | Name | Korean name |
|---|---|---|---|
| [`ka10014`](#ka10014) | `short_selling_trend()` | Short Selling Trend | 공매도추이요청 |

<a id="ka10014"></a>

## `ka10014` · `short_selling_trend()` — Short Selling Trend

공매도추이요청 · `POST /api/dostk/shsa`

```python
api.short_selling.short_selling_trend(stk_cd=..., strt_dt=..., end_dt=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stk_cd` | Stock code | 종목코드 | Y | 20 | Exchange-specific stock code (KRX:039490,NXT:039490_NX,SOR:039490_AL) |
| `tm_tp` | Time type | 시간구분 |  | 1 | 0: start date, 1: period |
| `strt_dt` | Start date | 시작일자 | Y | 8 | YYYYMMDD |
| `end_dt` | End date | 종료일자 | Y | 8 | YYYYMMDD |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `shrts_trnsn` (list) | Short selling trend | 공매도추이 |  |   |
| `shrts_trnsn[].dt` | Date | 일자 | 20 | YYYYMMDD |
| `shrts_trnsn[].close_pric` | Close price | 종가 | 20 | Unit: KRW, signed number |
| `shrts_trnsn[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `shrts_trnsn[].pred_pre` | Change from previous day | 전일대비 | 20 | Unit: KRW, signed number |
| `shrts_trnsn[].flu_rt` | Change rate | 등락율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `shrts_trnsn[].trde_qty` | Volume | 거래량 | 20 | Unit: 1 share |
| `shrts_trnsn[].shrts_qty` | Short selling volume | 공매도량 | 20 | Unit: 1 share |
| `shrts_trnsn[].ovr_shrts_qty` | Cumulative short selling volume | 누적공매도량 | 20 | Aggregated short selling volume for the set period |
| `shrts_trnsn[].trde_wght` | Trading weight | 매매비중 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `shrts_trnsn[].shrts_trde_prica` | Short selling trading value | 공매도거래대금 | 20 | Unit: KRW 1,000 |
| `shrts_trnsn[].shrts_avg_pric` | Short selling average price | 공매도평균가 | 20 | Unit: KRW |
