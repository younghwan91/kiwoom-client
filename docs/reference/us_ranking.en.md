---
seo_title: "Kiwoom REST API US Ranking TR fields — api.us.ranking"
description: "Fields of 35 Kiwoom REST API US Ranking TRs (usa01980, usa01990, usa20510, ...): field ID, English/Korean name, required, length, description and a Python call."
---

<!-- Generated file — do not edit by hand. `python scripts/gen_docs.py` rebuilds it from the TR catalog (kiwoom_client.spec) and scripts/reference_en/*.json. -->

# `api.us.ranking` — US Ranking

Request and response fields come from the TR catalog built from Kiwoom's official REST API spec ([source and license](https://github.com/younghwan91/kiwoom-client/blob/main/src/kiwoom_client/spec/SOURCE.md), Apache-2.0): field ID, Korean name, required, length and description. The **Name** column and the English descriptions are this project's own translation; a description still shown in Korean has no translation yet. When a meaning is unclear, the [Kiwoom REST API portal](https://openapi.kiwoom.com) is the reference (common coded values: `kiwoom_client.codes`). Pass every value as a string.

The common headers (`api-id`, `cont-yn`, `next-key`, `authorization`) are filled in by the library — for continuation use the method's `cont_yn` / `next_key` arguments or `request_all()`.

> US stocks (`api.us.*`) are **not yet verified against the live server**. The MCP server does not expose US-stock endpoints as tools.

| api_id | Method | Name | Korean name |
|---|---|---|---|
| [`usa01980`](#usa01980) | `realtime_lookup_rank()` | US Real-time Most Viewed Stocks | 미국주식 실시간 종목 조회 순위 |
| [`usa01990`](#usa01990) | `top_watchlist_registrations()` | US Top Watchlist Registrations | 미국주식 관심종목 등록 상위 |
| [`usa20510`](#usa20510) | `top_period_change()` | US Top Change Rate by Period (Stock/Sector) | 미국주식 기간별 등락률상위(주식/업종) |
| [`usa20511`](#usa20511) | `top_period_change_etf()` | US Top Change Rate by Period (ETF) | 미국주식 기간별 등락률상위(ETF) |
| [`usa20512`](#usa20512) | `top_period_change_watchlist()` | US Top Change Rate by Period (Watchlist) | 미국주식 기간별 등락률상위(관심종목) |
| [`usa20530`](#usa20530) | `top_volume_today()` | US Top Volume Today (Stock/Sector) | 미국주식 당일 거래량 상위(주식/업종) |
| [`usa20531`](#usa20531) | `top_volume_today_etf()` | US Top Volume Today (ETF) | 미국주식 당일 거래량 상위(ETF) |
| [`usa20540`](#usa20540) | `top_trade_value_today()` | US Top Trading Value Today (Stock/Sector) | 미국주식 당일 거래대금 상위(주식/업종) |
| [`usa20541`](#usa20541) | `top_trade_value_today_etf()` | US Top Trading Value Today (ETF) | 미국주식 당일 거래대금 상위(ETF) |
| [`usa20550`](#usa20550) | `top_market_cap()` | US Top Market Cap (Stock/Sector) | 미국주식 시가총액상위(주식/업종) |
| [`usa20551`](#usa20551) | `top_market_cap_etf()` | US Top Market Cap (ETF) | 미국주식 시가총액상위(ETF) |
| [`usa20880`](#usa20880) | `kiwoom_top_traded()` | Kiwoom Top Traded (US Stocks) | 키움 거래 상위 종목(미국주식) |
| [`usa20881`](#usa20881) | `kiwoom_top_traded_etf()` | Kiwoom Top Traded (US ETF) | 키움 거래 상위 종목(미국 ETF) |
| [`usa20910`](#usa20910) | `top_change_vs_prev_close()` | US Top Change vs Prev Close (Stock/Sector) | 미국주식 전일대비 등락률상위(주식/업종) |
| [`usa20911`](#usa20911) | `top_change_vs_prev_close_etf()` | US Top Change vs Prev Close (ETF) | 미국주식 전일대비 등락률상위(ETF) |
| [`usa20920`](#usa20920) | `top_change_vs_open()` | US Top Change vs Open (Stock/Sector) | 미국주식 시가대비 등락률상위(주식/업종) |
| [`usa20921`](#usa20921) | `top_change_vs_open_etf()` | US Top Change vs Open (ETF) | 미국주식 시가대비 등락률상위(ETF) |
| [`usa20922`](#usa20922) | `top_change_vs_open_watchlist()` | US Top Change vs Open (Watchlist) | 미국주식 시가대비 등락률상위(관심종목) |
| [`usa20940`](#usa20940) | `top_cumulative_change()` | US Top Cumulative Change (Stock/Sector) | 미국주식 누적 등락률 상위(주식/업종) |
| [`usa20941`](#usa20941) | `top_cumulative_change_etf()` | US Top Cumulative Change (ETF) | 미국주식 누적 등락률 상위(ETF) |
| [`usa20960`](#usa20960) | `top_prev_day_trading()` | US Top Previous-Day Trading (Stock/Sector) | 미국주식 전일 거래상위(주식/업종) |
| [`usa20961`](#usa20961) | `top_prev_day_trading_etf()` | US Top Previous-Day Trading (ETF) | 미국주식 전일 거래상위(ETF) |
| [`usa24110`](#usa24110) | `change_vs_high_low()` | US Rise/Fall vs High/Low (Stock/Sector) | 미국주식 최고최저가대비 상승하락(주식/업종) |
| [`usa24111`](#usa24111) | `change_vs_high_low_etf()` | US Rise/Fall vs High/Low (ETF) | 미국주식 최고최저가대비 상승하락(ETF) |
| [`usa24120`](#usa24120) | `rise_fall_on_date()` | US Rise/Fall on a Date (Stock/Sector) | 미국주식 특정일자 상승/하락 (주식/업종) |
| [`usa24121`](#usa24121) | `rise_fall_on_date_etf()` | US Rise/Fall on a Date (ETF) | 미국주식 특정일자 상승/하락(ETF) |
| [`usa24150`](#usa24150) | `top_turnover()` | US Top Turnover (Stock/Sector) | 미국주식 회전율 상위(주식/업종) |
| [`usa24151`](#usa24151) | `top_turnover_etf()` | US Top Turnover (ETF) | 미국주식 회전율 상위(ETF) |
| [`usa24160`](#usa24160) | `consecutive_rise_fall()` | US Consecutive Rise/Fall (Stock/Sector) | 미국주식 연속상승/하락 순위(주식/업종) |
| [`usa24161`](#usa24161) | `consecutive_rise_fall_etf()` | US Consecutive Rise/Fall (ETF) | 미국주식 연속상승/하락 순위(ETF) |
| [`usa24162`](#usa24162) | `consecutive_rise_fall_watchlist()` | US Consecutive Rise/Fall (Watchlist) | 미국주식 연속상승/하락 순위(관심종목) |
| [`usa24200`](#usa24200) | `top_order_book_remaining()` | US Top Order Book Remaining (Stock/Sector) | 미국주식 호가잔량상위(주식/업종) |
| [`usa24201`](#usa24201) | `top_order_book_remaining_etf()` | US Top Order Book Remaining (ETF) | 미국주식 호가잔량상위(ETF) |
| [`usa24290`](#usa24290) | `top_day_session_disparity()` | US Top Day-Session Disparity (Stock/Sector) | 미국주식 주간거래 괴리율 상위(주식/업종) |
| [`usa24291`](#usa24291) | `top_day_session_disparity_etf()` | US Top Day-Session Disparity (ETF) | 미국주식 주간거래 괴리율 상위(ETF) |

<a id="usa01980"></a>

## `usa01980` · `realtime_lookup_rank()` — US Real-time Most Viewed Stocks

미국주식 실시간 종목 조회 순위 · `POST /api/us/rkinfo`

```python
api.us.ranking.realtime_lookup_rank()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `svc_type` | Service type | 서비스 유형 |  | 4 | B286: 30 seconds,B281: 1 minute,B282: 10 minutes,B283: 1 hour,B284: same day |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `base_date` | Base date | 기준날짜 | 8 | YYYYMMDD |
| `base_time` | Base time | 기준시간 | 6 | HHmmss |
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].rank` | Rank | 종목순위 | 2 |   |
| `result_list[].stk_cd` | Stock code | 종목코드 | 16 |   |
| `result_list[].stk_nm` | Stock name | 종목명 | 40 |   |
| `result_list[].sign` | Change sign (vs previous day) | 등락부호 | 1 | +: rise, -: fall, '': unchanged |
| `result_list[].chg_val` | Rank change vs previous | 직전대비 순위변화값 | 2 |   |
| `result_list[].curr_pric` | Current price | 현재가 | 16 | Number formatted to 4 decimal places |
| `result_list[].sign_for_gjga` | Change sign vs base price | 기준가대비 부호 | 1 | +: rise, -: fall, '': unchanged |
| `result_list[].diff_rate_for_gjga` | Change rate vs base price | 기준가대비 등락률 | 10 | Unit: %, percentage formatted to 4 decimal places |
| `result_list[].sign_for_prev` | Change sign vs previous base | 직전기준대비 부호 | 1 | +: rise, -: fall, '': unchanged |
| `result_list[].diff_rate_for_prev` | Change rate vs previous base | 직전기준대비 등락률 | 10 | Unit: %, percentage formatted to 4 decimal places |
| `result_list[].stex_tp` | Exchange type | 거래소구분 | 2 | ND:NASDAQ,NY:NYSE,NA:AMEX |

<a id="usa01990"></a>

## `usa01990` · `top_watchlist_registrations()` — US Top Watchlist Registrations

미국주식 관심종목 등록 상위 · `POST /api/us/rkinfo`

```python
api.us.ranking.top_watchlist_registrations()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `dt_unit_tp` | Day/week/month unit type | 일,주,월단위구분 |  |  | D: day,W: week,M: month |
| `stk_tp` | Stock type | 시장구분 |  |  | A: all,S: stocks,E: ETF |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].rank` | Rank | 순위 |  |   |
| `result_list[].rank_flu_sig` | Rank change sign | 순위등락부호 |  | +: rise, -: fall, 0: no rank change, N: new entry |
| `result_list[].rank_flu` | Rank change amount | 순위등락폭 |  | Signed number |
| `result_list[].stex_tp` | Exchange type | 거래소구분 |  | ND:NASDAQ,NY:NYSE,NA:AMEX |
| `result_list[].stk_cd` | Stock code | 종목코드 |  |   |
| `result_list[].stk_nm` | Stock name | 종목명 |  |   |
| `result_list[].stk_enm` | Stock English name | 종목영문명 |  |   |
| `result_list[].cur_prc` | Current price | 현재가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].pred_pre_sig` | Change sign (vs previous day) | 전일거래량대비 |  | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `result_list[].pred_pre` | Change from previous day | 전일대비 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].flu_rt` | Change rate | 등락률 |  | Unit: %, signed percentage formatted to 2 decimal places |

<a id="usa20510"></a>

## `usa20510` · `top_period_change()` — US Top Change Rate by Period (Stock/Sector)

미국주식 기간별 등락률상위(주식/업종) · `POST /api/us/rkinfo`

```python
api.us.ranking.top_period_change()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stex_tp` | Exchange type | 거래소구분 |  |  | 0: all, 1: NYSE, 2: NASDAQ, 3: AMEX |
| `inds_cd` | Sector code | 업종코드 |  |  | 000: all, see the usa10101 API, when stk_tp (stock type) is 1 |
| `stk_tp` | Stock type | 종목구분 |  |  | 0: all, 1: stocks |
| `stk_cnd` | Stock condition | 종목조건 |  |  | 0: all, 1: margin 100%, 2: margin 50% |
| `tm` | Time | n일전 구분 |  |  | 1: previous day 5: 5 days 10: 10 days 30: 30 days, default: 1 |
| `trde_qty_tp` | Volume type | 거래량조건 |  |  | 0: all, 10,15,20,30,50,100,300,500 (units of 10,000) or more (ex. 50: 500,000 or more) |
| `pric_cnd` | Price condition | 가격조건 |  |  | 0: all, 1: under 5, 2: under 10, 3: 10 or more, 4: 10~20, 5: 20~50, 6: 50 or more, 7: 50~100, 8: under 100, 9: 100 or more, 10: 500 or more |
| `trde_prica_cnd` | Trading value condition | 거래대금조건 |  |  | 0: all, 1,3,5,10,30,50,100,300,500,1000,3000,5000 (USD, units of 10,000) or more (ex. 50: USD 500,000 or more) |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].rank` | Rank | 순위 |  |   |
| `result_list[].stex_tp` | Exchange type | 거래소구분 |  | ND:NASDAQ,NY:NYSE,NA:AMEX |
| `result_list[].stk_cd` | Stock code | 종목코드 |  |   |
| `result_list[].stk_nm` | Stock name | 종목명 |  |   |
| `result_list[].stk_enm` | Stock English name | 종목영문명 |  |   |
| `result_list[].stdt_base_pric` | Start date base price | 시작일기준가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].endt_base_pric` | End date base price | 종료일기준가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 |  | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `result_list[].pred_pre` | Change from previous day | 전일대비 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].flu_rt` | Change rate | 등락률 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `result_list[].stdt_trde_qty` | Start date volume | 시작일거래량 |  | Unit: 1 share |
| `result_list[].endt_trde_qty` | End date volume | 종료일거래량 |  | Unit: 1 share |

<a id="usa20511"></a>

## `usa20511` · `top_period_change_etf()` — US Top Change Rate by Period (ETF)

미국주식 기간별 등락률상위(ETF) · `POST /api/us/rkinfo`

```python
api.us.ranking.top_period_change_etf()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stex_tp` | Exchange type | 거래소구분 |  |  | 0: all, 1: NYSE, 2: NASDAQ, 3: AMEX |
| `etf_cat1` | ETF category code 1 | ETF코드1 |  |  | ETF major category code (used for ETFs at the major classification level), see the cate1 attribute of usa10105 |
| `etf_cat2` | ETF category code 2 | ETF코드2 |  |  | ETF mid category code (used for ETFs at the mid classification level), see the cate2 attribute of usa10105 |
| `stk_cnd` | Stock condition | 종목조건 |  |  | 0: all, 1: margin 100%, 2: margin 50% |
| `tm` | Time | n일전 구분 |  |  | 1: previous day 5: 5 days 10: 10 days 30: 30 days, default: 1 |
| `trde_qty_tp` | Volume type | 거래량조건 |  |  | 0: all, 10,15,20,30,50,100,300,500 (units of 10,000) or more (ex. 50: 500,000 or more) |
| `pric_cnd` | Price condition | 가격조건 |  |  | 0: all, 1: under 5, 2: under 10, 3: 10 or more, 4: 10~20, 5: 20~50, 6: 50 or more, 7: 50~100, 8: under 100, 9: 100 or more, 10: 500 or more |
| `trde_prica_cnd` | Trading value condition | 거래대금조건 |  |  | 0: all, 1,3,5,10,30,50,100,300,500,1000,3000,5000 (USD, units of 10,000) or more (ex. 50: USD 500,000 or more) |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].rank` | Rank | 순위 |  |   |
| `result_list[].stex_tp` | Exchange type | 거래소구분 |  |   |
| `result_list[].stk_cd` | Stock code | 종목코드 |  |   |
| `result_list[].stk_nm` | Stock name | 종목명 |  |   |
| `result_list[].stk_enm` | Stock English name | 종목영문명 |  |   |
| `result_list[].stdt_base_pric` | Start date base price | 시작일기준가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].endt_base_pric` | End date base price | 종료일기준가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 |  | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `result_list[].pred_pre` | Change from previous day | 전일대비 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].flu_rt` | Change rate | 등락률 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `result_list[].stdt_trde_qty` | Start date volume | 시작일거래량 |  | Unit: 1 share |
| `result_list[].endt_trde_qty` | End date volume | 종료일거래량 |  | Unit: 1 share |

<a id="usa20512"></a>

## `usa20512` · `top_period_change_watchlist()` — US Top Change Rate by Period (Watchlist)

미국주식 기간별 등락률상위(관심종목) · `POST /api/us/rkinfo`

```python
api.us.ranking.top_period_change_watchlist()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stex_tp` | Exchange type | 거래소구분 |  |  | 0: all, 1: NYSE, 2: NASDAQ, 3: AMEX |
| `stk_cd` | Stock code | 종목코드 |  |  | [{'stex_tp':'exchange type','stk_cd':'stock code'},...] |
| `tm` | Time | n일전 설정 |  |  | 1: previous day 5: 5 days 10: 10 days 30: 30 days, default: 1 |
| `trde_qty_tp` | Volume type | 거래량조건 |  |  | 0: all, 10,15,20,30,50,100,300,500 (units of 10,000) or more (ex. 50: 500,000 or more) |
| `stk_cnd` | Stock condition | 종목조건 |  |  | 0: all, 1: margin 100%, 2: margin 50% |
| `pric_cnd` | Price condition | 가격조건 |  |  | 0: all, 1: under 5, 2: under 10, 3: 10 or more, 4: 10~20, 5: 20~50, 6: 50 or more, 7: 50~100, 8: under 100, 9: 100 or more, 10: 500 or more |
| `trde_prica_cnd` | Trading value condition | 거래대금조건 |  |  | 0: all, 1,3,5,10,30,50,100,300,500,1000,3000,5000 (USD, units of 10,000) or more (ex. 50: USD 500,000 or more) |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].rank` | Rank | 순위 |  |   |
| `result_list[].stex_tp` | Exchange type | 거래소구분 |  | ND:NASDAQ,NY:NYSE,NA:AMEX |
| `result_list[].stk_cd` | Stock code | 종목코드 |  |   |
| `result_list[].stk_nm` | Stock name | 종목명 |  |   |
| `result_list[].stk_enm` | Stock English name | 종목영문명 |  |   |
| `result_list[].stdt_base_pric` | Start date base price | 시작일기준가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].endt_base_pric` | End date base price | 종료일기준가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 |  | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `result_list[].pred_pre` | Change from previous day | 전일대비 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].flu_rt` | Change rate | 등락률 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `result_list[].stdt_trde_qty` | Start date volume | 시작일거래량 |  | Unit: 1 share |
| `result_list[].endt_trde_qty` | End date volume | 종료일거래량 |  | Unit: 1 share |

<a id="usa20530"></a>

## `usa20530` · `top_volume_today()` — US Top Volume Today (Stock/Sector)

미국주식 당일 거래량 상위(주식/업종) · `POST /api/us/rkinfo`

```python
api.us.ranking.top_volume_today()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stex_tp` | Exchange type | 거래소 구분 |  |  | 0: all, 1: NYSE, 2: NASDAQ, 3: AMEX |
| `inds_cd` | Sector code | 업종코드 |  |  | 000: all, see the usa10101 API, when stk_tp (stock type) is 1 |
| `stk_tp` | Stock type | 종목 구분 |  |  | 0: all, 1: stocks |
| `trde_qty_tp` | Volume type | 거래량조건 |  |  | 0: all, 10,15,20,30,50,100,300,500 (units of 10,000) or more (ex. 50: 500,000 or more) |
| `qry_tp` | Query type | 정렬기준 구분 |  |  | 0: top volume, 1: top trading value, 2: top turnover ratio |
| `stk_cnd` | Stock condition | 종목필터 구분 |  |  | 0: all, 1: margin 100% only, 2: margin 50% only |
| `pric_cnd` | Price condition | 검색가격대 구분 |  |  | 0: all, 1: under 5, 2: under 10, 3: 10 or more, 4: 10~20, 5: 20~50, 6: 50 or more, 7: 50~100, 8: under 100, 9: 100 or more, 10: 500 or more |
| `trde_prica_cnd` | Trading value condition | 거래대금조건 |  |  | 0: all, 1,3,5,10,30,50,100,300,500,1000,3000,5000 (USD, units of 10,000) or more (ex. 50: USD 500,000 or more) |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].rank` | Rank | 순위 |  |   |
| `result_list[].stex_tp` | Exchange type | 거래소구분 |  | ND:NASDAQ,NY:NYSE,NA:AMEX |
| `result_list[].stk_cd` | Stock code | 종목코드 |  |   |
| `result_list[].stk_nm` | Stock name | 종목명 |  |   |
| `result_list[].stk_enm` | Stock English name | 종목영문명 |  |   |
| `result_list[].cur_prc` | Current price | 현재가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 |  | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `result_list[].pred_pre` | Change from previous day | 전일대비 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].flu_rt` | Change rate | 등락률 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `result_list[].acc_trde_qty` | Cumulative volume | 거래량 |  | Unit: 1 share |
| `result_list[].pred_rt` | Ratio vs previous day | 전일비 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `result_list[].trde_prica` | Trading value | 거래대금 |  | Unit: USD 1,000 |

<a id="usa20531"></a>

## `usa20531` · `top_volume_today_etf()` — US Top Volume Today (ETF)

미국주식 당일 거래량 상위(ETF) · `POST /api/us/rkinfo`

```python
api.us.ranking.top_volume_today_etf()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stex_tp` | Exchange type | 거래소 구분 |  |  | 0: all, 1: NYSE, 2: NASDAQ, 3: AMEX |
| `etf_cat1` | ETF category code 1 | ETF카테고리코드1 |  |  | ETF major category code (used for ETFs at the major classification level), see the cate1 attribute of usa10105 |
| `etf_cat2` | ETF category code 2 | ETF카테고리코드2 |  |  | ETF mid category code (used for ETFs at the mid classification level), see the cate2 attribute of usa10105 |
| `trde_qty_tp` | Volume type | 거래량조건 |  |  | 0: all, 10,15,20,30,50,100,300,500 (units of 10,000) or more (ex. 50: 500,000 or more) |
| `qry_tp` | Query type | 정렬기준 구분 |  |  | 0: top volume, 1: top trading value, 2: top turnover ratio |
| `stk_cnd` | Stock condition | 종목필터 구분 |  |  | 0: all, 1: margin 100% only, 2: margin 50% only |
| `pric_cnd` | Price condition | 검색가격대 구분 |  |  | 0: all, 1: under 5, 2: under 10, 3: 10 or more, 4: 10~20, 5: 20~50, 6: 50 or more, 7: 50~100, 8: under 100, 9: 100 or more, 10: 500 or more |
| `trde_prica_cnd` | Trading value condition | 거래대금조건 |  |  | 0: all, 1,3,5,10,30,50,100,300,500,1000,3000,5000 (USD, units of 10,000) or more (ex. 50: USD 500,000 or more) |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].rank` | Rank | 순위 |  |   |
| `result_list[].stex_tp` | Exchange type | 거래소구분 |  | ND:NASDAQ,NY:NYSE,NA:AMEX |
| `result_list[].stk_cd` | Stock code | 종목코드 |  |   |
| `result_list[].stk_nm` | Stock name | 종목명 |  |   |
| `result_list[].stk_enm` | Stock English name | 종목영문명 |  |   |
| `result_list[].cur_prc` | Current price | 현재가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 |  | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `result_list[].pred_pre` | Change from previous day | 전일대비 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].flu_rt` | Change rate | 등락률 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `result_list[].acc_trde_qty` | Cumulative volume | 거래량 |  | Unit: 1 share |
| `result_list[].pred_rt` | Ratio vs previous day | 전일비 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `result_list[].trde_prica` | Trading value | 거래대금 |  | Unit: USD 1,000 |

<a id="usa20540"></a>

## `usa20540` · `top_trade_value_today()` — US Top Trading Value Today (Stock/Sector)

미국주식 당일 거래대금 상위(주식/업종) · `POST /api/us/rkinfo`

```python
api.us.ranking.top_trade_value_today()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stex_tp` | Exchange type | 거래소 구분 |  |  | 0: all, 1: NYSE, 2: NASDAQ, 3: AMEX |
| `inds_cd` | Sector code | 업종코드 |  |  | 000: all, see the usa10101 API, when stk_tp (stock type) is 1 |
| `stk_tp` | Stock type | 종목 구분 |  |  | 0: all, 1: stocks |
| `trde_qty_tp` | Volume type | 거래량조건 |  |  | 0: all, 10,15,20,30,50,100,300,500 (units of 10,000) or more (ex. 50: 500,000 or more) |
| `stk_cnd` | Stock condition | 종목필터 구분 |  |  | 0: all, 1: margin 100% only, 2: margin 50% only |
| `pric_cnd` | Price condition | 검색가격대 구분 |  |  | 0: all, 1: under 5, 2: under 10, 3: 10 or more, 4: 10~20, 5: 20~50, 6: 50 or more, 7: 50~100, 8: under 100, 9: 100 or more, 10: 500 or more |
| `trde_prica_cnd` | Trading value condition | 거래대금조건 |  |  | 0: all, 1,3,5,10,30,50,100,300,500,1000,3000,5000 (USD, units of 10,000) or more (ex. 50: USD 500,000 or more) |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].rank` | Rank | 순위 |  |   |
| `result_list[].stex_tp` | Exchange type | 거래소 구분 |  | ND:NASDAQ,NY:NYSE,NA:AMEX |
| `result_list[].stk_cd` | Stock code | 종목코드 |  |   |
| `result_list[].stk_nm` | Stock name | 종목명 |  |   |
| `result_list[].stk_enm` | Stock English name | 종목영문명 |  |   |
| `result_list[].cur_prc` | Current price | 현재가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 |  | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `result_list[].pred_pre` | Change from previous day | 전일대비 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].flu_rt` | Change rate | 등락률 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `result_list[].acc_trde_qty` | Cumulative volume | 거래량 |  | Unit: 1 share |
| `result_list[].pred_trde_qty` | Previous-day volume | 전일거래량 |  | Unit: 1 share |
| `result_list[].trde_prica` | Trading value | 거래대금 |  | Unit: USD 1,000 |

<a id="usa20541"></a>

## `usa20541` · `top_trade_value_today_etf()` — US Top Trading Value Today (ETF)

미국주식 당일 거래대금 상위(ETF) · `POST /api/us/rkinfo`

```python
api.us.ranking.top_trade_value_today_etf()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stex_tp` | Exchange type | 거래소 구분 |  |  | 0: all, 1: NYSE, 2: NASDAQ, 3: AMEX |
| `etf_cat1` | ETF category code 1 | ETF카테고리코드1 |  |  | ETF major category code (used for ETFs at the major classification level), see the cate1 attribute of usa10105 |
| `etf_cat2` | ETF category code 2 | ETF카테고리코드2 |  |  | ETF mid category code (used for ETFs at the mid classification level), see the cate2 attribute of usa10105 |
| `trde_qty_tp` | Volume type | 거래량조건 |  |  | 0: all, 10,15,20,30,50,100,300,500 (units of 10,000) or more (ex. 50: 500,000 or more) |
| `stk_cnd` | Stock condition | 종목필터 구분 |  |  | 0: all, 1: margin 100% only, 2: margin 50% only |
| `pric_cnd` | Price condition | 검색가격대 구분 |  |  | 0: all, 1: under 5, 2: under 10, 3: 10 or more, 4: 10~20, 5: 20~50, 6: 50 or more, 7: 50~100, 8: under 100, 9: 100 or more, 10: 500 or more |
| `trde_prica_cnd` | Trading value condition | 거래대금조건 |  |  | 0: all, 1,3,5,10,30,50,100,300,500,1000,3000,5000 (USD, units of 10,000) or more (ex. 50: USD 500,000 or more) |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].rank` | Rank | 순위 |  |   |
| `result_list[].stex_tp` | Exchange type | 거래소 구분 |  |   |
| `result_list[].stk_cd` | Stock code | 종목코드 |  |   |
| `result_list[].stk_nm` | Stock name | 종목명 |  |   |
| `result_list[].stk_enm` | Stock English name | 종목영문명 |  |   |
| `result_list[].cur_prc` | Current price | 현재가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 |  | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `result_list[].pred_pre` | Change from previous day | 전일대비 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].flu_rt` | Change rate | 등락률 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `result_list[].acc_trde_qty` | Cumulative volume | 거래량 |  | Unit: 1 share |
| `result_list[].pred_trde_qty` | Previous-day volume | 전일거래량 |  | Unit: 1 share |
| `result_list[].trde_prica` | Trading value | 거래대금 |  | Unit: USD 1,000 |

<a id="usa20550"></a>

## `usa20550` · `top_market_cap()` — US Top Market Cap (Stock/Sector)

미국주식 시가총액상위(주식/업종) · `POST /api/us/rkinfo`

```python
api.us.ranking.top_market_cap()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stex_tp` | Exchange type | 거래소 구분 |  |  | 0: all, 1: NYSE, 2: NASDAQ, 3: AMEX |
| `inds_cd` | Sector code | 업종코드 |  |  | 000: all, see the usa10101 API, when stk_tp (stock type) is 1 |
| `stk_tp` | Stock type | 종목 구분 |  |  | 0: all, 1: stocks |
| `trde_qty_tp` | Volume type | 거래량조건 |  |  | 0: all, 10,15,20,30,50,100,300,500 (units of 10,000) or more (ex. 50: 500,000 or more) |
| `stk_cnd` | Stock condition | 종목필터 구분 |  |  | 0: all, 1: margin 100% only, 2: margin 50% only |
| `pric_cnd` | Price condition | 검색가격대 구분 |  |  | 0: all, 1: under 5, 2: under 10, 3: 10 or more, 4: 10~20, 5: 20~50, 6: 50 or more, 7: 50~100, 8: under 100, 9: 100 or more, 10: 500 or more |
| `trde_prica_cnd` | Trading value condition | 거래대금조건 |  |  | 0: all, 1,3,5,10,30,50,100,300,500,1000,3000,5000 (USD, units of 10,000) or more (ex. 50: USD 500,000 or more) |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].rank` | Rank | 순위 |  |   |
| `result_list[].mgn_type` | Margin rate | 증거금률 |  |   |
| `result_list[].stex_tp` | Exchange type | 거래소구분 |  | ND:NASDAQ,NY:NYSE,NA:AMEX |
| `result_list[].stk_cd` | Stock code | 종목코드 |  |   |
| `result_list[].stk_nm` | Stock name | 종목명 |  |   |
| `result_list[].stk_enm` | Stock English name | 종목영문명 |  |   |
| `result_list[].mac` | Market cap | 시가총액 |  | Unit: USD 1,000 |
| `result_list[].trde_pre_rt` | Volume change ratio | 거래대비율 |  | Number formatted to 2 decimal places |
| `result_list[].mac_wght` | Market cap weight | 시가총액비 |  | Number formatted to 2 decimal places |
| `result_list[].cur_prc` | Current price | 현재가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 |  | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `result_list[].pred_pre` | Change from previous day | 전일대비 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].flu_rt` | Change rate | 등락률 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `result_list[].acc_trde_qty` | Cumulative volume | 거래량 |  | Unit: 1 share |

<a id="usa20551"></a>

## `usa20551` · `top_market_cap_etf()` — US Top Market Cap (ETF)

미국주식 시가총액상위(ETF) · `POST /api/us/rkinfo`

```python
api.us.ranking.top_market_cap_etf()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stex_tp` | Exchange type | 거래소 구분 |  |  | 0: all, 1: NYSE, 2: NASDAQ, 3: AMEX |
| `etf_cat1` | ETF category code 1 | ETF카테고리코드1 |  |  | ETF major category code (used for ETFs at the major classification level), see the cate1 attribute of usa10105 |
| `etf_cat2` | ETF category code 2 | ETF카테고리코드2 |  |  | ETF mid category code (used for ETFs at the mid classification level), see the cate2 attribute of usa10105 |
| `trde_qty_tp` | Volume type | 거래량조건 |  |  | 0: all, 10,15,20,30,50,100,300,500 (units of 10,000) or more (ex. 50: 500,000 or more) |
| `stk_cnd` | Stock condition | 종목필터 구분 |  |  | 0: all, 1: margin 100% only, 2: margin 50% only |
| `pric_cnd` | Price condition | 검색가격대 구분 |  |  | 0: all, 1: under 5, 2: under 10, 3: 10 or more, 4: 10~20, 5: 20~50, 6: 50 or more, 7: 50~100, 8: under 100, 9: 100 or more, 10: 500 or more |
| `trde_prica_cnd` | Trading value condition | 거래대금조건 |  |  | 0: all, 1,3,5,10,30,50,100,300,500,1000,3000,5000 (USD, units of 10,000) or more (ex. 50: USD 500,000 or more) |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].rank` | Rank | 순위 |  |   |
| `result_list[].mgn_type` | Margin rate | 증거금률 |  |   |
| `result_list[].stex_tp` | Exchange type | 거래소구분 |  | ND:NASDAQ,NY:NYSE,NA:AMEX |
| `result_list[].stk_cd` | Stock code | 종목코드 |  |   |
| `result_list[].stk_nm` | Stock name | 종목명 |  |   |
| `result_list[].stk_enm` | Stock English name | 종목영문명 |  |   |
| `result_list[].mac` | Market cap | 시가총액 |  | Unit: USD 1,000 |
| `result_list[].trde_pre_rt` | Volume change ratio | 거래대비율 |  | Number formatted to 2 decimal places |
| `result_list[].mac_wght` | Market cap weight | 시가총액비 |  | Number formatted to 2 decimal places |
| `result_list[].cur_prc` | Current price | 현재가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 |  | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `result_list[].pred_pre` | Change from previous day | 전일대비 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].flu_rt` | Change rate | 등락률 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `result_list[].acc_trde_qty` | Cumulative volume | 거래량 |  | Unit: 1 share |

<a id="usa20880"></a>

## `usa20880` · `kiwoom_top_traded()` — Kiwoom Top Traded (US Stocks)

키움 거래 상위 종목(미국주식) · `POST /api/us/rkinfo`

```python
api.us.ranking.kiwoom_top_traded()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `qry_tp` | Query type | 조회구분 |  |  | 1: top buy, 2: top sell, 3: top net buying, 4: top holding balance, 5: top holding customers, 6: top trading share (US, US ETF minute data only), 7: top trading value (US, US ETF minute data only) |
| `dt_unit_tp` | Day/week/month unit type | 일,주,월단위구분 |  |  | 1: day, 2: week, 3: month, 4: year, minute units (5: 10 minutes, 6: 30 minutes, 7: 60 minutes, 8: 5 minutes) - US/US ETF only |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].stex_tp` | Exchange type | 거래소구분 |  |   |
| `result_list[].stk_cd` | Stock code | 종목코드 |  |   |
| `result_list[].stk_nm` | Stock name | 종목명 |  |   |
| `result_list[].stk_enm` | Stock English name | 종목영문명 |  |   |
| `result_list[].kw_high_rank` | Kiwoom top ranking | 키움상위순위 |  |   |
| `result_list[].kw_high_rank_sig` | Kiwoom top ranking change sign | 키움상위순위등락부호 |  | 0: new, 1: rise, 2: fall, 3: same |
| `result_list[].kw_high_rank_hl` | Kiwoom top ranking change | 키움상위 순위등락폭 |  |   |
| `result_list[].cur_prc` | Current price | 현재가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].flu_rt` | Change rate | 등락률 |  | Unit: %, signed percentage formatted to 2 decimal places |

<a id="usa20881"></a>

## `usa20881` · `kiwoom_top_traded_etf()` — Kiwoom Top Traded (US ETF)

키움 거래 상위 종목(미국 ETF) · `POST /api/us/rkinfo`

```python
api.us.ranking.kiwoom_top_traded_etf()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `qry_tp` | Query type | 조회구분 |  |  | 1: top buy, 2: top sell, 3: top net buying, 4: top holding balance, 5: top holding customers, 6: top trading share (US, US ETF minute data only), 7: top trading value (US, US ETF minute data only) |
| `dt_unit_tp` | Day/week/month unit type | 일,주,월단위구분 |  |  | 1: day, 2: week, 3: month, 4: year, minute units (5: 10 minutes, 6: 30 minutes, 7: 60 minutes, 8: 5 minutes) - US/US ETF only |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].stex_tp` | Exchange type | 거래소구분 |  |   |
| `result_list[].stk_cd` | Stock code | 종목코드 |  |   |
| `result_list[].stk_nm` | Stock name | 종목명 |  |   |
| `result_list[].stk_enm` | Stock English name | 종목영문명 |  |   |
| `result_list[].kw_high_rank` | Kiwoom top ranking | 키움상위순위 |  |   |
| `result_list[].kw_high_rank_sig` | Kiwoom top ranking change sign | 키움상위순위등락부호 |  | 0: new, 1: rise, 2: fall, 3: same |
| `result_list[].kw_high_rank_hl` | Kiwoom top ranking change | 키움상위 순위등락폭 |  |   |
| `result_list[].cur_prc` | Current price | 현재가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].flu_rt` | Change rate | 등락률 |  | Unit: %, signed percentage formatted to 2 decimal places |

<a id="usa20910"></a>

## `usa20910` · `top_change_vs_prev_close()` — US Top Change vs Prev Close (Stock/Sector)

미국주식 전일대비 등락률상위(주식/업종) · `POST /api/us/rkinfo`

```python
api.us.ranking.top_change_vs_prev_close()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stex_tp` | Exchange type | 거래소구분 |  |  | 0: all, 1: NYSE, 2: NASDAQ, 3: AMEX |
| `inds_cd` | Sector code | 업종코드 |  |  | 000: all, see the usa10101 API, when stk_tp (stock type) is 1 |
| `inds_cls_tp` | Overseas sector classification type | 미국업종구분 |  |  | When stk_tp (stock type) is 0, 0: all,1: Dow 30,2: NASDAQ 100,3: S&P500 |
| `sort_tp` | Sort type | 정렬기준 |  |  | 1: rise rate vs previous day, 2: rise amount vs previous day 3: unchanged 4: fall rate vs previous day 5: fall amount vs previous day |
| `stk_tp` | Stock type | 종목구분 |  |  | 0: all, 1: stocks |
| `stk_cnd` | Stock condition | 종목조건 |  |  | 0: all, 1: margin 100%, 2: margin 50% |
| `pric_cnd` | Price condition | 가격조건 |  |  | 0: all, 1: under 5, 2: under 10, 3: 10 or more, 4: 10~20, 5: 20~50, 6: 50 or more, 7: 50~100, 8: under 100, 9: 100 or more, 10: 500 or more |
| `trde_prica_cnd` | Trading value condition | 거래대금조건 |  |  | 0: all, 1,3,5,10,30,50,100,300,500,1000,3000,5000 (USD, units of 10,000) or more (ex. 50: USD 500,000 or more) |
| `trde_qty_tp` | Volume type | 거래량조건 |  |  | 0: all, 10,15,20,30,50,100,300,500 (units of 10,000) or more (ex. 50: 500,000 or more) |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].rank` | Rank | 순위 |  |   |
| `result_list[].stex_tp` | Exchange type | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | Stock code | 종목코드 |  |   |
| `result_list[].stk_nm` | Stock name | 종목명 |  |   |
| `result_list[].stk_enm` | Stock English name | 종목영문명 |  |   |
| `result_list[].cur_prc` | Current price | 현재가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 |  | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `result_list[].pred_pre` | Change from previous day | 전일대비 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].flu_rt` | Change rate | 등락률 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `result_list[].sel_req` | Sell remaining quantity | 매도잔량 |  | Unit: 1 share |
| `result_list[].buy_req` | Bid remaining quantity | 매수잔량 |  | Unit: 1 share |
| `result_list[].trde_qty` | Volume | 거래량 |  | Unit: 1 share |
| `result_list[].cnt` | Count | 횟수 |  |   |

<a id="usa20911"></a>

## `usa20911` · `top_change_vs_prev_close_etf()` — US Top Change vs Prev Close (ETF)

미국주식 전일대비 등락률상위(ETF) · `POST /api/us/rkinfo`

```python
api.us.ranking.top_change_vs_prev_close_etf()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stex_tp` | Exchange type | 거래소구분 |  |  | 0: all, 1: NYSE, 2: NASDAQ, 3: AMEX |
| `etf_cat1` | ETF category code 1 | ETF카테고리코드1 |  |  | ETF major category code (used for ETFs at the major classification level), see the cate1 attribute of usa10105 |
| `etf_cat2` | ETF category code 2 | ETF카테고리코드2 |  |  | ETF mid category code (used for ETFs at the mid classification level), see the cate2 attribute of usa10105 |
| `sort_tp` | Sort type | 정렬기준 |  |  | 1: rise rate vs previous day, 2: rise amount vs previous day 3: unchanged 4: fall rate vs previous day 5: fall amount vs previous day |
| `stk_cnd` | Stock condition | 종목조건 |  |  | 0: all, 1: margin 100%, 2: margin 50% |
| `pric_cnd` | Price condition | 가격조건 |  |  | 0: all, 1: under 5, 2: under 10, 3: 10 or more, 4: 10~20, 5: 20~50, 6: 50 or more, 7: 50~100, 8: under 100, 9: 100 or more, 10: 500 or more |
| `trde_prica_cnd` | Trading value condition | 거래대금조건 |  |  | 0: all, 1,3,5,10,30,50,100,300,500,1000,3000,5000 (USD, units of 10,000) or more (ex. 50: USD 500,000 or more) |
| `trde_qty_tp` | Volume type | 거래량조건 |  |  | 0: all, 10,15,20,30,50,100,300,500 (units of 10,000) or more (ex. 50: 500,000 or more) |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].rank` | Rank | 순위 |  |   |
| `result_list[].stex_tp` | Exchange type | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | Stock code | 종목코드 |  |   |
| `result_list[].stk_nm` | Stock name | 종목명 |  |   |
| `result_list[].stk_enm` | Stock English name | 종목영문명 |  |   |
| `result_list[].cur_prc` | Current price | 현재가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 |  | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `result_list[].pred_pre` | Change from previous day | 전일대비 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].flu_rt` | Change rate | 등락률 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `result_list[].sel_req` | Sell remaining quantity | 매도잔량 |  | Unit: 1 share |
| `result_list[].buy_req` | Bid remaining quantity | 매수잔량 |  | Unit: 1 share |
| `result_list[].trde_qty` | Volume | 거래량 |  | Unit: 1 share |
| `result_list[].cnt` | Count | 횟수 |  |   |

<a id="usa20920"></a>

## `usa20920` · `top_change_vs_open()` — US Top Change vs Open (Stock/Sector)

미국주식 시가대비 등락률상위(주식/업종) · `POST /api/us/rkinfo`

```python
api.us.ranking.top_change_vs_open()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stex_tp` | Exchange type | 거래소구분 |  |  | 0: all, 1: NYSE, 2: NASDAQ, 3: AMEX |
| `inds_cd` | Sector code | 업종코드 |  |  | 000: all, see the usa10101 API, when stk_tp (stock type) is 1 |
| `trde_qty_tp` | Volume type | 거래량조건 |  |  | 0: all, 10,15,20,30,50,100,300,500 (units of 10,000) or more (ex. 50: 500,000 or more) |
| `stk_tp` | Stock type | 종목구분 |  |  | 0: all, 1: stocks |
| `stk_cnd` | Stock condition | 종목조건 |  |  | 0: all, 1: margin 100%, 2: margin 50% |
| `pric_cnd` | Price condition | 가격조건 |  |  | 0: all, 1: under 5, 2: under 10, 3: 10 or more, 4: 10~20, 5: 20~50, 6: 50 or more, 7: 50~100, 8: under 100, 9: 100 or more, 10: 500 or more |
| `trde_prica_cnd` | Trading value condition | 거래대금조건 |  |  | 0: all, 1,3,5,10,30,50,100,300,500,1000,3000,5000 (USD, units of 10,000) or more (ex. 50: USD 500,000 or more) |
| `sort_tp` | Sort type | 정렬기준 |  |  | 1: rise rate, 2: fall rate |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].rank` | Rank | 순위 |  |   |
| `result_list[].stex_tp` | Exchange type | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | Stock code | 종목코드 |  |   |
| `result_list[].stk_nm` | Stock name | 종목명 |  |   |
| `result_list[].stk_enm` | Stock English name | 종목영문명 |  |   |
| `result_list[].cur_prc` | Current price | 현재가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 |  | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `result_list[].pred_pre` | Change from previous day | 전일대비 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].flu_rt` | Change rate | 등락률 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `result_list[].high_pric` | High price | 고가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].low_pric` | Low price | 저가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].open_pric_pre` | Change from open price | 시가대비 등락률 |  | Unit: %, percentage formatted to 2 decimal places |
| `result_list[].acc_trde_qty` | Cumulative volume | 거래량 |  | Unit: 1 share |
| `result_list[].cntr_tm` | Execution time | 체결시간 |  | HH:mm |
| `result_list[].open_pric` | Open price | 시가 |  | Unit: USD, signed number formatted to 4 decimal places |

<a id="usa20921"></a>

## `usa20921` · `top_change_vs_open_etf()` — US Top Change vs Open (ETF)

미국주식 시가대비 등락률상위(ETF) · `POST /api/us/rkinfo`

```python
api.us.ranking.top_change_vs_open_etf()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stex_tp` | Exchange type | 거래소구분 |  |  | 0: all, 1: NYSE, 2: NASDAQ, 3: AMEX |
| `etf_cat1` | ETF category code 1 | ETF카테고리코드1 |  |  | ETF major category code (used for ETFs at the major classification level), see the cate1 attribute of usa10105 |
| `etf_cat2` | ETF category code 2 | ETF카테고리코드2 |  |  | ETF mid category code (used for ETFs at the mid classification level), see the cate2 attribute of usa10105 |
| `trde_qty_tp` | Volume type | 거래량조건 |  |  | 0: all, 10,15,20,30,50,100,300,500 (units of 10,000) or more (ex. 50: 500,000 or more) |
| `stk_cnd` | Stock condition | 종목조건 |  |  | 0: all, 1: margin 100%, 2: margin 50% |
| `pric_cnd` | Price condition | 가격조건 |  |  | 0: all, 1: under 5, 2: under 10, 3: 10 or more, 4: 10~20, 5: 20~50, 6: 50 or more, 7: 50~100, 8: under 100, 9: 100 or more, 10: 500 or more |
| `trde_prica_cnd` | Trading value condition | 거래대금조건 |  |  | 0: all, 1,3,5,10,30,50,100,300,500,1000,3000,5000 (USD, units of 10,000) or more (ex. 50: USD 500,000 or more) |
| `sort_tp` | Sort type | 정렬기준 |  |  | 1: rise rate, 2: fall rate |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].rank` | Rank | 순위 |  |   |
| `result_list[].stex_tp` | Exchange type | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | Stock code | 종목코드 |  |   |
| `result_list[].stk_nm` | Stock name | 종목명 |  |   |
| `result_list[].stk_enm` | Stock English name | 종목영문명 |  |   |
| `result_list[].cur_prc` | Current price | 현재가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 |  | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `result_list[].pred_pre` | Change from previous day | 전일대비 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].flu_rt` | Change rate | 등락률 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `result_list[].high_pric` | High price | 고가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].low_pric` | Low price | 저가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].open_pric_pre` | Change from open price | 시가대비 등락률 |  | Unit: %, percentage formatted to 2 decimal places |
| `result_list[].acc_trde_qty` | Cumulative volume | 거래량 |  | Unit: 1 share |
| `result_list[].cntr_tm` | Execution time | 체결시간 |  | HH:mm |
| `result_list[].open_pric` | Open price | 시가 |  | Unit: USD, signed number formatted to 4 decimal places |

<a id="usa20922"></a>

## `usa20922` · `top_change_vs_open_watchlist()` — US Top Change vs Open (Watchlist)

미국주식 시가대비 등락률상위(관심종목) · `POST /api/us/rkinfo`

```python
api.us.ranking.top_change_vs_open_watchlist()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stex_tp` | Exchange type | 거래소구분 |  |  | 0: all, 1: NYSE, 2: NASDAQ, 3: AMEX |
| `stk_cd` | Stock code | 관심종목코드 |  |  | [{'stex_tp':'exchange type','stk_cd':'stock code'},...] |
| `sort_tp` | Sort type | 정렬기준 |  |  | 1: rise rate, 2: fall rate |
| `stk_tp` | Stock type | 종목구분 |  |  | 0: all, 1: stocks, 2: ETF |
| `stk_cnd` | Stock condition | 종목조건 |  |  | 0: all, 1: margin 100%, 2: margin 50% |
| `pric_cnd` | Price condition | 가격조건 |  |  | 0: all, 1: under 5, 2: under 10, 3: 10 or more, 4: 10~20, 5: 20~50, 6: 50 or more, 7: 50~100, 8: under 100, 9: 100 or more, 10: 500 or more |
| `trde_prica_cnd` | Trading value condition | 거래대금조건 |  |  | 0: all, 1,3,5,10,30,50,100,300,500,1000,3000,5000 (USD, units of 10,000) or more (ex. 50: USD 500,000 or more) |
| `trde_qty_tp` | Volume type | 거래량조건 |  |  | 0: all, 10,15,20,30,50,100,300,500 (units of 10,000) or more (ex. 50: 500,000 or more) |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].rank` | Rank | 순위 |  |   |
| `result_list[].stex_tp` | Exchange type | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | Stock code | 종목코드 |  |   |
| `result_list[].stk_nm` | Stock name | 종목명 |  |   |
| `result_list[].stk_enm` | Stock English name | 종목영문명 |  |   |
| `result_list[].cur_prc` | Current price | 현재가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 |  | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `result_list[].pred_pre` | Change from previous day | 전일대비 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].flu_rt` | Change rate | 등락률 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `result_list[].low_pric` | Low price | 저가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].high_pric` | High price | 고가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].open_pric_pre` | Change from open price | 시가대비 |  | Unit: %, percentage formatted to 2 decimal places |
| `result_list[].acc_trde_qty` | Cumulative volume | 거래량 |  | Unit: 1 share |
| `result_list[].cntr_tm` | Execution time | 시간 |  | HH:mm |
| `result_list[].open_pric` | Open price | 시가 |  | Unit: USD, signed number formatted to 4 decimal places |

<a id="usa20940"></a>

## `usa20940` · `top_cumulative_change()` — US Top Cumulative Change (Stock/Sector)

미국주식 누적 등락률 상위(주식/업종) · `POST /api/us/rkinfo`

```python
api.us.ranking.top_cumulative_change()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stex_tp` | Exchange type | 거래소 구분 |  |  | 0: all, 1: NYSE, 2: AMEX, 3: NASDAQ |
| `inds_cd` | Sector code | 업종코드 |  |  | 000: all, see the usa10101 API, when stk_tp (stock type) is 1 |
| `stk_tp` | Stock type | 종목구분 |  |  | 0: all, 1: stocks |
| `sort_tp` | Sort type | 정렬기준구분 |  |  | 0: rise rate, 1: rise amount, 3: fall rate, 4: fall amount |
| `pric_cnd1` | Price condition 1 | 가격1 구분 |  |  |   |
| `pric_cnd2` | Price condition 2 | 가격2 구분 |  |  |   |
| `base_dt` | Base date | 기준일자 |  |  | YYYYMMDD |
| `stk_cnd` | Stock condition | 종목조건 |  |  | 0: all |
| `trde_qty_tp` | Volume type | 거래량조건 |  |  | 0: all, 10,15,20,30,50,100,300,500 (units of 10,000) or more (ex. 50: 500,000 or more) |
| `pric_cnd` | Price condition | 검색가격대 구분 |  |  | 0: all 1: under 5, 2: under 10, 3: 10 or more, 4: 10~20, 5: 20~50, 6: 50 or more, 7: 50~100, 8: under 100, 9: 100 or more, 10: 500 or more |
| `trde_prica_cnd` | Trading value condition | 거래대금조건 |  |  | 0: all, 1,3,5,10,30,50,100,300,500,1000,3000,5000 (USD, units of 10,000) or more (ex. 50: USD 500,000 or more) |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].rank` | Rank | 순위 |  |   |
| `result_list[].mgn_type` | Margin rate | 증거금률 |  |   |
| `result_list[].stex_tp` | Exchange type | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | Stock code | 종목코드 |  |   |
| `result_list[].stk_nm` | Stock name | 종목명 |  |   |
| `result_list[].stk_enm` | Stock English name | 종목영문명 |  |   |
| `result_list[].cur_prc` | Current price | 현재가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 |  | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `result_list[].pred_pre` | Change from previous day | 전일대비 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].flu_rt` | Change rate | 등락률 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `result_list[].acc_trde_qty` | Cumulative volume | 거래량 |  | Unit: 1 share |
| `result_list[].hgst_pric` | Highest price | 최고가 |  | Unit: USD, number formatted to 4 decimal places |
| `result_list[].stk_high_dt` | Stock high date | 종목최고일자 |  | YYYYMMDD |
| `result_list[].lwst_pric` | Lowest price | 최저가 |  | Unit: USD, number formatted to 4 decimal places |
| `result_list[].stk_low_dt` | Stock low date | 종목최저일자 |  | YYYYMMDD |
| `result_list[].acc_flu_rt` | Cumulative change rate | 누적등락률 |  | Unit: %, percentage formatted to 2 decimal places |
| `result_list[].acc_flu_amt` | Cumulative change amount | 누적등락폭 |  | Unit: USD, number formatted to 4 decimal places |

<a id="usa20941"></a>

## `usa20941` · `top_cumulative_change_etf()` — US Top Cumulative Change (ETF)

미국주식 누적 등락률 상위(ETF) · `POST /api/us/rkinfo`

```python
api.us.ranking.top_cumulative_change_etf()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stex_tp` | Exchange type | 거래소 구분 |  |  | 0: all, 1: NYSE, 2: AMEX, 3: NASDAQ |
| `etf_cat1` | ETF category code 1 | ETF카테고리코드1 |  |  | ETF major category code (used for ETFs at the major classification level), see the cate1 attribute of usa10105 |
| `etf_cat2` | ETF category code 2 | ETF카테고리코드2 |  |  | ETF mid category code (used for ETFs at the mid classification level), see the cate2 attribute of usa10105 |
| `sort_tp` | Sort type | 정렬기준구분 |  |  | 0: rise rate, 1: rise amount, 3: fall rate, 4: fall amount |
| `pric_cnd1` | Price condition 1 | 가격1 구분 |  |  |   |
| `pric_cnd2` | Price condition 2 | 가격2 구분 |  |  |   |
| `base_dt` | Base date | 기준일자 |  |  | YYYYMMDD |
| `stk_cnd` | Stock condition | 종목조건 |  |  | 0: all |
| `trde_qty_tp` | Volume type | 거래량조건 |  |  | 0: all, 10,15,20,30,50,100,300,500 (units of 10,000) or more (ex. 50: 500,000 or more) |
| `pric_cnd` | Price condition | 검색가격대 구분 |  |  | 0: all 1: under 5, 2: under 10, 3: 10 or more, 4: 10~20, 5: 20~50, 6: 50 or more, 7: 50~100, 8: under 100, 9: 100 or more, 10: 500 or more |
| `trde_prica_cnd` | Trading value condition | 거래대금조건 |  |  | 0: all, 1,3,5,10,30,50,100,300,500,1000,3000,5000 (USD, units of 10,000) or more (ex. 50: USD 500,000 or more) |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].rank` | Rank | 순위 |  |   |
| `result_list[].mgn_type` | Margin rate | 증거금률 |  |   |
| `result_list[].stex_tp` | Exchange type | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | Stock code | 종목코드 |  |   |
| `result_list[].stk_nm` | Stock name | 종목명 |  |   |
| `result_list[].stk_enm` | Stock English name | 종목영문명 |  |   |
| `result_list[].cur_prc` | Current price | 현재가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 |  | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `result_list[].pred_pre` | Change from previous day | 전일대비 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].flu_rt` | Change rate | 등락률 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `result_list[].acc_trde_qty` | Cumulative volume | 거래량 |  | Unit: 1 share |
| `result_list[].hgst_pric` | Highest price | 최고가 |  | Unit: USD, number formatted to 4 decimal places |
| `result_list[].stk_high_dt` | Stock high date | 종목최고일자 |  | YYYYMMDD |
| `result_list[].lwst_pric` | Lowest price | 최저가 |  | Unit: USD, number formatted to 4 decimal places |
| `result_list[].stk_low_dt` | Stock low date | 종목최저일자 |  | YYYYMMDD |
| `result_list[].acc_flu_rt` | Cumulative change rate | 누적등락률 |  | Unit: %, percentage formatted to 2 decimal places |
| `result_list[].acc_flu_amt` | Cumulative change amount | 누적등락폭 |  | Unit: USD, number formatted to 4 decimal places |

<a id="usa20960"></a>

## `usa20960` · `top_prev_day_trading()` — US Top Previous-Day Trading (Stock/Sector)

미국주식 전일 거래상위(주식/업종) · `POST /api/us/rkinfo`

```python
api.us.ranking.top_prev_day_trading()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stex_tp` | Exchange type | 거래소 구분 |  |  | 0: all, 1: NYSE, 2: AMEX, 3: NASDAQ |
| `inds_cd` | Sector code | 업종코드 |  |  | 000: all, see the usa10101 API, when stk_tp (stock type) is 1 |
| `stk_tp` | Stock type | 종목 구분 |  |  | 0: all, 1: stocks |
| `qry_tp` | Query type | 정렬기준구분 |  |  | 0: top previous-day volume, 1: top previous-day trading value |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].rank` | Rank | 순위 |  |   |
| `result_list[].stex_tp` | Exchange type | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | Stock code | 종목코드 |  |   |
| `result_list[].stk_nm` | Stock name | 종목명 |  |   |
| `result_list[].stk_enm` | Stock English name | 종목영문명 |  |   |
| `result_list[].cur_prc` | Current price | 현재가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 |  | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `result_list[].pred_pre` | Change from previous day | 전일대비 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].pred_rt` | Ratio vs previous day | 전일비 |  | Unit: %, percentage formatted to 2 decimal places |
| `result_list[].acc_trde_qty` | Cumulative volume | 당일거래량 |  | Unit: 1 share |

<a id="usa20961"></a>

## `usa20961` · `top_prev_day_trading_etf()` — US Top Previous-Day Trading (ETF)

미국주식 전일 거래상위(ETF) · `POST /api/us/rkinfo`

```python
api.us.ranking.top_prev_day_trading_etf()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stex_tp` | Exchange type | 거래소 구분 |  |  | 0: all, 1: NYSE, 2: AMEX, 3: NASDAQ |
| `etf_cat1` | ETF category code 1 | ETF카테고리코드1 |  |  | ETF major category code (used for ETFs at the major classification level), see the cate1 attribute of usa10105 |
| `etf_cat2` | ETF category code 2 | ETF카테고리코드2 |  |  | ETF mid category code (used for ETFs at the mid classification level), see the cate2 attribute of usa10105 |
| `qry_tp` | Query type | 정렬기준구분 |  |  | 0: top previous-day volume, 1: top previous-day trading value |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].rank` | Rank | 순위 |  |   |
| `result_list[].stex_tp` | Exchange type | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | Stock code | 종목코드 |  |   |
| `result_list[].stk_nm` | Stock name | 종목명 |  |   |
| `result_list[].stk_enm` | Stock English name | 종목영문명 |  |   |
| `result_list[].cur_prc` | Current price | 현재가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 |  | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `result_list[].pred_pre` | Change from previous day | 전일대비 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].pred_rt` | Ratio vs previous day | 전일비 |  | Unit: %, percentage formatted to 2 decimal places |
| `result_list[].acc_trde_qty` | Cumulative volume | 당일거래량 |  | Unit: 1 share |

<a id="usa24110"></a>

## `usa24110` · `change_vs_high_low()` — US Rise/Fall vs High/Low (Stock/Sector)

미국주식 최고최저가대비 상승하락(주식/업종) · `POST /api/us/rkinfo`

```python
api.us.ranking.change_vs_high_low()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stex_tp` | Exchange type | 거래소 구분 |  |  | 0: all, 1: NYSE, 2: AMEX, 3: NASDAQ |
| `inds_cd` | Sector code | 업종코드 |  |  | 000: all, see the usa10101 API, when stk_tp (stock type) is 1 |
| `stk_tp` | Stock type | 종목 구분 |  |  | 0: all, 1: stocks |
| `sort_tp` | Sort type | 정렬기준구분 |  |  | 0: rise from low price, 1: fall from high price |
| `dt_tp` | Date type | 기간구분 |  |  | 0: year-to-date, 1: 52 weeks |
| `stk_cnd` | Stock condition | 종목조건 |  |  | 0: all, 1: margin 100%, 2: margin 50% |
| `trde_qty_tp` | Volume type | 거래량조건 |  |  | 0: all, 10,15,20,30,50,100,300,500 (units of 10,000) or more (ex. 50: 500,000 or more) |
| `pric_cnd` | Price condition | 가격조건 |  |  | 0: all 1: under 5, 2: under 10, 3: 10 or more, 4: 10~20, 5: 20~50, 6: 50 or more, 7: 50~100, 8: under 100, 9: 100 or more, 10: 500 or more |
| `trde_prica_cnd` | Trading value condition | 거래대금조건 |  |  | 0: all, 1,3,5,10,30,50,100,300,500,1000,3000,5000 (USD, units of 10,000) or more (ex. 50: USD 500,000 or more) |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].rank` | Rank | 순위 |  |   |
| `result_list[].mgn_type` | Margin rate | 증거금률 |  |   |
| `result_list[].stex_tp` | Exchange type | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | Stock code | 종목코드 |  |   |
| `result_list[].stk_nm` | Stock name | 종목명 |  |   |
| `result_list[].stk_enm` | Stock English name | 종목영문명 |  |   |
| `result_list[].cur_prc` | Current price | 현재가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 |  | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `result_list[].pred_pre` | Change from previous day | 전일대비 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].flu_rt` | Change rate | 등락률 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `result_list[].oyr_hgst` | Year high price | 연중최고가 |  | Unit: USD, number formatted to 4 decimal places |
| `result_list[].oyr_lwst` | Year low price | 연중최저가 |  | Unit: USD, number formatted to 4 decimal places |
| `result_list[].52wk_hgst_pric` | 52-week high price | 52주 최고가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].52wk_lwst_pric` | 52-week low price | 52주 최저가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].hl_pre_sig` | Change sign vs low/high price | 최저가/최고가 대비기호 |  | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `result_list[].hl_pre` | Change vs low/high price | 최저가/최고가대비 |  |   |
| `result_list[].pre_flu_rt` | Change rate | 대비등락율 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `result_list[].base_dt` | Base date | 최고/최저일시 |  | YYYYMMDD |
| `result_list[].acc_trde_qty` | Cumulative volume | 누적거래량 |  |   |

<a id="usa24111"></a>

## `usa24111` · `change_vs_high_low_etf()` — US Rise/Fall vs High/Low (ETF)

미국주식 최고최저가대비 상승하락(ETF) · `POST /api/us/rkinfo`

```python
api.us.ranking.change_vs_high_low_etf()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stex_tp` | Exchange type | 거래소 구분 |  |  | 0: all, 1: NYSE, 2: AMEX, 3: NASDAQ |
| `etf_cat1` | ETF category code 1 | ETF카테고리코드1 |  |  | ETF major category code (used for ETFs at the major classification level), see the cate1 attribute of usa10105 |
| `etf_cat2` | ETF category code 2 | ETF카테고리코드2 |  |  | ETF mid category code (used for ETFs at the mid classification level), see the cate2 attribute of usa10105 |
| `sort_tp` | Sort type | 정렬기준구분 |  |  | 0: rise from low price, 1: fall from high price |
| `dt_tp` | Date type | 기간구분 |  |  | 0: year-to-date, 1: 52 weeks |
| `stk_cnd` | Stock condition | 종목조건 |  |  | 0: all, 1: margin 100%, 2: margin 50% |
| `trde_qty_tp` | Volume type | 거래량조건 |  |  | 0: all, 10,15,20,30,50,100,300,500 (units of 10,000) or more (ex. 50: 500,000 or more) |
| `pric_cnd` | Price condition | 가격조건 |  |  | 0: all 1: under 5, 2: under 10, 3: 10 or more, 4: 10~20, 5: 20~50, 6: 50 or more, 7: 50~100, 8: under 100, 9: 100 or more, 10: 500 or more |
| `trde_prica_cnd` | Trading value condition | 거래대금조건 |  |  | 0: all, 1,3,5,10,30,50,100,300,500,1000,3000,5000 (USD, units of 10,000) or more (ex. 50: USD 500,000 or more) |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].rank` | Rank | 순위 |  |   |
| `result_list[].mgn_type` | Margin rate | 증거금률 |  |   |
| `result_list[].stex_tp` | Exchange type | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | Stock code | 종목코드 |  |   |
| `result_list[].stk_nm` | Stock name | 종목명 |  |   |
| `result_list[].stk_enm` | Stock English name | 종목영문명 |  |   |
| `result_list[].cur_prc` | Current price | 현재가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 |  | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `result_list[].pred_pre` | Change from previous day | 전일대비 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].flu_rt` | Change rate | 등락률 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `result_list[].oyr_hgst` | Year high price | 연중최고가 |  | Unit: USD, number formatted to 4 decimal places |
| `result_list[].oyr_lwst` | Year low price | 연중최저가 |  | Unit: USD, number formatted to 4 decimal places |
| `result_list[].52wk_hgst_pric` | 52-week high price | 52주 최고가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].52wk_lwst_pric` | 52-week low price | 52주 최저가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].hl_pre_sig` | Change sign vs low/high price | 최저가/최고가 대비기호 |  | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `result_list[].hl_pre` | Change vs low/high price | 최저가/최고가대비 |  |   |
| `result_list[].pre_flu_rt` | Change rate | 대비등락율 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `result_list[].base_dt` | Base date | 최고/최저일시 |  | YYYYMMDD |
| `result_list[].acc_trde_qty` | Cumulative volume | 누적거래량 |  |   |

<a id="usa24120"></a>

## `usa24120` · `rise_fall_on_date()` — US Rise/Fall on a Date (Stock/Sector)

미국주식 특정일자 상승/하락 (주식/업종) · `POST /api/us/rkinfo`

```python
api.us.ranking.rise_fall_on_date()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stex_tp` | Exchange type | 거래소구분 |  |  | 0: all, 1: NYSE, 2: AMEX, 3: NASDAQ |
| `inds_cd` | Sector code | 업종코드 |  |  | 000: all, see the usa10101 API, when stk_tp (stock type) is 1 |
| `stk_tp` | Stock type | 종목구분 |  |  | 0: all, 1: stocks |
| `stk_cnd` | Stock condition | 종목조건 |  |  | 0: all, 1: margin 100%, 2: margin 50% |
| `pric_cnd` | Price condition | 가격조건 |  |  | 0: all, 1: under 5, 2: under 10, 3: 10 or more, 4: 10~20, 5: 20~50, 6: 50 or more, 7: 50~100, 8: under 100, 9: 100 or more, 10: 500 or more |
| `trde_qty_tp` | Volume type | 거래량조건 |  |  | 0: all, 10,15,20,30,50,100,300,500 (units of 10,000) or more (ex. 50: 500,000 or more) |
| `trde_prica_cnd` | Trading value condition | 거래대금조건 |  |  | 0: all, 1,3,5,10,30,50,100,300,500,1000,3000,5000 (USD, units of 10,000) or more (ex. 50: USD 500,000 or more) |
| `base_dt` | Base date | 기간 |  |  | YYYYMMDD |
| `sort_tp` | Sort type | 정렬기준 구분 |  |  | 0: rise, 2: fall |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].rank` | Rank | 순위 |  |   |
| `result_list[].stex_tp` | Exchange type | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | Stock code | 종목코드 |  |   |
| `result_list[].stk_nm` | Stock name | 종목명 |  |   |
| `result_list[].stk_enm` | Stock English name | 종목영문명 |  |   |
| `result_list[].base_dt` | Base date | 기준일자 |  | YYYYMMDD |
| `result_list[].cur_prc` | Current price | 현재가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 |  | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `result_list[].pred_pre` | Change from previous day | 전일대비 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].acc_trde_qty` | Cumulative volume | 거래량 |  | Unit: 1 share |
| `result_list[].trde_prica` | Trading value | 누적거래대금 |  |   |
| `result_list[].open_pric` | Open price | 시가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].high_pric` | High price | 고가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].low_pric` | Low price | 저가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].flu_rt` | Change rate | 등락률 |  | Unit: %, percentage formatted to 5 decimal places |

<a id="usa24121"></a>

## `usa24121` · `rise_fall_on_date_etf()` — US Rise/Fall on a Date (ETF)

미국주식 특정일자 상승/하락(ETF) · `POST /api/us/rkinfo`

```python
api.us.ranking.rise_fall_on_date_etf()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stex_tp` | Exchange type | 거래소구분 |  |  | 0: all, 1: NYSE, 2: AMEX, 3: NASDAQ |
| `etf_cat1` | ETF category code 1 | ETF카테고리코드1 |  |  | ETF major category code (used for ETFs at the major classification level), see the cate1 attribute of usa10105 |
| `etf_cat2` | ETF category code 2 | ETF카테고리코드2 |  |  | ETF mid category code (used for ETFs at the mid classification level), see the cate2 attribute of usa10105 |
| `stk_cnd` | Stock condition | 종목조건 |  |  | 0: all, 1: margin 100%, 2: margin 50% |
| `pric_cnd` | Price condition | 가격조건 |  |  | 0: all, 1: under 5, 2: under 10, 3: 10 or more, 4: 10~20, 5: 20~50, 6: 50 or more, 7: 50~100, 8: under 100, 9: 100 or more, 10: 500 or more |
| `trde_qty_tp` | Volume type | 거래량조건 |  |  | 0: all, 10,15,20,30,50,100,300,500 (units of 10,000) or more (ex. 50: 500,000 or more) |
| `trde_prica_cnd` | Trading value condition | 거래대금조건 |  |  | 0: all, 1,3,5,10,30,50,100,300,500,1000,3000,5000 (USD, units of 10,000) or more (ex. 50: USD 500,000 or more) |
| `base_dt` | Base date | 기간 |  |  | YYYYMMDD |
| `sort_tp` | Sort type | 정렬기준 구분 |  |  | 0: rise, 2: fall |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].rank` | Rank | 순위 |  |   |
| `result_list[].stex_tp` | Exchange type | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | Stock code | 종목코드 |  |   |
| `result_list[].stk_nm` | Stock name | 종목명 |  |   |
| `result_list[].stk_enm` | Stock English name | 종목영문명 |  |   |
| `result_list[].base_dt` | Base date | 기준일자 |  | YYYYMMDD |
| `result_list[].cur_prc` | Current price | 현재가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 |  | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `result_list[].pred_pre` | Change from previous day | 전일대비 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].acc_trde_qty` | Cumulative volume | 거래량 |  | Unit: 1 share |
| `result_list[].trde_prica` | Trading value | 누적거래대금 |  |   |
| `result_list[].open_pric` | Open price | 시가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].high_pric` | High price | 고가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].low_pric` | Low price | 저가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].flu_rt` | Change rate | 등락률 |  | Unit: %, percentage formatted to 5 decimal places |

<a id="usa24150"></a>

## `usa24150` · `top_turnover()` — US Top Turnover (Stock/Sector)

미국주식 회전율 상위(주식/업종) · `POST /api/us/rkinfo`

```python
api.us.ranking.top_turnover()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stex_tp` | Exchange type | 거래소구분 |  |  | 0: all, 1: NYSE, 2: NASDAQ, 3: AMEX |
| `inds_cd` | Sector code | 업종코드 |  |  | 000: all, see the usa10101 API, when stk_tp (stock type) is 1 |
| `trde_qty_tp` | Volume type | 거래량조건 |  |  | 0: all, 10,15,20,30,50,100,300,500 (units of 10,000) or more (ex. 50: 500,000 or more) |
| `stk_tp` | Stock type | 종목구분 |  |  | 0: all, 1: stocks |
| `stk_cnd` | Stock condition | 종목조건 |  |  | 0: all, 1: margin 100%, 2: margin 50% |
| `pric_cnd` | Price condition | 가격조건 |  |  | 0: all, 1: under 5, 2: under 10, 3: 10 or more, 4: 10~20, 5: 20~50, 6: 50 or more, 7: 50~100, 8: under 100, 9: 100 or more, 10: 500 or more |
| `trde_prica_cnd` | Trading value condition | 거래대금조건 |  |  | 0: all, 1,3,5,10,30,50,100,300,500,1000,3000,5000 (USD, units of 10,000) or more (ex. 50: USD 500,000 or more) |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].rank` | Rank | 순위 |  |   |
| `result_list[].mgn_type` | Margin rate | 증거금률 |  |   |
| `result_list[].stex_tp` | Exchange type | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | Stock code | 종목코드 |  |   |
| `result_list[].stk_nm` | Stock name | 종목명 |  |   |
| `result_list[].stk_enm` | Stock English name | 종목영문명 |  |   |
| `result_list[].cur_prc` | Current price | 현재가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 |  | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `result_list[].pred_pre` | Change from previous day | 전일대비 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].flu_rt` | Change rate | 등락률 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `result_list[].trde_tern_rt` | Trading turnover rate | 거래회전율 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `result_list[].2d_avg_tern_rt` | 2-day average turnover rate | 2일 평균 회전율 |  | Unit: %, percentage formatted to 2 decimal places |
| `result_list[].10d_avg_tern_rt` | 10-day average turnover rate | 10일 평균 회전율 |  | Unit: %, percentage formatted to 2 decimal places |
| `result_list[].20d_avg_tern_rt` | 20-day average turnover rate | 20일 평균 회전율 |  | Unit: %, percentage formatted to 2 decimal places |

<a id="usa24151"></a>

## `usa24151` · `top_turnover_etf()` — US Top Turnover (ETF)

미국주식 회전율 상위(ETF) · `POST /api/us/rkinfo`

```python
api.us.ranking.top_turnover_etf()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stex_tp` | Exchange type | 거래소구분 |  |  | 0: all, 1: NYSE, 2: NASDAQ, 3: AMEX |
| `etf_cat1` | ETF category code 1 | ETF카테고리코드1 |  |  | ETF major category code (used for ETFs at the major classification level), see the cate1 attribute of usa10105 |
| `etf_cat2` | ETF category code 2 | ETF카테고리코드2 |  |  | ETF mid category code (used for ETFs at the mid classification level), see the cate2 attribute of usa10105 |
| `trde_qty_tp` | Volume type | 거래량조건 |  |  | 0: all, 10,15,20,30,50,100,300,500 (units of 10,000) or more (ex. 50: 500,000 or more) |
| `stk_cnd` | Stock condition | 종목조건 |  |  | 0: all, 1: margin 100%, 2: margin 50% |
| `pric_cnd` | Price condition | 가격조건 |  |  | 0: all, 1: under 5, 2: under 10, 3: 10 or more, 4: 10~20, 5: 20~50, 6: 50 or more, 7: 50~100, 8: under 100, 9: 100 or more, 10: 500 or more |
| `trde_prica_cnd` | Trading value condition | 거래대금조건 |  |  | 0: all, 1,3,5,10,30,50,100,300,500,1000,3000,5000 (USD, units of 10,000) or more (ex. 50: USD 500,000 or more) |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].rank` | Rank | 순위 |  |   |
| `result_list[].mgn_type` | Margin rate | 증거금률 |  |   |
| `result_list[].stex_tp` | Exchange type | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | Stock code | 종목코드 |  |   |
| `result_list[].stk_nm` | Stock name | 종목명 |  |   |
| `result_list[].stk_enm` | Stock English name | 종목영문명 |  |   |
| `result_list[].cur_prc` | Current price | 현재가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 |  | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `result_list[].pred_pre` | Change from previous day | 전일대비 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].flu_rt` | Change rate | 등락률 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `result_list[].trde_tern_rt` | Trading turnover rate | 거래회전율 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `result_list[].2d_avg_tern_rt` | 2-day average turnover rate | 2일 평균 회전율 |  | Unit: %, percentage formatted to 2 decimal places |
| `result_list[].10d_avg_tern_rt` | 10-day average turnover rate | 10일 평균 회전율 |  | Unit: %, percentage formatted to 2 decimal places |
| `result_list[].20d_avg_tern_rt` | 20-day average turnover rate | 20일 평균 회전율 |  | Unit: %, percentage formatted to 2 decimal places |

<a id="usa24160"></a>

## `usa24160` · `consecutive_rise_fall()` — US Consecutive Rise/Fall (Stock/Sector)

미국주식 연속상승/하락 순위(주식/업종) · `POST /api/us/rkinfo`

```python
api.us.ranking.consecutive_rise_fall()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stex_tp` | Exchange type | 거래소구분 |  |  | 0: all, 1: NYSE, 2: AMEX, 3: NASDAQ |
| `inds_cd` | Sector code | 업종코드 |  |  | 000: all, see the usa10101 API, when stk_tp (stock type) is 1 |
| `stk_tp` | Stock type | 종목구분 |  |  | 0: all, 1: stocks |
| `trde_qty_tp` | Volume type | 거래량조건 |  |  | 0: all, 10,15,20,30,50,100,300,500 (units of 10,000) or more (ex. 50: 500,000 or more) |
| `stk_cnd` | Stock condition | 종목조건 |  |  | 0: all, 1: margin 100%, 2: margin 50% |
| `pric_cnd` | Price condition | 가격조건 |  |  | 0: all, 1: under 5, 2: under 10, 3: 10 or more, 4: 10~20, 5: 20~50, 6: 50 or more, 7: 50~100, 8: under 100, 9: 100 or more, 10: 500 or more |
| `trde_prica_cnd` | Trading value condition | 거래대금조건 |  |  | 0: all, 1,3,5,10,30,50,100,300,500,1000,3000,5000 (USD, units of 10,000) or more (ex. 50: USD 500,000 or more) |
| `sort_tp` | Sort type | 정렬기준 |  |  | 0: consecutive-day rise, 1: consecutive-day unchanged, 2: consecutive-day fall, 3: rise vs base date, 4: unchanged vs base date, 5: fall vs base date |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].rank` | Rank | 순위 |  |   |
| `result_list[].mgn_type` | Margin rate | 증거금률 |  |   |
| `result_list[].stex_tp` | Exchange type | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | Stock code | 종목코드 |  |   |
| `result_list[].stk_nm` | Stock name | 종목명 |  |   |
| `result_list[].stk_enm` | Stock English name | 종목영문명 |  |   |
| `result_list[].cur_prc` | Current price | 현재가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 |  | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `result_list[].pred_pre` | Change from previous day | 전일대비 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].flu_rt` | Change rate | 등락률 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `result_list[].acc_trde_qty` | Cumulative volume | 누적거래량 |  |   |
| `result_list[].base_close_pric` | Base close price | 기준일종가 |  | Unit: USD, number formatted to 4 decimal places |
| `result_list[].base_pre_rt` | Change ratio vs base date | 기준일대비율 |  | Unit: %, percentage formatted to 2 decimal places |
| `result_list[].conti_dt` | Consecutive days | 연속일수 |  |   |

<a id="usa24161"></a>

## `usa24161` · `consecutive_rise_fall_etf()` — US Consecutive Rise/Fall (ETF)

미국주식 연속상승/하락 순위(ETF) · `POST /api/us/rkinfo`

```python
api.us.ranking.consecutive_rise_fall_etf()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stex_tp` | Exchange type | 거래소구분 |  |  | 0: all, 1: NYSE, 2: AMEX, 3: NASDAQ |
| `etf_cat1` | ETF category code 1 | ETF카테고리코드1 |  |  | ETF major category code (used for ETFs at the major classification level), see the cate1 attribute of usa10105 |
| `etf_cat2` | ETF category code 2 | ETF카테고리코드2 |  |  | ETF mid category code (used for ETFs at the mid classification level), see the cate2 attribute of usa10105 |
| `trde_qty_tp` | Volume type | 거래량조건 |  |  | 0: all, 10,15,20,30,50,100,300,500 (units of 10,000) or more (ex. 50: 500,000 or more) |
| `stk_cnd` | Stock condition | 종목조건 |  |  | 0: all, 1: margin 100%, 2: margin 50% |
| `pric_cnd` | Price condition | 가격조건 |  |  | 0: all, 1: under 5, 2: under 10, 3: 10 or more, 4: 10~20, 5: 20~50, 6: 50 or more, 7: 50~100, 8: under 100, 9: 100 or more, 10: 500 or more |
| `trde_prica_cnd` | Trading value condition | 거래대금조건 |  |  | 0: all, 1,3,5,10,30,50,100,300,500,1000,3000,5000 (USD, units of 10,000) or more (ex. 50: USD 500,000 or more) |
| `sort_tp` | Sort type | 정렬기준 |  |  | 0: consecutive-day rise, 1: consecutive-day unchanged, 2: consecutive-day fall, 3: rise vs base date, 4: unchanged vs base date, 5: fall vs base date |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].rank` | Rank | 순위 |  |   |
| `result_list[].mgn_type` | Margin rate | 증거금률 |  |   |
| `result_list[].stex_tp` | Exchange type | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | Stock code | 종목코드 |  |   |
| `result_list[].stk_nm` | Stock name | 종목명 |  |   |
| `result_list[].stk_enm` | Stock English name | 종목영문명 |  |   |
| `result_list[].cur_prc` | Current price | 현재가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 |  | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `result_list[].pred_pre` | Change from previous day | 전일대비 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].flu_rt` | Change rate | 등락률 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `result_list[].acc_trde_qty` | Cumulative volume | 누적거래량 |  |   |
| `result_list[].base_close_pric` | Base close price | 기준일종가 |  | Unit: USD, number formatted to 4 decimal places |
| `result_list[].base_pre_rt` | Change ratio vs base date | 기준일대비율 |  | Unit: %, percentage formatted to 2 decimal places |
| `result_list[].conti_dt` | Consecutive days | 연속일수 |  |   |

<a id="usa24162"></a>

## `usa24162` · `consecutive_rise_fall_watchlist()` — US Consecutive Rise/Fall (Watchlist)

미국주식 연속상승/하락 순위(관심종목) · `POST /api/us/rkinfo`

```python
api.us.ranking.consecutive_rise_fall_watchlist()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stex_tp` | Exchange type | 거래소구분 |  |  | 0: all, 1: NYSE, 2: AMEX, 3: NASDAQ |
| `stk_cd` | Stock code | 관심종목 |  |  | [{'stex_tp':'exchange type','stk_cd':'stock code'},...] |
| `trde_qty_tp` | Volume type | 거래량조건 |  |  | 0: all, 10,15,20,30,50,100,300,500 (units of 10,000) or more (ex. 50: 500,000 or more) |
| `stk_cnd` | Stock condition | 종목조건 |  |  | 0: all, 1: margin 100%, 2: margin 50% |
| `pric_cnd` | Price condition | 가격조건 |  |  | 0: all, 1: under 5, 2: under 10, 3: 10 or more, 4: 10~20, 5: 20~50, 6: 50 or more, 7: 50~100, 8: under 100, 9: 100 or more, 10: 500 or more |
| `trde_prica_cnd` | Trading value condition | 거래대금조건 |  |  | 0: all, 1,3,5,10,30,50,100,300,500,1000,3000,5000 (USD, units of 10,000) or more (ex. 50: USD 500,000 or more) |
| `sort_tp` | Sort type | 정렬기준 |  |  | 0: consecutive-day rise, 1: consecutive-day unchanged, 2: consecutive-day fall, 3: rise vs base date, 4: unchanged vs base date, 5: fall vs base date |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].rank` | Rank | 순위 |  |   |
| `result_list[].mgn_type` | Margin rate | 증거금률 |  |   |
| `result_list[].stex_tp` | Exchange type | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | Stock code | 종목코드 |  |   |
| `result_list[].stk_nm` | Stock name | 종목명 |  |   |
| `result_list[].stk_enm` | Stock English name | 종목영문명 |  |   |
| `result_list[].cur_prc` | Current price | 현재가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 |  | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `result_list[].pred_pre` | Change from previous day | 전일대비 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].flu_rt` | Change rate | 등락률 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `result_list[].acc_trde_qty` | Cumulative volume | 누적거래량 |  |   |
| `result_list[].base_close_pric` | Base close price | 기준일종가 |  | Unit: USD, number formatted to 4 decimal places |
| `result_list[].base_pre_rt` | Change ratio vs base date | 기준일대비율 |  | Unit: %, percentage formatted to 2 decimal places |
| `result_list[].conti_dt` | Consecutive days | 연속일수 |  |   |

<a id="usa24200"></a>

## `usa24200` · `top_order_book_remaining()` — US Top Order Book Remaining (Stock/Sector)

미국주식 호가잔량상위(주식/업종) · `POST /api/us/rkinfo`

```python
api.us.ranking.top_order_book_remaining()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stex_tp` | Exchange type | 거래소구분 |  |  | 0: all, 1: NYSE, 2: NASDAQ, 3: AMEX |
| `inds_cd` | Sector code | 업종코드 |  |  | 000: all, see the usa10101 API, when stk_tp (stock type) is 1 |
| `stk_tp` | Stock type | 종목구분 |  |  | 0: all, 1: stocks |
| `sort_tp` | Sort type | 정렬기준 |  |  | 1: by net buy remaining quantity, 2: by net sell remaining quantity, 3: by net buy ratio, 4: by net sell ratio |
| `stk_cnd` | Stock condition | 종목조건 |  |  | 0: all, 1: margin 100%, 2: margin 50% |
| `trde_qty_tp` | Volume type | 거래량조건 |  |  | 0: all, 10,15,20,30,50,100,300,500 (units of 10,000) or more (ex. 50: 500,000 or more) |
| `pric_cnd` | Price condition | 가격조건 |  |  | 0: all, 1: under 5, 2: under 10, 3: 10 or more, 4: 10~20, 5: 20~50, 6: 50 or more, 7: 50~100, 8: under 100, 9: 100 or more, 10: 500 or more |
| `trde_prica_cnd` | Trading value condition | 거래대금조건 |  |  | 0: all, 1,3,5,10,30,50,100,300,500,1000,3000,5000 (USD, units of 10,000) or more (ex. 50: USD 500,000 or more) |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].rank` | Rank | 순위 |  |   |
| `result_list[].mgn_type` | Margin rate | 증거금률 |  |   |
| `result_list[].stex_tp` | Exchange type | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | Stock code | 종목코드 |  |   |
| `result_list[].stk_nm` | Stock name | 종목명 |  |   |
| `result_list[].stk_enm` | Stock English name | 종목영문명 |  |   |
| `result_list[].cur_prc` | Current price | 현재가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 |  | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `result_list[].pred_pre` | Change from previous day | 전일대비 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].acc_trde_qty` | Cumulative volume | 거래량 |  | Unit: 1 share |
| `result_list[].tot_sel_req` | Total ask remaining quantity | 매도호가총잔량 |  | Unit: 1 share |
| `result_list[].tot_buy_req` | Total bid remaining quantity | 매수호가총잔량 |  | Unit: 1 share |
| `result_list[].buy_req` | Bid remaining quantity | 순매수잔량 |  | When searching by net buy remaining quantity/buy ratio |
| `result_list[].buy_rt` | Buy ratio | 매수비율 |  | Provided multiplied by 100 with the decimal point removed, e.g. "2658" means 26.58. |
| `result_list[].sel_req` | Sell remaining quantity | 순매도잔량 |  | When searching by net sell remaining quantity/sell ratio |
| `result_list[].sel_rt` | Sell ratio | 매도비율 |  | Provided multiplied by 100 with the decimal point removed, e.g. "2658" means 26.58. |
| `result_list[].cntr_tm` | Execution time | 시간 |  | HH:mm |

<a id="usa24201"></a>

## `usa24201` · `top_order_book_remaining_etf()` — US Top Order Book Remaining (ETF)

미국주식 호가잔량상위(ETF) · `POST /api/us/rkinfo`

```python
api.us.ranking.top_order_book_remaining_etf()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stex_tp` | Exchange type | 거래소구분 |  |  | 0: all, 1: NYSE, 2: NASDAQ, 3: AMEX |
| `etf_cat1` | ETF category code 1 | ETF카테고리코드1 |  |  | ETF major category code (used for ETFs at the major classification level), see the cate1 attribute of usa10105 |
| `etf_cat2` | ETF category code 2 | ETF카테고리코드2 |  |  | ETF mid category code (used for ETFs at the mid classification level), see the cate2 attribute of usa10105 |
| `sort_tp` | Sort type | 정렬기준 |  |  | 1: by net buy remaining quantity, 2: by net sell remaining quantity, 3: by net buy ratio, 4: by net sell ratio |
| `stk_cnd` | Stock condition | 종목조건 |  |  | 0: all, 1: margin 100%, 2: margin 50% |
| `trde_qty_tp` | Volume type | 거래량조건 |  |  | 0: all, 10,15,20,30,50,100,300,500 (units of 10,000) or more (ex. 50: 500,000 or more) |
| `pric_cnd` | Price condition | 가격조건 |  |  | 0: all, 1: under 5, 2: under 10, 3: 10 or more, 4: 10~20, 5: 20~50, 6: 50 or more, 7: 50~100, 8: under 100, 9: 100 or more, 10: 500 or more |
| `trde_prica_cnd` | Trading value condition | 거래대금조건 |  |  | 0: all, 1,3,5,10,30,50,100,300,500,1000,3000,5000 (USD, units of 10,000) or more (ex. 50: USD 500,000 or more) |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].rank` | Rank | 순위 |  |   |
| `result_list[].mgn_type` | Margin rate | 증거금률 |  |   |
| `result_list[].stex_tp` | Exchange type | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | Stock code | 종목코드 |  |   |
| `result_list[].stk_nm` | Stock name | 종목명 |  |   |
| `result_list[].stk_enm` | Stock English name | 종목영문명 |  |   |
| `result_list[].cur_prc` | Current price | 현재가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 |  | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `result_list[].pred_pre` | Change from previous day | 전일대비 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].acc_trde_qty` | Cumulative volume | 거래량 |  | Unit: 1 share |
| `result_list[].tot_sel_req` | Total ask remaining quantity | 매도호가총잔량 |  | Unit: 1 share |
| `result_list[].tot_buy_req` | Total bid remaining quantity | 매수호가총잔량 |  | Unit: 1 share |
| `result_list[].buy_req` | Bid remaining quantity | 순매수잔량 |  | When searching by net buy remaining quantity/buy ratio |
| `result_list[].buy_rt` | Buy ratio | 매수비율 |  | Provided multiplied by 100 with the decimal point removed, e.g. "2658" means 26.58. |
| `result_list[].sel_req` | Sell remaining quantity | 순매도잔량 |  | When searching by net sell remaining quantity/sell ratio |
| `result_list[].sel_rt` | Sell ratio | 매도비율 |  | Provided multiplied by 100 with the decimal point removed, e.g. "2658" means 26.58. |
| `result_list[].cntr_tm` | Execution time | 시간 |  | HH:mm |

<a id="usa24290"></a>

## `usa24290` · `top_day_session_disparity()` — US Top Day-Session Disparity (Stock/Sector)

미국주식 주간거래 괴리율 상위(주식/업종) · `POST /api/us/rkinfo`

```python
api.us.ranking.top_day_session_disparity()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stex_tp` | Exchange type | 거래소구분 |  |  | 0: all, 1: NYSE, 2: AMEX, 3: NASDAQ |
| `inds_cd` | Sector code | 업종코드 |  |  | 000: all, see the usa10101 API, when stk_tp (stock type) is 1 |
| `inds_cls_tp` | Overseas sector classification type | 해외주식업종분류구분 |  |  | When stk_tp (stock type) is 0, 0: all,1: Dow 30,2: NASDAQ 100,3: S&P500 |
| `stk_tp` | Stock type | 종목구분 |  |  | 0: all, 1: stocks |
| `stk_cnd` | Stock condition | 종목조건 |  |  | 0: all, 1: margin 100%, 2: margin 50% |
| `pric_cnd` | Price condition | 가격조건 |  |  | 0: all, 1: under 5, 2: under 10, 3: 10 or more, 4: 10~20, 5: 20~50, 6: 50 or more, 7: 50~100, 8: under 100, 9: 100 or more, 10: 500 or more |
| `trde_qty_tp` | Volume type | 거래량조건 |  |  | 0: all, 10,15,20,30,50,100,300,500 (units of 10,000) or more (ex. 50: 500,000 or more) |
| `trde_prica_cnd` | Trading value condition | 거래대금조건 |  |  | 0: all, 1,3,5,10,30,50,100,300,500,1000,3000,5000 (USD, units of 10,000) or more (ex. 50: USD 500,000 or more) |
| `sort_tp` | Sort type | 정렬기준 구분 |  |  | 0: rise rate, 1: rise amount, 2: unchanged, 3: fall rate, 4: fall amount |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].rank` | Rank | 순위 |  |   |
| `result_list[].mgn_type` | Margin rate | 증거금률 |  |   |
| `result_list[].stex_tp` | Exchange type | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | Stock code | 종목코드 |  |   |
| `result_list[].stk_nm` | Stock name | 종목명 |  |   |
| `result_list[].stk_enm` | Stock English name | 종목영문명 |  |   |
| `result_list[].cur_prc` | Current price | 현재가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 |  | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `result_list[].pred_pre` | Change from previous day | 전일대비 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].flu_rt` | Change rate | 등락률 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `result_list[].reg_close_pric` | Regular session close price | 정규장종가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].reg_pre_sig` | Change sign vs regular session | 정규장대비기호 |  | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `result_list[].reg_pre` | Change vs regular session | 정규장대비 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].dispty_rt` | Disparity rate | 괴리율 |  |   |
| `result_list[].cntr_tm` | Execution time | 체결시간 |  |   |
| `result_list[].cntr_str` | Execution strength | 체결강도 |  |   |
| `result_list[].cnt` | Count | 횟수 |  |   |

<a id="usa24291"></a>

## `usa24291` · `top_day_session_disparity_etf()` — US Top Day-Session Disparity (ETF)

미국주식 주간거래 괴리율 상위(ETF) · `POST /api/us/rkinfo`

```python
api.us.ranking.top_day_session_disparity_etf()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stex_tp` | Exchange type | 거래소구분 |  |  | 0: all, 1: NYSE, 2: AMEX, 3: NASDAQ |
| `etf_cat1` | ETF category code 1 | ETF카테고리코드1 |  |  | ETF major category code (used for ETFs at the major classification level), see the cate1 attribute of usa10105 |
| `etf_cat2` | ETF category code 2 | ETF카테고리코드2 |  |  | ETF mid category code (used for ETFs at the mid classification level), see the cate2 attribute of usa10105 |
| `stk_cnd` | Stock condition | 종목조건 |  |  | 0: all, 1: margin 100%, 2: margin 50% |
| `pric_cnd` | Price condition | 가격조건 |  |  | 0: all, 1: under 5, 2: under 10, 3: 10 or more, 4: 10~20, 5: 20~50, 6: 50 or more, 7: 50~100, 8: under 100, 9: 100 or more, 10: 500 or more |
| `trde_qty_tp` | Volume type | 거래량조건 |  |  | 0: all, 10,15,20,30,50,100,300,500 (units of 10,000) or more (ex. 50: 500,000 or more) |
| `trde_prica_cnd` | Trading value condition | 거래대금조건 |  |  | 0: all, 1,3,5,10,30,50,100,300,500,1000,3000,5000 (USD, units of 10,000) or more (ex. 50: USD 500,000 or more) |
| `sort_tp` | Sort type | 정렬기준 구분 |  |  | 0: rise rate, 1: rise amount, 2: unchanged, 3: fall rate, 4: fall amount |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].rank` | Rank | 순위 |  |   |
| `result_list[].mgn_type` | Margin rate | 증거금률 |  |   |
| `result_list[].stex_tp` | Exchange type | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | Stock code | 종목코드 |  |   |
| `result_list[].stk_nm` | Stock name | 종목명 |  |   |
| `result_list[].stk_enm` | Stock English name | 종목영문명 |  |   |
| `result_list[].cur_prc` | Current price | 현재가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 |  | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `result_list[].pred_pre` | Change from previous day | 전일대비 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].flu_rt` | Change rate | 등락률 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `result_list[].reg_close_pric` | Regular session close price | 정규장종가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].reg_pre_sig` | Change sign vs regular session | 정규장대비기호 |  | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `result_list[].reg_pre` | Change vs regular session | 정규장대비 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].sel_bid` | Ask price | 매도호가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].buy_bid` | Bid price | 매수호가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].dispty_rt` | Disparity rate | 괴리율 |  |   |
| `result_list[].cntr_tm` | Execution time | 체결시간 |  |   |
| `result_list[].cntr_str` | Execution strength | 체결강도 |  |   |
| `result_list[].cnt` | Count | 횟수 |  |   |
| `result_list[].sel_req` | Sell remaining quantity | 매도잔량 |  | Unit: 1 share |
| `result_list[].buy_req` | Bid remaining quantity | 매수잔량 |  | Unit: 1 share |
