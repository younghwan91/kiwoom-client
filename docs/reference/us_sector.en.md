---
seo_title: "Kiwoom REST API US Sector TR fields — api.us.sector"
description: "Fields of 2 Kiwoom REST API US Sector TRs (usa23000, usa23100): field ID, English/Korean name, required, length, description and a Python call."
---

<!-- Generated file — do not edit by hand. `python scripts/gen_docs.py` rebuilds it from the TR catalog (kiwoom_client.spec) and scripts/reference_en/*.json. -->

# `api.us.sector` — US Sector

Request and response fields come from the TR catalog built from Kiwoom's official REST API spec ([source and license](https://github.com/younghwan91/kiwoom-client/blob/main/src/kiwoom_client/spec/SOURCE.md), Apache-2.0): field ID, Korean name, required, length and description. The **Name** column and the English descriptions are this project's own translation; a description still shown in Korean has no translation yet. When a meaning is unclear, the [Kiwoom REST API portal](https://openapi.kiwoom.com) is the reference (common coded values: `kiwoom_client.codes`). Pass every value as a string.

The common headers (`api-id`, `cont-yn`, `next-key`, `authorization`) are filled in by the library — for continuation use the method's `cont_yn` / `next_key` arguments or `request_all()`.

> US stocks (`api.us.*`) are **not yet verified against the live server**. The MCP server does not expose US-stock endpoints as tools.

| api_id | Method | Name | Korean name |
|---|---|---|---|
| [`usa23000`](#usa23000) | `sector_period_return()` | US Sector Return by Period | 미국주식 업종별 기간별 수익률 조회 |
| [`usa23100`](#usa23100) | `sector_top_bottom_change()` | US Sector Top/Bottom Change Rate | 미국주식 업종별 등락률 상위/하위 조회 |

<a id="usa23000"></a>

## `usa23000` · `sector_period_return()` — US Sector Return by Period

미국주식 업종별 기간별 수익률 조회 · `POST /api/us/sect`

```python
api.us.sector.sector_period_return()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stex_tp` | Exchange type | 거래소 구분 |  |  | 0: all, 1: NYSE, 2: AMEX, 3: NASDAQ |
| `inds_cd` | Sector code | 업종 코드 |  |  | 0: all, see usa10101 |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].inds_cd` | Sector code | 업종코드 |  |   |
| `result_list[].inds_nm` | Sector name | 업종명 |  |   |
| `result_list[].perf_1d` | 1-day return rate | 1일 수익률 |  | Number formatted to 2 decimal places |
| `result_list[].perf_5d` | 5-day return rate | 5일 수익률 |  | Number formatted to 2 decimal places |
| `result_list[].perf_1m` | 1-month return rate | 1개월 수익률 |  | Number formatted to 2 decimal places |
| `result_list[].perf_3m` | 3-month return rate | 3개월 수익률 |  | Number formatted to 2 decimal places |
| `result_list[].perf_6m` | 6-month return rate | 6개월 수익률 |  | Number formatted to 2 decimal places |
| `result_list[].perf_ytd` | Year-to-date return rate | 연중 수익률 |  | Number formatted to 2 decimal places |
| `result_list[].perf_1y` | 1-year return rate | 1년 수익률 |  | Number formatted to 2 decimal places |

<a id="usa23100"></a>

## `usa23100` · `sector_top_bottom_change()` — US Sector Top/Bottom Change Rate

미국주식 업종별 등락률 상위/하위 조회 · `POST /api/us/sect`

```python
api.us.sector.sector_top_bottom_change()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stex_tp` | Exchange type | 거래소 구분 |  |  | 0: all, 1: NY (NYSE), 2: NA (AMEX), 3: ND (NASDAQ) |
| `sort_tp` | Sort type | 정렬기준구분 |  |  | 1: top change rate, 2: bottom change rate |
| `inds_cd` | Sector code | 업종코드 |  |  | 000: all (default), see usa10101 |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].stex_tp` | Exchange type | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | Stock code | 종목코드 |  |   |
| `result_list[].stk_nm` | Stock name | 한글종목명 |  |   |
| `result_list[].stk_enm` | Stock English name | 영문종목명 |  |   |
| `result_list[].cur_prc` | Current price | 현재가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 |  | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `result_list[].pred_pre` | Change from previous day | 전일대비 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].flu_rt` | Change rate | 등락률 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `result_list[].acc_trde_qty` | Cumulative volume | 거래량 |  |   |
| `result_list[].sel_bid` | Ask price | 매도호가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].buy_bid` | Bid price | 매수호가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].open_pric` | Open price | 시가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].high_pric` | High price | 고가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].low_pric` | Low price | 저가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].cntr_tm` | Execution time | 시간 |  | HH:mm |
