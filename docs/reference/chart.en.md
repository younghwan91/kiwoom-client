---
seo_title: "Kiwoom REST API Chart TR fields — api.chart"
description: "Fields of 21 Kiwoom REST API Chart TRs (ka10060, ka10064, ka10079, ...): field ID, English/Korean name, required, length, description and a Python call."
---

<!-- Generated file — do not edit by hand. `python scripts/gen_docs.py` rebuilds it from the TR catalog (kiwoom_client.spec) and scripts/reference_en/*.json. -->

# `api.chart` — Chart

Request and response fields come from the TR catalog built from Kiwoom's official REST API spec ([source and license](https://github.com/younghwan91/kiwoom-client/blob/main/src/kiwoom_client/spec/SOURCE.md), Apache-2.0): field ID, Korean name, required, length and description. The **Name** column and the English descriptions are this project's own translation; a description still shown in Korean has no translation yet. When a meaning is unclear, the [Kiwoom REST API portal](https://openapi.kiwoom.com) is the reference (common coded values: `kiwoom_client.codes`). Pass every value as a string.

The common headers (`api-id`, `cont-yn`, `next-key`, `authorization`) are filled in by the library — for continuation use the method's `cont_yn` / `next_key` arguments or `request_all()`.

| api_id | Method | Name | Korean name |
|---|---|---|---|
| [`ka10060`](#ka10060) | `investor_institution_chart()` | Investor/Institution Chart by Stock | 종목별투자자기관별차트요청 |
| [`ka10064`](#ka10064) | `intraday_investor_chart()` | Intraday Investor Trading Chart by Time Slot | 장중투자자별매매차트요청 |
| [`ka10079`](#ka10079) | `stock_tick_chart()` | Stock Tick Chart | 주식틱차트조회요청 |
| [`ka10080`](#ka10080) | `stock_minute_chart()` | Stock Minute Chart | 주식분봉차트조회요청 |
| [`ka10081`](#ka10081) | `stock_daily_chart()` | Stock Daily Chart | 주식일봉차트조회요청 |
| [`ka10082`](#ka10082) | `stock_weekly_chart()` | Stock Weekly Chart | 주식주봉차트조회요청 |
| [`ka10083`](#ka10083) | `stock_monthly_chart()` | Stock Monthly Chart | 주식월봉차트조회요청 |
| [`ka10094`](#ka10094) | `stock_yearly_chart()` | Stock Yearly Chart | 주식년봉차트조회요청 |
| [`ka20004`](#ka20004) | `industry_tick_chart()` | Industry Tick Chart | 업종틱차트조회요청 |
| [`ka20005`](#ka20005) | `industry_minute_chart()` | Industry Minute Chart | 업종분봉조회요청 |
| [`ka20006`](#ka20006) | `industry_daily_chart()` | Industry Daily Chart | 업종일봉조회요청 |
| [`ka20007`](#ka20007) | `industry_weekly_chart()` | Industry Weekly Chart | 업종주봉조회요청 |
| [`ka20008`](#ka20008) | `industry_monthly_chart()` | Industry Monthly Chart | 업종월봉조회요청 |
| [`ka20019`](#ka20019) | `industry_yearly_chart()` | Industry Yearly Chart | 업종년봉조회요청 |
| [`ka50079`](#ka50079) | `gold_spot_tick_chart()` | Gold Spot Tick Chart | 금현물틱차트조회요청 |
| [`ka50080`](#ka50080) | `gold_spot_minute_chart()` | Gold Spot Minute Chart | 금현물분봉차트조회요청 |
| [`ka50081`](#ka50081) | `gold_spot_daily_chart()` | Gold Spot Daily Chart | 금현물일봉차트조회요청 |
| [`ka50082`](#ka50082) | `gold_spot_weekly_chart()` | Gold Spot Weekly Chart | 금현물주봉차트조회요청 |
| [`ka50083`](#ka50083) | `gold_spot_monthly_chart()` | Gold Spot Monthly Chart | 금현물월봉차트조회요청 |
| [`ka50091`](#ka50091) | `gold_spot_intraday_tick_chart()` | Gold Spot Intraday Tick Chart | 금현물당일틱차트조회요청 |
| [`ka50092`](#ka50092) | `gold_spot_intraday_minute_chart()` | Gold Spot Intraday Minute Chart | 금현물당일분봉차트조회요청 |

<a id="ka10060"></a>

## `ka10060` · `investor_institution_chart()` — Investor/Institution Chart by Stock

종목별투자자기관별차트요청 · `POST /api/dostk/chart`

```python
api.chart.investor_institution_chart(dt=..., stk_cd=..., amt_qty_tp=..., trde_tp=..., unit_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `dt` | Date | 일자 | Y | 8 | YYYYMMDD |
| `stk_cd` | Stock code | 종목코드 | Y | 20 | Exchange-specific stock code (KRX:039490,NXT:039490_NX,SOR:039490_AL) |
| `amt_qty_tp` | Amount/quantity type | 금액수량구분 | Y | 1 | 1: amount, 2: quantity |
| `trde_tp` | Trade type | 매매구분 | Y | 1 | 0: net buying, 1: buy, 2: sell |
| `unit_tp` | Unit type | 단위구분 | Y | 4 | 1000: thousand shares, 1: single shares |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `stk_invsr_orgn_chart` (list) | Investor and institution chart by stock | 종목별투자자기관별차트 |  |   |
| `stk_invsr_orgn_chart[].dt` | Date | 일자 | 20 | YYYYMMDD |
| `stk_invsr_orgn_chart[].cur_prc` | Current price | 현재가 | 20 | Unit: KRW, signed number |
| `stk_invsr_orgn_chart[].pred_pre` | Change from previous day | 전일대비 | 20 | Unit: KRW, signed number |
| `stk_invsr_orgn_chart[].acc_trde_prica` | Cumulative trading value | 누적거래대금 | 20 | Unit: KRW 1 million |
| `stk_invsr_orgn_chart[].ind_invsr` | Individual investors | 개인투자자 | 20 | Unit: KRW 1 million |
| `stk_invsr_orgn_chart[].frgnr_invsr` | Foreign investors | 외국인투자자 | 20 | Unit: KRW 1 million |
| `stk_invsr_orgn_chart[].orgn` | Institutions | 기관계 | 20 | Unit: KRW 1 million |
| `stk_invsr_orgn_chart[].fnnc_invt` | Financial investment | 금융투자 | 20 | Unit: KRW 1 million |
| `stk_invsr_orgn_chart[].insrnc` | Insurance | 보험 | 20 | Unit: KRW 1 million |
| `stk_invsr_orgn_chart[].invtrt` | Investment trusts | 투신 | 20 | Unit: KRW 1 million |
| `stk_invsr_orgn_chart[].etc_fnnc` | Other financial institutions | 기타금융 | 20 | Unit: KRW 1 million |
| `stk_invsr_orgn_chart[].bank` | Banks | 은행 | 20 | Unit: KRW 1 million |
| `stk_invsr_orgn_chart[].penfnd_etc` | Pension funds etc. | 연기금등 | 20 | Unit: KRW 1 million |
| `stk_invsr_orgn_chart[].samo_fund` | Private equity funds | 사모펀드 | 20 | Unit: KRW 1 million |
| `stk_invsr_orgn_chart[].natn` | Government | 국가 | 20 | Unit: KRW 1 million |
| `stk_invsr_orgn_chart[].etc_corp` | Other corporations | 기타법인 | 20 | Unit: KRW 1 million |
| `stk_invsr_orgn_chart[].natfor` | Domestic/foreign investors | 내외국인 | 20 | Unit: KRW 1 million |

<a id="ka10064"></a>

## `ka10064` · `intraday_investor_chart()` — Intraday Investor Trading Chart by Time Slot

장중투자자별매매차트요청 · `POST /api/dostk/chart`

```python
api.chart.intraday_investor_chart(mrkt_tp=..., amt_qty_tp=..., trde_tp=..., stk_cd=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `mrkt_tp` | Market type | 시장구분 | Y | 3 | 000: all, 001: KOSPI, 101: KOSDAQ |
| `amt_qty_tp` | Amount/quantity type | 금액수량구분 | Y | 1 | 1: amount, 2: quantity |
| `trde_tp` | Trade type | 매매구분 | Y | 1 | 0: net buying, 1: buy, 2: sell |
| `stk_cd` | Stock code | 종목코드 | Y | 20 | Exchange-specific stock code (KRX:039490,NXT:039490_NX,SOR:039490_AL) |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `opmr_invsr_trde_chart` (list) | Intraday trading by investor chart | 장중투자자별매매차트 |  |   |
| `opmr_invsr_trde_chart[].tm` | Time | 시간 | 20 | HHmmss |
| `opmr_invsr_trde_chart[].frgnr_invsr` | Foreign investors | 외국인투자자 | 20 | Unit: 1 share or KRW 1 million (set by the amt_qty_tp parameter) |
| `opmr_invsr_trde_chart[].orgn` | Institutions | 기관계 | 20 | Unit: 1 share or KRW 1 million (set by the amt_qty_tp parameter) |
| `opmr_invsr_trde_chart[].invtrt` | Investment trusts | 투신 | 20 | Unit: 1 share or KRW 1 million (set by the amt_qty_tp parameter) |
| `opmr_invsr_trde_chart[].insrnc` | Insurance | 보험 | 20 | Unit: 1 share or KRW 1 million (set by the amt_qty_tp parameter) |
| `opmr_invsr_trde_chart[].bank` | Banks | 은행 | 20 | Unit: 1 share or KRW 1 million (set by the amt_qty_tp parameter) |
| `opmr_invsr_trde_chart[].penfnd_etc` | Pension funds etc. | 연기금등 | 20 | Unit: 1 share or KRW 1 million (set by the amt_qty_tp parameter) |
| `opmr_invsr_trde_chart[].etc_corp` | Other corporations | 기타법인 | 20 | Unit: 1 share or KRW 1 million (set by the amt_qty_tp parameter) |
| `opmr_invsr_trde_chart[].natn` | Government | 국가 | 20 | Unit: 1 share or KRW 1 million (set by the amt_qty_tp parameter) |

<a id="ka10079"></a>

## `ka10079` · `stock_tick_chart()` — Stock Tick Chart

주식틱차트조회요청 · `POST /api/dostk/chart`

```python
api.chart.stock_tick_chart(stk_cd=..., tic_scope=..., upd_stkpc_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stk_cd` | Stock code | 종목코드 | Y | 20 | Exchange-specific stock code (KRX:039490,NXT:039490_NX,SOR:039490_AL) |
| `tic_scope` | Tick range | 틱범위 | Y | 2 | 1: 1 tick, 3: 3 ticks, 5: 5 ticks, 10: 10 ticks, 30: 30 ticks |
| `upd_stkpc_tp` | Adjusted price type | 수정주가구분 | Y | 1 | 0 or 1 |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `stk_cd` | Stock code | 종목코드 | 6 |   |
| `last_tic_cnt` | Last tick count | 마지막틱갯수 |  |   |
| `stk_tic_chart_qry` (list) | Stock tick chart | 주식틱차트조회 |  |   |
| `stk_tic_chart_qry[].cur_prc` | Current price | 현재가 | 20 | Unit: KRW |
| `stk_tic_chart_qry[].trde_qty` | Volume | 거래량 | 20 | Unit: 1 share |
| `stk_tic_chart_qry[].cntr_tm` | Execution time | 체결시간 | 20 | YYYYMMDDHHmmss |
| `stk_tic_chart_qry[].open_pric` | Open price | 시가 | 20 | Unit: KRW |
| `stk_tic_chart_qry[].high_pric` | High price | 고가 | 20 | Unit: KRW |
| `stk_tic_chart_qry[].low_pric` | Low price | 저가 | 20 | Unit: KRW |
| `stk_tic_chart_qry[].pred_pre` | Change from previous day | 전일대비 | 20 | Current price - previous day close price |
| `stk_tic_chart_qry[].pred_pre_sig` | Change sign (vs previous day) | 전일대비 기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |

<a id="ka10080"></a>

## `ka10080` · `stock_minute_chart()` — Stock Minute Chart

주식분봉차트조회요청 · `POST /api/dostk/chart`

```python
api.chart.stock_minute_chart(stk_cd=..., tic_scope=..., upd_stkpc_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stk_cd` | Stock code | 종목코드 | Y | 20 | Exchange-specific stock code (KRX:039490,NXT:039490_NX,SOR:039490_AL) |
| `tic_scope` | Tick range | 틱범위 | Y | 2 | 1: 1 minute, 3: 3 minutes, 5: 5 minutes, 10: 10 minutes, 15: 15 minutes, 30: 30 minutes, 45: 45 minutes, 60: 60 minutes |
| `upd_stkpc_tp` | Adjusted price type | 수정주가구분 | Y | 1 | 0 or 1 |
| `base_dt` | Base date | 기준일자 |  | 8 | YYYYMMDD |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `stk_cd` | Stock code | 종목코드 | 6 |   |
| `stk_min_pole_chart_qry` (list) | Stock minute chart | 주식분봉차트조회 |  |   |
| `stk_min_pole_chart_qry[].cur_prc` | Current price | 현재가(종가) | 20 | Unit: KRW, signed number |
| `stk_min_pole_chart_qry[].trde_qty` | Volume | 거래량 | 20 | Unit: 1 share |
| `stk_min_pole_chart_qry[].cntr_tm` | Execution time | 체결시간 | 20 | YYYYMMDDHHmmss |
| `stk_min_pole_chart_qry[].open_pric` | Open price | 시가 | 20 | Unit: KRW, signed number |
| `stk_min_pole_chart_qry[].high_pric` | High price | 고가 | 20 | Unit: KRW, signed number |
| `stk_min_pole_chart_qry[].low_pric` | Low price | 저가 | 20 | Unit: KRW, signed number |
| `stk_min_pole_chart_qry[].pred_pre` | Change from previous day | 전일대비 | 20 | Current price - previous day close price |
| `stk_min_pole_chart_qry[].pred_pre_sig` | Change sign (vs previous day) | 전일대비 기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |

<a id="ka10081"></a>

## `ka10081` · `stock_daily_chart()` — Stock Daily Chart

주식일봉차트조회요청 · `POST /api/dostk/chart`

```python
api.chart.stock_daily_chart(stk_cd=..., base_dt=..., upd_stkpc_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stk_cd` | Stock code | 종목코드 | Y | 20 | Exchange-specific stock code (KRX:039490,NXT:039490_NX,SOR:039490_AL) |
| `base_dt` | Base date | 기준일자 | Y | 8 | YYYYMMDD |
| `upd_stkpc_tp` | Adjusted price type | 수정주가구분 | Y | 1 | 0 or 1 / If you want adjusted prices applied, set base_dt to a date on or after the rights record date and query or use continuation. For example, querying Samsung Electronics with base_dt set to May 4, 2018 (stock split rights date) and adjusted price applied (1) returns data before May 4, 2018 with adjusted prices in the 30,000 KRW range. Continuation works the same way. If base_dt is set to May 3, 2018 or earlier, before the rights date, adjusted prices are not applied and prices of 2,000,000 KRW or more are returned. To query historical chart data with adjusted prices applied, set base_dt to a date after the relevant rights date, set adjusted price applied (1), then query and use continuation |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `stk_cd` | Stock code | 종목코드 | 6 |   |
| `stk_dt_pole_chart_qry` (list) | Stock daily chart | 주식일봉차트조회 |  |   |
| `stk_dt_pole_chart_qry[].cur_prc` | Current price | 현재가 | 20 | Unit: KRW |
| `stk_dt_pole_chart_qry[].trde_qty` | Volume | 거래량 | 20 | Unit: 1 share |
| `stk_dt_pole_chart_qry[].trde_prica` | Trading value | 거래대금 | 20 | Unit: KRW 1 million |
| `stk_dt_pole_chart_qry[].dt` | Date | 일자 | 20 | YYYYMMDD |
| `stk_dt_pole_chart_qry[].open_pric` | Open price | 시가 | 20 | Unit: KRW |
| `stk_dt_pole_chart_qry[].high_pric` | High price | 고가 | 20 | Unit: KRW |
| `stk_dt_pole_chart_qry[].low_pric` | Low price | 저가 | 20 | Unit: KRW |
| `stk_dt_pole_chart_qry[].pred_pre` | Change from previous day | 전일대비 | 20 | Current price - previous day close price |
| `stk_dt_pole_chart_qry[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `stk_dt_pole_chart_qry[].trde_tern_rt` | Trading turnover rate | 거래회전율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |

<a id="ka10082"></a>

## `ka10082` · `stock_weekly_chart()` — Stock Weekly Chart

주식주봉차트조회요청 · `POST /api/dostk/chart`

```python
api.chart.stock_weekly_chart(stk_cd=..., base_dt=..., upd_stkpc_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stk_cd` | Stock code | 종목코드 | Y | 20 | Exchange-specific stock code (KRX:039490,NXT:039490_NX,SOR:039490_AL) |
| `base_dt` | Base date | 기준일자 | Y | 8 | YYYYMMDD |
| `upd_stkpc_tp` | Adjusted price type | 수정주가구분 | Y | 1 | 0 or 1 |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `stk_cd` | Stock code | 종목코드 | 6 |   |
| `stk_stk_pole_chart_qry` (list) | Stock weekly chart | 주식주봉차트조회 |  |   |
| `stk_stk_pole_chart_qry[].cur_prc` | Current price | 현재가 | 20 | Unit: KRW |
| `stk_stk_pole_chart_qry[].trde_qty` | Volume | 거래량 | 20 | Unit: 1 share |
| `stk_stk_pole_chart_qry[].trde_prica` | Trading value | 거래대금 | 20 | Unit: KRW |
| `stk_stk_pole_chart_qry[].dt` | Date | 일자 | 20 | YYYYMMDD |
| `stk_stk_pole_chart_qry[].open_pric` | Open price | 시가 | 20 | Unit: KRW |
| `stk_stk_pole_chart_qry[].high_pric` | High price | 고가 | 20 | Unit: KRW |
| `stk_stk_pole_chart_qry[].low_pric` | Low price | 저가 | 20 | Unit: KRW |
| `stk_stk_pole_chart_qry[].pred_pre` | Change from previous day | 전일대비 | 20 | Current price - previous day close price |
| `stk_stk_pole_chart_qry[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `stk_stk_pole_chart_qry[].trde_tern_rt` | Trading turnover rate | 거래회전율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |

<a id="ka10083"></a>

## `ka10083` · `stock_monthly_chart()` — Stock Monthly Chart

주식월봉차트조회요청 · `POST /api/dostk/chart`

```python
api.chart.stock_monthly_chart(stk_cd=..., base_dt=..., upd_stkpc_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stk_cd` | Stock code | 종목코드 | Y | 20 | Exchange-specific stock code (KRX:039490,NXT:039490_NX,SOR:039490_AL) |
| `base_dt` | Base date | 기준일자 | Y | 8 | YYYYMMDD |
| `upd_stkpc_tp` | Adjusted price type | 수정주가구분 | Y | 1 | 0 or 1 |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `stk_cd` | Stock code | 종목코드 | 6 |   |
| `stk_mth_pole_chart_qry` (list) | Stock monthly chart | 주식월봉차트조회 |  |   |
| `stk_mth_pole_chart_qry[].cur_prc` | Current price | 현재가 | 20 | Unit: KRW |
| `stk_mth_pole_chart_qry[].trde_qty` | Volume | 거래량 | 20 | Unit: 1 share |
| `stk_mth_pole_chart_qry[].trde_prica` | Trading value | 거래대금 | 20 | Unit: KRW |
| `stk_mth_pole_chart_qry[].dt` | Date | 일자 | 20 | YYYYMMDD |
| `stk_mth_pole_chart_qry[].open_pric` | Open price | 시가 | 20 | Unit: KRW |
| `stk_mth_pole_chart_qry[].high_pric` | High price | 고가 | 20 | Unit: KRW |
| `stk_mth_pole_chart_qry[].low_pric` | Low price | 저가 | 20 | Unit: KRW |
| `stk_mth_pole_chart_qry[].pred_pre` | Change from previous day | 전일대비 | 20 | Current price - previous day close price |
| `stk_mth_pole_chart_qry[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `stk_mth_pole_chart_qry[].trde_tern_rt` | Trading turnover rate | 거래회전율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |

<a id="ka10094"></a>

## `ka10094` · `stock_yearly_chart()` — Stock Yearly Chart

주식년봉차트조회요청 · `POST /api/dostk/chart`

```python
api.chart.stock_yearly_chart(stk_cd=..., base_dt=..., upd_stkpc_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stk_cd` | Stock code | 종목코드 | Y | 20 | Exchange-specific stock code (KRX:039490,NXT:039490_NX,SOR:039490_AL) |
| `base_dt` | Base date | 기준일자 | Y | 8 | YYYYMMDD |
| `upd_stkpc_tp` | Adjusted price type | 수정주가구분 | Y | 1 | 0 or 1 |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `stk_cd` | Stock code | 종목코드 | 6 |   |
| `stk_yr_pole_chart_qry` (list) | Stock yearly chart | 주식년봉차트조회 |  |   |
| `stk_yr_pole_chart_qry[].cur_prc` | Current price | 현재가 | 20 | Unit: KRW |
| `stk_yr_pole_chart_qry[].trde_qty` | Volume | 거래량 | 20 | Unit: 1 share |
| `stk_yr_pole_chart_qry[].trde_prica` | Trading value | 거래대금 | 20 | Unit: KRW |
| `stk_yr_pole_chart_qry[].dt` | Date | 일자 | 20 | YYYYMMDD |
| `stk_yr_pole_chart_qry[].open_pric` | Open price | 시가 | 20 | Unit: KRW |
| `stk_yr_pole_chart_qry[].high_pric` | High price | 고가 | 20 | Unit: KRW |
| `stk_yr_pole_chart_qry[].low_pric` | Low price | 저가 | 20 | Unit: KRW |

<a id="ka20004"></a>

## `ka20004` · `industry_tick_chart()` — Industry Tick Chart

업종틱차트조회요청 · `POST /api/dostk/chart`

```python
api.chart.industry_tick_chart(inds_cd=..., tic_scope=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `inds_cd` | Sector code | 업종코드 | Y | 3 | 001: composite (KOSPI), 002: large cap, 003: mid cap, 004: small cap, 101: composite (KOSDAQ), 201: KOSPI200, 302: KOSTAR, 701: KRX100, others: see sector codes |
| `tic_scope` | Tick range | 틱범위 | Y | 2 | 1: 1 tick, 3: 3 ticks, 5: 5 ticks, 10: 10 ticks, 30: 30 ticks |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `inds_cd` | Sector code | 업종코드 | 20 |   |
| `inds_tic_chart_qry` (list) | Sector tick chart query | 업종틱차트조회 |  |   |
| `inds_tic_chart_qry[].cur_prc` | Current price | 현재가 | 20 | Unit: index ※ Index values are provided multiplied by 100 with the decimal point removed. |
| `inds_tic_chart_qry[].trde_qty` | Volume | 거래량 | 20 | Unit: 1 share |
| `inds_tic_chart_qry[].cntr_tm` | Execution time | 체결시간 | 20 | YYYYMMDDHHmmss |
| `inds_tic_chart_qry[].open_pric` | Open price | 시가 | 20 | Unit: index ※ Index values are provided multiplied by 100 with the decimal point removed. |
| `inds_tic_chart_qry[].high_pric` | High price | 고가 | 20 | Unit: index ※ Index values are provided multiplied by 100 with the decimal point removed. |
| `inds_tic_chart_qry[].low_pric` | Low price | 저가 | 20 | Unit: index ※ Index values are provided multiplied by 100 with the decimal point removed. |
| `inds_tic_chart_qry[].pred_pre` | Change from previous day | 전일대비 | 20 | Current price - previous day close price |
| `inds_tic_chart_qry[].pred_pre_sig` | Change sign (vs previous day) | 전일대비 기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |

<a id="ka20005"></a>

## `ka20005` · `industry_minute_chart()` — Industry Minute Chart

업종분봉조회요청 · `POST /api/dostk/chart`

```python
api.chart.industry_minute_chart(inds_cd=..., tic_scope=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `inds_cd` | Sector code | 업종코드 | Y | 3 | 001: composite (KOSPI), 002: large cap, 003: mid cap, 004: small cap, 101: composite (KOSDAQ), 201: KOSPI200, 302: KOSTAR, 701: KRX100, others: see sector codes |
| `tic_scope` | Tick range | 틱범위 | Y | 2 | 1: 1 minute, 3: 3 minutes, 5: 5 minutes, 10: 10 minutes, 15: 15 minutes, 30: 30 minutes, 45: 45 minutes, 60: 60 minutes |
| `base_dt` | Base date | 기준일자 |  | 8 | YYYYMMDD |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `inds_cd` | Sector code | 업종코드 | 20 |   |
| `inds_min_pole_qry` (list) | Sector minute chart query | 업종분봉조회 |  |   |
| `inds_min_pole_qry[].cur_prc` | Current price | 현재가 | 20 | Unit: index ※ Index values are provided multiplied by 100 with the decimal point removed. |
| `inds_min_pole_qry[].trde_qty` | Volume | 거래량 | 20 |   |
| `inds_min_pole_qry[].cntr_tm` | Execution time | 체결시간 | 20 |   |
| `inds_min_pole_qry[].open_pric` | Open price | 시가 | 20 | Unit: index ※ Index values are provided multiplied by 100 with the decimal point removed. |
| `inds_min_pole_qry[].high_pric` | High price | 고가 | 20 | Unit: index ※ Index values are provided multiplied by 100 with the decimal point removed. |
| `inds_min_pole_qry[].low_pric` | Low price | 저가 | 20 | Unit: index ※ Index values are provided multiplied by 100 with the decimal point removed. |
| `inds_min_pole_qry[].acc_trde_qty` | Cumulative volume | 누적거래량 | 20 | Unit: 1 share |
| `inds_min_pole_qry[].pred_pre` | Change from previous day | 전일대비 | 20 | Current price - previous day close price |
| `inds_min_pole_qry[].pred_pre_sig` | Change sign (vs previous day) | 전일대비 기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |

<a id="ka20006"></a>

## `ka20006` · `industry_daily_chart()` — Industry Daily Chart

업종일봉조회요청 · `POST /api/dostk/chart`

```python
api.chart.industry_daily_chart(inds_cd=..., base_dt=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `inds_cd` | Sector code | 업종코드 | Y | 3 | 001: composite (KOSPI), 002: large cap, 003: mid cap, 004: small cap, 101: composite (KOSDAQ), 201: KOSPI200, 302: KOSTAR, 701: KRX100, others: see sector codes |
| `base_dt` | Base date | 기준일자 | Y | 8 | YYYYMMDD |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `inds_cd` | Sector code | 업종코드 | 20 |   |
| `inds_dt_pole_qry` (list) | Sector daily chart query | 업종일봉조회 |  |   |
| `inds_dt_pole_qry[].cur_prc` | Current price | 현재가 | 20 | Unit: index ※ Index values are provided multiplied by 100 with the decimal point removed. |
| `inds_dt_pole_qry[].trde_qty` | Volume | 거래량 | 20 | Unit: 1 share |
| `inds_dt_pole_qry[].dt` | Date | 일자 | 20 | YYYYMMDD |
| `inds_dt_pole_qry[].open_pric` | Open price | 시가 | 20 | Unit: index ※ Index values are provided multiplied by 100 with the decimal point removed. |
| `inds_dt_pole_qry[].high_pric` | High price | 고가 | 20 | Unit: index ※ Index values are provided multiplied by 100 with the decimal point removed. |
| `inds_dt_pole_qry[].low_pric` | Low price | 저가 | 20 | Unit: index ※ Index values are provided multiplied by 100 with the decimal point removed. |
| `inds_dt_pole_qry[].trde_prica` | Trading value | 거래대금 | 20 | Unit: KRW 1 million |

<a id="ka20007"></a>

## `ka20007` · `industry_weekly_chart()` — Industry Weekly Chart

업종주봉조회요청 · `POST /api/dostk/chart`

```python
api.chart.industry_weekly_chart(inds_cd=..., base_dt=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `inds_cd` | Sector code | 업종코드 | Y | 8 | 001: composite (KOSPI), 002: large cap, 003: mid cap, 004: small cap, 101: composite (KOSDAQ), 201: KOSPI200, 302: KOSTAR, 701: KRX100, others: see sector codes |
| `base_dt` | Base date | 기준일자 | Y | 3 | YYYYMMDD |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `inds_cd` | Sector code | 업종코드 | 20 |   |
| `inds_stk_pole_qry` (list) | Sector weekly chart query | 업종주봉조회 |  |   |
| `inds_stk_pole_qry[].cur_prc` | Current price | 현재가 | 20 | Unit: index ※ Index values are provided multiplied by 100 with the decimal point removed. |
| `inds_stk_pole_qry[].trde_qty` | Volume | 거래량 | 20 | Unit: 1 share |
| `inds_stk_pole_qry[].dt` | Date | 일자 | 20 | YYYYMMDD |
| `inds_stk_pole_qry[].open_pric` | Open price | 시가 | 20 | Unit: index ※ Index values are provided multiplied by 100 with the decimal point removed. |
| `inds_stk_pole_qry[].high_pric` | High price | 고가 | 20 | Unit: index ※ Index values are provided multiplied by 100 with the decimal point removed. |
| `inds_stk_pole_qry[].low_pric` | Low price | 저가 | 20 | Unit: index ※ Index values are provided multiplied by 100 with the decimal point removed. |
| `inds_stk_pole_qry[].trde_prica` | Trading value | 거래대금 | 20 | Unit: KRW 1 million |

<a id="ka20008"></a>

## `ka20008` · `industry_monthly_chart()` — Industry Monthly Chart

업종월봉조회요청 · `POST /api/dostk/chart`

```python
api.chart.industry_monthly_chart(inds_cd=..., base_dt=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `inds_cd` | Sector code | 업종코드 | Y | 3 | 001: composite (KOSPI), 002: large cap, 003: mid cap, 004: small cap, 101: composite (KOSDAQ), 201: KOSPI200, 302: KOSTAR, 701: KRX100, others: see sector codes |
| `base_dt` | Base date | 기준일자 | Y | 8 | YYYYMMDD |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `inds_cd` | Sector code | 업종코드 | 20 |   |
| `inds_mth_pole_qry` (list) | Sector monthly chart query | 업종월봉조회 |  |   |
| `inds_mth_pole_qry[].cur_prc` | Current price | 현재가 | 20 | Unit: index ※ Index values are provided multiplied by 100 with the decimal point removed. |
| `inds_mth_pole_qry[].trde_qty` | Volume | 거래량 | 20 | Unit: 1 share |
| `inds_mth_pole_qry[].dt` | Date | 일자 | 20 | YYYYMMDD |
| `inds_mth_pole_qry[].open_pric` | Open price | 시가 | 20 | Unit: index ※ Index values are provided multiplied by 100 with the decimal point removed. |
| `inds_mth_pole_qry[].high_pric` | High price | 고가 | 20 | Unit: index ※ Index values are provided multiplied by 100 with the decimal point removed. |
| `inds_mth_pole_qry[].low_pric` | Low price | 저가 | 20 | Unit: index ※ Index values are provided multiplied by 100 with the decimal point removed. |
| `inds_mth_pole_qry[].trde_prica` | Trading value | 거래대금 | 20 |   |

<a id="ka20019"></a>

## `ka20019` · `industry_yearly_chart()` — Industry Yearly Chart

업종년봉조회요청 · `POST /api/dostk/chart`

```python
api.chart.industry_yearly_chart(inds_cd=..., base_dt=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `inds_cd` | Sector code | 업종코드 | Y | 3 | 001: composite (KOSPI), 002: large cap, 003: mid cap, 004: small cap, 101: composite (KOSDAQ), 201: KOSPI200, 302: KOSTAR, 701: KRX100, others: see sector codes |
| `base_dt` | Base date | 기준일자 | Y | 8 | YYYYMMDD |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `inds_cd` | Sector code | 업종코드 | 20 |   |
| `inds_yr_pole_qry` (list) | Sector yearly chart query | 업종년봉조회 |  |   |
| `inds_yr_pole_qry[].cur_prc` | Current price | 현재가 | 20 | Unit: index ※ Index values are provided multiplied by 100 with the decimal point removed. |
| `inds_yr_pole_qry[].trde_qty` | Volume | 거래량 | 20 | Unit: 1 share |
| `inds_yr_pole_qry[].dt` | Date | 일자 | 20 | YYYYMMDD |
| `inds_yr_pole_qry[].open_pric` | Open price | 시가 | 20 | Unit: index ※ Index values are provided multiplied by 100 with the decimal point removed. |
| `inds_yr_pole_qry[].high_pric` | High price | 고가 | 20 | Unit: index ※ Index values are provided multiplied by 100 with the decimal point removed. |
| `inds_yr_pole_qry[].low_pric` | Low price | 저가 | 20 | Unit: index ※ Index values are provided multiplied by 100 with the decimal point removed. |
| `inds_yr_pole_qry[].trde_prica` | Trading value | 거래대금 | 20 | Unit: KRW 1 million |

<a id="ka50079"></a>

## `ka50079` · `gold_spot_tick_chart()` — Gold Spot Tick Chart

금현물틱차트조회요청 · `POST /api/dostk/chart`

```python
api.chart.gold_spot_tick_chart(stk_cd=..., tic_scope=..., upd_stkpc_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stk_cd` | Stock code | 종목코드 | Y | 20 | M04020000 gold 99.99_1kg, M04020100 mini gold 99.99_100g |
| `tic_scope` | Tick range | 틱범위 | Y | 2 | 1: 1 tick, 3: 3 ticks, 5: 5 ticks, 10: 10 ticks, 30: 30 ticks |
| `upd_stkpc_tp` | Adjusted price type | 수정주가구분 | Y | 1 | 0 or 1 |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `gds_tic_chart_qry` (list) | Gold spot tick chart query | 금현물틱차트조회 |  |   |
| `gds_tic_chart_qry[].cur_prc` | Current price | 현재가 | 20 | Unit: KRW |
| `gds_tic_chart_qry[].pred_pre` | Change from previous day | 전일대비 | 20 | Unit: KRW |
| `gds_tic_chart_qry[].trde_qty` | Volume | 거래량 | 20 | Unit: 1 share |
| `gds_tic_chart_qry[].open_pric` | Open price | 시가 | 20 | Unit: KRW |
| `gds_tic_chart_qry[].high_pric` | High price | 고가 | 20 | Unit: KRW |
| `gds_tic_chart_qry[].low_pric` | Low price | 저가 |  | Unit: KRW |
| `gds_tic_chart_qry[].cntr_tm` | Execution time | 체결시간 | 20 | YYYYMMDDHHmmss |
| `gds_tic_chart_qry[].dt` | Date | 일자 | 20 | YYYYMMDDHHmmss |
| `gds_tic_chart_qry[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |

<a id="ka50080"></a>

## `ka50080` · `gold_spot_minute_chart()` — Gold Spot Minute Chart

금현물분봉차트조회요청 · `POST /api/dostk/chart`

```python
api.chart.gold_spot_minute_chart(stk_cd=..., tic_scope=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stk_cd` | Stock code | 종목코드 | Y | 20 | M04020000 gold 99.99_1kg, M04020100 mini gold 99.99_100g |
| `tic_scope` | Tick range | 틱범위 | Y | 3 | 1: 1 minute, 3: 3 minutes, 5: 5 minutes, 10: 10 minutes, 15: 15 minutes, 30: 30 minutes, 45: 45 minutes, 60: 60 minutes |
| `upd_stkpc_tp` | Adjusted price type | 수정주가구분 |  | 1 | 0 or 1 |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `gds_min_chart_qry` (list) | Gold spot minute chart query | 금현물분봉차트조회 |  |   |
| `gds_min_chart_qry[].cur_prc` | Current price | 현재가 | 20 | Unit: KRW |
| `gds_min_chart_qry[].pred_pre` | Change from previous day | 전일대비 | 20 | Unit: KRW |
| `gds_min_chart_qry[].acc_trde_qty` | Cumulative volume | 누적거래량 | 20 | Unit: 1 share |
| `gds_min_chart_qry[].trde_qty` | Volume | 거래량 | 20 | Unit: 1 share |
| `gds_min_chart_qry[].open_pric` | Open price | 시가 | 20 | Unit: KRW |
| `gds_min_chart_qry[].high_pric` | High price | 고가 | 20 | Unit: KRW |
| `gds_min_chart_qry[].low_pric` | Low price | 저가 | 20 | Unit: KRW |
| `gds_min_chart_qry[].cntr_tm` | Execution time | 체결시간 | 20 | YYYYMMDDHHmmss |
| `gds_min_chart_qry[].dt` | Date | 일자 | 20 | YYYYMMDDHHmmss |
| `gds_min_chart_qry[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |

<a id="ka50081"></a>

## `ka50081` · `gold_spot_daily_chart()` — Gold Spot Daily Chart

금현물일봉차트조회요청 · `POST /api/dostk/chart`

```python
api.chart.gold_spot_daily_chart(stk_cd=..., base_dt=..., upd_stkpc_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stk_cd` | Stock code | 종목코드 | Y | 20 | M04020000 gold 99.99_1kg, M04020100 mini gold 99.99_100g |
| `base_dt` | Base date | 기준일자 | Y | 8 | YYYYMMDD |
| `upd_stkpc_tp` | Adjusted price type | 수정주가구분 | Y | 1 | 0 or 1 |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `gds_day_chart_qry` (list) | Gold spot daily chart query | 금현물일봉차트조회 |  |   |
| `gds_day_chart_qry[].cur_prc` | Current price | 현재가 | 20 | Unit: KRW |
| `gds_day_chart_qry[].acc_trde_qty` | Cumulative volume | 누적 거래량 | 20 | Unit: 1 share |
| `gds_day_chart_qry[].acc_trde_prica` | Cumulative trading value | 누적 거래대금 | 20 | Unit: KRW 1 million |
| `gds_day_chart_qry[].open_pric` | Open price | 시가 | 20 | Unit: KRW |
| `gds_day_chart_qry[].high_pric` | High price | 고가 | 20 | Unit: KRW |
| `gds_day_chart_qry[].low_pric` | Low price | 저가 | 20 | Unit: KRW |
| `gds_day_chart_qry[].dt` | Date | 일자 | 20 | YYYYMMDD |
| `gds_day_chart_qry[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |

<a id="ka50082"></a>

## `ka50082` · `gold_spot_weekly_chart()` — Gold Spot Weekly Chart

금현물주봉차트조회요청 · `POST /api/dostk/chart`

```python
api.chart.gold_spot_weekly_chart(stk_cd=..., base_dt=..., upd_stkpc_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stk_cd` | Stock code | 종목코드 | Y | 20 | M04020000 gold 99.99_1kg, M04020100 mini gold 99.99_100g |
| `base_dt` | Base date | 기준일자 | Y | 8 | YYYYMMDD |
| `upd_stkpc_tp` | Adjusted price type | 수정주가구분 | Y | 1 | 0 or 1 |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `gds_week_chart_qry` (list) | Gold spot weekly chart query | 금현물일봉차트조회 |  |   |
| `gds_week_chart_qry[].cur_prc` | Current price | 현재가 | 20 | Unit: KRW |
| `gds_week_chart_qry[].acc_trde_qty` | Cumulative volume | 누적 거래량 | 20 | Unit: 1 share |
| `gds_week_chart_qry[].acc_trde_prica` | Cumulative trading value | 누적 거래대금 | 20 | Unit: KRW 1 million |
| `gds_week_chart_qry[].open_pric` | Open price | 시가 | 20 | Unit: KRW |
| `gds_week_chart_qry[].high_pric` | High price | 고가 | 20 | Unit: KRW |
| `gds_week_chart_qry[].low_pric` | Low price | 저가 | 20 | Unit: KRW |
| `gds_week_chart_qry[].dt` | Date | 일자 | 20 | YYYYMMDDHHmmss |

<a id="ka50083"></a>

## `ka50083` · `gold_spot_monthly_chart()` — Gold Spot Monthly Chart

금현물월봉차트조회요청 · `POST /api/dostk/chart`

```python
api.chart.gold_spot_monthly_chart(stk_cd=..., base_dt=..., upd_stkpc_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stk_cd` | Stock code | 종목코드 | Y | 20 | M04020000 gold 99.99_1kg, M04020100 mini gold 99.99_100g |
| `base_dt` | Base date | 기준일자 | Y | 8 | YYYYMMDD |
| `upd_stkpc_tp` | Adjusted price type | 수정주가구분 | Y | 1 | 0 or 1 |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `gds_month_chart_qry` (list) | Gold spot monthly chart query | 금현물일봉차트조회 |  |   |
| `gds_month_chart_qry[].cur_prc` | Current price | 현재가 | 20 | Unit: KRW |
| `gds_month_chart_qry[].acc_trde_qty` | Cumulative volume | 누적 거래량 | 20 | Unit: 1 share |
| `gds_month_chart_qry[].acc_trde_prica` | Cumulative trading value | 누적 거래대금 | 20 | Unit: KRW |
| `gds_month_chart_qry[].open_pric` | Open price | 시가 | 20 | Unit: KRW |
| `gds_month_chart_qry[].high_pric` | High price | 고가 | 20 | Unit: KRW |
| `gds_month_chart_qry[].low_pric` | Low price | 저가 | 20 | Unit: KRW |
| `gds_month_chart_qry[].dt` | Date | 일자 | 20 | YYYYMMDDHHmmss |

<a id="ka50091"></a>

## `ka50091` · `gold_spot_intraday_tick_chart()` — Gold Spot Intraday Tick Chart

금현물당일틱차트조회요청 · `POST /api/dostk/chart`

```python
api.chart.gold_spot_intraday_tick_chart(stk_cd=..., tic_scope=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stk_cd` | Stock code | 종목코드 | Y | 20 | M04020000 gold 99.99_1kg, M04020100 mini gold 99.99_100g |
| `tic_scope` | Tick range | 틱범위 | Y | 2 | 1: 1 tick, 3: 3 ticks, 5: 5 ticks, 10: 10 ticks, 30: 30 ticks |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `gds_tic_chart_qry` (list) | Gold spot tick chart query | 금현물일봉차트조회 |  |   |
| `gds_tic_chart_qry[].cntr_pric` | Execution price | 체결가 | 20 | Unit: KRW |
| `gds_tic_chart_qry[].pred_pre` | Change from previous day | 전일 대비(원) | 20 | Unit: KRW |
| `gds_tic_chart_qry[].trde_qty` | Volume | 거래량(체결량) | 20 | Unit: 1 share |
| `gds_tic_chart_qry[].open_pric` | Open price | 시가 | 20 | Unit: KRW |
| `gds_tic_chart_qry[].high_pric` | High price | 고가 | 20 | Unit: KRW |
| `gds_tic_chart_qry[].low_pric` | Low price | 저가 | 20 | Unit: KRW |
| `gds_tic_chart_qry[].cntr_tm` | Execution time | 체결시간 | 20 | YYYYMMDDHHmmss |
| `gds_tic_chart_qry[].dt` | Date | 일자 | 20 | YYYYMMDDHHmmss |
| `gds_tic_chart_qry[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |

<a id="ka50092"></a>

## `ka50092` · `gold_spot_intraday_minute_chart()` — Gold Spot Intraday Minute Chart

금현물당일분봉차트조회요청 · `POST /api/dostk/chart`

```python
api.chart.gold_spot_intraday_minute_chart(stk_cd=..., tic_scope=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stk_cd` | Stock code | 종목코드 | Y | 20 | M04020000 gold 99.99_1kg, M04020100 mini gold 99.99_100g |
| `tic_scope` | Tick range | 틱범위 | Y | 2 | 1: 1 minute, 3: 3 minutes, 5: 5 minutes, 10: 10 minutes, 15: 15 minutes, 30: 30 minutes, 45: 45 minutes, 60: 60 minutes |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `gds_min_chart_qry` (list) | Gold spot minute chart query | 금현물일봉차트조회 |  |   |
| `gds_min_chart_qry[].cntr_pric` | Execution price | 체결가 | 20 | Unit: KRW |
| `gds_min_chart_qry[].pred_pre` | Change from previous day | 전일 대비(원) | 20 | Unit: KRW |
| `gds_min_chart_qry[].acc_trde_qty` | Cumulative volume | 누적 거래량 | 20 | Unit: 1 share |
| `gds_min_chart_qry[].acc_trde_prica` | Cumulative trading value | 누적 거래대금 | 20 | Unit: KRW 1 million |
| `gds_min_chart_qry[].trde_qty` | Volume | 거래량(체결량) | 20 | Unit: 1 share |
| `gds_min_chart_qry[].open_pric` | Open price | 시가 | 20 | Unit: KRW |
| `gds_min_chart_qry[].high_pric` | High price | 고가 | 20 | Unit: KRW |
| `gds_min_chart_qry[].low_pric` | Low price | 저가 | 20 | Unit: KRW |
| `gds_min_chart_qry[].cntr_tm` | Execution time | 체결시간 | 20 | YYYYMMDDHHmmss |
| `gds_min_chart_qry[].dt` | Date | 일자 | 20 | YYYYMMDDHHmmss |
| `gds_min_chart_qry[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 | 20 |   |
