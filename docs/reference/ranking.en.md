---
seo_title: "Kiwoom REST API Ranking TR fields — api.ranking"
description: "Fields of 23 Kiwoom REST API Ranking TRs (ka10020, ka10021, ka10022, ...): field ID, English/Korean name, required, length, description and a Python call."
---

<!-- Generated file — do not edit by hand. `python scripts/gen_docs.py` rebuilds it from the TR catalog (kiwoom_client.spec) and scripts/reference_en/*.json. -->

# `api.ranking` — Ranking

Request and response fields come from the TR catalog built from Kiwoom's official REST API spec ([source and license](https://github.com/younghwan91/kiwoom-client/blob/main/src/kiwoom_client/spec/SOURCE.md), Apache-2.0): field ID, Korean name, required, length and description. The **Name** column and the English descriptions are this project's own translation; a description still shown in Korean has no translation yet. When a meaning is unclear, the [Kiwoom REST API portal](https://openapi.kiwoom.com) is the reference (common coded values: `kiwoom_client.codes`). Pass every value as a string.

The common headers (`api-id`, `cont-yn`, `next-key`, `authorization`) are filled in by the library — for continuation use the method's `cont_yn` / `next_key` arguments or `request_all()`.

| api_id | Method | Name | Korean name |
|---|---|---|---|
| [`ka10020`](#ka10020) | `top_order_book_volume()` | Top Order Book Volume | 호가잔량상위요청 |
| [`ka10021`](#ka10021) | `sudden_order_book_increase()` | Sudden Order Book Increase | 호가잔량급증요청 |
| [`ka10022`](#ka10022) | `sudden_order_ratio_increase()` | Sudden Order Ratio Increase | 잔량율급증요청 |
| [`ka10023`](#ka10023) | `sudden_volume_increase()` | Sudden Volume Increase | 거래량급증요청 |
| [`ka10027`](#ka10027) | `top_change_rate()` | Top Change Rate vs Previous Day | 전일대비등락률상위요청 |
| [`ka10029`](#ka10029) | `top_expected_change_rate()` | Top Expected Execution Change Rate | 예상체결등락률상위요청 |
| [`ka10030`](#ka10030) | `top_volume_today()` | Top Volume Today | 당일거래량상위요청 |
| [`ka10031`](#ka10031) | `top_volume_yesterday()` | Top Volume Yesterday | 전일거래량상위요청 |
| [`ka10032`](#ka10032) | `top_trading_value()` | Top Trading Value | 거래대금상위요청 |
| [`ka10033`](#ka10033) | `top_credit_ratio()` | Top Credit Ratio | 신용비율상위요청 |
| [`ka10034`](#ka10034) | `top_foreign_trades_by_period()` | Top Foreign Trades by Period | 외인기간별매매상위요청 |
| [`ka10035`](#ka10035) | `top_foreign_consecutive_buy()` | Top Foreign Consecutive Net Buy | 외인연속순매매상위요청 |
| [`ka10036`](#ka10036) | `top_foreign_limit_increase()` | Top Foreign Limit Exhaustion Rate Increase | 외인한도소진율증가상위 |
| [`ka10037`](#ka10037) | `top_foreign_broker_trading()` | Top Foreign Holding Broker Trading | 외국계창구매매상위요청 |
| [`ka10038`](#ka10038) | `broker_ranking_by_stock()` | Broker Ranking by Stock | 종목별증권사순위요청 |
| [`ka10039`](#ka10039) | `top_broker_by_stock()` | Top Broker by Stock | 증권사별매매상위요청 |
| [`ka10040`](#ka10040) | `main_brokers_today()` | Main Brokers Today | 당일주요거래원요청 |
| [`ka10042`](#ka10042) | `top_net_buying_brokers()` | Top Net Buying Brokers | 순매수거래원순위요청 |
| [`ka10053`](#ka10053) | `departed_brokers_today()` | Departed Brokers Today | 당일상위이탈원요청 |
| [`ka10062`](#ka10062) | `same_day_net_buying_rank()` | Same Day Net Buying Rank | 동일순매매순위요청 |
| [`ka10065`](#ka10065) | `top_intraday_investor_trading()` | Top Intraday Investor Trading by Time | 장중투자자별매매상위요청 |
| [`ka10098`](#ka10098) | `after_hours_change_rate_rank()` | After Hours Change Rate Rank | 시간외단일가등락율순위요청 |
| [`ka90009`](#ka90009) | `top_foreign_institution_trades()` | Top Foreign Institution Trades | 외국인기관매매상위요청 |

<a id="ka10020"></a>

## `ka10020` · `top_order_book_volume()` — Top Order Book Volume

호가잔량상위요청 · `POST /api/dostk/rkinfo`

```python
api.ranking.top_order_book_volume(mrkt_tp=..., sort_tp=..., trde_qty_tp=..., stk_cnd=..., crd_cnd=..., stex_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `mrkt_tp` | Market type | 시장구분 | Y | 3 | 001: KOSPI, 101: KOSDAQ |
| `sort_tp` | Sort type | 정렬구분 | Y | 1 | 1: by net buy remaining quantity, 2: by net sell remaining quantity, 3: by buy ratio, 4: by sell ratio |
| `trde_qty_tp` | Volume type | 거래량구분 | Y | 4 | 0000: before market open (0 shares or more), 0010: 10,000 shares or more, 0050: 50,000 shares or more, 00100: 100,000 shares or more |
| `stk_cnd` | Stock condition | 종목조건 | Y | 1 | 0: query all, 1: exclude administrative issues, 5: exclude margin 100%, 6: margin 100% only, 7: margin 40% only, 8: margin 30% only, 9: margin 20% only |
| `crd_cnd` | Credit condition | 신용조건 | Y | 1 | 0: query all, 1: credit margin loan group A, 2: credit margin loan group B, 3: credit margin loan group C, 4: credit margin loan group D, 7: credit margin loan group E, 9: all credit margin loans |
| `stex_tp` | Exchange type | 거래소구분 | Y | 1 | 1: KRX, 2: NXT 3. integrated |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `bid_req_upper` (list) | Top quote remaining quantity | 호가잔량상위 |  |   |
| `bid_req_upper[].stk_cd` | Stock code | 종목코드 | 20 |   |
| `bid_req_upper[].stk_nm` | Stock name | 종목명 | 40 |   |
| `bid_req_upper[].cur_prc` | Current price | 현재가 | 20 | Unit: KRW, signed number |
| `bid_req_upper[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `bid_req_upper[].pred_pre` | Change from previous day | 전일대비 | 20 | Unit: KRW, signed number |
| `bid_req_upper[].trde_qty` | Volume | 거래량 | 20 | Unit: 1 share |
| `bid_req_upper[].tot_sel_req` | Total ask remaining quantity | 총매도잔량 | 20 | Unit: 1 share |
| `bid_req_upper[].tot_buy_req` | Total bid remaining quantity | 총매수잔량 | 20 | Unit: 1 share |
| `bid_req_upper[].netprps_req` | Net buying remaining quantity | 순매수잔량 | 20 | Unit: 1 share |
| `bid_req_upper[].buy_rt` | Buy ratio | 매수비율 | 20 | Unit: %, percentage formatted to 2 decimal places |

<a id="ka10021"></a>

## `ka10021` · `sudden_order_book_increase()` — Sudden Order Book Increase

호가잔량급증요청 · `POST /api/dostk/rkinfo`

```python
api.ranking.sudden_order_book_increase(mrkt_tp=..., trde_tp=..., sort_tp=..., tm_tp=..., trde_qty_tp=..., stk_cnd=..., stex_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `mrkt_tp` | Market type | 시장구분 | Y | 3 | 001: KOSPI, 101: KOSDAQ |
| `trde_tp` | Trade type | 매매구분 | Y | 1 | 1: bid remaining quantity, 2: ask remaining quantity |
| `sort_tp` | Sort type | 정렬구분 | Y | 1 | 1: surge amount, 2: surge rate |
| `tm_tp` | Time type | 시간구분 | Y | 2 | Enter minutes |
| `trde_qty_tp` | Volume type | 거래량구분 | Y | 4 | 1: 1,000 shares or more, 5: 5,000 shares or more, 10: 10,000 shares or more, 50: 50,000 shares or more, 100: 100,000 shares or more |
| `stk_cnd` | Stock condition | 종목조건 | Y | 1 | 0: query all, 1: exclude administrative issues, 5: exclude margin 100%, 6: margin 100% only, 7: margin 40% only, 8: margin 30% only, 9: margin 20% only |
| `stex_tp` | Exchange type | 거래소구분 | Y | 1 | 1: KRX, 2: NXT 3. integrated |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `bid_req_sdnin` (list) | Quote remaining quantity surge | 호가잔량급증 |  |   |
| `bid_req_sdnin[].stk_cd` | Stock code | 종목코드 | 20 |   |
| `bid_req_sdnin[].stk_nm` | Stock name | 종목명 | 40 |   |
| `bid_req_sdnin[].cur_prc` | Current price | 현재가 | 20 | Unit: KRW, signed number |
| `bid_req_sdnin[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `bid_req_sdnin[].pred_pre` | Change from previous day | 전일대비 | 20 | Unit: KRW, signed number |
| `bid_req_sdnin[].int` | Base ratio | 기준량 | 20 | Unit: 1 share |
| `bid_req_sdnin[].now` | Current | 현재 | 20 | Unit: 1 share |
| `bid_req_sdnin[].sdnin_qty` | Surge quantity | 급증수량 | 20 | Unit: 1 share |
| `bid_req_sdnin[].sdnin_rt` | Surge rate | 급증률 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `bid_req_sdnin[].tot_buy_qty` | Total buy quantity | 총매수량 | 20 | Unit: 1 share |

<a id="ka10022"></a>

## `ka10022` · `sudden_order_ratio_increase()` — Sudden Order Ratio Increase

잔량율급증요청 · `POST /api/dostk/rkinfo`

```python
api.ranking.sudden_order_ratio_increase(mrkt_tp=..., rt_tp=..., tm_tp=..., trde_qty_tp=..., stk_cnd=..., stex_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `mrkt_tp` | Market type | 시장구분 | Y | 3 | 001: KOSPI, 101: KOSDAQ |
| `rt_tp` | Ratio type | 비율구분 | Y | 1 | 1: buy/sell ratio, 2: sell/buy ratio |
| `tm_tp` | Time type | 시간구분 | Y | 2 | Enter minutes |
| `trde_qty_tp` | Volume type | 거래량구분 | Y | 1 | 5: 5,000 shares or more, 10: 10,000 shares or more, 50: 50,000 shares or more, 100: 100,000 shares or more |
| `stk_cnd` | Stock condition | 종목조건 | Y | 1 | 0: query all, 1: exclude administrative issues, 5: exclude margin 100%, 6: margin 100% only, 7: margin 40% only, 8: margin 30% only, 9: margin 20% only |
| `stex_tp` | Exchange type | 거래소구분 | Y | 1 | 1: KRX, 2: NXT 3. integrated |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `req_rt_sdnin` (list) | Remaining quantity ratio surge | 잔량율급증 |  |   |
| `req_rt_sdnin[].stk_cd` | Stock code | 종목코드 | 20 |   |
| `req_rt_sdnin[].stk_nm` | Stock name | 종목명 | 40 |   |
| `req_rt_sdnin[].cur_prc` | Current price | 현재가 | 20 | Unit: KRW, signed number |
| `req_rt_sdnin[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `req_rt_sdnin[].pred_pre` | Change from previous day | 전일대비 | 20 | Unit: KRW, signed number |
| `req_rt_sdnin[].int` | Base ratio | 기준률 | 20 | Unit: %, percentage formatted to 2 decimal places |
| `req_rt_sdnin[].now_rt` | Current ratio | 현재비율 | 20 | Unit: %, percentage formatted to 2 decimal places |
| `req_rt_sdnin[].sdnin_rt` | Surge rate | 급증률 | 20 | Unit: %, percentage formatted to 2 decimal places |
| `req_rt_sdnin[].tot_sel_req` | Total ask remaining quantity | 총매도잔량 | 20 | Unit: 1 share |
| `req_rt_sdnin[].tot_buy_req` | Total bid remaining quantity | 총매수잔량 | 20 | Unit: 1 share |

<a id="ka10023"></a>

## `ka10023` · `sudden_volume_increase()` — Sudden Volume Increase

거래량급증요청 · `POST /api/dostk/rkinfo`

```python
api.ranking.sudden_volume_increase(mrkt_tp=..., sort_tp=..., tm_tp=..., trde_qty_tp=..., stk_cnd=..., pric_tp=..., stex_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `mrkt_tp` | Market type | 시장구분 | Y | 3 | 000: all, 001: KOSPI, 101: KOSDAQ |
| `sort_tp` | Sort type | 정렬구분 | Y | 1 | 1: surge amount, 2: surge rate, 3: sharp decrease amount, 4: sharp decrease rate |
| `tm_tp` | Time type | 시간구분 | Y | 1 | 1: minute, 2: previous day |
| `trde_qty_tp` | Volume type | 거래량구분 | Y | 1 | 5: 5,000 shares or more, 10: 10,000 shares or more, 50: 50,000 shares or more, 100: 100,000 shares or more, 200: 200,000 shares or more, 300: 300,000 shares or more, 500: 500,000 shares or more, 1000: 1,000,000 shares or more |
| `tm` | Time | 시간 |  | 2 | Enter minutes |
| `stk_cnd` | Stock condition | 종목조건 | Y | 1 | 0: query all, 1: exclude administrative issues, 3: exclude preferred stocks, 11: exclude liquidation-trading stocks, 4: exclude administrative issues and preferred stocks, 5: exclude margin 100%, 6: margin 100% only, 13: margin 60% only, 12: margin 50% only, 7: margin 40% only, 8: margin 30% only, 9: margin 20% only, 17: exclude ETN, 14: exclude ETF, 18: exclude ETF+ETN, 15: exclude SPAC, 20: exclude ETF+ETN+SPAC |
| `pric_tp` | Price type | 가격구분 | Y | 1 | 0: query all, 2: 50,000 KRW or more, 5: 10,000 KRW or more, 6: 5,000 KRW or more, 8: 1,000 KRW or more, 9: 100,000 KRW or more |
| `stex_tp` | Exchange type | 거래소구분 | Y | 1 | 1: KRX, 2: NXT 3. integrated |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `trde_qty_sdnin` (list) | Volume surge | 거래량급증 |  |   |
| `trde_qty_sdnin[].stk_cd` | Stock code | 종목코드 | 20 |   |
| `trde_qty_sdnin[].stk_nm` | Stock name | 종목명 | 40 |   |
| `trde_qty_sdnin[].cur_prc` | Current price | 현재가 | 20 | Unit: KRW, signed number |
| `trde_qty_sdnin[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `trde_qty_sdnin[].pred_pre` | Change from previous day | 전일대비 | 20 | Unit: KRW, signed number |
| `trde_qty_sdnin[].flu_rt` | Change rate | 등락률 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `trde_qty_sdnin[].prev_trde_qty` | Previous volume | 이전거래량 | 20 | Unit: 1 share |
| `trde_qty_sdnin[].now_trde_qty` | Current volume | 현재거래량 | 20 | Unit: 1 share |
| `trde_qty_sdnin[].sdnin_qty` | Surge quantity | 급증량 | 20 | Unit: 1 share, signed number |
| `trde_qty_sdnin[].sdnin_rt` | Surge rate | 급증률 | 20 | Unit: %, signed percentage formatted to 2 decimal places |

<a id="ka10027"></a>

## `ka10027` · `top_change_rate()` — Top Change Rate vs Previous Day

전일대비등락률상위요청 · `POST /api/dostk/rkinfo`

```python
api.ranking.top_change_rate(mrkt_tp=..., sort_tp=..., trde_qty_cnd=..., stk_cnd=..., crd_cnd=..., updown_incls=..., pric_cnd=..., trde_prica_cnd=..., stex_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `mrkt_tp` | Market type | 시장구분 | Y | 3 | 000: all, 001: KOSPI, 101: KOSDAQ |
| `sort_tp` | Sort type | 정렬구분 | Y | 1 | 1: rise rate, 2: rise amount, 3: fall rate, 4: fall amount, 5: unchanged |
| `trde_qty_cnd` | Volume condition | 거래량조건 | Y | 5 | 0000: query all, 0010: 10,000 shares or more, 0050: 50,000 shares or more, 0100: 100,000 shares or more, 0150: 150,000 shares or more, 0200: 200,000 shares or more, 0300: 300,000 shares or more, 0500: 500,000 shares or more, 1000: 1,000,000 shares or more |
| `stk_cnd` | Stock condition | 종목조건 | Y | 2 | 0: query all, 1: exclude administrative issues, 4: exclude preferred stocks + administrative issues, 3: exclude preferred stocks, 5: exclude margin 100%, 6: margin 100% only, 7: margin 40% only, 8: margin 30% only, 9: margin 20% only, 11: exclude liquidation-trading stocks, 12: margin 50% only, 13: margin 60% only, 14: exclude ETF, 15: exclude SPAC, 16: exclude ETF+ETN |
| `crd_cnd` | Credit condition | 신용조건 | Y | 1 | 0: query all, 1: credit margin loan group A, 2: credit margin loan group B, 3: credit margin loan group C, 4: credit margin loan group D, 7: credit margin loan group E, 9: all credit margin loans |
| `updown_incls` | Include upper/lower limit | 상하한포함 | Y | 2 | 0: exclude, 1: include |
| `pric_cnd` | Price condition | 가격조건 | Y | 2 | 0: query all, 1: under 1,000 KRW, 2: 1,000~2,000 KRW, 3: 2,000~5,000 KRW, 4: 5,000~10,000 KRW, 5: 10,000 KRW or more, 8: 1,000 KRW or more, 10: under 10,000 KRW |
| `trde_prica_cnd` | Trading value condition | 거래대금조건 | Y | 4 | 0: query all, 3: 30 million KRW or more, 5: 50 million KRW or more, 10: 100 million KRW or more, 30: 300 million KRW or more, 50: 500 million KRW or more, 100: 1 billion KRW or more, 300: 3 billion KRW or more, 500: 5 billion KRW or more, 1000: 10 billion KRW or more, 3000: 30 billion KRW or more, 5000: 50 billion KRW or more |
| `stex_tp` | Exchange type | 거래소구분 | Y | 1 | 1: KRX, 2: NXT 3. integrated |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `pred_pre_flu_rt_upper` (list) | Top change rate vs previous day | 전일대비등락률상위 |  |   |
| `pred_pre_flu_rt_upper[].stk_cls` | Stock classification | 종목분류 | 20 |   |
| `pred_pre_flu_rt_upper[].stk_cd` | Stock code | 종목코드 | 20 |   |
| `pred_pre_flu_rt_upper[].stk_nm` | Stock name | 종목명 | 40 |   |
| `pred_pre_flu_rt_upper[].cur_prc` | Current price | 현재가 | 20 | Unit: KRW, signed number |
| `pred_pre_flu_rt_upper[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `pred_pre_flu_rt_upper[].pred_pre` | Change from previous day | 전일대비 | 20 | Unit: KRW, signed number |
| `pred_pre_flu_rt_upper[].flu_rt` | Change rate | 등락률 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `pred_pre_flu_rt_upper[].sel_req` | Sell remaining quantity | 매도잔량 | 20 | Unit: 1 share |
| `pred_pre_flu_rt_upper[].buy_req` | Bid remaining quantity | 매수잔량 | 20 | Unit: 1 share |
| `pred_pre_flu_rt_upper[].now_trde_qty` | Current volume | 현재거래량 | 20 | Unit: 1 share |
| `pred_pre_flu_rt_upper[].cntr_str` | Execution strength | 체결강도 | 20 | Unit: %, percentage formatted to 2 decimal places |
| `pred_pre_flu_rt_upper[].cnt` | Count | 횟수 | 20 |   |

<a id="ka10029"></a>

## `ka10029` · `top_expected_change_rate()` — Top Expected Execution Change Rate

예상체결등락률상위요청 · `POST /api/dostk/rkinfo`

```python
api.ranking.top_expected_change_rate(mrkt_tp=..., sort_tp=..., trde_qty_cnd=..., stk_cnd=..., crd_cnd=..., pric_cnd=..., stex_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `mrkt_tp` | Market type | 시장구분 | Y | 3 | 000: all, 001: KOSPI, 101: KOSDAQ |
| `sort_tp` | Sort type | 정렬구분 | Y | 1 | 1: rise rate, 2: rise amount, 3: unchanged, 4: fall rate, 5: fall amount, 6: executed quantity, 7: upper limit, 8: lower limit |
| `trde_qty_cnd` | Volume condition | 거래량조건 | Y | 5 | 0: query all, 1;1,000 shares or more, 3: 3,000 shares, 5: 5,000 shares, 10: 10,000 shares or more, 50: 50,000 shares or more, 100: 100,000 shares or more |
| `stk_cnd` | Stock condition | 종목조건 | Y | 2 | 0: query all, 1: exclude administrative issues, 3: exclude preferred stocks, 4: exclude administrative issues and preferred stocks, 5: exclude margin 100%, 6: margin 100% only, 7: margin 40% only, 8: margin 30% only, 9: margin 20% only, 11: exclude liquidation-trading stocks, 12: margin 50% only, 13: margin 60% only, 14: exclude ETF, 15: exclude SPAC, 16: exclude ETF+ETN |
| `crd_cnd` | Credit condition | 신용조건 | Y | 1 | 0: query all, 1: credit margin loan group A, 2: credit margin loan group B, 3: credit margin loan group C, 4: credit margin loan group D, 5: exclude credit limit exceeded, 7: credit margin loan group E, 8: credit stock loan, 9: all credit margin loans |
| `pric_cnd` | Price condition | 가격조건 | Y | 2 | 0: query all, 1: under 1,000 KRW, 2: 1,000~2,000 KRW, 3: 2,000~5,000 KRW, 4: 5,000~10,000 KRW, 5: 10,000 KRW or more, 8: 1,000 KRW or more, 10: under 10,000 KRW |
| `stex_tp` | Exchange type | 거래소구분 | Y | 1 | 1: KRX, 2: NXT 3. integrated |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `exp_cntr_flu_rt_upper` (list) | Top expected execution change rate | 예상체결등락률상위 |  |   |
| `exp_cntr_flu_rt_upper[].stk_cd` | Stock code | 종목코드 | 20 |   |
| `exp_cntr_flu_rt_upper[].stk_nm` | Stock name | 종목명 | 40 |   |
| `exp_cntr_flu_rt_upper[].exp_cntr_pric` | Expected execution price | 예상체결가 | 20 | Unit: KRW, signed number |
| `exp_cntr_flu_rt_upper[].base_pric` | Base price | 기준가 | 20 | Unit: KRW, signed number |
| `exp_cntr_flu_rt_upper[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `exp_cntr_flu_rt_upper[].pred_pre` | Change from previous day | 전일대비 | 20 | Unit: KRW, signed number |
| `exp_cntr_flu_rt_upper[].flu_rt` | Change rate | 등락률 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `exp_cntr_flu_rt_upper[].exp_cntr_qty` | Expected executed quantity | 예상체결량 | 20 | Unit: 1 share |
| `exp_cntr_flu_rt_upper[].sel_req` | Sell remaining quantity | 매도잔량 | 20 | Unit: 1 share |
| `exp_cntr_flu_rt_upper[].sel_bid` | Ask price | 매도호가 | 20 | Unit: KRW, signed number |
| `exp_cntr_flu_rt_upper[].buy_bid` | Bid price | 매수호가 | 20 | Unit: KRW, signed number |
| `exp_cntr_flu_rt_upper[].buy_req` | Bid remaining quantity | 매수잔량 | 20 | Unit: 1 share |

<a id="ka10030"></a>

## `ka10030` · `top_volume_today()` — Top Volume Today

당일거래량상위요청 · `POST /api/dostk/rkinfo`

```python
api.ranking.top_volume_today(mrkt_tp=..., sort_tp=..., mang_stk_incls=..., crd_tp=..., trde_qty_tp=..., pric_tp=..., trde_prica_tp=..., mrkt_open_tp=..., stex_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `mrkt_tp` | Market type | 시장구분 | Y | 3 | 000: all, 001: KOSPI, 101: KOSDAQ |
| `sort_tp` | Sort type | 정렬구분 | Y | 1 | 1: volume, 2: turnover ratio, 3: trading value |
| `mang_stk_incls` | Include administrative issues | 관리종목포함 | Y | 1 | 0: include administrative issues, 1: exclude administrative issues, 3: exclude preferred stocks, 11: exclude liquidation-trading stocks, 4: exclude administrative issues and preferred stocks, 5: exclude margin 100%, 6: margin 100% only, 13: margin 60% only, 12: margin 50% only, 7: margin 40% only, 8: margin 30% only, 9: margin 20% only, 14: exclude ETF, 15: exclude SPAC, 16: exclude ETF+ETN |
| `crd_tp` | Credit type | 신용구분 | Y | 1 | 0: query all, 9: all credit margin loans, 1: credit margin loan group A, 2: credit margin loan group B, 3: credit margin loan group C, 4: credit margin loan group D, 8: credit stock loan |
| `trde_qty_tp` | Volume type | 거래량구분 | Y | 1 | 0: query all, 5: 5,000 shares or more, 10: 10,000 shares or more, 50: 50,000 shares or more, 100: 100,000 shares or more, 200: 200,000 shares or more, 300: 300,000 shares or more, 500: 5,000,000 shares or more, 1000: 1,000,000 shares or more |
| `pric_tp` | Price type | 가격구분 | Y | 1 | 0: query all, 1: under 1,000 KRW, 2: 1,000 KRW or more, 3: 1,000~2,000 KRW, 4: 2,000~5,000 KRW, 5: 5,000 KRW or more, 6: 5,000~10,000 KRW, 10: under 10,000 KRW, 7: 10,000 KRW or more, 8: 50,000 KRW or more, 9: 100,000 KRW or more |
| `trde_prica_tp` | Trading value type | 거래대금구분 | Y | 1 | 0: query all, 1: 10 million KRW or more, 3: 30 million KRW or more, 4: 50 million KRW or more, 10: 100 million KRW or more, 30: 300 million KRW or more, 50: 500 million KRW or more, 100: 1 billion KRW or more, 300: 3 billion KRW or more, 500: 5 billion KRW or more, 1000: 10 billion KRW or more, 3000: 30 billion KRW or more, 5000: 50 billion KRW or more |
| `mrkt_open_tp` | Market session type | 장운영구분 | Y | 1 | 0: query all, 1: intraday, 2: pre-market after-hours, 3: post-market after-hours |
| `stex_tp` | Exchange type | 거래소구분 | Y | 1 | 1: KRX, 2: NXT 3. integrated |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `tdy_trde_qty_upper` (list) | Today's top volume | 당일거래량상위 |  |   |
| `tdy_trde_qty_upper[].stk_cd` | Stock code | 종목코드 | 20 |   |
| `tdy_trde_qty_upper[].stk_nm` | Stock name | 종목명 | 40 |   |
| `tdy_trde_qty_upper[].cur_prc` | Current price | 현재가 | 20 | Unit: KRW, signed number |
| `tdy_trde_qty_upper[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `tdy_trde_qty_upper[].pred_pre` | Change from previous day | 전일대비 | 20 | Unit: KRW, signed number |
| `tdy_trde_qty_upper[].flu_rt` | Change rate | 등락률 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `tdy_trde_qty_upper[].trde_qty` | Volume | 거래량 | 20 | Unit: 1 share |
| `tdy_trde_qty_upper[].pred_rt` | Ratio vs previous day | 전일비 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `tdy_trde_qty_upper[].trde_tern_rt` | Trading turnover rate | 거래회전율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `tdy_trde_qty_upper[].trde_amt` | Trading amount | 거래금액 | 20 | Unit: KRW 1 million |
| `tdy_trde_qty_upper[].opmr_trde_qty` | Intraday volume | 장중거래량 | 20 |   |
| `tdy_trde_qty_upper[].opmr_pred_rt` | Intraday ratio vs previous day | 장중전일비 | 20 |   |
| `tdy_trde_qty_upper[].opmr_trde_rt` | Intraday turnover rate | 장중거래회전율 | 20 |   |
| `tdy_trde_qty_upper[].opmr_trde_amt` | Intraday trading amount | 장중거래금액 | 20 |   |
| `tdy_trde_qty_upper[].af_mkrt_trde_qty` | After-hours volume | 장후거래량 | 20 |   |
| `tdy_trde_qty_upper[].af_mkrt_pred_rt` | After-hours ratio vs previous day | 장후전일비 | 20 |   |
| `tdy_trde_qty_upper[].af_mkrt_trde_rt` | After-hours turnover rate | 장후거래회전율 | 20 |   |
| `tdy_trde_qty_upper[].af_mkrt_trde_amt` | After-hours trading amount | 장후거래금액 | 20 |   |
| `tdy_trde_qty_upper[].bf_mkrt_trde_qty` | Pre-market volume | 장전거래량 | 20 |   |
| `tdy_trde_qty_upper[].bf_mkrt_pred_rt` | Pre-market ratio vs previous day | 장전전일비 | 20 |   |
| `tdy_trde_qty_upper[].bf_mkrt_trde_rt` | Pre-market turnover rate | 장전거래회전율 | 20 |   |
| `tdy_trde_qty_upper[].bf_mkrt_trde_amt` | Pre-market trading amount | 장전거래금액 | 20 |   |

<a id="ka10031"></a>

## `ka10031` · `top_volume_yesterday()` — Top Volume Yesterday

전일거래량상위요청 · `POST /api/dostk/rkinfo`

```python
api.ranking.top_volume_yesterday(mrkt_tp=..., qry_tp=..., rank_strt=..., rank_end=..., stex_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `mrkt_tp` | Market type | 시장구분 | Y | 3 | 000: all, 001: KOSPI, 101: KOSDAQ |
| `qry_tp` | Query type | 조회구분 | Y | 1 | 1: top 100 stocks by previous-day volume, 2: top 100 stocks by previous-day trading value |
| `rank_strt` | Rank start | 순위시작 | Y | 3 | Start rank to query, from 0 to 100 |
| `rank_end` | Rank end | 순위끝 | Y | 3 | End rank to query, from 0 to 100 |
| `stex_tp` | Exchange type | 거래소구분 | Y | 1 | 1: KRX, 2: NXT 3. integrated |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `pred_trde_qty_upper` (list) | Top previous-day volume | 전일거래량상위 |  |   |
| `pred_trde_qty_upper[].stk_cd` | Stock code | 종목코드 | 20 |   |
| `pred_trde_qty_upper[].stk_nm` | Stock name | 종목명 | 40 |   |
| `pred_trde_qty_upper[].cur_prc` | Current price | 현재가 | 20 | Unit: KRW, signed number |
| `pred_trde_qty_upper[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `pred_trde_qty_upper[].pred_pre` | Change from previous day | 전일대비 | 20 | Unit: KRW, signed number |
| `pred_trde_qty_upper[].trde_qty` | Volume | 거래량 | 20 | Unit: 1 share |

<a id="ka10032"></a>

## `ka10032` · `top_trading_value()` — Top Trading Value

거래대금상위요청 · `POST /api/dostk/rkinfo`

```python
api.ranking.top_trading_value(mrkt_tp=..., mang_stk_incls=..., stex_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `mrkt_tp` | Market type | 시장구분 | Y | 3 | 000: all, 001: KOSPI, 101: KOSDAQ |
| `mang_stk_incls` | Include administrative issues | 관리종목포함 | Y | 1 | 0: exclude administrative issues, 1: include administrative issues |
| `stex_tp` | Exchange type | 거래소구분 | Y | 1 | 1: KRX, 2: NXT 3. integrated |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `trde_prica_upper` (list) | Top trading value | 거래대금상위 |  |   |
| `trde_prica_upper[].stk_cd` | Stock code | 종목코드 | 20 |   |
| `trde_prica_upper[].now_rank` | Current rank | 현재순위 | 20 |   |
| `trde_prica_upper[].pred_rank` | Previous-day rank | 전일순위 | 20 |   |
| `trde_prica_upper[].stk_nm` | Stock name | 종목명 | 40 |   |
| `trde_prica_upper[].cur_prc` | Current price | 현재가 | 20 | Unit: KRW, signed number |
| `trde_prica_upper[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `trde_prica_upper[].pred_pre` | Change from previous day | 전일대비 | 20 | Unit: KRW, signed number |
| `trde_prica_upper[].flu_rt` | Change rate | 등락률 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `trde_prica_upper[].sel_bid` | Ask price | 매도호가 | 20 | Unit: KRW, signed number |
| `trde_prica_upper[].buy_bid` | Bid price | 매수호가 | 20 | Unit: KRW, signed number |
| `trde_prica_upper[].now_trde_qty` | Current volume | 현재거래량 | 20 | Unit: 1 share |
| `trde_prica_upper[].pred_trde_qty` | Previous-day volume | 전일거래량 | 20 | Unit: 1 share |
| `trde_prica_upper[].trde_prica` | Trading value | 거래대금 | 20 | Unit: KRW 1 million |

<a id="ka10033"></a>

## `ka10033` · `top_credit_ratio()` — Top Credit Ratio

신용비율상위요청 · `POST /api/dostk/rkinfo`

```python
api.ranking.top_credit_ratio(mrkt_tp=..., trde_qty_tp=..., stk_cnd=..., updown_incls=..., crd_cnd=..., stex_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `mrkt_tp` | Market type | 시장구분 | Y | 3 | 000: all, 001: KOSPI, 101: KOSDAQ |
| `trde_qty_tp` | Volume type | 거래량구분 | Y | 3 | 0: query all, 10: 10,000 shares or more, 50: 50,000 shares or more, 100: 100,000 shares or more, 200: 200,000 shares or more, 300: 300,000 shares or more, 500: 500,000 shares or more, 1000: 1,000,000 shares or more |
| `stk_cnd` | Stock condition | 종목조건 | Y | 1 | 0: query all, 1: exclude administrative issues, 5: exclude margin 100%, 6: margin 100% only, 7: margin 40% only, 8: margin 30% only, 9: margin 20% only |
| `updown_incls` | Include upper/lower limit | 상하한포함 | Y | 1 | 0: exclude upper/lower limit, 1: include upper/lower limit |
| `crd_cnd` | Credit condition | 신용조건 | Y | 1 | 0: query all, 1: credit margin loan group A, 2: credit margin loan group B, 3: credit margin loan group C, 4: credit margin loan group D, 7: credit margin loan group E, 9: all credit margin loans |
| `stex_tp` | Exchange type | 거래소구분 | Y | 1 | 1: KRX, 2: NXT 3. integrated |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `crd_rt_upper` (list) | Top credit ratio | 신용비율상위 |  |   |
| `crd_rt_upper[].stk_infr` | Stock information | 종목정보 | 20 |   |
| `crd_rt_upper[].stk_cd` | Stock code | 종목코드 | 20 |   |
| `crd_rt_upper[].stk_nm` | Stock name | 종목명 | 40 |   |
| `crd_rt_upper[].cur_prc` | Current price | 현재가 | 20 | Unit: KRW, signed number |
| `crd_rt_upper[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `crd_rt_upper[].pred_pre` | Change from previous day | 전일대비 | 20 | Unit: KRW, signed number |
| `crd_rt_upper[].flu_rt` | Change rate | 등락률 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `crd_rt_upper[].crd_rt` | Credit ratio | 신용비율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `crd_rt_upper[].sel_req` | Sell remaining quantity | 매도잔량 | 20 | Unit: 1 share |
| `crd_rt_upper[].buy_req` | Bid remaining quantity | 매수잔량 | 20 | Unit: 1 share |
| `crd_rt_upper[].now_trde_qty` | Current volume | 현재거래량 | 20 | Unit: 1 share |

<a id="ka10034"></a>

## `ka10034` · `top_foreign_trades_by_period()` — Top Foreign Trades by Period

외인기간별매매상위요청 · `POST /api/dostk/rkinfo`

```python
api.ranking.top_foreign_trades_by_period(mrkt_tp=..., trde_tp=..., dt=..., stex_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `mrkt_tp` | Market type | 시장구분 | Y | 3 | 000: all, 001: KOSPI, 101: KOSDAQ |
| `trde_tp` | Trade type | 매매구분 | Y | 1 | 1: net selling, 2: net buying, 3: net trading |
| `dt` | Date | 기간 | Y | 2 | 0: today, 1: previous day, 5: 5 days, 10;10 days, 20: 20 days, 60: 60 days |
| `stex_tp` | Exchange type | 거래소구분 | Y | 1 | 1: KRX, 2: NXT, 3: integrated |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `for_dt_trde_upper` (list) | Top foreign trading by period | 외인기간별매매상위 |  |   |
| `for_dt_trde_upper[].rank` | Rank | 순위 | 20 |   |
| `for_dt_trde_upper[].stk_cd` | Stock code | 종목코드 | 20 |   |
| `for_dt_trde_upper[].stk_nm` | Stock name | 종목명 | 40 |   |
| `for_dt_trde_upper[].cur_prc` | Current price | 현재가 | 20 | Unit: KRW, signed number |
| `for_dt_trde_upper[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `for_dt_trde_upper[].pred_pre` | Change from previous day | 전일대비 | 20 | Unit: KRW, signed number |
| `for_dt_trde_upper[].sel_bid` | Ask price | 매도호가 | 20 | Unit: KRW, signed number |
| `for_dt_trde_upper[].buy_bid` | Bid price | 매수호가 | 20 | Unit: KRW, signed number |
| `for_dt_trde_upper[].trde_qty` | Volume | 거래량 | 20 | Unit: 1 share |
| `for_dt_trde_upper[].netprps_qty` | Net buying quantity | 순매수량 | 20 | Unit: 1 share, signed number |
| `for_dt_trde_upper[].gain_pos_stkcnt` | Acquirable shares | 취득가능주식수 | 20 | Unit: 1 share |

<a id="ka10035"></a>

## `ka10035` · `top_foreign_consecutive_buy()` — Top Foreign Consecutive Net Buy

외인연속순매매상위요청 · `POST /api/dostk/rkinfo`

```python
api.ranking.top_foreign_consecutive_buy(mrkt_tp=..., trde_tp=..., base_dt_tp=..., stex_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `mrkt_tp` | Market type | 시장구분 | Y | 3 | 000: all, 001: KOSPI, 101: KOSDAQ |
| `trde_tp` | Trade type | 매매구분 | Y | 1 | 1: consecutive net selling, 2: consecutive net buying |
| `base_dt_tp` | Base date type | 기준일구분 | Y | 1 | 0: based on today, 1: based on previous day |
| `stex_tp` | Exchange type | 거래소구분 | Y | 1 | 1: KRX, 2: NXT, 3: integrated |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `for_cont_nettrde_upper` (list) | Top foreign consecutive net trading | 외인연속순매매상위 |  |   |
| `for_cont_nettrde_upper[].stk_cd` | Stock code | 종목코드 | 20 |   |
| `for_cont_nettrde_upper[].stk_nm` | Stock name | 종목명 | 40 |   |
| `for_cont_nettrde_upper[].cur_prc` | Current price | 현재가 | 20 | Unit: KRW, signed number |
| `for_cont_nettrde_upper[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `for_cont_nettrde_upper[].pred_pre` | Change from previous day | 전일대비 | 20 | Unit: KRW, signed number |
| `for_cont_nettrde_upper[].dm1` | D-1 | D-1 | 20 | Unit: 1 share, signed number |
| `for_cont_nettrde_upper[].dm2` | D-2 | D-2 | 20 | Unit: 1 share, signed number |
| `for_cont_nettrde_upper[].dm3` | D-3 | D-3 | 20 | Unit: 1 share, signed number |
| `for_cont_nettrde_upper[].tot` | Total | 합계 | 20 | Unit: 1 share, signed number |
| `for_cont_nettrde_upper[].limit_exh_rt` | Limit exhaustion rate | 한도소진율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `for_cont_nettrde_upper[].pred_pre_1` | Change from previous day 1 | 전일대비1 | 20 |   |
| `for_cont_nettrde_upper[].pred_pre_2` | Change from previous day 2 | 전일대비2 | 20 |   |
| `for_cont_nettrde_upper[].pred_pre_3` | Change from previous day 3 | 전일대비3 | 20 |   |

<a id="ka10036"></a>

## `ka10036` · `top_foreign_limit_increase()` — Top Foreign Limit Exhaustion Rate Increase

외인한도소진율증가상위 · `POST /api/dostk/rkinfo`

```python
api.ranking.top_foreign_limit_increase(mrkt_tp=..., dt=..., stex_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `mrkt_tp` | Market type | 시장구분 | Y | 3 | 000: all, 001: KOSPI, 101: KOSDAQ |
| `dt` | Date | 기간 | Y | 2 | 0: today, 1: previous day, 5: 5 days, 10;10 days, 20: 20 days, 60: 60 days |
| `stex_tp` | Exchange type | 거래소구분 | Y | 1 | 1: KRX, 2: NXT, 3: integrated |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `for_limit_exh_rt_incrs_upper` (list) | Top foreign limit exhaustion rate increase | 외인한도소진율증가상위 |  |   |
| `for_limit_exh_rt_incrs_upper[].rank` | Rank | 순위 | 20 |   |
| `for_limit_exh_rt_incrs_upper[].stk_cd` | Stock code | 종목코드 | 20 |   |
| `for_limit_exh_rt_incrs_upper[].stk_nm` | Stock name | 종목명 | 40 |   |
| `for_limit_exh_rt_incrs_upper[].cur_prc` | Current price | 현재가 | 20 | Unit: KRW, signed number |
| `for_limit_exh_rt_incrs_upper[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `for_limit_exh_rt_incrs_upper[].pred_pre` | Change from previous day | 전일대비 | 20 | Unit: KRW, signed number |
| `for_limit_exh_rt_incrs_upper[].trde_qty` | Volume | 거래량 | 20 | Unit: 1 share |
| `for_limit_exh_rt_incrs_upper[].poss_stkcnt` | Shares held | 보유주식수 | 20 | Unit: 1 share |
| `for_limit_exh_rt_incrs_upper[].gain_pos_stkcnt` | Acquirable shares | 취득가능주식수 | 20 | Unit: 1 share |
| `for_limit_exh_rt_incrs_upper[].base_limit_exh_rt` | Base limit exhaustion rate | 기준한도소진율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `for_limit_exh_rt_incrs_upper[].limit_exh_rt` | Limit exhaustion rate | 한도소진율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `for_limit_exh_rt_incrs_upper[].exh_rt_incrs` | Exhaustion rate increase | 소진율증가 | 20 | Unit: %, signed percentage formatted to 2 decimal places |

<a id="ka10037"></a>

## `ka10037` · `top_foreign_broker_trading()` — Top Foreign Holding Broker Trading

외국계창구매매상위요청 · `POST /api/dostk/rkinfo`

```python
api.ranking.top_foreign_broker_trading(mrkt_tp=..., dt=..., trde_tp=..., sort_tp=..., stex_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `mrkt_tp` | Market type | 시장구분 | Y | 3 | 000: all, 001: KOSPI, 101: KOSDAQ |
| `dt` | Date | 기간 | Y | 2 | 0: today, 1: previous day, 5: 5 days, 10;10 days, 20: 20 days, 60: 60 days |
| `trde_tp` | Trade type | 매매구분 | Y | 1 | 1: net buying, 2: net selling, 3: buy, 4: sell |
| `sort_tp` | Sort type | 정렬구분 | Y | 1 | 1: amount, 2: quantity |
| `stex_tp` | Exchange type | 거래소구분 | Y | 1 | 1: KRX, 2: NXT, 3: integrated |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `frgn_wicket_trde_upper` (list) | Top foreign broker trading | 외국계창구매매상위 |  |   |
| `frgn_wicket_trde_upper[].rank` | Rank | 순위 | 20 |   |
| `frgn_wicket_trde_upper[].stk_cd` | Stock code | 종목코드 | 20 |   |
| `frgn_wicket_trde_upper[].stk_nm` | Stock name | 종목명 | 40 |   |
| `frgn_wicket_trde_upper[].cur_prc` | Current price | 현재가 | 20 | Unit: KRW, signed number |
| `frgn_wicket_trde_upper[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `frgn_wicket_trde_upper[].pred_pre` | Change from previous day | 전일대비 | 20 | Unit: KRW, signed number |
| `frgn_wicket_trde_upper[].flu_rt` | Change rate | 등락율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `frgn_wicket_trde_upper[].sel_trde_qty` | Sell volume | 매도거래량 | 20 | Unit: 1 share, signed number |
| `frgn_wicket_trde_upper[].buy_trde_qty` | Buy volume | 매수거래량 | 20 | Unit: 1 share, signed number |
| `frgn_wicket_trde_upper[].netprps_trde_qty` | Net buying volume | 순매수거래량 | 20 | Unit: 1 share, signed number |
| `frgn_wicket_trde_upper[].netprps_prica` | Net buying value | 순매수대금 | 20 | Unit: KRW 1 million |
| `frgn_wicket_trde_upper[].trde_qty` | Volume | 거래량 | 20 | Unit: 1 share |
| `frgn_wicket_trde_upper[].trde_prica` | Trading value | 거래대금 | 20 | Unit: KRW 1 million |

<a id="ka10038"></a>

## `ka10038` · `broker_ranking_by_stock()` — Broker Ranking by Stock

종목별증권사순위요청 · `POST /api/dostk/rkinfo`

```python
api.ranking.broker_ranking_by_stock(stk_cd=..., qry_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stk_cd` | Stock code | 종목코드 | Y | 6 | Exchange-specific stock code (KRX:039490,NXT:039490_NX,SOR:039490_AL) |
| `strt_dt` | Start date | 시작일자 |  | 8 | YYYYMMDD (4-digit year, 2-digit month, 2-digit day format) |
| `end_dt` | End date | 종료일자 |  | 8 | YYYYMMDD (4-digit year, 2-digit month, 2-digit day format) |
| `qry_tp` | Query type | 조회구분 | Y | 1 | 1: sort by net selling rank, 2: sort by net buying rank |
| `dt` | Date | 기간 |  | 2 | 1: previous day, 4: 5 days, 9: 10 days, 19: 20 days, 39: 40 days, 59: 60 days, 119: 120 days * To query by start date and end date, set the period (dt) value to empty ('') |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `rank_1` | Cumulative buy quantity over period | 기간별 누적 매수량 | 20 | Unit: 1 share, signed number |
| `rank_2` | Cumulative sell quantity over period | 기간별 누적 매도량 | 20 | Unit: 1 share, signed number |
| `rank_3` | Cumulative net buying over period | 기간별 누적 순매수 | 20 | Unit: 1 share, signed number |
| `prid_trde_qty` | Volume over period | 기간중거래량 | 20 | Unit: 1 share |
| `stk_sec_rank` (list) | Broker ranking by stock | 종목별증권사순위 |  |   |
| `stk_sec_rank[].rank` | Rank | 순위 | 20 |   |
| `stk_sec_rank[].mmcm_nm` | Member firm name | 회원사명 | 20 |   |
| `stk_sec_rank[].buy_qty` | Buy quantity | 매수수량 | 20 | Unit: 1 share, signed number |
| `stk_sec_rank[].sell_qty` | Sell quantity | 매도수량 | 20 | Unit: 1 share, signed number |
| `stk_sec_rank[].acc_netprps_qty` | Cumulative net buying quantity | 누적순매수수량 | 20 | Unit: 1 share, signed number |

<a id="ka10039"></a>

## `ka10039` · `top_broker_by_stock()` — Top Broker by Stock

증권사별매매상위요청 · `POST /api/dostk/rkinfo`

```python
api.ranking.top_broker_by_stock(mmcm_cd=..., trde_qty_tp=..., trde_tp=..., dt=..., stex_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `mmcm_cd` | Member firm code | 회원사코드 | Y | 3 | For member firm codes, query ka10102 |
| `trde_qty_tp` | Volume type | 거래량구분 | Y | 4 | 0: all, 5: 5,000 shares, 10: 10,000 shares, 50: 50,000 shares, 100: 100,000 shares, 500: 500,000 shares, 1000: 1,000,000 shares |
| `trde_tp` | Trade type | 매매구분 | Y | 2 | 1: net buying, 2: net selling |
| `dt` | Date | 기간 | Y | 2 | 0: today, 1: previous day, 5: 5 days, 10: 10 days, 60: 60 days |
| `stex_tp` | Exchange type | 거래소구분 | Y | 1 | 1: KRX, 2: NXT 3. integrated |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `sec_trde_upper` (list) | Top trading by broker | 증권사별매매상위 |  |   |
| `sec_trde_upper[].rank` | Rank | 순위 | 20 |   |
| `sec_trde_upper[].stk_cd` | Stock code | 종목코드 | 20 |   |
| `sec_trde_upper[].stk_nm` | Stock name | 종목명 | 40 |   |
| `sec_trde_upper[].prid_stkpc_flu` | Stock price change over period | 기간중주가등락 | 20 | Unit: KRW, signed number |
| `sec_trde_upper[].flu_rt` | Change rate | 등락율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `sec_trde_upper[].prid_trde_qty` | Volume over period | 기간중거래량 | 20 | Unit: 1 share |
| `sec_trde_upper[].netprps` | Net buying | 순매수 | 20 | Unit: 1 share, signed number |
| `sec_trde_upper[].buy_trde_qty` | Buy volume | 매수거래량 | 20 | Unit: 1 share, signed number |
| `sec_trde_upper[].sel_trde_qty` | Sell volume | 매도거래량 | 20 | Unit: 1 share, signed number |
| `sec_trde_upper[].netprps_amt` | Net buying amount | 순매수금액 | 20 | Unit: KRW 1,000, signed number |
| `sec_trde_upper[].buy_amt` | Buy amount | 매수금액 | 20 | Unit: KRW 1,000, signed number |
| `sec_trde_upper[].sell_amt` | Sell amount | 매도금액 | 20 | Unit: KRW 1,000, signed number |

<a id="ka10040"></a>

## `ka10040` · `main_brokers_today()` — Main Brokers Today

당일주요거래원요청 · `POST /api/dostk/rkinfo`

```python
api.ranking.main_brokers_today(stk_cd=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stk_cd` | Stock code | 종목코드 | Y | 6 | Exchange-specific stock code (KRX:039490,NXT:039490_NX,SOR:039490_AL) |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `sel_trde_ori_irds_1` | Sell broker 1 change | 매도거래원별증감1 |  | Unit: 1 share, signed number |
| `sel_trde_ori_qty_1` | Sell broker 1 quantity | 매도거래원수량1 |  | Unit: 1 share, signed number |
| `sel_trde_ori_1` | Sell broker 1 | 매도거래원1 |  |   |
| `sel_trde_ori_cd_1` | Sell broker code 1 | 매도거래원코드1 |  |   |
| `buy_trde_ori_1` | Buy broker 1 | 매수거래원1 |  |   |
| `buy_trde_ori_cd_1` | Buy broker code 1 | 매수거래원코드1 |  |   |
| `buy_trde_ori_qty_1` | Buy broker quantity 1 | 매수거래원수량1 |  | Unit: 1 share, signed number |
| `buy_trde_ori_irds_1` | Buy broker change 1 | 매수거래원별증감1 |  | Unit: 1 share, signed number |
| `sel_trde_ori_irds_2` | Sell broker 2 change | 매도거래원별증감2 |  | Unit: 1 share, signed number |
| `sel_trde_ori_qty_2` | Sell broker 2 quantity | 매도거래원수량2 |  | Unit: 1 share, signed number |
| `sel_trde_ori_2` | Sell broker 2 | 매도거래원2 |  |   |
| `sel_trde_ori_cd_2` | Sell broker code 2 | 매도거래원코드2 |  |   |
| `buy_trde_ori_2` | Buy broker 2 | 매수거래원2 |  |   |
| `buy_trde_ori_cd_2` | Buy broker code 2 | 매수거래원코드2 |  |   |
| `buy_trde_ori_qty_2` | Buy broker quantity 2 | 매수거래원수량2 |  | Unit: 1 share, signed number |
| `buy_trde_ori_irds_2` | Buy broker change 2 | 매수거래원별증감2 |  | Unit: 1 share, signed number |
| `sel_trde_ori_irds_3` | Sell broker 3 change | 매도거래원별증감3 |  | Unit: 1 share, signed number |
| `sel_trde_ori_qty_3` | Sell broker 3 quantity | 매도거래원수량3 |  | Unit: 1 share, signed number |
| `sel_trde_ori_3` | Sell broker 3 | 매도거래원3 |  |   |
| `sel_trde_ori_cd_3` | Sell broker code 3 | 매도거래원코드3 |  |   |
| `buy_trde_ori_3` | Buy broker 3 | 매수거래원3 |  |   |
| `buy_trde_ori_cd_3` | Buy broker code 3 | 매수거래원코드3 |  |   |
| `buy_trde_ori_qty_3` | Buy broker quantity 3 | 매수거래원수량3 |  | Unit: 1 share, signed number |
| `buy_trde_ori_irds_3` | Buy broker change 3 | 매수거래원별증감3 |  | Unit: 1 share, signed number |
| `sel_trde_ori_irds_4` | Sell broker 4 change | 매도거래원별증감4 |  | Unit: 1 share, signed number |
| `sel_trde_ori_qty_4` | Sell broker 4 quantity | 매도거래원수량4 |  | Unit: 1 share, signed number |
| `sel_trde_ori_4` | Sell broker 4 | 매도거래원4 |  |   |
| `sel_trde_ori_cd_4` | Sell broker code 4 | 매도거래원코드4 |  |   |
| `buy_trde_ori_4` | Buy broker 4 | 매수거래원4 |  |   |
| `buy_trde_ori_cd_4` | Buy broker code 4 | 매수거래원코드4 |  |   |
| `buy_trde_ori_qty_4` | Buy broker quantity 4 | 매수거래원수량4 |  | Unit: 1 share, signed number |
| `buy_trde_ori_irds_4` | Buy broker change 4 | 매수거래원별증감4 |  | Unit: 1 share, signed number |
| `sel_trde_ori_irds_5` | Sell broker 5 change | 매도거래원별증감5 |  | Unit: 1 share, signed number |
| `sel_trde_ori_qty_5` | Sell broker 5 quantity | 매도거래원수량5 |  | Unit: 1 share, signed number |
| `sel_trde_ori_5` | Sell broker 5 | 매도거래원5 |  |   |
| `sel_trde_ori_cd_5` | Sell broker code 5 | 매도거래원코드5 |  |   |
| `buy_trde_ori_5` | Buy broker 5 | 매수거래원5 |  |   |
| `buy_trde_ori_cd_5` | Buy broker code 5 | 매수거래원코드5 |  |   |
| `buy_trde_ori_qty_5` | Buy broker quantity 5 | 매수거래원수량5 |  | Unit: 1 share, signed number |
| `buy_trde_ori_irds_5` | Buy broker change 5 | 매수거래원별증감5 |  | Unit: 1 share, signed number |
| `frgn_sel_prsm_sum_chang` | Foreign brokers estimated sell total change | 외국계매도추정합변동 |  | Unit: 1 share, signed number |
| `frgn_sel_prsm_sum` | Foreign brokers estimated sell total | 외국계매도추정합 |  | Unit: 1 share, signed number |
| `frgn_buy_prsm_sum` | Foreign brokers estimated buy total | 외국계매수추정합 |  | Unit: 1 share, signed number |
| `frgn_buy_prsm_sum_chang` | Foreign brokers estimated buy total change | 외국계매수추정합변동 |  | Unit: 1 share, signed number |
| `tdy_main_trde_ori` (list) | Today's major brokers | 당일주요거래원 |  |   |
| `tdy_main_trde_ori[].sel_scesn_tm` | Sell exit time | 매도이탈시간 | 20 |   |
| `tdy_main_trde_ori[].sell_qty` | Sell quantity | 매도수량 | 20 |   |
| `tdy_main_trde_ori[].sel_upper_scesn_ori` | Top sell broker exited | 매도상위이탈원 | 20 |   |
| `tdy_main_trde_ori[].buy_scesn_tm` | Buy exit time | 매수이탈시간 | 20 |   |
| `tdy_main_trde_ori[].buy_qty` | Buy quantity | 매수수량 | 20 |   |
| `tdy_main_trde_ori[].buy_upper_scesn_ori` | Top buy exiting broker | 매수상위이탈원 | 20 |   |
| `tdy_main_trde_ori[].qry_dt` | Query date | 조회일자 | 20 |   |
| `tdy_main_trde_ori[].qry_tm` | Query time | 조회시간 | 20 |   |

<a id="ka10042"></a>

## `ka10042` · `top_net_buying_brokers()` — Top Net Buying Brokers

순매수거래원순위요청 · `POST /api/dostk/rkinfo`

```python
api.ranking.top_net_buying_brokers(stk_cd=..., qry_dt_tp=..., pot_tp=..., sort_base=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stk_cd` | Stock code | 종목코드 | Y | 6 | Exchange-specific stock code (KRX:039490,NXT:039490_NX,SOR:039490_AL) |
| `strt_dt` | Start date | 시작일자 |  | 8 | YYYYMMDD (4-digit year, 2-digit month, 2-digit day format) |
| `end_dt` | End date | 종료일자 |  | 8 | YYYYMMDD (4-digit year, 2-digit month, 2-digit day format) |
| `qry_dt_tp` | Query period type | 조회기간구분 | Y | 1 | 0: query by period, 1: query by start date and end date |
| `pot_tp` | Point-in-time type | 시점구분 | Y | 1 | 0: today, 1: previous day |
| `dt` | Date | 기간 |  | 4 | 5: 5 days, 10: 10 days, 20: 20 days, 40: 40 days, 60: 60 days, 120: 120 days |
| `sort_base` | Sort basis | 정렬기준 | Y | 1 | 1: by close price, 2: by date |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `netprps_trde_ori_rank` (list) | Net buying broker rank | 순매수거래원순위 |  |   |
| `netprps_trde_ori_rank[].rank` | Rank | 순위 | 20 |   |
| `netprps_trde_ori_rank[].mmcm_cd` | Member firm code | 회원사코드 | 20 |   |
| `netprps_trde_ori_rank[].mmcm_nm` | Member firm name | 회원사명 | 20 |   |

<a id="ka10053"></a>

## `ka10053` · `departed_brokers_today()` — Departed Brokers Today

당일상위이탈원요청 · `POST /api/dostk/rkinfo`

```python
api.ranking.departed_brokers_today(stk_cd=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stk_cd` | Stock code | 종목코드 | Y | 6 | Exchange-specific stock code (KRX:039490,NXT:039490_NX,SOR:039490_AL) |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `tdy_upper_scesn_ori` (list) | Today's top broker exited | 당일상위이탈원 |  |   |
| `tdy_upper_scesn_ori[].sel_scesn_tm` | Sell exit time | 매도이탈시간 | 20 | HHmmss |
| `tdy_upper_scesn_ori[].sell_qty` | Sell quantity | 매도수량 | 20 | Unit: 1 share |
| `tdy_upper_scesn_ori[].sel_upper_scesn_ori` | Top sell broker exited | 매도상위이탈원 | 20 |   |
| `tdy_upper_scesn_ori[].buy_scesn_tm` | Buy exit time | 매수이탈시간 | 20 | HHmmss |
| `tdy_upper_scesn_ori[].buy_qty` | Buy quantity | 매수수량 | 20 | Unit: 1 share |
| `tdy_upper_scesn_ori[].buy_upper_scesn_ori` | Top buy exiting broker | 매수상위이탈원 | 20 |   |
| `tdy_upper_scesn_ori[].qry_dt` | Query date | 조회일자 | 20 |   |
| `tdy_upper_scesn_ori[].qry_tm` | Query time | 조회시간 | 20 |   |

<a id="ka10062"></a>

## `ka10062` · `same_day_net_buying_rank()` — Same Day Net Buying Rank

동일순매매순위요청 · `POST /api/dostk/rkinfo`

```python
api.ranking.same_day_net_buying_rank(strt_dt=..., mrkt_tp=..., trde_tp=..., sort_cnd=..., unit_tp=..., stex_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `strt_dt` | Start date | 시작일자 | Y | 8 | YYYYMMDD (4-digit year, 2-digit month, 2-digit day format) |
| `end_dt` | End date | 종료일자 |  | 8 | YYYYMMDD (4-digit year, 2-digit month, 2-digit day format) |
| `mrkt_tp` | Market type | 시장구분 | Y | 3 | 000: all, 001: KOSPI, 101: KOSDAQ |
| `trde_tp` | Trade type | 매매구분 | Y | 1 | 1: net buying, 2: net selling |
| `sort_cnd` | Sort condition | 정렬조건 | Y | 1 | 1: quantity, 2: amount |
| `unit_tp` | Unit type | 단위구분 | Y | 1 | 1: single shares, 1000: thousand shares |
| `stex_tp` | Exchange type | 거래소구분 | Y | 1 | 1: KRX, 2: NXT 3. integrated |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `eql_nettrde_rank` (list) | Same net trading ranking | 동일순매매순위 |  |   |
| `eql_nettrde_rank[].stk_cd` | Stock code | 종목코드 | 20 |   |
| `eql_nettrde_rank[].rank` | Rank | 순위 | 20 |   |
| `eql_nettrde_rank[].stk_nm` | Stock name | 종목명 | 40 |   |
| `eql_nettrde_rank[].cur_prc` | Current price | 현재가 | 20 | Unit: KRW, signed number |
| `eql_nettrde_rank[].pre_sig` | Change sign | 대비기호 | 20 |   |
| `eql_nettrde_rank[].pred_pre` | Change from previous day | 전일대비 | 20 | Unit: KRW, signed number |
| `eql_nettrde_rank[].flu_rt` | Change rate | 등락율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `eql_nettrde_rank[].acc_trde_qty` | Cumulative volume | 누적거래량 | 20 | Unit: 1 share |
| `eql_nettrde_rank[].orgn_nettrde_qty` | Institutions net trading quantity | 기관순매매수량 | 20 | Unit: 1 share or 1,000 shares (set by the unit_tp parameter), signed number |
| `eql_nettrde_rank[].orgn_nettrde_amt` | Institutions net trading amount | 기관순매매금액 | 20 | Unit: KRW 1 million, signed number |
| `eql_nettrde_rank[].orgn_nettrde_avg_pric` | Institutions net trading average price | 기관순매매평균가 | 20 | Unit: KRW 1 million |
| `eql_nettrde_rank[].for_nettrde_qty` | Foreign net trading quantity | 외인순매매수량 | 20 | Unit: 1 share or 1,000 shares (set by the unit_tp parameter), signed number |
| `eql_nettrde_rank[].for_nettrde_amt` | Foreign net trading amount | 외인순매매금액 | 20 | Unit: KRW 1 million, signed number |
| `eql_nettrde_rank[].for_nettrde_avg_pric` | Foreign net trading average price | 외인순매매평균가 | 20 | Unit: KRW 1 million |
| `eql_nettrde_rank[].nettrde_qty` | Net trading quantity | 순매매수량 | 20 | Unit: 1 share or 1,000 shares (set by the unit_tp parameter), signed number |
| `eql_nettrde_rank[].nettrde_amt` | Net trading amount | 순매매금액 | 20 | Unit: KRW 1 million, signed number |

<a id="ka10065"></a>

## `ka10065` · `top_intraday_investor_trading()` — Top Intraday Investor Trading by Time

장중투자자별매매상위요청 · `POST /api/dostk/rkinfo`

```python
api.ranking.top_intraday_investor_trading(trde_tp=..., mrkt_tp=..., orgn_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `trde_tp` | Trade type | 매매구분 | Y | 1 | 1: net buying, 2: net selling |
| `mrkt_tp` | Market type | 시장구분 | Y | 3 | 000: all, 001: KOSPI, 101: KOSDAQ |
| `orgn_tp` | Institution type | 기관구분 | Y | 4 | 9000: foreign investors, 9100: foreign-affiliated, 1000: financial investment, 3000: investment trusts, 5000: other financial institutions, 4000: banks, 2000: insurance, 6000: pension funds, 7000: government, 7100: other corporations, 9999: institutions total |
| `amt_qty_tp` | Amount/quantity type | 금액수량구분 |  | 1 | 1: amount, 2: quantity |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `opmr_invsr_trde_upper` (list) | Top intraday trading by investor | 장중투자자별매매상위 |  |   |
| `opmr_invsr_trde_upper[].stk_cd` | Stock code | 종목코드 | 20 |   |
| `opmr_invsr_trde_upper[].stk_nm` | Stock name | 종목명 | 40 |   |
| `opmr_invsr_trde_upper[].sel_qty` | Sell volume | 매도금액/매도량 | 20 | Unit: 1 share or KRW 1 million (set by the amt_qty_tp parameter), signed number |
| `opmr_invsr_trde_upper[].buy_qty` | Buy quantity | 매수금액/매수량 | 20 | Unit: 1 share or KRW 1 million (set by the amt_qty_tp parameter), signed number |
| `opmr_invsr_trde_upper[].netslmt` | Net buying/selling | 순매수/순매도 | 20 | Unit: 1 share or KRW 1 million (set by the trde_tp parameter), signed number |

<a id="ka10098"></a>

## `ka10098` · `after_hours_change_rate_rank()` — After Hours Change Rate Rank

시간외단일가등락율순위요청 · `POST /api/dostk/rkinfo`

```python
api.ranking.after_hours_change_rate_rank(mrkt_tp=..., sort_base=..., stk_cnd=..., trde_qty_cnd=..., crd_cnd=..., trde_prica=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `mrkt_tp` | Market type | 시장구분 | Y | 3 | 000: all, 001: KOSPI, 101: KOSDAQ |
| `sort_base` | Sort basis | 정렬기준 | Y | 1 | 1: rise rate, 2: rise amount, 3: fall rate, 4: fall amount, 5: unchanged |
| `stk_cnd` | Stock condition | 종목조건 | Y | 2 | 0: query all, 1: exclude administrative issues, 2: exclude liquidation-trading stocks, 3: exclude preferred stocks, 4: exclude administrative issues and preferred stocks, 5: exclude margin 100%, 6: margin 100% only, 7: margin 40% only, 8: margin 30% only, 9: margin 20% only, 12: margin 50% only, 13: margin 60% only, 14: exclude ETF, 15: exclude SPAC, 16: exclude ETF+ETN, 17: exclude ETN |
| `trde_qty_cnd` | Volume condition | 거래량조건 | Y | 5 | 0: query all, 10: 100 shares or more, 50: 500 shares or more, 100;1,000 shares or more, 500: 5,000 shares or more, 1000: 10,000 shares or more, 5000: 50,000 shares or more, 10000: 100,000 shares or more |
| `crd_cnd` | Credit condition | 신용조건 | Y | 1 | 0: query all, 9: all credit margin loans, 1: credit margin loan group A, 2: credit margin loan group B, 3: credit margin loan group C, 4: credit margin loan group D, 7: credit margin loan group E, 8: credit stock loan, 5: exclude credit limit exceeded |
| `trde_prica` | Trading value | 거래대금 | Y | 5 | 0: query all, 5: 5 million KRW or more, 10: 10 million KRW or more, 30: 30 million KRW or more, 50: 50 million KRW or more, 100: 100 million KRW or more, 300: 300 million KRW or more, 500: 500 million KRW or more, 1000: 1 billion KRW or more, 3000: 3 billion KRW or more, 5000: 5 billion KRW or more, 10000: 10 billion KRW or more |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `ovt_sigpric_flu_rt_rank` (list) | After-hours single-price change rate rank | 시간외단일가등락율순위 |  |   |
| `ovt_sigpric_flu_rt_rank[].rank` | Rank | 순위 | 20 |   |
| `ovt_sigpric_flu_rt_rank[].stk_cd` | Stock code | 종목코드 | 20 |   |
| `ovt_sigpric_flu_rt_rank[].stk_nm` | Stock name | 종목명 | 40 |   |
| `ovt_sigpric_flu_rt_rank[].cur_prc` | Current price | 현재가 | 20 | Unit: KRW, signed number |
| `ovt_sigpric_flu_rt_rank[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `ovt_sigpric_flu_rt_rank[].pred_pre` | Change from previous day | 전일대비 | 20 | Unit: KRW, signed number |
| `ovt_sigpric_flu_rt_rank[].flu_rt` | Change rate | 등락률 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `ovt_sigpric_flu_rt_rank[].sel_tot_req` | Total sell remaining quantity | 매도총잔량 | 20 | Unit: 1 share |
| `ovt_sigpric_flu_rt_rank[].buy_tot_req` | Total buy remaining quantity | 매수총잔량 | 20 | Unit: 1 share |
| `ovt_sigpric_flu_rt_rank[].acc_trde_qty` | Cumulative volume | 누적거래량 | 20 | Unit: 1 share |
| `ovt_sigpric_flu_rt_rank[].acc_trde_prica` | Cumulative trading value | 누적거래대금 | 20 | Unit: KRW 1 million |
| `ovt_sigpric_flu_rt_rank[].tdy_close_pric` | Today's close price | 당일종가 | 20 | Unit: KRW |
| `ovt_sigpric_flu_rt_rank[].tdy_close_pric_flu_rt` | Today's close price change rate | 당일종가등락률 | 20 | Unit: %, signed percentage formatted to 2 decimal places |

<a id="ka90009"></a>

## `ka90009` · `top_foreign_institution_trades()` — Top Foreign Institution Trades

외국인기관매매상위요청 · `POST /api/dostk/rkinfo`

```python
api.ranking.top_foreign_institution_trades(mrkt_tp=..., amt_qty_tp=..., qry_dt_tp=..., stex_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `mrkt_tp` | Market type | 시장구분 | Y | 3 | 000: all, 001: KOSPI, 101: KOSDAQ |
| `amt_qty_tp` | Amount/quantity type | 금액수량구분 | Y | 1 | 1: amount (10 million), 2: quantity (thousand) |
| `qry_dt_tp` | Query period type | 조회일자구분 | Y | 1 | 0: exclude query date, 1: include query date |
| `date` | Date | 날짜 |  | 8 | YYYYMMDD (4-digit year, 2-digit month, 2-digit day format) |
| `stex_tp` | Exchange type | 거래소구분 | Y | 1 | 1: KRX, 2: NXT, 3: integrated |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `frgnr_orgn_trde_upper` (list) | Top foreign and institutional trading | 외국인기관매매상위 |  |   |
| `frgnr_orgn_trde_upper[].for_netslmt_stk_cd` | Foreign net selling stock code | 외인순매도종목코드 | 20 |   |
| `frgnr_orgn_trde_upper[].for_netslmt_stk_nm` | Foreign net selling stock name | 외인순매도종목명 | 20 |   |
| `frgnr_orgn_trde_upper[].for_netslmt_amt` | Foreign net selling amount | 외인순매도금액 | 20 | Unit: 10 million, signed number |
| `frgnr_orgn_trde_upper[].for_netslmt_qty` | Foreign net selling quantity | 외인순매도수량 | 20 | Unit: 1,000 shares (thousand shares), signed number |
| `frgnr_orgn_trde_upper[].for_netprps_stk_cd` | Foreign net buying stock code | 외인순매수종목코드 | 20 |   |
| `frgnr_orgn_trde_upper[].for_netprps_stk_nm` | Foreign net buying stock name | 외인순매수종목명 | 20 |   |
| `frgnr_orgn_trde_upper[].for_netprps_amt` | Foreign net buying amount | 외인순매수금액 | 20 | Unit: 10 million, signed number |
| `frgnr_orgn_trde_upper[].for_netprps_qty` | Foreign net buying quantity | 외인순매수수량 | 20 | Unit: 1,000 shares (thousand shares), signed number |
| `frgnr_orgn_trde_upper[].orgn_netslmt_stk_cd` | Institutions net selling stock code | 기관순매도종목코드 | 20 |   |
| `frgnr_orgn_trde_upper[].orgn_netslmt_stk_nm` | Institutions net selling stock name | 기관순매도종목명 | 20 |   |
| `frgnr_orgn_trde_upper[].orgn_netslmt_amt` | Institutions net selling amount | 기관순매도금액 | 20 | Unit: 10 million, signed number |
| `frgnr_orgn_trde_upper[].orgn_netslmt_qty` | Institutions net selling quantity | 기관순매도수량 | 20 | Unit: 1,000 shares (thousand shares), signed number |
| `frgnr_orgn_trde_upper[].orgn_netprps_stk_cd` | Institutions net buying stock code | 기관순매수종목코드 | 20 |   |
| `frgnr_orgn_trde_upper[].orgn_netprps_stk_nm` | Institutions net buying stock name | 기관순매수종목명 | 20 |   |
| `frgnr_orgn_trde_upper[].orgn_netprps_amt` | Institutions net buying amount | 기관순매수금액 | 20 | Unit: 10 million, signed number |
| `frgnr_orgn_trde_upper[].orgn_netprps_qty` | Institutions net buying quantity | 기관순매수수량 | 20 | Unit: 1,000 shares (thousand shares), signed number |
