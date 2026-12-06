---
seo_title: "Kiwoom REST API Market Condition TR fields — api.market"
description: "Fields of 25 Kiwoom REST API Market Condition TRs (ka10004, ka10005, ka10006, ...): field ID, English/Korean name, required, length, description and a Python call."
---

<!-- Generated file — do not edit by hand. `python scripts/gen_docs.py` rebuilds it from the TR catalog (kiwoom_client.spec) and scripts/reference_en/*.json. -->

# `api.market` — Market Condition

Request and response fields come from the TR catalog built from Kiwoom's official REST API spec ([source and license](https://github.com/younghwan91/kiwoom-client/blob/main/src/kiwoom_client/spec/SOURCE.md), Apache-2.0): field ID, Korean name, required, length and description. The **Name** column and the English descriptions are this project's own translation; a description still shown in Korean has no translation yet. When a meaning is unclear, the [Kiwoom REST API portal](https://openapi.kiwoom.com) is the reference (common coded values: `kiwoom_client.codes`). Pass every value as a string.

The common headers (`api-id`, `cont-yn`, `next-key`, `authorization`) are filled in by the library — for continuation use the method's `cont_yn` / `next_key` arguments or `request_all()`.

| api_id | Method | Name | Korean name |
|---|---|---|---|
| [`ka10004`](#ka10004) | `stock_quote()` | Stock Quote | 주식호가요청 |
| [`ka10005`](#ka10005) | `stock_daily_weekly_monthly()` | Stock Daily/Weekly/Monthly by Time | 주식일주월시분요청 |
| [`ka10006`](#ka10006) | `stock_minute_price()` | Stock Minute Price | 주식시분요청 |
| [`ka10007`](#ka10007) | `order_book_info()` | Order Book Info | 시세표성정보요청 |
| [`ka10011`](#ka10011) | `rights_issue_price()` | Rights Issue Price | 신주인수권전체시세요청 |
| [`ka10044`](#ka10044) | `daily_institutional_trading()` | Daily Institutional Trading by Stock | 일별기관매매종목요청 |
| [`ka10045`](#ka10045) | `institutional_trading_trend()` | Institutional Trading Trend by Stock | 종목별기관매매추이요청 |
| [`ka10046`](#ka10046) | `hourly_execution_strength()` | Hourly Execution Strength | 체결강도추이시간별요청 |
| [`ka10047`](#ka10047) | `daily_execution_strength()` | Daily Execution Strength | 체결강도추이일별요청 |
| [`ka10063`](#ka10063) | `intraday_investor_trading()` | Intraday Investor Trading by Time Slot | 장중투자자별매매요청 |
| [`ka10066`](#ka10066) | `after_hours_investor_trading()` | After-Hours Investor Trading | 장마감후투자자별매매요청 |
| [`ka10078`](#ka10078) | `broker_stock_trading_trend()` | Broker Stock Trading Trend | 증권사별종목매매동향요청 |
| [`ka10086`](#ka10086) | `daily_stock_price()` | Daily Stock Price | 일별주가요청 |
| [`ka10087`](#ka10087) | `after_hours_single_price()` | After-Hours Single Price | 시간외단일가요청 |
| [`ka50010`](#ka50010) | `gold_spot_execution_trend()` | Gold Spot Execution Trend | 금현물체결추이 |
| [`ka50012`](#ka50012) | `gold_spot_daily_trend()` | Gold Spot Daily Trend | 금현물일별추이 |
| [`ka50087`](#ka50087) | `gold_spot_expected_execution()` | Gold Spot Expected Execution | 금현물예상체결 |
| [`ka50100`](#ka50100) | `gold_spot_price_info()` | Gold Spot Price Info | 금현물 시세정보 |
| [`ka50101`](#ka50101) | `gold_spot_order_book()` | Gold Spot Order Book | 금현물 호가 |
| [`ka90005`](#ka90005) | `program_trading_by_time()` | Program Trading by Time Slot | 프로그램매매추이요청 시간대별 |
| [`ka90006`](#ka90006) | `program_arbitrage_balance()` | Program Arbitrage Balance Trend | 프로그램매매차익잔고추이요청 |
| [`ka90007`](#ka90007) | `cumulative_program_trading()` | Cumulative Program Trading Trend | 프로그램매매누적추이요청 |
| [`ka90008`](#ka90008) | `program_trading_by_stock_time()` | Program Trading by Stock and Time Slot | 종목시간별프로그램매매추이요청 |
| [`ka90010`](#ka90010) | `program_trading_by_date()` | Program Trading by Date | 프로그램매매추이요청 일자별 |
| [`ka90013`](#ka90013) | `program_trading_by_stock_day()` | Program Trading by Stock and Day | 종목일별프로그램매매추이요청 |

<a id="ka10004"></a>

## `ka10004` · `stock_quote()` — Stock Quote

주식호가요청 · `POST /api/dostk/mrkcond`

```python
api.market.stock_quote(stk_cd=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stk_cd` | Stock code | 종목코드 | Y | 20 | Exchange-specific stock code (KRX:039490,NXT:039490_NX,SOR:039490_AL) |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `bid_req_base_tm` | Quote remaining quantity base time | 호가잔량기준시간 | 20 | YYYYMMDD |
| `sel_10th_pre_req_pre` | Ask 10 remaining quantity change | 매도10차선잔량대비 | 20 | Unit: 1 share, signed number |
| `sel_10th_pre_req` | Ask 10 remaining quantity | 매도10차선잔량 | 20 | Unit: 1 share |
| `sel_10th_pre_bid` | Ask price 10 | 매도10차선호가 | 20 | Unit: KRW, signed number |
| `sel_9th_pre_req_pre` | Ask 9 remaining quantity change | 매도9차선잔량대비 | 20 | Unit: 1 share, signed number |
| `sel_9th_pre_req` | Ask 9 remaining quantity | 매도9차선잔량 | 20 | Unit: 1 share |
| `sel_9th_pre_bid` | Ask price 9 | 매도9차선호가 | 20 | Unit: KRW, signed number |
| `sel_8th_pre_req_pre` | Ask 8 remaining quantity change | 매도8차선잔량대비 | 20 | Unit: 1 share, signed number |
| `sel_8th_pre_req` | Ask 8 remaining quantity | 매도8차선잔량 | 20 | Unit: 1 share |
| `sel_8th_pre_bid` | Ask price 8 | 매도8차선호가 | 20 | Unit: KRW, signed number |
| `sel_7th_pre_req_pre` | Ask 7 remaining quantity change | 매도7차선잔량대비 | 20 | Unit: 1 share, signed number |
| `sel_7th_pre_req` | Ask 7 remaining quantity | 매도7차선잔량 | 20 | Unit: 1 share |
| `sel_7th_pre_bid` | Ask price 7 | 매도7차선호가 | 20 | Unit: KRW, signed number |
| `sel_6th_pre_req_pre` | Ask 6 remaining quantity change | 매도6차선잔량대비 | 20 | Unit: 1 share, signed number |
| `sel_6th_pre_req` | Ask 6 remaining quantity | 매도6차선잔량 | 20 | Unit: 1 share |
| `sel_6th_pre_bid` | Ask price 6 | 매도6차선호가 | 20 | Unit: KRW, signed number |
| `sel_5th_pre_req_pre` | Ask 5 remaining quantity change | 매도5차선잔량대비 | 20 | Unit: 1 share, signed number |
| `sel_5th_pre_req` | Ask 5 remaining quantity | 매도5차선잔량 | 20 | Unit: 1 share |
| `sel_5th_pre_bid` | Ask price 5 | 매도5차선호가 | 20 | Unit: KRW, signed number |
| `sel_4th_pre_req_pre` | Ask 4 remaining quantity change | 매도4차선잔량대비 | 20 | Unit: 1 share, signed number |
| `sel_4th_pre_req` | Ask 4 remaining quantity | 매도4차선잔량 | 20 | Unit: 1 share |
| `sel_4th_pre_bid` | Ask price 4 | 매도4차선호가 | 20 | Unit: KRW, signed number |
| `sel_3th_pre_req_pre` | Ask 3 remaining quantity change | 매도3차선잔량대비 | 20 | Unit: 1 share, signed number |
| `sel_3th_pre_req` | Ask 3 remaining quantity | 매도3차선잔량 | 20 | Unit: 1 share |
| `sel_3th_pre_bid` | Ask price 3 | 매도3차선호가 | 20 | Unit: KRW, signed number |
| `sel_2th_pre_req_pre` | Ask 2 remaining quantity change | 매도2차선잔량대비 | 20 | Unit: 1 share, signed number |
| `sel_2th_pre_req` | Ask 2 remaining quantity | 매도2차선잔량 | 20 | Unit: 1 share |
| `sel_2th_pre_bid` | Ask price 2 | 매도2차선호가 | 20 | Unit: KRW, signed number |
| `sel_1th_pre_req_pre` | Ask 1 remaining quantity change | 매도1차선잔량대비 | 20 | Unit: 1 share, signed number |
| `sel_fpr_req` | Best ask remaining quantity | 매도최우선잔량 | 20 | Unit: 1 share |
| `sel_fpr_bid` | Best ask price | 매도최우선호가 | 20 | Unit: KRW, signed number |
| `buy_fpr_bid` | Best bid price | 매수최우선호가 | 20 | Unit: KRW, signed number |
| `buy_fpr_req` | Best bid remaining quantity | 매수최우선잔량 | 20 | Unit: 1 share |
| `buy_1th_pre_req_pre` | Bid level 1 remaining quantity change | 매수1차선잔량대비 | 20 | Unit: 1 share, signed number |
| `buy_2th_pre_bid` | Bid level 2 price | 매수2차선호가 | 20 | Unit: KRW, signed number |
| `buy_2th_pre_req` | Bid level 2 remaining quantity | 매수2차선잔량 | 20 | Unit: 1 share |
| `buy_2th_pre_req_pre` | Bid level 2 remaining quantity change | 매수2차선잔량대비 | 20 | Unit: 1 share, signed number |
| `buy_3th_pre_bid` | Bid level 3 price | 매수3차선호가 | 20 | Unit: KRW, signed number |
| `buy_3th_pre_req` | Bid level 3 remaining quantity | 매수3차선잔량 | 20 | Unit: 1 share |
| `buy_3th_pre_req_pre` | Bid level 3 remaining quantity change | 매수3차선잔량대비 | 20 | Unit: 1 share, signed number |
| `buy_4th_pre_bid` | Bid level 4 price | 매수4차선호가 | 20 | Unit: KRW, signed number |
| `buy_4th_pre_req` | Bid level 4 remaining quantity | 매수4차선잔량 | 20 | Unit: 1 share |
| `buy_4th_pre_req_pre` | Bid level 4 remaining quantity change | 매수4차선잔량대비 | 20 | Unit: 1 share, signed number |
| `buy_5th_pre_bid` | Bid level 5 price | 매수5차선호가 | 20 | Unit: KRW, signed number |
| `buy_5th_pre_req` | Bid level 5 remaining quantity | 매수5차선잔량 | 20 | Unit: 1 share |
| `buy_5th_pre_req_pre` | Bid level 5 remaining quantity change | 매수5차선잔량대비 | 20 | Unit: 1 share, signed number |
| `buy_6th_pre_bid` | Bid level 6 price | 매수6차선호가 | 20 | Unit: KRW, signed number |
| `buy_6th_pre_req` | Bid level 6 remaining quantity | 매수6차선잔량 | 20 | Unit: 1 share |
| `buy_6th_pre_req_pre` | Bid level 6 remaining quantity change | 매수6차선잔량대비 | 20 | Unit: 1 share, signed number |
| `buy_7th_pre_bid` | Bid level 7 price | 매수7차선호가 | 20 | Unit: KRW, signed number |
| `buy_7th_pre_req` | Bid level 7 remaining quantity | 매수7차선잔량 | 20 | Unit: 1 share |
| `buy_7th_pre_req_pre` | Bid level 7 remaining quantity change | 매수7차선잔량대비 | 20 | Unit: 1 share, signed number |
| `buy_8th_pre_bid` | Bid level 8 price | 매수8차선호가 | 20 | Unit: KRW, signed number |
| `buy_8th_pre_req` | Bid level 8 remaining quantity | 매수8차선잔량 | 20 | Unit: 1 share |
| `buy_8th_pre_req_pre` | Bid level 8 remaining quantity change | 매수8차선잔량대비 | 20 | Unit: 1 share, signed number |
| `buy_9th_pre_bid` | Bid level 9 price | 매수9차선호가 | 20 | Unit: KRW, signed number |
| `buy_9th_pre_req` | Bid level 9 remaining quantity | 매수9차선잔량 | 20 | Unit: 1 share |
| `buy_9th_pre_req_pre` | Bid level 9 remaining quantity change | 매수9차선잔량대비 | 20 | Unit: 1 share, signed number |
| `buy_10th_pre_bid` | Bid level 10 price | 매수10차선호가 | 20 | Unit: KRW, signed number |
| `buy_10th_pre_req` | Bid level 10 remaining quantity | 매수10차선잔량 | 20 | Unit: 1 share |
| `buy_10th_pre_req_pre` | Bid level 10 remaining quantity change | 매수10차선잔량대비 | 20 | Unit: 1 share, signed number |
| `tot_sel_req_jub_pre` | Total ask remaining quantity change from previous | 총매도잔량직전대비 | 20 | Unit: 1 share, signed number |
| `tot_sel_req` | Total ask remaining quantity | 총매도잔량 | 20 | Unit: 1 share |
| `tot_buy_req` | Total bid remaining quantity | 총매수잔량 | 20 | Unit: 1 share |
| `tot_buy_req_jub_pre` | Total bid remaining quantity change from previous | 총매수잔량직전대비 | 20 | Unit: 1 share, signed number |
| `ovt_sel_req_pre` | After-hours sell remaining quantity change | 시간외매도잔량대비 | 20 | Unit: 1 share, signed number |
| `ovt_sel_req` | After-hours sell remaining quantity | 시간외매도잔량 | 20 | Unit: 1 share, after-hours total ask quote remaining quantity |
| `ovt_buy_req` | After-hours buy remaining quantity | 시간외매수잔량 | 20 | Unit: 1 share, after-hours total bid quote remaining quantity |
| `ovt_buy_req_pre` | After-hours buy remaining quantity change | 시간외매수잔량대비 | 20 | Unit: 1 share, signed number, after-hours total bid quote remaining quantity change from previous |

<a id="ka10005"></a>

## `ka10005` · `stock_daily_weekly_monthly()` — Stock Daily/Weekly/Monthly by Time

주식일주월시분요청 · `POST /api/dostk/mrkcond`

```python
api.market.stock_daily_weekly_monthly(stk_cd=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stk_cd` | Stock code | 종목코드 | Y | 20 | Exchange-specific stock code (KRX:039490,NXT:039490_NX,SOR:039490_AL) |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `stk_ddwkmm` (list) | Stock daily/weekly/monthly/minute | 주식일주월시분 |  |   |
| `stk_ddwkmm[].date` | Date | 날짜 | 20 | YYYYMMDD |
| `stk_ddwkmm[].open_pric` | Open price | 시가 | 20 | Unit: KRW, signed number |
| `stk_ddwkmm[].high_pric` | High price | 고가 | 20 | Unit: KRW, signed number |
| `stk_ddwkmm[].low_pric` | Low price | 저가 | 20 | Unit: KRW, signed number |
| `stk_ddwkmm[].close_pric` | Close price | 종가 | 20 | Unit: KRW, signed number |
| `stk_ddwkmm[].pre` | Change | 대비 | 20 | Unit: KRW, signed number |
| `stk_ddwkmm[].flu_rt` | Change rate | 등락률 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `stk_ddwkmm[].trde_qty` | Volume | 거래량 | 20 | Unit: 1 share |
| `stk_ddwkmm[].trde_prica` | Trading value | 거래대금 | 20 | Unit: KRW 1 million |
| `stk_ddwkmm[].for_poss` | Foreign holdings | 외인보유 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `stk_ddwkmm[].for_wght` | Foreign weight | 외인비중 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `stk_ddwkmm[].for_netprps` | Foreign net buying | 외인순매수 | 20 |   |
| `stk_ddwkmm[].orgn_netprps` | Institutions net buying | 기관순매수 | 20 |   |
| `stk_ddwkmm[].ind_netprps` | Individuals net buying | 개인순매수 | 20 |   |
| `stk_ddwkmm[].frgn` | Foreign brokers | 외국계 | 20 | Unit: 1 share, signed number |
| `stk_ddwkmm[].crd_remn_rt` | Credit balance rate | 신용잔고율 | 20 |   |
| `stk_ddwkmm[].prm` | Program | 프로그램 | 20 | Unit: 1 share, signed number |

<a id="ka10006"></a>

## `ka10006` · `stock_minute_price()` — Stock Minute Price

주식시분요청 · `POST /api/dostk/mrkcond`

```python
api.market.stock_minute_price(stk_cd=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stk_cd` | Stock code | 종목코드 | Y | 20 | Exchange-specific stock code (KRX:039490,NXT:039490_NX,SOR:039490_AL) |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `date` | Date | 날짜 | 20 | YYYYMMDD |
| `open_pric` | Open price | 시가 | 20 | Unit: KRW, signed number |
| `high_pric` | High price | 고가 | 20 | Unit: KRW, signed number |
| `low_pric` | Low price | 저가 | 20 | Unit: KRW, signed number |
| `close_pric` | Close price | 종가 | 20 | Unit: KRW, signed number |
| `pre` | Change | 대비 | 20 | Unit: KRW, signed number |
| `flu_rt` | Change rate | 등락률 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `trde_qty` | Volume | 거래량 | 20 | Unit: 1 share |
| `trde_prica` | Trading value | 거래대금 | 20 | Unit: KRW 1 million |
| `cntr_str` | Execution strength | 체결강도 | 20 | Unit: %, percentage formatted to 2 decimal places |

<a id="ka10007"></a>

## `ka10007` · `order_book_info()` — Order Book Info

시세표성정보요청 · `POST /api/dostk/mrkcond`

```python
api.market.order_book_info(stk_cd=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stk_cd` | Stock code | 종목코드 | Y | 20 | Exchange-specific stock code (KRX:039490,NXT:039490_NX,SOR:039490_AL) |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `stk_nm` | Stock name | 종목명 | 40 |   |
| `stk_cd` | Stock code | 종목코드 | 6 |   |
| `date` | Date | 날짜 | 20 | YYYYMMDD |
| `tm` | Time | 시간 | 20 | HHmmss |
| `pred_close_pric` | Previous-day close price | 전일종가 | 20 | Unit: KRW |
| `pred_trde_qty` | Previous-day volume | 전일거래량 | 20 | Unit: 1 share |
| `upl_pric` | Upper limit price | 상한가 | 20 | Unit: KRW, signed number |
| `lst_pric` | Lower limit price | 하한가 | 20 | Unit: KRW, signed number |
| `pred_trde_prica` | Previous-day trading value | 전일거래대금 | 20 | Unit: KRW 1 million |
| `flo_stkcnt` | Listed shares | 상장주식수 | 20 | Unit: 1 share |
| `cur_prc` | Current price | 현재가 | 20 | Unit: KRW, signed number |
| `smbol` | Sign | 부호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `flu_rt` | Change rate | 등락률 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `pred_rt` | Ratio vs previous day | 전일비 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `open_pric` | Open price | 시가 | 20 | Unit: KRW, signed number |
| `high_pric` | High price | 고가 | 20 | Unit: KRW, signed number |
| `low_pric` | Low price | 저가 | 20 | Unit: KRW, signed number |
| `cntr_qty` | Executed quantity | 체결량 | 20 | Unit: 1 share |
| `trde_qty` | Volume | 거래량 | 20 | Unit: 1 share |
| `trde_prica` | Trading value | 거래대금 | 20 | Unit: KRW 1 million |
| `exp_cntr_pric` | Expected execution price | 예상체결가 | 20 | Unit: KRW, signed number |
| `exp_cntr_qty` | Expected executed quantity | 예상체결량 | 20 | Unit: 1 share |
| `exp_sel_pri_bid` | Expected best ask price | 예상매도우선호가 | 20 | Unit: KRW, signed number |
| `exp_buy_pri_bid` | Expected best bid price | 예상매수우선호가 | 20 | Unit: KRW, signed number |
| `trde_strt_dt` | Trading start date | 거래시작일 | 20 | YYYYMMDD |
| `exec_pric` | Exercise price | 행사가격 | 20 | Unit: KRW |
| `hgst_pric` | Highest price | 최고가 | 20 | Unit: KRW, signed number |
| `lwst_pric` | Lowest price | 최저가 | 20 | Unit: KRW, signed number |
| `hgst_pric_dt` | Highest price date | 최고가일 | 20 | YYYYMMDD |
| `lwst_pric_dt` | Lowest price date | 최저가일 | 20 | YYYYMMDD |
| `sel_1bid` | Ask price 1 | 매도1호가 | 20 | Unit: KRW, signed number |
| `sel_2bid` | Ask price 2 | 매도2호가 | 20 | Unit: KRW, signed number |
| `sel_3bid` | Ask price 3 | 매도3호가 | 20 | Unit: KRW, signed number |
| `sel_4bid` | Ask price 4 | 매도4호가 | 20 | Unit: KRW, signed number |
| `sel_5bid` | Ask price 5 | 매도5호가 | 20 | Unit: KRW, signed number |
| `sel_6bid` | Ask price 6 | 매도6호가 | 20 | Unit: KRW, signed number |
| `sel_7bid` | Ask price 7 | 매도7호가 | 20 | Unit: KRW, signed number |
| `sel_8bid` | Ask price 8 | 매도8호가 | 20 | Unit: KRW, signed number |
| `sel_9bid` | Ask price 9 | 매도9호가 | 20 | Unit: KRW, signed number |
| `sel_10bid` | Ask price 10 | 매도10호가 | 20 | Unit: KRW, signed number |
| `buy_1bid` | Bid price 1 | 매수1호가 | 20 | Unit: KRW, signed number |
| `buy_2bid` | Bid price 2 | 매수2호가 | 20 | Unit: KRW, signed number |
| `buy_3bid` | Bid price 3 | 매수3호가 | 20 | Unit: KRW, signed number |
| `buy_4bid` | Bid price 4 | 매수4호가 | 20 | Unit: KRW, signed number |
| `buy_5bid` | Bid price 5 | 매수5호가 | 20 | Unit: KRW, signed number |
| `buy_6bid` | Bid price 6 | 매수6호가 | 20 | Unit: KRW, signed number |
| `buy_7bid` | Bid price 7 | 매수7호가 | 20 | Unit: KRW, signed number |
| `buy_8bid` | Bid price 8 | 매수8호가 | 20 | Unit: KRW, signed number |
| `buy_9bid` | Bid price 9 | 매수9호가 | 20 | Unit: KRW, signed number |
| `buy_10bid` | Bid price 10 | 매수10호가 | 20 | Unit: KRW, signed number |
| `sel_1bid_req` | Ask 1 remaining quantity | 매도1호가잔량 | 20 | Unit: 1 share |
| `sel_2bid_req` | Ask 2 remaining quantity | 매도2호가잔량 | 20 | Unit: 1 share |
| `sel_3bid_req` | Ask 3 remaining quantity | 매도3호가잔량 | 20 | Unit: 1 share |
| `sel_4bid_req` | Ask 4 remaining quantity | 매도4호가잔량 | 20 | Unit: 1 share |
| `sel_5bid_req` | Ask 5 remaining quantity | 매도5호가잔량 | 20 | Unit: 1 share |
| `sel_6bid_req` | Ask 6 remaining quantity | 매도6호가잔량 | 20 | Unit: 1 share |
| `sel_7bid_req` | Ask 7 remaining quantity | 매도7호가잔량 | 20 | Unit: 1 share |
| `sel_8bid_req` | Ask 8 remaining quantity | 매도8호가잔량 | 20 | Unit: 1 share |
| `sel_9bid_req` | Ask 9 remaining quantity | 매도9호가잔량 | 20 | Unit: 1 share |
| `sel_10bid_req` | Ask 10 remaining quantity | 매도10호가잔량 | 20 | Unit: 1 share |
| `buy_1bid_req` | Bid 1 remaining quantity | 매수1호가잔량 | 20 | Unit: 1 share |
| `buy_2bid_req` | Bid 2 remaining quantity | 매수2호가잔량 | 20 | Unit: 1 share |
| `buy_3bid_req` | Bid 3 remaining quantity | 매수3호가잔량 | 20 | Unit: 1 share |
| `buy_4bid_req` | Bid 4 remaining quantity | 매수4호가잔량 | 20 | Unit: 1 share |
| `buy_5bid_req` | Bid 5 remaining quantity | 매수5호가잔량 | 20 | Unit: 1 share |
| `buy_6bid_req` | Bid 6 remaining quantity | 매수6호가잔량 | 20 | Unit: 1 share |
| `buy_7bid_req` | Bid 7 remaining quantity | 매수7호가잔량 | 20 | Unit: 1 share |
| `buy_8bid_req` | Bid 8 remaining quantity | 매수8호가잔량 | 20 | Unit: 1 share |
| `buy_9bid_req` | Bid 9 remaining quantity | 매수9호가잔량 | 20 | Unit: 1 share |
| `buy_10bid_req` | Bid 10 remaining quantity | 매수10호가잔량 | 20 | Unit: 1 share |
| `sel_1bid_jub_pre` | Ask 1 change from previous | 매도1호가직전대비 | 20 | Unit: 1 share, signed number |
| `sel_2bid_jub_pre` | Ask 2 change from previous | 매도2호가직전대비 | 20 | Unit: 1 share, signed number |
| `sel_3bid_jub_pre` | Ask 3 change from previous | 매도3호가직전대비 | 20 | Unit: 1 share, signed number |
| `sel_4bid_jub_pre` | Ask 4 change from previous | 매도4호가직전대비 | 20 | Unit: 1 share, signed number |
| `sel_5bid_jub_pre` | Ask 5 change from previous | 매도5호가직전대비 | 20 | Unit: 1 share, signed number |
| `sel_6bid_jub_pre` | Ask 6 change from previous | 매도6호가직전대비 | 20 | Unit: 1 share, signed number |
| `sel_7bid_jub_pre` | Ask 7 change from previous | 매도7호가직전대비 | 20 | Unit: 1 share, signed number |
| `sel_8bid_jub_pre` | Ask 8 change from previous | 매도8호가직전대비 | 20 | Unit: 1 share, signed number |
| `sel_9bid_jub_pre` | Ask 9 change from previous | 매도9호가직전대비 | 20 | Unit: 1 share, signed number |
| `sel_10bid_jub_pre` | Ask 10 change from previous | 매도10호가직전대비 | 20 | Unit: 1 share, signed number |
| `buy_1bid_jub_pre` | Bid 1 change vs previous | 매수1호가직전대비 | 20 | Unit: 1 share, signed number |
| `buy_2bid_jub_pre` | Bid 2 change vs previous | 매수2호가직전대비 | 20 | Unit: 1 share, signed number |
| `buy_3bid_jub_pre` | Bid 3 change vs previous | 매수3호가직전대비 | 20 | Unit: 1 share, signed number |
| `buy_4bid_jub_pre` | Bid 4 change vs previous | 매수4호가직전대비 | 20 | Unit: 1 share, signed number |
| `buy_5bid_jub_pre` | Bid 5 change vs previous | 매수5호가직전대비 | 20 | Unit: 1 share, signed number |
| `buy_6bid_jub_pre` | Bid 6 change vs previous | 매수6호가직전대비 | 20 | Unit: 1 share, signed number |
| `buy_7bid_jub_pre` | Bid 7 change vs previous | 매수7호가직전대비 | 20 | Unit: 1 share, signed number |
| `buy_8bid_jub_pre` | Bid 8 change vs previous | 매수8호가직전대비 | 20 | Unit: 1 share, signed number |
| `buy_9bid_jub_pre` | Bid 9 change vs previous | 매수9호가직전대비 | 20 | Unit: 1 share, signed number |
| `buy_10bid_jub_pre` | Bid 10 change vs previous | 매수10호가직전대비 | 20 | Unit: 1 share, signed number |
| `sel_1bid_cnt` | Ask 1 order count | 매도1호가건수 | 20 |   |
| `sel_2bid_cnt` | Ask 2 order count | 매도2호가건수 | 20 |   |
| `sel_3bid_cnt` | Ask 3 order count | 매도3호가건수 | 20 |   |
| `sel_4bid_cnt` | Ask 4 order count | 매도4호가건수 | 20 |   |
| `sel_5bid_cnt` | Ask 5 order count | 매도5호가건수 | 20 |   |
| `buy_1bid_cnt` | Bid 1 count | 매수1호가건수 | 20 |   |
| `buy_2bid_cnt` | Bid 2 count | 매수2호가건수 | 20 |   |
| `buy_3bid_cnt` | Bid 3 count | 매수3호가건수 | 20 |   |
| `buy_4bid_cnt` | Bid 4 count | 매수4호가건수 | 20 |   |
| `buy_5bid_cnt` | Bid 5 count | 매수5호가건수 | 20 |   |
| `lpsel_1bid_req` | LP ask 1 remaining quantity | LP매도1호가잔량 | 20 | Unit: 1 share |
| `lpsel_2bid_req` | LP ask 2 remaining quantity | LP매도2호가잔량 | 20 | Unit: 1 share |
| `lpsel_3bid_req` | LP ask 3 remaining quantity | LP매도3호가잔량 | 20 | Unit: 1 share |
| `lpsel_4bid_req` | LP ask 4 remaining quantity | LP매도4호가잔량 | 20 | Unit: 1 share |
| `lpsel_5bid_req` | LP ask 5 remaining quantity | LP매도5호가잔량 | 20 | Unit: 1 share |
| `lpsel_6bid_req` | LP ask 6 remaining quantity | LP매도6호가잔량 | 20 | Unit: 1 share |
| `lpsel_7bid_req` | LP ask 7 remaining quantity | LP매도7호가잔량 | 20 | Unit: 1 share |
| `lpsel_8bid_req` | LP ask 8 quote remaining quantity | LP매도8호가잔량 | 20 | Unit: 1 share |
| `lpsel_9bid_req` | LP ask 9 quote remaining quantity | LP매도9호가잔량 | 20 | Unit: 1 share |
| `lpsel_10bid_req` | LP ask 10 remaining quantity | LP매도10호가잔량 | 20 | Unit: 1 share |
| `lpbuy_1bid_req` | LP bid 1 remaining quantity | LP매수1호가잔량 | 20 | Unit: 1 share |
| `lpbuy_2bid_req` | LP bid 2 remaining quantity | LP매수2호가잔량 | 20 | Unit: 1 share |
| `lpbuy_3bid_req` | LP bid 3 remaining quantity | LP매수3호가잔량 | 20 | Unit: 1 share |
| `lpbuy_4bid_req` | LP bid 4 remaining quantity | LP매수4호가잔량 | 20 | Unit: 1 share |
| `lpbuy_5bid_req` | LP bid 5 remaining quantity | LP매수5호가잔량 | 20 | Unit: 1 share |
| `lpbuy_6bid_req` | LP bid 6 remaining quantity | LP매수6호가잔량 | 20 | Unit: 1 share |
| `lpbuy_7bid_req` | LP bid 7 remaining quantity | LP매수7호가잔량 | 20 | Unit: 1 share |
| `lpbuy_8bid_req` | LP bid 8 remaining quantity | LP매수8호가잔량 | 20 | Unit: 1 share |
| `lpbuy_9bid_req` | LP bid 9 remaining quantity | LP매수9호가잔량 | 20 | Unit: 1 share |
| `lpbuy_10bid_req` | LP bid 10 remaining quantity | LP매수10호가잔량 | 20 | Unit: 1 share |
| `tot_buy_req` | Total bid remaining quantity | 총매수잔량 | 20 | Unit: 1 share |
| `tot_sel_req` | Total ask remaining quantity | 총매도잔량 | 20 | Unit: 1 share |
| `tot_buy_cnt` | Total buy count | 총매수건수 | 20 |   |
| `tot_sel_cnt` | Total sell count | 총매도건수 | 20 |   |

<a id="ka10011"></a>

## `ka10011` · `rights_issue_price()` — Rights Issue Price

신주인수권전체시세요청 · `POST /api/dostk/mrkcond`

```python
api.market.rights_issue_price(newstk_recvrht_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `newstk_recvrht_tp` | Stock warrant type | 신주인수권구분 | Y | 2 | 00: all, 05: warrant securities, 07: subscription warrant certificate |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `newstk_recvrht_mrpr` (list) | Stock warrant quote | 신주인수권시세 |  |   |
| `newstk_recvrht_mrpr[].stk_cd` | Stock code | 종목코드 | 20 |   |
| `newstk_recvrht_mrpr[].stk_nm` | Stock name | 종목명 | 40 |   |
| `newstk_recvrht_mrpr[].cur_prc` | Current price | 현재가 | 20 | Unit: KRW, signed number |
| `newstk_recvrht_mrpr[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 | 20 |   |
| `newstk_recvrht_mrpr[].pred_pre` | Change from previous day | 전일대비 | 20 | Unit: KRW, signed number |
| `newstk_recvrht_mrpr[].flu_rt` | Change rate | 등락율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `newstk_recvrht_mrpr[].fpr_sel_bid` | Best ask price | 최우선매도호가 | 20 | Unit: KRW, signed number |
| `newstk_recvrht_mrpr[].fpr_buy_bid` | Best bid price | 최우선매수호가 | 20 | Unit: KRW, signed number |
| `newstk_recvrht_mrpr[].acc_trde_qty` | Cumulative volume | 누적거래량 | 20 | Unit: 1 share |
| `newstk_recvrht_mrpr[].open_pric` | Open price | 시가 | 20 | Unit: KRW, signed number |
| `newstk_recvrht_mrpr[].high_pric` | High price | 고가 | 20 | Unit: KRW, signed number |
| `newstk_recvrht_mrpr[].low_pric` | Low price | 저가 | 20 | Unit: KRW, signed number |

<a id="ka10044"></a>

## `ka10044` · `daily_institutional_trading()` — Daily Institutional Trading by Stock

일별기관매매종목요청 · `POST /api/dostk/mrkcond`

```python
api.market.daily_institutional_trading(strt_dt=..., end_dt=..., trde_tp=..., mrkt_tp=..., stex_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `strt_dt` | Start date | 시작일자 | Y | 8 | YYYYMMDD |
| `end_dt` | End date | 종료일자 | Y | 8 | YYYYMMDD |
| `trde_tp` | Trade type | 매매구분 | Y | 1 | 1: net selling, 2: net buying |
| `mrkt_tp` | Market type | 시장구분 | Y | 3 | 001: KOSPI, 101: KOSDAQ |
| `stex_tp` | Exchange type | 거래소구분 | Y | 1 | 1: KRX, 2: NXT 3. integrated |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `daly_orgn_trde_stk` (list) | Daily institutional trading stocks | 일별기관매매종목 |  |   |
| `daly_orgn_trde_stk[].stk_cd` | Stock code | 종목코드 | 20 |   |
| `daly_orgn_trde_stk[].stk_nm` | Stock name | 종목명 | 40 |   |
| `daly_orgn_trde_stk[].netprps_qty` | Net buying quantity | 순매수수량 | 20 | Unit: 100 shares |
| `daly_orgn_trde_stk[].netprps_amt` | Net buying amount | 순매수금액 | 20 | Unit: KRW 1 million |

<a id="ka10045"></a>

## `ka10045` · `institutional_trading_trend()` — Institutional Trading Trend by Stock

종목별기관매매추이요청 · `POST /api/dostk/mrkcond`

```python
api.market.institutional_trading_trend(stk_cd=..., strt_dt=..., end_dt=..., orgn_prsm_unp_tp=..., for_prsm_unp_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stk_cd` | Stock code | 종목코드 | Y | 20 | Exchange-specific stock code (KRX:039490,NXT:039490_NX,SOR:039490_AL) |
| `strt_dt` | Start date | 시작일자 | Y | 8 | YYYYMMDD |
| `end_dt` | End date | 종료일자 | Y | 8 | YYYYMMDD |
| `orgn_prsm_unp_tp` | Institutions estimated price type | 기관추정단가구분 | Y | 1 | 1: buy unit price, 2: sell unit price |
| `for_prsm_unp_tp` | Foreign estimated unit price type | 외인추정단가구분 | Y | 1 | 1: buy unit price, 2: sell unit price |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `orgn_prsm_avg_pric` | Institutions estimated average price | 기관추정평균가 |  | Unit: KRW |
| `for_prsm_avg_pric` | Foreign estimated average price | 외인추정평균가 |  | Unit: KRW |
| `stk_orgn_trde_trnsn` (list) | Institutional trading trend by stock | 종목별기관매매추이 |  |   |
| `stk_orgn_trde_trnsn[].dt` | Date | 일자 | 20 | YYYYMMDD |
| `stk_orgn_trde_trnsn[].close_pric` | Close price | 종가 | 20 | Unit: KRW, signed number |
| `stk_orgn_trde_trnsn[].pre_sig` | Change sign | 대비기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `stk_orgn_trde_trnsn[].pred_pre` | Change from previous day | 전일대비 | 20 | Unit: KRW, signed number |
| `stk_orgn_trde_trnsn[].flu_rt` | Change rate | 등락율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `stk_orgn_trde_trnsn[].trde_qty` | Volume | 거래량 | 20 | Unit: 1 share |
| `stk_orgn_trde_trnsn[].orgn_dt_acc` | Institutions period cumulative | 기관기간누적 | 20 |   |
| `stk_orgn_trde_trnsn[].orgn_daly_nettrde_qty` | Institutions daily net trading quantity | 기관일별순매매수량 | 20 | Unit: 1 share |
| `stk_orgn_trde_trnsn[].for_dt_acc` | Foreign period cumulative | 외인기간누적 | 20 |   |
| `stk_orgn_trde_trnsn[].for_daly_nettrde_qty` | Foreign daily net trading quantity | 외인일별순매매수량 | 20 | Unit: 1 share |
| `stk_orgn_trde_trnsn[].limit_exh_rt` | Limit exhaustion rate | 한도소진율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |

<a id="ka10046"></a>

## `ka10046` · `hourly_execution_strength()` — Hourly Execution Strength

체결강도추이시간별요청 · `POST /api/dostk/mrkcond`

```python
api.market.hourly_execution_strength(stk_cd=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stk_cd` | Stock code | 종목코드 | Y | 6 | Exchange-specific stock code (KRX:039490,NXT:039490_NX,SOR:039490_AL) |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `cntr_str_tm` (list) | Execution strength by time | 체결강도시간별 |  |   |
| `cntr_str_tm[].cntr_tm` | Execution time | 체결시간 | 20 | HHmmss |
| `cntr_str_tm[].cur_prc` | Current price | 현재가 | 20 | Unit: KRW, signed number |
| `cntr_str_tm[].pred_pre` | Change from previous day | 전일대비 | 20 | Unit: KRW, signed number |
| `cntr_str_tm[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `cntr_str_tm[].flu_rt` | Change rate | 등락율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `cntr_str_tm[].trde_qty` | Volume | 거래량 | 20 | Unit: 1 share |
| `cntr_str_tm[].acc_trde_prica` | Cumulative trading value | 누적거래대금 | 20 | Unit: KRW 1 million |
| `cntr_str_tm[].acc_trde_qty` | Cumulative volume | 누적거래량 | 20 | Unit: 1 share |
| `cntr_str_tm[].cntr_str` | Execution strength | 체결강도 | 20 | Unit: %, percentage formatted to 2 decimal places |
| `cntr_str_tm[].cntr_str_5min` | Execution strength 5 | 체결강도5분 | 20 | Unit: %, percentage formatted to 2 decimal places |
| `cntr_str_tm[].cntr_str_20min` | Execution strength 20 | 체결강도20분 | 20 | Unit: %, percentage formatted to 2 decimal places |
| `cntr_str_tm[].cntr_str_60min` | Execution strength 60 | 체결강도60분 | 20 | Unit: %, percentage formatted to 2 decimal places |
| `cntr_str_tm[].stex_tp` | Exchange type | 거래소구분 | 20 |   |

<a id="ka10047"></a>

## `ka10047` · `daily_execution_strength()` — Daily Execution Strength

체결강도추이일별요청 · `POST /api/dostk/mrkcond`

```python
api.market.daily_execution_strength(stk_cd=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stk_cd` | Stock code | 종목코드 | Y | 6 | Exchange-specific stock code (KRX:039490,NXT:039490_NX,SOR:039490_AL) |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `cntr_str_daly` (list) | Daily execution strength | 체결강도일별 |  |   |
| `cntr_str_daly[].dt` | Date | 일자 | 20 | YYYYMMDD |
| `cntr_str_daly[].cur_prc` | Current price | 현재가 | 20 | Unit: KRW, signed number |
| `cntr_str_daly[].pred_pre` | Change from previous day | 전일대비 | 20 | Unit: KRW, signed number |
| `cntr_str_daly[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `cntr_str_daly[].flu_rt` | Change rate | 등락율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `cntr_str_daly[].trde_qty` | Volume | 거래량 | 20 | Unit: 1 share |
| `cntr_str_daly[].acc_trde_prica` | Cumulative trading value | 누적거래대금 | 20 | Unit: KRW 1 million |
| `cntr_str_daly[].acc_trde_qty` | Cumulative volume | 누적거래량 | 20 | Unit: 1 share |
| `cntr_str_daly[].cntr_str` | Execution strength | 체결강도 | 20 | Unit: %, percentage formatted to 2 decimal places |
| `cntr_str_daly[].cntr_str_5min` | Execution strength 5 | 체결강도5일 | 20 | Unit: %, percentage formatted to 2 decimal places |
| `cntr_str_daly[].cntr_str_20min` | Execution strength 20 | 체결강도20일 | 20 | Unit: %, percentage formatted to 2 decimal places |
| `cntr_str_daly[].cntr_str_60min` | Execution strength 60 | 체결강도60일 | 20 | Unit: %, percentage formatted to 2 decimal places |

<a id="ka10063"></a>

## `ka10063` · `intraday_investor_trading()` — Intraday Investor Trading by Time Slot

장중투자자별매매요청 · `POST /api/dostk/mrkcond`

```python
api.market.intraday_investor_trading(mrkt_tp=..., amt_qty_tp=..., invsr=..., frgn_all=..., smtm_netprps_tp=..., stex_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `mrkt_tp` | Market type | 시장구분 | Y | 3 | 000: all, 001: KOSPI, 101: KOSDAQ |
| `amt_qty_tp` | Amount/quantity type | 금액수량구분 | Y | 1 | 1: amount & quantity |
| `invsr` | By investor | 투자자별 | Y | 1 | 6: foreign investors, 7: institutions total, 1: investment trusts, 0: insurance, 2: banks, 3: pension funds, 4: government, 5: other corporations |
| `frgn_all` | All foreign brokers | 외국계전체 | Y | 1 | 1: checked, 0: unchecked |
| `smtm_netprps_tp` | Simultaneous net buying type | 동시순매수구분 | Y | 1 | 1: checked, 0: unchecked |
| `stex_tp` | Exchange type | 거래소구분 | Y | 1 | 1: KRX, 2: NXT 3. integrated |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `opmr_invsr_trde` (list) | Intraday trading by investor | 장중투자자별매매 |  |   |
| `opmr_invsr_trde[].stk_cd` | Stock code | 종목코드 | 20 |   |
| `opmr_invsr_trde[].stk_nm` | Stock name | 종목명 | 40 |   |
| `opmr_invsr_trde[].cur_prc` | Current price | 현재가 | 20 | Unit: KRW, signed number |
| `opmr_invsr_trde[].pre_sig` | Change sign | 대비기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `opmr_invsr_trde[].pred_pre` | Change from previous day | 전일대비 | 20 | Unit: KRW, signed number |
| `opmr_invsr_trde[].flu_rt` | Change rate | 등락율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `opmr_invsr_trde[].acc_trde_qty` | Cumulative volume | 누적거래량 | 20 | Unit: 1 share |
| `opmr_invsr_trde[].netprps_amt` | Net buying amount | 순매수금액 | 20 | Unit: KRW 1 million |
| `opmr_invsr_trde[].prev_netprps_amt` | Previous net buying amount | 이전순매수금액 | 20 | Unit: KRW 1 million |
| `opmr_invsr_trde[].buy_amt` | Buy amount | 매수금액 | 20 | Unit: KRW 1 million |
| `opmr_invsr_trde[].netprps_amt_irds` | Net buying amount change | 순매수금액증감 | 20 | Unit: KRW 1 million |
| `opmr_invsr_trde[].buy_amt_irds` | Buy amount change | 매수금액증감 | 20 | Unit: KRW 1 million |
| `opmr_invsr_trde[].sell_amt` | Sell amount | 매도금액 | 20 | Unit: KRW 1 million |
| `opmr_invsr_trde[].sell_amt_irds` | Sell amount change | 매도금액증감 | 20 | Unit: KRW 1 million |
| `opmr_invsr_trde[].netprps_qty` | Net buying quantity | 순매수수량 | 20 | Unit: 1 share |
| `opmr_invsr_trde[].prev_pot_netprps_qty` | Previous point net buying quantity | 이전시점순매수수량 | 20 | Unit: 1 share |
| `opmr_invsr_trde[].netprps_irds` | Net buying change | 순매수증감 | 20 | Unit: 1 share |
| `opmr_invsr_trde[].buy_qty` | Buy quantity | 매수수량 | 20 | Unit: 1 share |
| `opmr_invsr_trde[].buy_qty_irds` | Buy quantity change | 매수수량증감 | 20 | Unit: 1 share |
| `opmr_invsr_trde[].sell_qty` | Sell quantity | 매도수량 | 20 | Unit: 1 share |
| `opmr_invsr_trde[].sell_qty_irds` | Sell quantity change | 매도수량증감 | 20 | Unit: 1 share |

<a id="ka10066"></a>

## `ka10066` · `after_hours_investor_trading()` — After-Hours Investor Trading

장마감후투자자별매매요청 · `POST /api/dostk/mrkcond`

```python
api.market.after_hours_investor_trading(mrkt_tp=..., amt_qty_tp=..., trde_tp=..., stex_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `mrkt_tp` | Market type | 시장구분 | Y | 3 | 000: all, 001: KOSPI, 101: KOSDAQ |
| `amt_qty_tp` | Amount/quantity type | 금액수량구분 | Y | 1 | 1: amount, 2: quantity |
| `trde_tp` | Trade type | 매매구분 | Y | 1 | 0: net buying, 1: buy, 2: sell |
| `stex_tp` | Exchange type | 거래소구분 | Y | 1 | 1: KRX, 2: NXT 3. integrated |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `opaf_invsr_trde` (list) | Intraday trading by investor chart | 장중투자자별매매차트 |  |   |
| `opaf_invsr_trde[].stk_cd` | Stock code | 종목코드 | 20 |   |
| `opaf_invsr_trde[].stk_nm` | Stock name | 종목명 | 40 |   |
| `opaf_invsr_trde[].cur_prc` | Current price | 현재가 | 20 | Unit: KRW, signed number |
| `opaf_invsr_trde[].pre_sig` | Change sign | 대비기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `opaf_invsr_trde[].pred_pre` | Change from previous day | 전일대비 | 20 | Unit: KRW, signed number |
| `opaf_invsr_trde[].flu_rt` | Change rate | 등락률 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `opaf_invsr_trde[].trde_qty` | Volume | 거래량 | 20 | Unit: 1 share |
| `opaf_invsr_trde[].ind_invsr` | Individual investors | 개인투자자 | 20 | Unit: KRW 1 million, 1 share |
| `opaf_invsr_trde[].frgnr_invsr` | Foreign investors | 외국인투자자 | 20 | Unit: KRW 1 million, 1 share |
| `opaf_invsr_trde[].orgn` | Institutions | 기관계 | 20 | Unit: KRW 1 million, 1 share |
| `opaf_invsr_trde[].fnnc_invt` | Financial investment | 금융투자 | 20 | Unit: KRW 1 million, 1 share |
| `opaf_invsr_trde[].insrnc` | Insurance | 보험 | 20 | Unit: KRW 1 million, 1 share |
| `opaf_invsr_trde[].invtrt` | Investment trusts | 투신 | 20 | Unit: KRW 1 million, 1 share |
| `opaf_invsr_trde[].etc_fnnc` | Other financial institutions | 기타금융 | 20 | Unit: KRW 1 million, 1 share |
| `opaf_invsr_trde[].bank` | Banks | 은행 | 20 | Unit: KRW 1 million, 1 share |
| `opaf_invsr_trde[].penfnd_etc` | Pension funds etc. | 연기금등 | 20 | Unit: KRW 1 million, 1 share |
| `opaf_invsr_trde[].samo_fund` | Private equity funds | 사모펀드 | 20 | Unit: KRW 1 million, 1 share |
| `opaf_invsr_trde[].natn` | Government | 국가 | 20 | Unit: KRW 1 million, 1 share |
| `opaf_invsr_trde[].etc_corp` | Other corporations | 기타법인 | 20 | Unit: KRW 1 million, 1 share |

<a id="ka10078"></a>

## `ka10078` · `broker_stock_trading_trend()` — Broker Stock Trading Trend

증권사별종목매매동향요청 · `POST /api/dostk/mrkcond`

```python
api.market.broker_stock_trading_trend(mmcm_cd=..., stk_cd=..., strt_dt=..., end_dt=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `mmcm_cd` | Member firm code | 회원사코드 | Y | 3 | For member firm codes, query ka10102 |
| `stk_cd` | Stock code | 종목코드 | Y | 20 | Exchange-specific stock code (KRX:039490,NXT:039490_NX,SOR:039490_AL) |
| `strt_dt` | Start date | 시작일자 | Y | 8 | YYYYMMDD |
| `end_dt` | End date | 종료일자 | Y | 8 | YYYYMMDD |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `sec_stk_trde_trend` (list) | Stock trading trend by broker | 증권사별종목매매동향 |  |   |
| `sec_stk_trde_trend[].dt` | Date | 일자 | 20 | YYYYMMDD |
| `sec_stk_trde_trend[].cur_prc` | Current price | 현재가 | 20 | Unit: KRW, signed number |
| `sec_stk_trde_trend[].pre_sig` | Change sign | 대비기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `sec_stk_trde_trend[].pred_pre` | Change from previous day | 전일대비 | 20 | Unit: KRW, signed number |
| `sec_stk_trde_trend[].flu_rt` | Change rate | 등락율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `sec_stk_trde_trend[].acc_trde_qty` | Cumulative volume | 누적거래량 | 20 | Unit: 1 share |
| `sec_stk_trde_trend[].netprps_qty` | Net buying quantity | 순매수수량 | 20 | Unit: 1 share |
| `sec_stk_trde_trend[].buy_qty` | Buy quantity | 매수수량 | 20 | Unit: 1 share |
| `sec_stk_trde_trend[].sell_qty` | Sell quantity | 매도수량 | 20 | Unit: 1 share |

<a id="ka10086"></a>

## `ka10086` · `daily_stock_price()` — Daily Stock Price

일별주가요청 · `POST /api/dostk/mrkcond`

```python
api.market.daily_stock_price(stk_cd=..., qry_dt=..., indc_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stk_cd` | Stock code | 종목코드 | Y | 20 | Exchange-specific stock code (KRX:039490,NXT:039490_NX,SOR:039490_AL) |
| `qry_dt` | Query date | 조회일자 | Y | 8 | YYYYMMDD |
| `indc_tp` | Display type | 표시구분 | Y | 1 | 0: quantity, 1: amount (million KRW) |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `daly_stkpc` (list) | Daily stock price | 일별주가 |  |   |
| `daly_stkpc[].date` | Date | 날짜 | 20 | YYYYMMDD |
| `daly_stkpc[].open_pric` | Open price | 시가 | 20 | Unit: KRW, signed number |
| `daly_stkpc[].high_pric` | High price | 고가 | 20 | Unit: KRW, signed number |
| `daly_stkpc[].low_pric` | Low price | 저가 | 20 | Unit: KRW, signed number |
| `daly_stkpc[].close_pric` | Close price | 종가 | 20 | Unit: KRW, signed number |
| `daly_stkpc[].pred_rt` | Ratio vs previous day | 전일비 | 20 | Unit: KRW, signed number |
| `daly_stkpc[].flu_rt` | Change rate | 등락률 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `daly_stkpc[].trde_qty` | Volume | 거래량 | 20 | Unit: 1 share |
| `daly_stkpc[].amt_mn` | Amount (million) | 금액(백만) | 20 | Unit: KRW 1 million |
| `daly_stkpc[].crd_rt` | Credit ratio | 신용비 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `daly_stkpc[].ind` | Individuals | 개인 | 20 | Unit: KRW 1 million, 1 share, signed number |
| `daly_stkpc[].orgn` | Institutions | 기관 | 20 | Unit: KRW 1 million, 1 share, signed number |
| `daly_stkpc[].for_qty` | Foreign quantity | 외인수량 | 20 | Unit: KRW 1 million, 1 share, signed number |
| `daly_stkpc[].frgn` | Foreign brokers | 외국계 | 20 | Unit: KRW 1 million, 1 share, signed number |
| `daly_stkpc[].prm` | Program | 프로그램 | 20 | Unit: KRW 1 million, 1 share, signed number |
| `daly_stkpc[].for_rt` | Foreign ownership ratio | 외인비 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `daly_stkpc[].for_poss` | Foreign holdings | 외인보유 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `daly_stkpc[].for_wght` | Foreign weight | 외인비중 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `daly_stkpc[].for_netprps` | Foreign net buying | 외인순매수 | 20 | Unit: KRW 1 million, 1 share, signed number |
| `daly_stkpc[].orgn_netprps` | Institutions net buying | 기관순매수 | 20 | Unit: KRW 1 million, 1 share, signed number |
| `daly_stkpc[].ind_netprps` | Individuals net buying | 개인순매수 | 20 | Unit: KRW 1 million, 1 share, signed number |
| `daly_stkpc[].crd_remn_rt` | Credit balance rate | 신용잔고율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |

<a id="ka10087"></a>

## `ka10087` · `after_hours_single_price()` — After-Hours Single Price

시간외단일가요청 · `POST /api/dostk/mrkcond`

```python
api.market.after_hours_single_price(stk_cd=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stk_cd` | Stock code | 종목코드 | Y | 6 |   |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `bid_req_base_tm` | Quote remaining quantity base time | 호가잔량기준시간 |  | HHmmss |
| `ovt_sigpric_sel_bid_jub_pre_5` | After-hours single-price ask change from previous 5 | 시간외단일가_매도호가직전대비5 |  | Unit: 1 share, signed number |
| `ovt_sigpric_sel_bid_jub_pre_4` | After-hours single-price ask change from previous 4 | 시간외단일가_매도호가직전대비4 |  | Unit: 1 share, signed number |
| `ovt_sigpric_sel_bid_jub_pre_3` | After-hours single-price ask change from previous 3 | 시간외단일가_매도호가직전대비3 |  | Unit: 1 share, signed number |
| `ovt_sigpric_sel_bid_jub_pre_2` | After-hours single-price ask change from previous 2 | 시간외단일가_매도호가직전대비2 |  | Unit: 1 share, signed number |
| `ovt_sigpric_sel_bid_jub_pre_1` | After-hours single-price ask change from previous 1 | 시간외단일가_매도호가직전대비1 |  | Unit: 1 share, signed number |
| `ovt_sigpric_sel_bid_qty_5` | After-hours single-price ask quantity 5 | 시간외단일가_매도호가수량5 |  | Unit: 1 share |
| `ovt_sigpric_sel_bid_qty_4` | After-hours single-price ask quantity 4 | 시간외단일가_매도호가수량4 |  | Unit: 1 share |
| `ovt_sigpric_sel_bid_qty_3` | After-hours single-price ask quantity 3 | 시간외단일가_매도호가수량3 |  | Unit: 1 share |
| `ovt_sigpric_sel_bid_qty_2` | After-hours single-price ask quantity 2 | 시간외단일가_매도호가수량2 |  | Unit: 1 share |
| `ovt_sigpric_sel_bid_qty_1` | After-hours single-price ask quantity 1 | 시간외단일가_매도호가수량1 |  | Unit: 1 share |
| `ovt_sigpric_sel_bid_5` | After-hours single-price ask price 5 | 시간외단일가_매도호가5 |  | Unit: KRW, signed number |
| `ovt_sigpric_sel_bid_4` | After-hours single-price ask price 4 | 시간외단일가_매도호가4 |  | Unit: KRW, signed number |
| `ovt_sigpric_sel_bid_3` | After-hours single-price ask price 3 | 시간외단일가_매도호가3 |  | Unit: KRW, signed number |
| `ovt_sigpric_sel_bid_2` | After-hours single-price ask price 2 | 시간외단일가_매도호가2 |  | Unit: KRW, signed number |
| `ovt_sigpric_sel_bid_1` | After-hours single-price ask price 1 | 시간외단일가_매도호가1 |  | Unit: KRW, signed number |
| `ovt_sigpric_buy_bid_1` | After-hours single-price bid price 1 | 시간외단일가_매수호가1 |  | Unit: KRW, signed number |
| `ovt_sigpric_buy_bid_2` | After-hours single-price bid price 2 | 시간외단일가_매수호가2 |  | Unit: KRW, signed number |
| `ovt_sigpric_buy_bid_3` | After-hours single-price bid price 3 | 시간외단일가_매수호가3 |  | Unit: KRW, signed number |
| `ovt_sigpric_buy_bid_4` | After-hours single-price bid price 4 | 시간외단일가_매수호가4 |  | Unit: KRW, signed number |
| `ovt_sigpric_buy_bid_5` | After-hours single-price bid price 5 | 시간외단일가_매수호가5 |  | Unit: KRW, signed number |
| `ovt_sigpric_buy_bid_qty_1` | After-hours single-price bid quantity 1 | 시간외단일가_매수호가수량1 |  | Unit: 1 share |
| `ovt_sigpric_buy_bid_qty_2` | After-hours single-price bid quantity 2 | 시간외단일가_매수호가수량2 |  | Unit: 1 share |
| `ovt_sigpric_buy_bid_qty_3` | After-hours single-price bid quantity 3 | 시간외단일가_매수호가수량3 |  | Unit: 1 share |
| `ovt_sigpric_buy_bid_qty_4` | After-hours single-price bid quantity 4 | 시간외단일가_매수호가수량4 |  | Unit: 1 share |
| `ovt_sigpric_buy_bid_qty_5` | After-hours single-price bid quantity 5 | 시간외단일가_매수호가수량5 |  | Unit: 1 share |
| `ovt_sigpric_buy_bid_jub_pre_1` | After-hours single-price bid change from previous 1 | 시간외단일가_매수호가직전대비1 |  | Unit: 1 share, signed number |
| `ovt_sigpric_buy_bid_jub_pre_2` | After-hours single-price bid change from previous 2 | 시간외단일가_매수호가직전대비2 |  | Unit: 1 share, signed number |
| `ovt_sigpric_buy_bid_jub_pre_3` | After-hours single-price bid change from previous 3 | 시간외단일가_매수호가직전대비3 |  | Unit: 1 share, signed number |
| `ovt_sigpric_buy_bid_jub_pre_4` | After-hours single-price bid change from previous 4 | 시간외단일가_매수호가직전대비4 |  | Unit: 1 share, signed number |
| `ovt_sigpric_buy_bid_jub_pre_5` | After-hours single-price bid change from previous 5 | 시간외단일가_매수호가직전대비5 |  | Unit: 1 share, signed number |
| `ovt_sigpric_sel_bid_tot_req` | After-hours single-price ask total remaining quantity | 시간외단일가_매도호가총잔량 |  | Unit: 1 share |
| `ovt_sigpric_buy_bid_tot_req` | After-hours single-price bid total remaining quantity | 시간외단일가_매수호가총잔량 |  | Unit: 1 share |
| `sel_bid_tot_req_jub_pre` | Total ask remaining quantity change from previous | 매도호가총잔량직전대비 |  | Unit: 1 share, signed number |
| `sel_bid_tot_req` | Total ask remaining quantity | 매도호가총잔량 |  | Unit: 1 share |
| `buy_bid_tot_req` | Total bid remaining quantity | 매수호가총잔량 |  | Unit: 1 share |
| `buy_bid_tot_req_jub_pre` | Total bid remaining quantity change vs previous | 매수호가총잔량직전대비 |  | Unit: 1 share, signed number |
| `ovt_sel_bid_tot_req_jub_pre` | After-hours ask total remaining quantity change from previous | 시간외매도호가총잔량직전대비 |  | Unit: 1 share, signed number |
| `ovt_sel_bid_tot_req` | After-hours ask total remaining quantity | 시간외매도호가총잔량 |  | Unit: 1 share |
| `ovt_buy_bid_tot_req` | After-hours bid total remaining quantity | 시간외매수호가총잔량 |  | Unit: 1 share |
| `ovt_buy_bid_tot_req_jub_pre` | After-hours bid total remaining quantity change from previous | 시간외매수호가총잔량직전대비 |  | Unit: 1 share, signed number |
| `ovt_sigpric_cur_prc` | After-hours single-price current price | 시간외단일가_현재가 |  | Unit: KRW, signed number |
| `ovt_sigpric_pred_pre_sig` | After-hours single-price change sign (vs previous day) | 시간외단일가_전일대비기호 |  |   |
| `ovt_sigpric_pred_pre` | After-hours single-price change from previous day | 시간외단일가_전일대비 |  | Unit: KRW, signed number |
| `ovt_sigpric_flu_rt` | After-hours single-price change rate | 시간외단일가_등락률 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `ovt_sigpric_acc_trde_qty` | After-hours single-price cumulative volume | 시간외단일가_누적거래량 |  | Unit: 1 share |

<a id="ka50010"></a>

## `ka50010` · `gold_spot_execution_trend()` — Gold Spot Execution Trend

금현물체결추이 · `POST /api/dostk/mrkcond`

```python
api.market.gold_spot_execution_trend(stk_cd=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stk_cd` | Stock code | 종목코드 | Y | 20 | M04020000 gold 99.99_1kg, M04020100 mini gold 99.99_100g |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `gold_cntr` (list) | Gold spot execution trend | 금현물체결추이 |  |   |
| `gold_cntr[].cntr_pric` | Execution price | 체결가 | 20 | Unit: KRW, signed number |
| `gold_cntr[].pred_pre` | Change from previous day | 전일 대비 | 20 | Unit: KRW, signed number |
| `gold_cntr[].flu_rt` | Change rate | 등락율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `gold_cntr[].trde_qty` | Volume | 누적 거래량 | 20 | Unit: 1 share |
| `gold_cntr[].acc_trde_prica` | Cumulative trading value | 누적 거래대금 | 20 | Unit: KRW |
| `gold_cntr[].cntr_trde_qty` | Execution volume | 거래량(체결량) | 20 | Unit: 1 share |
| `gold_cntr[].tm` | Time | 체결시간 | 20 | HHmmss |
| `gold_cntr[].pre_sig` | Change sign | 전일대비기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `gold_cntr[].pri_sel_bid_unit` | Priority ask price unit | 매도호가 | 20 | Unit: KRW, signed number |
| `gold_cntr[].pri_buy_bid_unit` | Priority bid price unit | 매수호가 | 20 | Unit: KRW, signed number |
| `gold_cntr[].trde_pre` | Volume ratio vs previous day | 전일 거래량 대비 비율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `gold_cntr[].trde_tern_rt` | Trading turnover rate | 전일 거래량 대비 순간 거래량 비율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `gold_cntr[].cntr_str` | Execution strength | 체결강도 | 20 | Unit: %, percentage formatted to 2 decimal places |

<a id="ka50012"></a>

## `ka50012` · `gold_spot_daily_trend()` — Gold Spot Daily Trend

금현물일별추이 · `POST /api/dostk/mrkcond`

```python
api.market.gold_spot_daily_trend(stk_cd=..., base_dt=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stk_cd` | Stock code | 종목코드 | Y | 20 | M04020000 gold 99.99_1kg, M04020100 mini gold 99.99_100g |
| `base_dt` | Base date | 기준일자 | Y | 8 | YYYYMMDD |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `gold_daly_trnsn` (list) | Gold spot daily trend | 금현물일별추이 |  |   |
| `gold_daly_trnsn[].cur_prc` | Current price | 종가 | 20 | Unit: KRW, signed number |
| `gold_daly_trnsn[].pred_pre` | Change from previous day | 전일 대비 | 20 | Unit: KRW, signed number |
| `gold_daly_trnsn[].flu_rt` | Change rate | 등락율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `gold_daly_trnsn[].trde_qty` | Volume | 누적 거래량 | 20 | Unit: 1,000 shares |
| `gold_daly_trnsn[].acc_trde_prica` | Cumulative trading value | 누적 거래대금(백만) | 20 | Unit: KRW 1 million |
| `gold_daly_trnsn[].open_pric` | Open price | 시가 | 20 | Unit: KRW, signed number |
| `gold_daly_trnsn[].high_pric` | High price | 고가 | 20 | Unit: KRW, signed number |
| `gold_daly_trnsn[].low_pric` | Low price | 저가 | 20 | Unit: KRW, signed number |
| `gold_daly_trnsn[].dt` | Date | 일자 | 20 | YYYYMMDD |
| `gold_daly_trnsn[].pre_sig` | Change sign | 전일대비기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `gold_daly_trnsn[].orgn_netprps` | Institutions net buying | 기관 순매수 수량 | 20 | Unit: 1,000 shares |
| `gold_daly_trnsn[].for_netprps` | Foreign net buying | 외국인 순매수 수량 | 20 | Unit: 1,000 shares |
| `gold_daly_trnsn[].ind_netprps` | Individuals net buying | 순매매량(개인) | 20 | Unit: 1,000 shares |

<a id="ka50087"></a>

## `ka50087` · `gold_spot_expected_execution()` — Gold Spot Expected Execution

금현물예상체결 · `POST /api/dostk/mrkcond`

```python
api.market.gold_spot_expected_execution(stk_cd=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stk_cd` | Stock code | 종목코드 | Y | 20 | M04020000 gold 99.99_1kg, M04020100 mini gold 99.99_100g |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `gold_expt_exec` (list) | Gold spot expected execution | 금현물예상체결 |  |   |
| `gold_expt_exec[].exp_cntr_pric` | Expected execution price | 예상 체결가 | 20 | Unit: KRW, signed number |
| `gold_expt_exec[].exp_pred_pre` | Expected execution price change from previous day | 예상 체결가 전일대비 | 20 | Unit: KRW, signed number |
| `gold_expt_exec[].exp_flu_rt` | Expected execution price change rate | 예상 체결가 등락율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `gold_expt_exec[].exp_acc_trde_qty` | Expected executed quantity (cumulative) | 예상 체결 수량(누적) | 20 |   |
| `gold_expt_exec[].exp_cntr_trde_qty` | Expected executed quantity | 예상 체결 수량 | 20 |   |
| `gold_expt_exec[].exp_tm` | Expected execution time | 예상 체결 시간 | 20 | HHmmss |
| `gold_expt_exec[].exp_pre_sig` | Expected execution price change sign | 예상 체결가 전일대비기호 | 20 |   |
| `gold_expt_exec[].stex_tp` | Exchange type | 거래소 구분 |  |   |

<a id="ka50100"></a>

## `ka50100` · `gold_spot_price_info()` — Gold Spot Price Info

금현물 시세정보 · `POST /api/dostk/mrkcond`

```python
api.market.gold_spot_price_info(stk_cd=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stk_cd` | Stock code | 종목코드 | Y | 20 | M04020000: gold 99.99_1kg, M04020100: mini gold 99.99_100g |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 | 20 |   |
| `pred_pre` | Change from previous day | 전일대비 | 20 | Unit: KRW, signed number |
| `flu_rt` | Change rate | 등락율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `trde_qty` | Volume | 거래량 | 20 | Unit: 1 share |
| `open_pric` | Open price | 시가 | 20 | Unit: KRW, signed number |
| `high_pric` | High price | 고가 | 20 | Unit: KRW, signed number |
| `low_pric` | Low price | 저가 | 20 | Unit: KRW, signed number |
| `pred_rt` | Ratio vs previous day | 전일비 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `upl_pric` | Upper limit price | 상한가 | 20 | Unit: KRW, signed number |
| `lst_pric` | Lower limit price | 하한가 | 20 | Unit: KRW, signed number |
| `pred_close_pric` | Previous-day close price | 전일종가 | 20 | Unit: KRW |

<a id="ka50101"></a>

## `ka50101` · `gold_spot_order_book()` — Gold Spot Order Book

금현물 호가 · `POST /api/dostk/mrkcond`

```python
api.market.gold_spot_order_book(stk_cd=..., tic_scope=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stk_cd` | Stock code | 종목코드 | Y | 20 | M04020000 gold 99.99_1kg, M04020100 mini gold 99.99_100g |
| `tic_scope` | Tick range | 틱범위 | Y | 2 | 1: 1 tick, 3: 3 ticks, 5: 5 ticks, 10: 10 ticks, 30: 30 ticks |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `gold_bid` (list) | Gold spot quotes | 금현물호가 |  |   |
| `gold_bid[].cntr_pric` | Execution price | 체결가 | 20 | Unit: KRW, signed number |
| `gold_bid[].pred_pre` | Change from previous day | 전일 대비(원) | 20 | Unit: KRW, signed number |
| `gold_bid[].flu_rt` | Change rate | 등락율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `gold_bid[].trde_qty` | Volume | 누적 거래량 | 20 | Unit: 1 share |
| `gold_bid[].acc_trde_prica` | Cumulative trading value | 누적 거래대금 | 20 | Unit: KRW 1 million |
| `gold_bid[].cntr_trde_qty` | Execution volume | 거래량(체결량) | 20 | Unit: 1 share |
| `gold_bid[].tm` | Time | 체결시간 | 20 | HHmmss |
| `gold_bid[].pre_sig` | Change sign | 전일대비기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `gold_bid[].pri_sel_bid_unit` | Priority ask price unit | 매도호가 | 20 | Unit: KRW, signed number |
| `gold_bid[].pri_buy_bid_unit` | Priority bid price unit | 매수호가 | 20 | Unit: KRW, signed number |
| `gold_bid[].trde_pre` | Volume ratio vs previous day | 전일 거래량 대비 비율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `gold_bid[].trde_tern_rt` | Trading turnover rate | 전일 거래량 대비 순간 거래량 비율 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `gold_bid[].cntr_str` | Execution strength | 체결강도 | 20 | Unit: %, percentage formatted to 2 decimal places |
| `gold_bid[].lpmmcm_nm_1` | LP member firm name 1 | K.O 접근도 | 20 |   |
| `gold_bid[].stex_tp` | Exchange type | 거래소구분 | 20 |   |

<a id="ka90005"></a>

## `ka90005` · `program_trading_by_time()` — Program Trading by Time Slot

프로그램매매추이요청 시간대별 · `POST /api/dostk/mrkcond`

```python
api.market.program_trading_by_time(date=..., amt_qty_tp=..., mrkt_tp=..., min_tic_tp=..., stex_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `date` | Date | 날짜 | Y | 8 | YYYYMMDD |
| `amt_qty_tp` | Amount/quantity type | 금액수량구분 | Y | 1 | 1: amount (million KRW), 2: quantity (thousand shares) |
| `mrkt_tp` | Market type | 시장구분 | Y | 10 | KOSPI- exchange type 1:P00101, 2:P001_NX01, 3:P001_AL01 KOSDAQ- exchange type 1:P10102, 2:P101_NX02, 3:P101_AL02 |
| `min_tic_tp` | Minute/tick type | 분틱구분 | Y | 1 | 0: tick, 1: minute |
| `stex_tp` | Exchange type | 거래소구분 | Y | 1 | 1: KRX, 2: NXT 3. integrated |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `prm_trde_trnsn` (list) | Program trading trend | 프로그램매매추이 |  |   |
| `prm_trde_trnsn[].cntr_tm` | Execution time | 체결시간 | 20 | HHmmss |
| `prm_trde_trnsn[].dfrt_trde_sel` | Arbitrage trading sell | 차익거래매도 | 20 | Unit: KRW 1 million |
| `prm_trde_trnsn[].dfrt_trde_buy` | Arbitrage trading buy | 차익거래매수 | 20 | Unit: KRW 1 million |
| `prm_trde_trnsn[].dfrt_trde_netprps` | Arbitrage trading net buying | 차익거래순매수 | 20 | Unit: KRW 1 million, signed number |
| `prm_trde_trnsn[].ndiffpro_trde_sel` | Non-arbitrage sell | 비차익거래매도 | 20 | Unit: KRW 1 million |
| `prm_trde_trnsn[].ndiffpro_trde_buy` | Non-arbitrage buy | 비차익거래매수 | 20 | Unit: KRW 1 million |
| `prm_trde_trnsn[].ndiffpro_trde_netprps` | Non-arbitrage net buying | 비차익거래순매수 | 20 | Unit: KRW 1 million, signed number |
| `prm_trde_trnsn[].dfrt_trde_sell_qty` | Arbitrage trading sell quantity | 차익거래매도수량 | 20 | Unit: 1,000 shares |
| `prm_trde_trnsn[].dfrt_trde_buy_qty` | Arbitrage trading buy quantity | 차익거래매수수량 | 20 | Unit: 1,000 shares |
| `prm_trde_trnsn[].dfrt_trde_netprps_qty` | Arbitrage trading net buying quantity | 차익거래순매수수량 | 20 | Unit: 1,000 shares, signed number |
| `prm_trde_trnsn[].ndiffpro_trde_sell_qty` | Non-arbitrage sell quantity | 비차익거래매도수량 | 20 | Unit: 1,000 shares |
| `prm_trde_trnsn[].ndiffpro_trde_buy_qty` | Non-arbitrage buy quantity | 비차익거래매수수량 | 20 | Unit: 1,000 shares |
| `prm_trde_trnsn[].ndiffpro_trde_netprps_qty` | Non-arbitrage net buying quantity | 비차익거래순매수수량 | 20 | Unit: 1,000 shares, signed number |
| `prm_trde_trnsn[].all_sel` | Total sell | 전체매도 | 20 | Unit: KRW 1 million |
| `prm_trde_trnsn[].all_buy` | Total buy | 전체매수 | 20 | Unit: KRW 1 million |
| `prm_trde_trnsn[].all_netprps` | Total net buying | 전체순매수 | 20 | Unit: KRW 1 million, signed number |
| `prm_trde_trnsn[].kospi200` | KOSPI200 | KOSPI200 | 20 | Signed number |
| `prm_trde_trnsn[].basis` | Basis | BASIS | 20 | Number formatted to 2 decimal places |

<a id="ka90006"></a>

## `ka90006` · `program_arbitrage_balance()` — Program Arbitrage Balance Trend

프로그램매매차익잔고추이요청 · `POST /api/dostk/mrkcond`

```python
api.market.program_arbitrage_balance(date=..., stex_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `date` | Date | 날짜 | Y | 8 | YYYYMMDD |
| `stex_tp` | Exchange type | 거래소구분 | Y | 1 | 1: KRX, 2: NXT 3. integrated |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `prm_trde_dfrt_remn_trnsn` (list) | Program trading arbitrage balance trend | 프로그램매매차익잔고추이 |  |   |
| `prm_trde_dfrt_remn_trnsn[].dt` | Date | 일자 | 20 | YYYYMMDD |
| `prm_trde_dfrt_remn_trnsn[].buy_dfrt_trde_qty` | Buy arbitrage trading quantity | 매수차익거래수량 | 20 | Unit: 1,000 shares |
| `prm_trde_dfrt_remn_trnsn[].buy_dfrt_trde_amt` | Buy arbitrage trading amount | 매수차익거래금액 | 20 | Unit: KRW 1 million |
| `prm_trde_dfrt_remn_trnsn[].buy_dfrt_trde_irds_amt` | Buy arbitrage trading change amount | 매수차익거래증감액 | 20 | Unit: KRW 1 million, signed number |
| `prm_trde_dfrt_remn_trnsn[].sel_dfrt_trde_qty` | Sell arbitrage trading quantity | 매도차익거래수량 | 20 | Unit: 1,000 shares |
| `prm_trde_dfrt_remn_trnsn[].sel_dfrt_trde_amt` | Sell arbitrage trading amount | 매도차익거래금액 | 20 | Unit: KRW 1 million |
| `prm_trde_dfrt_remn_trnsn[].sel_dfrt_trde_irds_amt` | Sell arbitrage trading change amount | 매도차익거래증감액 | 20 | Unit: KRW 1 million, signed number |

<a id="ka90007"></a>

## `ka90007` · `cumulative_program_trading()` — Cumulative Program Trading Trend

프로그램매매누적추이요청 · `POST /api/dostk/mrkcond`

```python
api.market.cumulative_program_trading(date=..., amt_qty_tp=..., mrkt_tp=..., stex_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `date` | Date | 날짜 | Y | 8 | YYYYMMDD (only data for 1 year back from the end date can be queried) |
| `amt_qty_tp` | Amount/quantity type | 금액수량구분 | Y | 1 | 1: amount, 2: quantity |
| `mrkt_tp` | Market type | 시장구분 | Y | 5 | 0: KOSPI, 1: KOSDAQ |
| `stex_tp` | Exchange type | 거래소구분 | Y | 1 | 1: KRX, 2: NXT, 3: integrated |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `prm_trde_acc_trnsn` (list) | Program trading cumulative trend | 프로그램매매누적추이 |  |   |
| `prm_trde_acc_trnsn[].dt` | Date | 일자 | 20 | YYYYMMDD |
| `prm_trde_acc_trnsn[].kospi200` | KOSPI200 | KOSPI200 | 20 | Signed number |
| `prm_trde_acc_trnsn[].basis` | Basis | BASIS | 20 | Number formatted to 2 decimal places |
| `prm_trde_acc_trnsn[].dfrt_trde_tdy` | Arbitrage trading today | 차익거래당일 | 20 | Unit: KRW 1 million or 1,000 shares, signed number |
| `prm_trde_acc_trnsn[].dfrt_trde_acc` | Arbitrage trading cumulative | 차익거래누적 | 20 | Unit: KRW 1 million or 1,000 shares, signed number |
| `prm_trde_acc_trnsn[].ndiffpro_trde_tdy` | Non-arbitrage trading today | 비차익거래당일 | 20 | Unit: KRW 1 million or 1,000 shares, signed number |
| `prm_trde_acc_trnsn[].ndiffpro_trde_acc` | Non-arbitrage trading cumulative | 비차익거래누적 | 20 | Unit: KRW 1 million or 1,000 shares, signed number |
| `prm_trde_acc_trnsn[].all_tdy` | Total today | 전체당일 | 20 | Unit: KRW 1 million or 1,000 shares, signed number |
| `prm_trde_acc_trnsn[].all_acc` | Total cumulative | 전체누적 | 20 | Unit: KRW 1 million or 1,000 shares, signed number |

<a id="ka90008"></a>

## `ka90008` · `program_trading_by_stock_time()` — Program Trading by Stock and Time Slot

종목시간별프로그램매매추이요청 · `POST /api/dostk/mrkcond`

```python
api.market.program_trading_by_stock_time(amt_qty_tp=..., stk_cd=..., date=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `amt_qty_tp` | Amount/quantity type | 금액수량구분 | Y | 1 | 1: amount, 2: quantity |
| `stk_cd` | Stock code | 종목코드 | Y | 6 | Exchange-specific stock code (KRX:039490,NXT:039490_NX,SOR:039490_AL) |
| `date` | Date | 날짜 | Y | 8 | YYYYMMDD |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `stk_tm_prm_trde_trnsn` (list) | Intraday program trading trend by stock | 종목시간별프로그램매매추이 |  |   |
| `stk_tm_prm_trde_trnsn[].tm` | Time | 시간 | 20 | HHmmss |
| `stk_tm_prm_trde_trnsn[].cur_prc` | Current price | 현재가 | 20 | Unit: KRW, signed number |
| `stk_tm_prm_trde_trnsn[].pre_sig` | Change sign | 대비기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `stk_tm_prm_trde_trnsn[].pred_pre` | Change from previous day | 전일대비 | 20 | Unit: KRW, signed number |
| `stk_tm_prm_trde_trnsn[].flu_rt` | Change rate | 등락율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `stk_tm_prm_trde_trnsn[].trde_qty` | Volume | 거래량 | 20 | Unit: 1 share |
| `stk_tm_prm_trde_trnsn[].prm_sell_amt` | Program sell amount | 프로그램매도금액 | 20 | Unit: KRW 1 million |
| `stk_tm_prm_trde_trnsn[].prm_buy_amt` | Program buy amount | 프로그램매수금액 | 20 | Unit: KRW 1 million |
| `stk_tm_prm_trde_trnsn[].prm_netprps_amt` | Program net buying amount | 프로그램순매수금액 | 20 | Unit: KRW 1 million, signed number |
| `stk_tm_prm_trde_trnsn[].prm_netprps_amt_irds` | Program net buying amount change | 프로그램순매수금액증감 | 20 | Unit: KRW 1 million, signed number |
| `stk_tm_prm_trde_trnsn[].prm_sell_qty` | Program sell quantity | 프로그램매도수량 | 20 | Unit: 1 share |
| `stk_tm_prm_trde_trnsn[].prm_buy_qty` | Program buy quantity | 프로그램매수수량 | 20 | Unit: 1 share |
| `stk_tm_prm_trde_trnsn[].prm_netprps_qty` | Program net buying quantity | 프로그램순매수수량 | 20 | Unit: 1 share, signed number |
| `stk_tm_prm_trde_trnsn[].prm_netprps_qty_irds` | Program net buying quantity change | 프로그램순매수수량증감 | 20 | Unit: 1 share, signed number |
| `stk_tm_prm_trde_trnsn[].base_pric_tm` | Base price time | 기준가시간 | 20 | HHmmss |
| `stk_tm_prm_trde_trnsn[].dbrt_trde_rpy_sum` | Securities lending repaid shares total | 대차거래상환주수합 | 20 |   |
| `stk_tm_prm_trde_trnsn[].remn_rcvord_sum` | Balance received order total | 잔고수주합 | 20 |   |
| `stk_tm_prm_trde_trnsn[].stex_tp` | Exchange type | 거래소구분 | 20 | KRX , NXT , integrated |

<a id="ka90010"></a>

## `ka90010` · `program_trading_by_date()` — Program Trading by Date

프로그램매매추이요청 일자별 · `POST /api/dostk/mrkcond`

```python
api.market.program_trading_by_date(date=..., amt_qty_tp=..., mrkt_tp=..., min_tic_tp=..., stex_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `date` | Date | 날짜 | Y | 8 | YYYYMMDD |
| `amt_qty_tp` | Amount/quantity type | 금액수량구분 | Y | 1 | 1: amount (million KRW), 2: quantity (thousand shares) |
| `mrkt_tp` | Market type | 시장구분 | Y | 10 | KOSPI- exchange type 1:P00101, 2:P001_NX01, 3:P001_AL01 KOSDAQ- exchange type 1:P10102, 2:P101_NX02, 3:P001_AL02 |
| `min_tic_tp` | Minute/tick type | 분틱구분 | Y | 1 | 0: tick, 1: minute |
| `stex_tp` | Exchange type | 거래소구분 | Y | 1 | 1: KRX, 2: NXT 3. integrated |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `prm_trde_trnsn` (list) | Program trading trend | 프로그램매매추이 |  |   |
| `prm_trde_trnsn[].cntr_tm` | Execution time | 체결시간 | 20 | YYYYMMDDHHmmss |
| `prm_trde_trnsn[].dfrt_trde_sel` | Arbitrage trading sell | 차익거래매도 | 20 | Unit: KRW 1 million |
| `prm_trde_trnsn[].dfrt_trde_buy` | Arbitrage trading buy | 차익거래매수 | 20 | Unit: KRW 1 million |
| `prm_trde_trnsn[].dfrt_trde_netprps` | Arbitrage trading net buying | 차익거래순매수 | 20 | Unit: KRW 1 million, signed number |
| `prm_trde_trnsn[].ndiffpro_trde_sel` | Non-arbitrage sell | 비차익거래매도 | 20 | Unit: KRW 1 million |
| `prm_trde_trnsn[].ndiffpro_trde_buy` | Non-arbitrage buy | 비차익거래매수 | 20 | Unit: KRW 1 million |
| `prm_trde_trnsn[].ndiffpro_trde_netprps` | Non-arbitrage net buying | 비차익거래순매수 | 20 | Unit: KRW 1 million, signed number |
| `prm_trde_trnsn[].dfrt_trde_sell_qty` | Arbitrage trading sell quantity | 차익거래매도수량 | 20 | Unit: 1,000 shares |
| `prm_trde_trnsn[].dfrt_trde_buy_qty` | Arbitrage trading buy quantity | 차익거래매수수량 | 20 | Unit: 1,000 shares |
| `prm_trde_trnsn[].dfrt_trde_netprps_qty` | Arbitrage trading net buying quantity | 차익거래순매수수량 | 20 | Unit: 1,000 shares, signed number |
| `prm_trde_trnsn[].ndiffpro_trde_sell_qty` | Non-arbitrage sell quantity | 비차익거래매도수량 | 20 | Unit: 1,000 shares |
| `prm_trde_trnsn[].ndiffpro_trde_buy_qty` | Non-arbitrage buy quantity | 비차익거래매수수량 | 20 | Unit: 1,000 shares |
| `prm_trde_trnsn[].ndiffpro_trde_netprps_qty` | Non-arbitrage net buying quantity | 비차익거래순매수수량 | 20 | Unit: 1,000 shares, signed number |
| `prm_trde_trnsn[].all_sel` | Total sell | 전체매도 | 20 | Unit: KRW 1 million |
| `prm_trde_trnsn[].all_buy` | Total buy | 전체매수 | 20 | Unit: KRW 1 million |
| `prm_trde_trnsn[].all_netprps` | Total net buying | 전체순매수 | 20 | Unit: KRW 1 million, signed number |
| `prm_trde_trnsn[].kospi200` | KOSPI200 | KOSPI200 | 20 | Signed number formatted to 2 decimal places |
| `prm_trde_trnsn[].basis` | Basis | BASIS | 20 | Number formatted to 2 decimal places |

<a id="ka90013"></a>

## `ka90013` · `program_trading_by_stock_day()` — Program Trading by Stock and Day

종목일별프로그램매매추이요청 · `POST /api/dostk/mrkcond`

```python
api.market.program_trading_by_stock_day(stk_cd=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `amt_qty_tp` | Amount/quantity type | 금액수량구분 |  | 1 | 1: amount, 2: quantity |
| `stk_cd` | Stock code | 종목코드 | Y | 20 | Exchange-specific stock code (KRX:039490,NXT:039490_NX,SOR:039490_AL) |
| `date` | Date | 날짜 |  | 8 | YYYYMMDD |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `stk_daly_prm_trde_trnsn` (list) | Daily program trading trend by stock | 종목일별프로그램매매추이 |  |   |
| `stk_daly_prm_trde_trnsn[].dt` | Date | 일자 | 20 | YYYYMMDD |
| `stk_daly_prm_trde_trnsn[].cur_prc` | Current price | 현재가 | 20 | Unit: KRW, signed number |
| `stk_daly_prm_trde_trnsn[].pre_sig` | Change sign | 대비기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `stk_daly_prm_trde_trnsn[].pred_pre` | Change from previous day | 전일대비 | 20 | Unit: KRW, signed number |
| `stk_daly_prm_trde_trnsn[].flu_rt` | Change rate | 등락율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `stk_daly_prm_trde_trnsn[].trde_qty` | Volume | 거래량 | 20 | Unit: 1 share |
| `stk_daly_prm_trde_trnsn[].prm_sell_amt` | Program sell amount | 프로그램매도금액 | 20 | Unit: KRW 1 million |
| `stk_daly_prm_trde_trnsn[].prm_buy_amt` | Program buy amount | 프로그램매수금액 | 20 | Unit: KRW 1 million |
| `stk_daly_prm_trde_trnsn[].prm_netprps_amt` | Program net buying amount | 프로그램순매수금액 | 20 | Unit: KRW 1 million, signed number |
| `stk_daly_prm_trde_trnsn[].prm_netprps_amt_irds` | Program net buying amount change | 프로그램순매수금액증감 | 20 | Unit: KRW 1 million, signed number |
| `stk_daly_prm_trde_trnsn[].prm_sell_qty` | Program sell quantity | 프로그램매도수량 | 20 | Unit: 1 share |
| `stk_daly_prm_trde_trnsn[].prm_buy_qty` | Program buy quantity | 프로그램매수수량 | 20 | Unit: 1 share |
| `stk_daly_prm_trde_trnsn[].prm_netprps_qty` | Program net buying quantity | 프로그램순매수수량 | 20 | Unit: 1 share, signed number |
| `stk_daly_prm_trde_trnsn[].prm_netprps_qty_irds` | Program net buying quantity change | 프로그램순매수수량증감 | 20 | Unit: 1 share, signed number |
| `stk_daly_prm_trde_trnsn[].base_pric_tm` | Base price time | 기준가시간 | 20 | HHmmss |
| `stk_daly_prm_trde_trnsn[].dbrt_trde_rpy_sum` | Securities lending repaid shares total | 대차거래상환주수합 | 20 |   |
| `stk_daly_prm_trde_trnsn[].remn_rcvord_sum` | Balance received order total | 잔고수주합 | 20 |   |
| `stk_daly_prm_trde_trnsn[].stex_tp` | Exchange type | 거래소구분 | 20 | KRX , NXT , integrated |
