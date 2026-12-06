---
seo_title: "Kiwoom REST API US Market TR fields — api.us.market"
description: "Fields of 5 Kiwoom REST API US Market TRs (usa20100, usa20101, usa20150, ...): field ID, English/Korean name, required, length, description and a Python call."
---

<!-- Generated file — do not edit by hand. `python scripts/gen_docs.py` rebuilds it from the TR catalog (kiwoom_client.spec) and scripts/reference_en/*.json. -->

# `api.us.market` — US Market

Request and response fields come from the TR catalog built from Kiwoom's official REST API spec ([source and license](https://github.com/younghwan91/kiwoom-client/blob/main/src/kiwoom_client/spec/SOURCE.md), Apache-2.0): field ID, Korean name, required, length and description. The **Name** column and the English descriptions are this project's own translation; a description still shown in Korean has no translation yet. When a meaning is unclear, the [Kiwoom REST API portal](https://openapi.kiwoom.com) is the reference (common coded values: `kiwoom_client.codes`). Pass every value as a string.

The common headers (`api-id`, `cont-yn`, `next-key`, `authorization`) are filled in by the library — for continuation use the method's `cont_yn` / `next_key` arguments or `request_all()`.

> US stocks (`api.us.*`) are **not yet verified against the live server**. The MCP server does not expose US-stock endpoints as tools.

| api_id | Method | Name | Korean name |
|---|---|---|---|
| [`usa20100`](#usa20100) | `current_price()` | US Current Price and Stock Info | 미국주식 현재가 종목정보 |
| [`usa20101`](#usa20101) | `order_book()` | US 10-Level Order Book | 미국주식 현재가 10호가 |
| [`usa20150`](#usa20150) | `trade_details()` | US Detailed Trades | 미국주식 상세 체결내역 |
| [`usa20151`](#usa20151) | `daily_trades()` | US Daily Trades | 미국주식 일별 체결내역 |
| [`usa20590`](#usa20590) | `daily_prices()` | US Daily Prices | 미국주식 일별주가 |

<a id="usa20100"></a>

## `usa20100` · `current_price()` — US Current Price and Stock Info

미국주식 현재가 종목정보 · `POST /api/us/mrkcond`

```python
api.us.market.current_price(stex_tp=..., stk_cd=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stex_tp` | Exchange type | 거래소구분 | Y |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `stk_cd` | Stock code | 종목코드 | Y |  |   |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `stex_tp` | Exchange type | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `stk_cd` | Stock code | 종목코드 |  |   |
| `stk_nm` | Stock name | 종목명 |  |   |
| `stk_enm` | Stock English name | 종목영문명 |  |   |
| `52wk_hgst_pric` | 52-week high price | 52주 최고가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `52wk_hgst_pric_pre_rt` | Ratio vs 52-week high | 52주 최고가 대비율 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `52wk_hgst_pric_dt` | 52-week high date | 52주 최고가일 |  | YYYYMMDD |
| `52wk_lwst_pric` | 52-week low price | 52주 최저가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `52wk_lwst_pric_pre_rt` | Ratio vs 52-week low | 52주 최저가 대비율 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `52wk_lwst_pric_dt` | 52-week low date | 52주 최저가일 |  | YYYYMMDD |
| `stk_cnt` | Number of shares | 주식수 |  | Unit: 1 share |
| `mac` | Market cap | 시가총액 |  | Unit: USD 1,000 |
| `setl_mm` | Fiscal year-end month | 결산월 |  |   |
| `lg_inds_cd` | Major sector type | 대업종구분 |  |   |
| `sm_inds_cd` | Small sector type | 소업종구분 |  |   |
| `cur_prc` | Current price | 현재가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 |  | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `pred_pre` | Change from previous day | 전일대비 |  | Unit: USD, signed number formatted to 4 decimal places |
| `flu_rt` | Change rate | 등락률 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `acc_trde_qty` | Cumulative volume | 누적거래량 |  | Unit: 1 share |
| `oyr_hgst` | Year high price | 연중최고가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `oyr_hgst_dt` | Year high date | 연중최고가일 |  | YYYYMMDD |
| `oyr_hgst_pre_rt` | Change ratio vs year high | 연중최고가 대비율 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `oyr_lwst` | Year low price | 연중최저가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `oyr_lwst_dt` | Year low date | 연중최저가일 |  | YYYYMMDD |
| `oyr_lwst_pre_rt` | Change ratio vs year low | 연중최저가 대비율 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `pre_open_pric` | Previous-day open price | 전일시가 |  | Unit: USD, number formatted to 4 decimal places |
| `pre_high_pric` | Previous-day high price | 전일고가 |  | Unit: USD, number formatted to 4 decimal places |
| `pre_low_pric` | Previous-day low price | 전일저가 |  | Unit: USD, number formatted to 4 decimal places |
| `base_close_pric` | Base close price | 전일종가 |  | Unit: USD, number formatted to 4 decimal places |
| `upl_pric` | Upper limit price | 상한가 |  | Unit: USD, number formatted to 4 decimal places |
| `lst_pric` | Lower limit price | 하한가 |  | Unit: USD, number formatted to 4 decimal places |
| `trde_qty_unit` | Trading unit | 매매수량단위 |  |   |
| `uncert_lv` | Uncertainty | 불확실성 |  |   |
| `comp_adv_tp` | Competitive advantage | 경쟁우위 |  |   |
| `curr_unit` | Currency unit | 통화단위 |  |   |
| `open_pric` | Open price | 시가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `high_pric` | High price | 고가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `low_pric` | Low price | 저가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `trd_susp_tp` | Trading halt flag | 거래정지여부 |  |   |
| `base_exrt` | Exchange rate | 환율 |  | Number formatted to 2 decimal places |

<a id="usa20101"></a>

## `usa20101` · `order_book()` — US 10-Level Order Book

미국주식 현재가 10호가 · `POST /api/us/mrkcond`

```python
api.us.market.order_book(stex_tp=..., stk_cd=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stex_tp` | Exchange type | 거래소구분 | Y |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `stk_cd` | Stock code | 종목코드 | Y |  |   |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `stex_tp` | Exchange type | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `stk_cd` | Stock code | 종목코드 |  |   |
| `stk_nm` | Stock name | 종목명 |  |   |
| `stk_enm` | Stock English name | 종목영문명 |  |   |
| `cur_prc` | Current price | 현재가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `pred_pre` | Change from previous day | 전일대비 |  | Unit: USD, signed number formatted to 4 decimal places |
| `flu_rt` | Change rate | 등락률 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `trde_qty` | Volume | 거래량 |  | Unit: 1 share |
| `trde_prica` | Trading value | 거래대금 |  | Unit: USD 1,000 |
| `open_pric` | Open price | 시가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `high_pric` | High price | 고가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `low_pric` | Low price | 저가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `bid_tm` | Quote time | 호가시간 |  | HH:mm |
| `dt` | Date | 일자 |  | YYYYMMDD |
| `pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 |  | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `fpr_sel_bid` | Best ask price | 최우선매도호가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `fpr_buy_bid` | Best bid price | 최우선매수호가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `pre_trde_rt` | Trading ratio vs previous day | 전일거래대비 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `trde_tern_rt` | Trading turnover rate | 거래회전율 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `sel_1bid` | Ask price 1 | 매도1호가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `sel_2bid` | Ask price 2 | 매도2호가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `sel_3bid` | Ask price 3 | 매도3호가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `sel_4bid` | Ask price 4 | 매도4호가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `sel_5bid` | Ask price 5 | 매도5호가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `sel_6bid` | Ask price 6 | 매도6호가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `sel_7bid` | Ask price 7 | 매도7호가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `sel_8bid` | Ask price 8 | 매도8호가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `sel_9bid` | Ask price 9 | 매도9호가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `sel_10bid` | Ask price 10 | 매도10호가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `buy_1bid` | Bid price 1 | 매수1호가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `buy_2bid` | Bid price 2 | 매수2호가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `buy_3bid` | Bid price 3 | 매수3호가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `buy_4bid` | Bid price 4 | 매수4호가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `buy_5bid` | Bid price 5 | 매수5호가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `buy_6bid` | Bid price 6 | 매수6호가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `buy_7bid` | Bid price 7 | 매수7호가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `buy_8bid` | Bid price 8 | 매수8호가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `buy_9bid` | Bid price 9 | 매수9호가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `buy_10bid` | Bid price 10 | 매수10호가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `sel_1bid_req` | Ask 1 remaining quantity | 매도1호가잔량 |  | Unit: 1 share |
| `sel_2bid_req` | Ask 2 remaining quantity | 매도2호가잔량 |  | Unit: 1 share |
| `sel_3bid_req` | Ask 3 remaining quantity | 매도3호가잔량 |  | Unit: 1 share |
| `sel_4bid_req` | Ask 4 remaining quantity | 매도4호가잔량 |  | Unit: 1 share |
| `sel_5bid_req` | Ask 5 remaining quantity | 매도5호가잔량 |  | Unit: 1 share |
| `sel_6bid_req` | Ask 6 remaining quantity | 매도6호가잔량 |  | Unit: 1 share |
| `sel_7bid_req` | Ask 7 remaining quantity | 매도7호가잔량 |  | Unit: 1 share |
| `sel_8bid_req` | Ask 8 remaining quantity | 매도8호가잔량 |  | Unit: 1 share |
| `sel_9bid_req` | Ask 9 remaining quantity | 매도9호가잔량 |  | Unit: 1 share |
| `sel_10bid_req` | Ask 10 remaining quantity | 매도10호가잔량 |  | Unit: 1 share |
| `buy_1bid_req` | Bid 1 remaining quantity | 매수1호가잔량 |  | Unit: 1 share |
| `buy_2bid_req` | Bid 2 remaining quantity | 매수2호가잔량 |  | Unit: 1 share |
| `buy_3bid_req` | Bid 3 remaining quantity | 매수3호가잔량 |  | Unit: 1 share |
| `buy_4bid_req` | Bid 4 remaining quantity | 매수4호가잔량 |  | Unit: 1 share |
| `buy_5bid_req` | Bid 5 remaining quantity | 매수5호가잔량 |  | Unit: 1 share |
| `buy_6bid_req` | Bid 6 remaining quantity | 매수6호가잔량 |  | Unit: 1 share |
| `buy_7bid_req` | Bid 7 remaining quantity | 매수7호가잔량 |  | Unit: 1 share |
| `buy_8bid_req` | Bid 8 remaining quantity | 매수8호가잔량 |  | Unit: 1 share |
| `buy_9bid_req` | Bid 9 remaining quantity | 매수9호가잔량 |  | Unit: 1 share |
| `buy_10bid_req` | Bid 10 remaining quantity | 매수10호가잔량 |  | Unit: 1 share |
| `sel_1bid_jub_pre` | Ask 1 change from previous | 매도1호가직전대비 |  |   |
| `sel_2bid_jub_pre` | Ask 2 change from previous | 매도2호가직전대비 |  |   |
| `sel_3bid_jub_pre` | Ask 3 change from previous | 매도3호가직전대비 |  |   |
| `sel_4bid_jub_pre` | Ask 4 change from previous | 매도4호가직전대비 |  |   |
| `sel_5bid_jub_pre` | Ask 5 change from previous | 매도5호가직전대비 |  |   |
| `sel_6bid_jub_pre` | Ask 6 change from previous | 매도6호가직전대비 |  |   |
| `sel_7bid_jub_pre` | Ask 7 change from previous | 매도7호가직전대비 |  |   |
| `sel_8bid_jub_pre` | Ask 8 change from previous | 매도8호가직전대비 |  |   |
| `sel_9bid_jub_pre` | Ask 9 change from previous | 매도9호가직전대비 |  |   |
| `sel_10bid_jub_pre` | Ask 10 change from previous | 매도10호가직전대비 |  |   |
| `buy_1th_pre_req_pre` | Bid level 1 remaining quantity change | 매수1차선잔량대비 |  |   |
| `buy_1bid_jub_pre` | Bid 1 change vs previous | 매수1호가직전대비 |  |   |
| `buy_2bid_jub_pre` | Bid 2 change vs previous | 매수2호가직전대비 |  |   |
| `buy_3bid_jub_pre` | Bid 3 change vs previous | 매수3호가직전대비 |  |   |
| `buy_4bid_jub_pre` | Bid 4 change vs previous | 매수4호가직전대비 |  |   |
| `buy_5bid_jub_pre` | Bid 5 change vs previous | 매수5호가직전대비 |  |   |
| `buy_6bid_jub_pre` | Bid 6 change vs previous | 매수6호가직전대비 |  |   |
| `buy_7bid_jub_pre` | Bid 7 change vs previous | 매수7호가직전대비 |  |   |
| `buy_8bid_jub_pre` | Bid 8 change vs previous | 매수8호가직전대비 |  |   |
| `buy_9bid_jub_pre` | Bid 9 change vs previous | 매수9호가직전대비 |  |   |
| `buy_10bid_jub_pre` | Bid 10 change vs previous | 매수10호가직전대비 |  |   |
| `tot_sel_req` | Total ask remaining quantity | 총매도잔량 |  | Unit: 1 share |
| `sel_bid_tot_req_jub_pre` | Total ask remaining quantity change from previous | 매도호가총잔량직전대비 |  |   |
| `tot_buy_req` | Total bid remaining quantity | 총매수잔량 |  | Unit: 1 share |
| `buy_bid_tot_req_jub_pre` | Total bid remaining quantity change vs previous | 매수호가총잔량직전대비 |  |   |
| `netprps_req` | Net buying remaining quantity | 순매수잔량 |  | Unit: 1 share |
| `netslmt_req` | Net selling remaining quantity | 순매도잔량 |  | Unit: 1 share |
| `upl_pric` | Upper limit price | 상한가 |  | Unit: USD, number formatted to 4 decimal places |
| `base_pric` | Base price | 기준가 |  | Unit: USD, number formatted to 4 decimal places |

<a id="usa20150"></a>

## `usa20150` · `trade_details()` — US Detailed Trades

미국주식 상세 체결내역 · `POST /api/us/mrkcond`

```python
api.us.market.trade_details(stex_tp=..., stk_cd=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stex_tp` | Exchange type | 거래소구분 | Y |  | NA:AMEX,ND:NASDAQ,NY:NYSE |
| `stk_cd` | Stock code | 종목코드 | Y |  |   |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].cur_prc` | Current price | 현재가, 종가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].pred_pre` | Change from previous day | 전일대비 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].flu_rt` | Change rate | 등락률 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `result_list[].trde_qty` | Volume | 거래량 |  | Unit: 1 share, signed number |
| `result_list[].cntr_tm` | Execution time | 체결시간 |  | HHmmss |
| `result_list[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 |  | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |

<a id="usa20151"></a>

## `usa20151` · `daily_trades()` — US Daily Trades

미국주식 일별 체결내역 · `POST /api/us/mrkcond`

```python
api.us.market.daily_trades(stex_tp=..., stk_cd=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stex_tp` | Exchange type | 거래소구분 | Y |  | NA:AMEX,ND:NASDAQ,NY:NYSE |
| `stk_cd` | Stock code | 종목코드 | Y |  |   |
| `base_dt` | Base date | 기준일자 |  |  | Queries records before the reference date |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].dt` | Date | 일자 |  | YYYYMMDD |
| `result_list[].cur_prc` | Current price | 현재가, 종가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 |  | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `result_list[].pred_pre` | Change from previous day | 전일대비 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].flu_rt` | Change rate | 등락률 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `result_list[].acc_trde_qty` | Cumulative volume | 누적거래량 |  | Unit: 1 share |

<a id="usa20590"></a>

## `usa20590` · `daily_prices()` — US Daily Prices

미국주식 일별주가 · `POST /api/us/mrkcond`

```python
api.us.market.daily_prices()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stex_tp` | Exchange type | 거래소구분 |  |  | NA:AMEX,ND:NASDAQ,NY:NYSE |
| `stk_cd` | Stock code | 종목코드 |  |  |   |
| `base_dt` | Base date | 기준일자 |  |  | Queries records before the reference date |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].dt` | Date | 일자 |  | YYYYMMDD |
| `result_list[].cur_prc` | Current price | 현재가(종가) |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 |  | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `result_list[].pred_pre` | Change from previous day | 전일대비 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].flu_rt` | Change rate | 등락률 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `result_list[].acc_trde_qty` | Cumulative volume | 누적거래량 |  | Unit: 1 share |
| `result_list[].trde_prica` | Trading value | 누적금액 |  | Unit: USD 1,000 |
| `result_list[].open_pric` | Open price | 시가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].high_pric` | High price | 고가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].low_pric` | Low price | 저가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].base_pric` | Base price | 기준가 |  | Unit: USD, number formatted to 4 decimal places |
| `result_list[].base_open_flu_rt` | Open price change rate vs base price | 기준가대비 시가등락율 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `result_list[].base_high_flu_rt` | High price change rate vs base price | 기준가대비 고가등락율 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `result_list[].base_low_flu_rt` | Low price change rate vs base price | 기준가대비 저가등락율 |  | Unit: %, signed percentage formatted to 2 decimal places |
