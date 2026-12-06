---
seo_title: "Kiwoom REST API Theme TR fields — api.theme"
description: "Fields of 2 Kiwoom REST API Theme TRs (ka90001, ka90002): field ID, English/Korean name, required, length, description and a Python call."
---

<!-- Generated file — do not edit by hand. `python scripts/gen_docs.py` rebuilds it from the TR catalog (kiwoom_client.spec) and scripts/reference_en/*.json. -->

# `api.theme` — Theme

Request and response fields come from the TR catalog built from Kiwoom's official REST API spec ([source and license](https://github.com/younghwan91/kiwoom-client/blob/main/src/kiwoom_client/spec/SOURCE.md), Apache-2.0): field ID, Korean name, required, length and description. The **Name** column and the English descriptions are this project's own translation; a description still shown in Korean has no translation yet. When a meaning is unclear, the [Kiwoom REST API portal](https://openapi.kiwoom.com) is the reference (common coded values: `kiwoom_client.codes`). Pass every value as a string.

The common headers (`api-id`, `cont-yn`, `next-key`, `authorization`) are filled in by the library — for continuation use the method's `cont_yn` / `next_key` arguments or `request_all()`.

| api_id | Method | Name | Korean name |
|---|---|---|---|
| [`ka90001`](#ka90001) | `theme_group_list()` | Theme Group List | 테마그룹별요청 |
| [`ka90002`](#ka90002) | `theme_component_stocks()` | Theme Component Stocks | 테마구성종목요청 |

<a id="ka90001"></a>

## `ka90001` · `theme_group_list()` — Theme Group List

테마그룹별요청 · `POST /api/dostk/thme`

```python
api.theme.theme_group_list(qry_tp=..., date_tp=..., flu_pl_amt_tp=..., stex_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `qry_tp` | Query type | 검색구분 | Y | 1 | 0: search all, 1: theme search, 2: stock search |
| `stk_cd` | Stock code | 종목코드 |  | 6 | Stock code to search |
| `date_tp` | Date type | 날짜구분 | Y | 2 | n days ago (enter a date from 1 to 99 days) |
| `thema_nm` | Theme name | 테마명 |  | 50 | Theme name to search |
| `flu_pl_amt_tp` | Change return type | 등락수익구분 | Y | 1 | 1: top period return rate, 2: bottom period return rate, 3: top change rate, 4: bottom change rate |
| `stex_tp` | Exchange type | 거래소구분 | Y | 1 | 1: KRX, 2: NXT 3. integrated |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `thema_grp` (list) | By theme group | 테마그룹별 |  |   |
| `thema_grp[].thema_grp_cd` | Theme group code | 테마그룹코드 | 20 |   |
| `thema_grp[].thema_nm` | Theme name | 테마명 | 20 |   |
| `thema_grp[].stk_num` | Number of stocks | 종목수 | 20 |   |
| `thema_grp[].flu_sig` | Change sign | 등락기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `thema_grp[].flu_rt` | Change rate | 등락율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `thema_grp[].rising_stk_num` | Rising stock count | 상승종목수 | 20 |   |
| `thema_grp[].fall_stk_num` | Falling stocks count | 하락종목수 | 20 |   |
| `thema_grp[].dt_prft_rt` | Period return rate | 기간수익률 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `thema_grp[].main_stk` | Major stocks | 주요종목 | 20 |   |

<a id="ka90002"></a>

## `ka90002` · `theme_component_stocks()` — Theme Component Stocks

테마구성종목요청 · `POST /api/dostk/thme`

```python
api.theme.theme_component_stocks(thema_grp_cd=..., stex_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `date_tp` | Date type | 날짜구분 |  | 1 | Enter a date from 1 to 99 days |
| `thema_grp_cd` | Theme group code | 테마그룹코드 | Y | 6 | Theme group code number |
| `stex_tp` | Exchange type | 거래소구분 | Y | 1 | 1: KRX, 2: NXT 3. integrated |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `flu_rt` | Change rate | 등락률 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `dt_prft_rt` | Period return rate | 기간수익률 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `thema_comp_stk` (list) | Theme constituent stocks | 테마구성종목 |  |   |
| `thema_comp_stk[].stk_cd` | Stock code | 종목코드 | 20 |   |
| `thema_comp_stk[].stk_nm` | Stock name | 종목명 | 40 |   |
| `thema_comp_stk[].cur_prc` | Current price | 현재가 | 20 | Unit: KRW, signed number |
| `thema_comp_stk[].flu_sig` | Change sign | 등락기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `thema_comp_stk[].pred_pre` | Change from previous day | 전일대비 | 20 | Unit: KRW, signed number |
| `thema_comp_stk[].flu_rt` | Change rate | 등락율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `thema_comp_stk[].acc_trde_qty` | Cumulative volume | 누적거래량 | 20 | Unit: 1 share |
| `thema_comp_stk[].sel_bid` | Ask price | 매도호가 | 20 | Unit: KRW, signed number |
| `thema_comp_stk[].sel_req` | Sell remaining quantity | 매도잔량 | 20 | Unit: 1 share |
| `thema_comp_stk[].buy_bid` | Bid price | 매수호가 | 20 | Unit: KRW, signed number |
| `thema_comp_stk[].buy_req` | Bid remaining quantity | 매수잔량 | 20 | Unit: 1 share |
| `thema_comp_stk[].dt_prft_rt_n` | Period return rate n | 기간수익률n | 20 | Unit: %, signed percentage formatted to 2 decimal places |
