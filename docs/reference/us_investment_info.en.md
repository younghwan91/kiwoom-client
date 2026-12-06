---
seo_title: "Kiwoom REST API US Investment info TR fields — api.us.investment_info"
description: "Fields of 1 Kiwoom REST API US Investment info TRs (usa24300): field ID, English/Korean name, required, length, description and a Python call."
---

<!-- Generated file — do not edit by hand. `python scripts/gen_docs.py` rebuilds it from the TR catalog (kiwoom_client.spec) and scripts/reference_en/*.json. -->

# `api.us.investment_info` — US Investment info

Request and response fields come from the TR catalog built from Kiwoom's official REST API spec ([source and license](https://github.com/younghwan91/kiwoom-client/blob/main/src/kiwoom_client/spec/SOURCE.md), Apache-2.0): field ID, Korean name, required, length and description. The **Name** column and the English descriptions are this project's own translation; a description still shown in Korean has no translation yet. When a meaning is unclear, the [Kiwoom REST API portal](https://openapi.kiwoom.com) is the reference (common coded values: `kiwoom_client.codes`). Pass every value as a string.

The common headers (`api-id`, `cont-yn`, `next-key`, `authorization`) are filled in by the library — for continuation use the method's `cont_yn` / `next_key` arguments or `request_all()`.

> US stocks (`api.us.*`) are **not yet verified against the live server**. The MCP server does not expose US-stock endpoints as tools.

| api_id | Method | Name | Korean name |
|---|---|---|---|
| [`usa24300`](#usa24300) | `research()` | US Stock/ETF Research | 미국주식 리서치(미국주식/ETF) |

<a id="usa24300"></a>

## `usa24300` · `research()` — US Stock/ETF Research

미국주식 리서치(미국주식/ETF) · `POST /api/us/invtinfo`

```python
api.us.investment_info.research()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `qry_tp` | Query type | 주식/ETF 구분 |  |  | 0: US stock 1: global ETF |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].stex_tp` | Exchange type | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | Stock code | 종목코드 |  |   |
| `result_list[].stk_nm` | Stock name | 종목명 |  |   |
| `result_list[].stk_enm` | Stock English name | 종목영문명 |  |   |
| `result_list[].cur_prc` | Current price | 현재가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 |  | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `result_list[].pred_pre` | Change from previous day | 전일대비 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].flu_rt` | Change rate | 등락률 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `result_list[].acc_trde_qty` | Cumulative volume | 누적거래량 |  |   |
