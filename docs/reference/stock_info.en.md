---
seo_title: "Kiwoom REST API Stock Information TR fields — api.stock_info"
description: "Fields of 31 Kiwoom REST API Stock Information TRs (ka00198, ka10001, ka10002, ...): field ID, English/Korean name, required, length, description and a Python call."
---

<!-- Generated file — do not edit by hand. `python scripts/gen_docs.py` rebuilds it from the TR catalog (kiwoom_client.spec) and scripts/reference_en/*.json. -->

# `api.stock_info` — Stock Information

Request and response fields come from the TR catalog built from Kiwoom's official REST API spec ([source and license](https://github.com/younghwan91/kiwoom-client/blob/main/src/kiwoom_client/spec/SOURCE.md), Apache-2.0): field ID, Korean name, required, length and description. The **Name** column and the English descriptions are this project's own translation; a description still shown in Korean has no translation yet. When a meaning is unclear, the [Kiwoom REST API portal](https://openapi.kiwoom.com) is the reference (common coded values: `kiwoom_client.codes`). Pass every value as a string.

The common headers (`api-id`, `cont-yn`, `next-key`, `authorization`) are filled in by the library — for continuation use the method's `cont_yn` / `next_key` arguments or `request_all()`.

| api_id | Method | Name | Korean name |
|---|---|---|---|
| [`ka00198`](#ka00198) | `realtime_stock_inquiry_rank()` | Real-time Stock Inquiry Ranking | 실시간종목조회순위 |
| [`ka10001`](#ka10001) | `basic_stock_info()` | Basic Stock Info | 주식기본정보요청 |
| [`ka10002`](#ka10002) | `stock_trading_agent()` | Stock Trading Agent | 주식거래원요청 |
| [`ka10003`](#ka10003) | `execution_info()` | Execution Info | 체결정보요청 |
| [`ka10013`](#ka10013) | `credit_trading_trend()` | Credit Trading Trend | 신용매매동향요청 |
| [`ka10015`](#ka10015) | `daily_transaction_detail()` | Daily Transaction Detail | 일별거래상세요청 |
| [`ka10016`](#ka10016) | `new_high_low()` | New High/Low | 신고저가요청 |
| [`ka10017`](#ka10017) | `upper_lower_limit()` | Upper/Lower Limit Price | 상하한가요청 |
| [`ka10018`](#ka10018) | `near_high_low()` | Near High/Low | 고저가근접요청 |
| [`ka10019`](#ka10019) | `rapid_price_change()` | Rapid Price Change | 가격급등락요청 |
| [`ka10024`](#ka10024) | `trading_volume_update()` | Trading Volume Update | 거래량갱신요청 |
| [`ka10025`](#ka10025) | `volume_concentration()` | Volume Concentration | 매물대집중요청 |
| [`ka10026`](#ka10026) | `high_low_per()` | High/Low PER | 고저PER요청 |
| [`ka10028`](#ka10028) | `change_rate_vs_opening()` | Change Rate vs Opening Price | 시가대비등락률요청 |
| [`ka10043`](#ka10043) | `trading_agent_supply_demand()` | Trading Agent Supply/Demand Trend Analysis | 거래원매물대분석요청 |
| [`ka10052`](#ka10052) | `trading_agent_instant_volume()` | Trading Agent Instant Volume | 거래원순간거래량요청 |
| [`ka10054`](#ka10054) | `vi_triggered_stocks()` | VI Triggered Stocks | 변동성완화장치발동종목요청 |
| [`ka10055`](#ka10055) | `today_vs_yesterday_volume()` | Today vs Yesterday Execution Volume | 당일전일체결량요청 |
| [`ka10058`](#ka10058) | `daily_trading_by_investor()` | Daily Trading by Investor | 투자자별일별매매종목요청 |
| [`ka10059`](#ka10059) | `investor_institution_by_stock()` | Investor/Institution by Stock | 종목별투자자기관별요청 |
| [`ka10061`](#ka10061) | `investor_institution_aggregate()` | Investor/Institution by Stock Aggregate | 종목별투자자기관별합계요청 |
| [`ka10084`](#ka10084) | `today_vs_yesterday_execution()` | Today vs Yesterday Execution | 당일전일체결요청 |
| [`ka10095`](#ka10095) | `watchlist_stock_info()` | Watchlist Stock Info | 지정종목 정보요청 |
| [`ka10099`](#ka10099) | `stock_info_list()` | Stock Info List | 종목정보 리스트 |
| [`ka10100`](#ka10100) | `stock_info_inquiry()` | Stock Info Inquiry | 종목정보 조회 |
| [`ka10101`](#ka10101) | `industry_code_list()` | Industry Code List | 업종코드 리스트 |
| [`ka10102`](#ka10102) | `member_company_list()` | Member Company List | 회원사 리스트 |
| [`ka90003`](#ka90003) | `program_buy_top50()` | Program Buy Top 50 | 프로그램순매수상위50요청 |
| [`ka90004`](#ka90004) | `program_trading_by_stock()` | Program Trading by Stock | 종목별프로그램매매현황요청 |
| [`kt20016`](#kt20016) | `margin_loan_available_stocks()` | Margin Loan Available Stocks | 신용융자 가능종목요청 |
| [`kt20017`](#kt20017) | `margin_loan_inquiry()` | Margin Loan Inquiry | 신용융자 가능문의 |

<a id="ka00198"></a>

## `ka00198` · `realtime_stock_inquiry_rank()` — Real-time Stock Inquiry Ranking

실시간종목조회순위 · `POST /api/dostk/stkinfo`

```python
api.stock_info.realtime_stock_inquiry_rank(qry_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `qry_tp` | Query type | 구분 | Y | 1 | 1: 1 minute, 2: 10 minutes, 3: 1 hour, 4: same-day cumulative, 5: 30 seconds |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `item_inq_rank` (list) | Real-time stock query ranking | 실시간종목조회순위 |  |   |
| `item_inq_rank[].stk_nm` | Stock name | 종목명 | 40 |   |
| `item_inq_rank[].bigd_rank` | Big data rank | 빅데이터 순위 | 20 | 0: no rank change |
| `item_inq_rank[].rank_chg` | Rank change | 순위 등락 | 20 | Output as empty ('') when there is no rank change (rank_chg=0) |
| `item_inq_rank[].rank_chg_sign` | Rank change sign | 순위 등락 부호 | 20 | Rank up: +, rank down: -, no rank change: ' |
| `item_inq_rank[].past_curr_prc` | Past current price | 과거 현재가 | 20 | Stock price at the reference point, signed KRW value |
| `item_inq_rank[].base_comp_sign` | Change sign vs base price | 기준가 대비 부호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `item_inq_rank[].base_comp_chgr` | Change rate vs base price | 기준가 대비 등락율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `item_inq_rank[].prev_base_sign` | Change sign vs previous base | 직전 기준 대비 부호 | 20 |   |
| `item_inq_rank[].prev_base_chgr` | Change rate vs previous base | 직전 기준 대비 등락율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `item_inq_rank[].dt` | Date | 일자 | 20 | Reference date, YYYYMMDD |
| `item_inq_rank[].tm` | Time | 시간 | 20 | Reference time, HHmmss |
| `item_inq_rank[].stk_cd` | Stock code | 종목코드 | 20 |   |

<a id="ka10001"></a>

## `ka10001` · `basic_stock_info()` — Basic Stock Info

주식기본정보요청 · `POST /api/dostk/stkinfo`

```python
api.stock_info.basic_stock_info(stk_cd=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stk_cd` | Stock code | 종목코드 | Y | 20 | Exchange-specific stock code (KRX:039490,NXT:039490_NX,SOR:039490_AL) |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `stk_cd` | Stock code | 종목코드 | 20 |   |
| `stk_nm` | Stock name | 종목명 | 40 |   |
| `setl_mm` | Fiscal year-end month | 결산월 | 20 |   |
| `fav` | Par value | 액면가 | 20 | Unit: KRW |
| `cap` | Capital | 자본금 | 20 | Unit: KRW 100 million |
| `flo_stk` | Listed shares | 상장주식 | 20 | Unit: KRW 1,000 |
| `crd_rt` | Credit ratio | 신용비율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `oyr_hgst` | Year high price | 연중최고 | 20 | Unit: KRW, signed number |
| `oyr_lwst` | Year low price | 연중최저 | 20 | Unit: KRW, signed number |
| `mac` | Market cap | 시가총액 | 20 | Unit: KRW 100 million |
| `mac_wght` | Market cap weight | 시가총액비중 | 20 |   |
| `for_exh_rt` | Foreign exhaustion rate | 외인소진률 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `repl_pric` | Substitute price | 대용가 | 20 | Unit: KRW |
| `per` | PER | PER | 20 | [ Note ] PER and ROE values are data provided by an external vendor and are updated once a week or during earnings season |
| `eps` | EPS | EPS | 20 |   |
| `roe` | ROE | ROE | 20 | [ Note ] PER and ROE values are data provided by an external vendor and are updated once a week or during earnings season |
| `pbr` | PBR | PBR | 20 |   |
| `ev` | EV | EV | 20 |   |
| `bps` | BPS | BPS | 20 |   |
| `sale_amt` | Sales revenue | 매출액 | 20 | Unit: KRW 100 million |
| `bus_pro` | Operating profit | 영업이익 | 20 | Unit: KRW 100 million |
| `cup_nga` | Net income | 당기순이익 | 20 | Unit: KRW 100 million |
| `250hgst` | 250-day high | 250최고 | 20 | Unit: KRW, signed number |
| `250lwst` | 250-day low | 250최저 | 20 | Unit: KRW, signed number |
| `high_pric` | High price | 고가 | 20 | Unit: KRW, signed number |
| `open_pric` | Open price | 시가 | 20 | Unit: KRW, signed number |
| `low_pric` | Low price | 저가 | 20 | Unit: KRW, signed number |
| `upl_pric` | Upper limit price | 상한가 | 20 | Unit: KRW, signed number |
| `lst_pric` | Lower limit price | 하한가 | 20 | Unit: KRW, signed number |
| `base_pric` | Base price | 기준가 | 20 | Unit: KRW |
| `exp_cntr_pric` | Expected execution price | 예상체결가 | 20 |   |
| `exp_cntr_qty` | Expected executed quantity | 예상체결수량 | 20 |   |
| `250hgst_pric_dt` | 250-day high date | 250최고가일 | 20 | YYYYMMDD |
| `250hgst_pric_pre_rt` | Ratio vs 250-day high | 250최고가대비율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `250lwst_pric_dt` | 250-day low date | 250최저가일 | 20 | YYYYMMDD |
| `250lwst_pric_pre_rt` | Ratio vs 250-day low | 250최저가대비율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `cur_prc` | Current price | 현재가 | 20 | Unit: KRW, signed number |
| `pre_sig` | Change sign | 대비기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `pred_pre` | Change from previous day | 전일대비 | 20 | Unit: KRW, signed number |
| `flu_rt` | Change rate | 등락율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `trde_qty` | Volume | 거래량 | 20 | Unit: 1 share |
| `trde_pre` | Volume ratio vs previous day | 거래대비 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `fav_unit` | Par value unit | 액면가단위 | 20 |   |
| `dstr_stk` | Free float shares | 유통주식 | 20 | Unit: 1 share |
| `dstr_rt` | Free float ratio | 유통비율 | 20 | Unit: %, signed percentage formatted to 1 decimal place |

<a id="ka10002"></a>

## `ka10002` · `stock_trading_agent()` — Stock Trading Agent

주식거래원요청 · `POST /api/dostk/stkinfo`

```python
api.stock_info.stock_trading_agent(stk_cd=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stk_cd` | Stock code | 종목코드 | Y | 20 | Exchange-specific stock code (KRX:039490,NXT:039490_NX,SOR:039490_AL) |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `stk_cd` | Stock code | 종목코드 | 20 |   |
| `stk_nm` | Stock name | 종목명 | 40 |   |
| `cur_prc` | Current price | 현재가 | 20 | Unit: KRW, signed number |
| `flu_smbol` | Change sign | 등락부호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `base_pric` | Base price | 기준가 | 20 | Unit: KRW |
| `pred_pre` | Change from previous day | 전일대비 | 20 | Unit: KRW, signed number |
| `flu_rt` | Change rate | 등락율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `sel_trde_ori_nm_1` | Sell broker name 1 | 매도거래원명1 | 20 |   |
| `sel_trde_ori_1` | Sell broker 1 | 매도거래원1 | 20 |   |
| `sel_trde_qty_1` | Sell volume 1 | 매도거래량1 | 20 | Unit: 1 share, signed number |
| `buy_trde_ori_nm_1` | Buy broker name 1 | 매수거래원명1 | 20 |   |
| `buy_trde_ori_1` | Buy broker 1 | 매수거래원1 | 20 |   |
| `buy_trde_qty_1` | Buy volume 1 | 매수거래량1 | 20 | Unit: 1 share, signed number |
| `sel_trde_ori_nm_2` | Sell broker name 2 | 매도거래원명2 | 20 |   |
| `sel_trde_ori_2` | Sell broker 2 | 매도거래원2 | 20 |   |
| `sel_trde_qty_2` | Sell volume 2 | 매도거래량2 | 20 | Unit: 1 share, signed number |
| `buy_trde_ori_nm_2` | Buy broker name 2 | 매수거래원명2 | 20 |   |
| `buy_trde_ori_2` | Buy broker 2 | 매수거래원2 | 20 |   |
| `buy_trde_qty_2` | Buy volume 2 | 매수거래량2 | 20 | Unit: 1 share, signed number |
| `sel_trde_ori_nm_3` | Sell broker name 3 | 매도거래원명3 | 20 |   |
| `sel_trde_ori_3` | Sell broker 3 | 매도거래원3 | 20 |   |
| `sel_trde_qty_3` | Sell volume 3 | 매도거래량3 | 20 | Unit: 1 share, signed number |
| `buy_trde_ori_nm_3` | Buy broker name 3 | 매수거래원명3 | 20 |   |
| `buy_trde_ori_3` | Buy broker 3 | 매수거래원3 | 20 |   |
| `buy_trde_qty_3` | Buy volume 3 | 매수거래량3 | 20 | Unit: 1 share, signed number |
| `sel_trde_ori_nm_4` | Sell broker name 4 | 매도거래원명4 | 20 |   |
| `sel_trde_ori_4` | Sell broker 4 | 매도거래원4 | 20 |   |
| `sel_trde_qty_4` | Sell volume 4 | 매도거래량4 | 20 | Unit: 1 share, signed number |
| `buy_trde_ori_nm_4` | Buy broker name 4 | 매수거래원명4 | 20 |   |
| `buy_trde_ori_4` | Buy broker 4 | 매수거래원4 | 20 |   |
| `buy_trde_qty_4` | Buy volume 4 | 매수거래량4 | 20 | Unit: 1 share, signed number |
| `sel_trde_ori_nm_5` | Sell broker name 5 | 매도거래원명5 | 20 |   |
| `sel_trde_ori_5` | Sell broker 5 | 매도거래원5 | 20 |   |
| `sel_trde_qty_5` | Sell volume 5 | 매도거래량5 | 20 | Unit: 1 share, signed number |
| `buy_trde_ori_nm_5` | Buy broker name 5 | 매수거래원명5 | 20 |   |
| `buy_trde_ori_5` | Buy broker 5 | 매수거래원5 | 20 |   |
| `buy_trde_qty_5` | Buy volume 5 | 매수거래량5 | 20 | Unit: 1 share, signed number |

<a id="ka10003"></a>

## `ka10003` · `execution_info()` — Execution Info

체결정보요청 · `POST /api/dostk/stkinfo`

```python
api.stock_info.execution_info(stk_cd=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stk_cd` | Stock code | 종목코드 | Y | 20 | Exchange-specific stock code (KRX:039490,NXT:039490_NX,SOR:039490_AL) |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `cntr_infr` (list) | Execution info | 체결정보 |  |   |
| `cntr_infr[].tm` | Time | 시간 | 20 | HHmmss |
| `cntr_infr[].cur_prc` | Current price | 현재가 | 20 | Unit: KRW, signed number |
| `cntr_infr[].pred_pre` | Change from previous day | 전일대비 | 20 | Unit: KRW, signed number |
| `cntr_infr[].pre_rt` | Change ratio | 대비율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `cntr_infr[].pri_sel_bid_unit` | Priority ask price unit | 우선매도호가단위 | 20 | Unit: KRW, signed number |
| `cntr_infr[].pri_buy_bid_unit` | Priority bid price unit | 우선매수호가단위 | 20 | Unit: KRW, signed number |
| `cntr_infr[].cntr_trde_qty` | Execution volume | 체결거래량 | 20 | Unit: 1 share, signed number |
| `cntr_infr[].sign` | Change sign (vs previous day) | sign | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `cntr_infr[].acc_trde_qty` | Cumulative volume | 누적거래량 | 20 | Unit: 1 share |
| `cntr_infr[].acc_trde_prica` | Cumulative trading value | 누적거래대금 | 20 | Unit: KRW |
| `cntr_infr[].cntr_str` | Execution strength | 체결강도 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `cntr_infr[].stex_tp` | Exchange type | 거래소구분 | 20 | KRX , NXT , integrated |

<a id="ka10013"></a>

## `ka10013` · `credit_trading_trend()` — Credit Trading Trend

신용매매동향요청 · `POST /api/dostk/stkinfo`

```python
api.stock_info.credit_trading_trend(stk_cd=..., dt=..., qry_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stk_cd` | Stock code | 종목코드 | Y | 20 | Exchange-specific stock code (KRX:039490,NXT:039490_NX,SOR:039490_AL) |
| `dt` | Date | 일자 | Y | 8 | YYYYMMDD |
| `qry_tp` | Query type | 조회구분 | Y | 1 | 1: margin loan, 2: stock loan |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `crd_trde_trend` (list) | Credit trading trend | 신용매매동향 |  |   |
| `crd_trde_trend[].dt` | Date | 일자 | 20 | YYYYMMDD |
| `crd_trde_trend[].cur_prc` | Current price | 현재가 | 20 | Unit: KRW, signed number |
| `crd_trde_trend[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `crd_trde_trend[].pred_pre` | Change from previous day | 전일대비 | 20 | Unit: KRW, signed number |
| `crd_trde_trend[].trde_qty` | Volume | 거래량 | 20 | Unit: 1 share |
| `crd_trde_trend[].new` | New | 신규 | 20 | Margin loan unit: KRW 1 million, stock loan unit: 1 million shares |
| `crd_trde_trend[].rpya` | Repayment | 상환 | 20 | Margin loan unit: KRW 1 million, stock loan unit: 1 million shares |
| `crd_trde_trend[].remn` | Balance | 잔고 | 20 | Margin loan unit: KRW 1 million, stock loan unit: 1 million shares |
| `crd_trde_trend[].amt` | Amount | 금액 | 20 | Margin loan unit: KRW 1 million, stock loan unit: 1 million shares |
| `crd_trde_trend[].pre` | Change | 대비 | 20 | Margin loan unit: KRW 1 million, stock loan unit: 1 million shares, signed number |
| `crd_trde_trend[].shr_rt` | Lending ratio | 공여율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `crd_trde_trend[].remn_rt` | Balance ratio | 잔고율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |

<a id="ka10015"></a>

## `ka10015` · `daily_transaction_detail()` — Daily Transaction Detail

일별거래상세요청 · `POST /api/dostk/stkinfo`

```python
api.stock_info.daily_transaction_detail(stk_cd=..., strt_dt=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stk_cd` | Stock code | 종목코드 | Y | 20 | Exchange-specific stock code (KRX:039490,NXT:039490_NX,SOR:039490_AL) |
| `strt_dt` | Start date | 시작일자 | Y | 8 | YYYMMDD, queries daily trade information prior to the start date |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `daly_trde_dtl` (list) | Daily trading details | 일별거래상세 |  |   |
| `daly_trde_dtl[].dt` | Date | 일자 | 20 | YYYYMMDD |
| `daly_trde_dtl[].close_pric` | Close price | 종가 | 20 | Unit: KRW, signed number |
| `daly_trde_dtl[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `daly_trde_dtl[].pred_pre` | Change from previous day | 전일대비 | 20 | Unit: KRW, signed number |
| `daly_trde_dtl[].flu_rt` | Change rate | 등락율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `daly_trde_dtl[].trde_qty` | Volume | 거래량 | 20 | Unit: 1 share |
| `daly_trde_dtl[].trde_prica` | Trading value | 거래대금 | 20 | Unit: KRW 1 million |
| `daly_trde_dtl[].bf_mkrt_trde_qty` | Pre-market volume | 장전거래량 | 20 | Unit: 1 share |
| `daly_trde_dtl[].bf_mkrt_trde_wght` | Pre-market trading weight | 장전거래비중 | 20 | Unit: %, percentage formatted to 2 decimal places |
| `daly_trde_dtl[].opmr_trde_qty` | Intraday volume | 장중거래량 | 20 | Unit: 1 share |
| `daly_trde_dtl[].opmr_trde_wght` | Intraday trading weight | 장중거래비중 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `daly_trde_dtl[].af_mkrt_trde_qty` | After-hours volume | 장후거래량 | 20 | Unit: 1 share |
| `daly_trde_dtl[].af_mkrt_trde_wght` | After-hours trading weight | 장후거래비중 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `daly_trde_dtl[].tot_3` | Total sell executed quantity | 합계3 | 20 |   |
| `daly_trde_dtl[].prid_trde_qty` | Volume over period | 기간중거래량 | 20 |   |
| `daly_trde_dtl[].cntr_str` | Execution strength | 체결강도 | 20 |   |
| `daly_trde_dtl[].for_poss` | Foreign holdings | 외인보유 | 20 |   |
| `daly_trde_dtl[].for_wght` | Foreign weight | 외인비중 | 20 |   |
| `daly_trde_dtl[].for_netprps` | Foreign net buying | 외인순매수 | 20 |   |
| `daly_trde_dtl[].orgn_netprps` | Institutions net buying | 기관순매수 | 20 |   |
| `daly_trde_dtl[].ind_netprps` | Individuals net buying | 개인순매수 | 20 |   |
| `daly_trde_dtl[].frgn` | Foreign brokers | 외국계 | 20 |   |
| `daly_trde_dtl[].crd_remn_rt` | Credit balance rate | 신용잔고율 | 20 |   |
| `daly_trde_dtl[].prm` | Program | 프로그램 | 20 |   |
| `daly_trde_dtl[].bf_mkrt_trde_prica` | Pre-market trading value | 장전거래대금 | 20 | Unit: KRW 1 million |
| `daly_trde_dtl[].bf_mkrt_trde_prica_wght` | Pre-market trading value weight | 장전거래대금비중 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `daly_trde_dtl[].opmr_trde_prica` | Intraday trading value | 장중거래대금 | 20 | Unit: KRW 1 million |
| `daly_trde_dtl[].opmr_trde_prica_wght` | Intraday trading value weight | 장중거래대금비중 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `daly_trde_dtl[].af_mkrt_trde_prica` | After-hours trading value | 장후거래대금 | 20 | Unit: KRW 1 million |
| `daly_trde_dtl[].af_mkrt_trde_prica_wght` | After-hours trading value weight | 장후거래대금비중 | 20 | Unit: %, signed percentage formatted to 2 decimal places |

<a id="ka10016"></a>

## `ka10016` · `new_high_low()` — New High/Low

신고저가요청 · `POST /api/dostk/stkinfo`

```python
api.stock_info.new_high_low(mrkt_tp=..., ntl_tp=..., high_low_close_tp=..., stk_cnd=..., trde_qty_tp=..., crd_cnd=..., updown_incls=..., dt=..., stex_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `mrkt_tp` | Market type | 시장구분 | Y | 3 | 000: all, 001: KOSPI, 101: KOSDAQ |
| `ntl_tp` | New high/low type | 신고저구분 | Y | 1 | 1: new high, 2: new low |
| `high_low_close_tp` | High/low/close type | 고저종구분 | Y | 1 | 1: based on high/low, 2: based on close price |
| `stk_cnd` | Stock condition | 종목조건 | Y | 1 | 0: query all, 1: exclude administrative issues, 3: exclude preferred stocks, 5: exclude margin 100%, 6: margin 100% only, 7: margin 40% only, 8: margin 30% only |
| `trde_qty_tp` | Volume type | 거래량구분 | Y | 5 | 00000: query all, 00010: 10,000 shares or more, 00050: 50,000 shares or more, 00100: 100,000 shares or more, 00150: 150,000 shares or more, 00200: 200,000 shares or more, 00300: 300,000 shares or more, 00500: 500,000 shares or more, 01000: 1,000,000 shares or more |
| `crd_cnd` | Credit condition | 신용조건 | Y | 1 | 0: query all, 1: credit margin loan group A, 2: credit margin loan group B, 3: credit margin loan group C, 4: credit margin loan group D, 7: credit margin loan group E, 9: all credit margin loans |
| `updown_incls` | Include upper/lower limit | 상하한포함 | Y | 1 | 0: exclude, 1: include |
| `dt` | Date | 기간 | Y | 3 | 5: 5 days, 10: 10 days, 20: 20 days, 60: 60 days, 250: 250 days, up to 250 days can be entered |
| `stex_tp` | Exchange type | 거래소구분 | Y | 1 | 1: KRX, 2: NXT 3. integrated |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `ntl_pric` (list) | New high/low price | 신고저가 |  |   |
| `ntl_pric[].stk_cd` | Stock code | 종목코드 | 20 |   |
| `ntl_pric[].stk_nm` | Stock name | 종목명 | 40 |   |
| `ntl_pric[].cur_prc` | Current price | 현재가 | 20 | Unit: KRW, signed number |
| `ntl_pric[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `ntl_pric[].pred_pre` | Change from previous day | 전일대비 | 20 | Unit: KRW, signed number |
| `ntl_pric[].flu_rt` | Change rate | 등락률 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `ntl_pric[].trde_qty` | Volume | 거래량 | 20 | Unit: 1 share |
| `ntl_pric[].pred_trde_qty_pre_rt` | Ratio vs previous-day volume | 전일거래량대비율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `ntl_pric[].sel_bid` | Ask price | 매도호가 | 20 | Unit: KRW, signed number |
| `ntl_pric[].buy_bid` | Bid price | 매수호가 | 20 | Unit: KRW, signed number |
| `ntl_pric[].high_pric` | High price | 고가 | 20 | Unit: KRW |
| `ntl_pric[].low_pric` | Low price | 저가 | 20 | Unit: KRW |

<a id="ka10017"></a>

## `ka10017` · `upper_lower_limit()` — Upper/Lower Limit Price

상하한가요청 · `POST /api/dostk/stkinfo`

```python
api.stock_info.upper_lower_limit(mrkt_tp=..., updown_tp=..., sort_tp=..., stk_cnd=..., trde_qty_tp=..., crd_cnd=..., trde_gold_tp=..., stex_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `mrkt_tp` | Market type | 시장구분 | Y | 3 | 000: all, 001: KOSPI, 101: KOSDAQ |
| `updown_tp` | Change type | 상하한구분 | Y | 1 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall, 6: previous-day upper limit, 7: previous-day lower limit |
| `sort_tp` | Sort type | 정렬구분 | Y | 1 | 1: by stock code, 2: by consecutive count (top 100), 3: by change rate |
| `stk_cnd` | Stock condition | 종목조건 | Y | 1 | 0: query all, 1: exclude administrative issues, 3: exclude preferred stocks, 4: exclude preferred stocks + administrative issues, 5: exclude margin 100%, 6: margin 100% only, 7: margin 40% only, 8: margin 30% only, 9: margin 20% only, 10: exclude preferred stocks + administrative issues + investment caution stocks |
| `trde_qty_tp` | Volume type | 거래량구분 | Y | 5 | 00000: query all, 00010: 10,000 shares or more, 00050: 50,000 shares or more, 00100: 100,000 shares or more, 00150: 150,000 shares or more, 00200: 200,000 shares or more, 00300: 300,000 shares or more, 00500: 500,000 shares or more, 01000: 1,000,000 shares or more |
| `crd_cnd` | Credit condition | 신용조건 | Y | 1 | 0: query all, 1: credit margin loan group A, 2: credit margin loan group B, 3: credit margin loan group C, 4: credit margin loan group D, 7: credit margin loan group E, 9: all credit margin loans |
| `trde_gold_tp` | Price range type | 매매금구분 | Y | 1 | 0: query all, 1: under 1,000 KRW, 2: 1,000~2,000 KRW, 3: 2,000~3,000 KRW, 4: 5,000~10,000 KRW, 5: 10,000 KRW or more, 8: 1,000 KRW or more |
| `stex_tp` | Exchange type | 거래소구분 | Y | 1 | 1: KRX, 2: NXT 3. integrated |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `updown_pric` (list) | Upper/lower limit price | 상하한가 |  |   |
| `updown_pric[].stk_cd` | Stock code | 종목코드 | 20 |   |
| `updown_pric[].stk_infr` | Stock information | 종목정보 | 20 |   |
| `updown_pric[].stk_nm` | Stock name | 종목명 | 40 |   |
| `updown_pric[].cur_prc` | Current price | 현재가 | 20 | Unit: KRW, signed number |
| `updown_pric[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `updown_pric[].pred_pre` | Change from previous day | 전일대비 | 20 | Unit: KRW, signed number |
| `updown_pric[].flu_rt` | Change rate | 등락률 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `updown_pric[].trde_qty` | Volume | 거래량 | 20 | Unit: 1 share |
| `updown_pric[].pred_trde_qty` | Previous-day volume | 전일거래량 | 20 | Unit: 1 share |
| `updown_pric[].sel_req` | Sell remaining quantity | 매도잔량 | 20 | Unit: 1 share |
| `updown_pric[].sel_bid` | Ask price | 매도호가 | 20 | Unit: KRW, signed number |
| `updown_pric[].buy_bid` | Bid price | 매수호가 | 20 | Unit: KRW, signed number |
| `updown_pric[].buy_req` | Bid remaining quantity | 매수잔량 | 20 | Unit: 1 share |
| `updown_pric[].cnt` | Count | 횟수 | 20 |   |

<a id="ka10018"></a>

## `ka10018` · `near_high_low()` — Near High/Low

고저가근접요청 · `POST /api/dostk/stkinfo`

```python
api.stock_info.near_high_low(high_low_tp=..., alacc_rt=..., mrkt_tp=..., trde_qty_tp=..., stk_cnd=..., crd_cnd=..., stex_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `high_low_tp` | High/low type | 고저구분 | Y | 1 | 1: high price, 2: low price |
| `alacc_rt` | Proximity rate | 근접율 | Y | 2 | 05:0.5 10:1.0, 15:1.5, 20:2.0. 25:2.5, 30:3.0 |
| `mrkt_tp` | Market type | 시장구분 | Y | 3 | 000: all, 001: KOSPI, 101: KOSDAQ |
| `trde_qty_tp` | Volume type | 거래량구분 | Y | 5 | 00000: query all, 00010: 10,000 shares or more, 00050: 50,000 shares or more, 00100: 100,000 shares or more, 00150: 150,000 shares or more, 00200: 200,000 shares or more, 00300: 300,000 shares or more, 00500: 500,000 shares or more, 01000: 1,000,000 shares or more |
| `stk_cnd` | Stock condition | 종목조건 | Y | 1 | 0: query all, 1: exclude administrative issues, 3: exclude preferred stocks, 5: exclude margin 100%, 6: margin 100% only, 7: margin 40% only, 8: margin 30% only |
| `crd_cnd` | Credit condition | 신용조건 | Y | 1 | 0: query all, 1: credit margin loan group A, 2: credit margin loan group B, 3: credit margin loan group C, 4: credit margin loan group D, 7: credit margin loan group E, 9: all credit margin loans |
| `stex_tp` | Exchange type | 거래소구분 | Y | 1 | 1: KRX, 2: NXT 3. integrated |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `high_low_pric_alacc` (list) | High/low price proximity | 고저가근접 |  |   |
| `high_low_pric_alacc[].stk_cd` | Stock code | 종목코드 | 20 |   |
| `high_low_pric_alacc[].stk_nm` | Stock name | 종목명 | 40 |   |
| `high_low_pric_alacc[].cur_prc` | Current price | 현재가 | 20 | Unit: KRW, signed number |
| `high_low_pric_alacc[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `high_low_pric_alacc[].pred_pre` | Change from previous day | 전일대비 | 20 | Unit: KRW, signed number |
| `high_low_pric_alacc[].flu_rt` | Change rate | 등락률 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `high_low_pric_alacc[].trde_qty` | Volume | 거래량 | 20 | Unit: 1 share |
| `high_low_pric_alacc[].sel_bid` | Ask price | 매도호가 | 20 | Unit: KRW, signed number |
| `high_low_pric_alacc[].buy_bid` | Bid price | 매수호가 | 20 | Unit: KRW, signed number |
| `high_low_pric_alacc[].tdy_high_pric` | Today's high price | 당일고가 | 20 | Unit: KRW, signed number |
| `high_low_pric_alacc[].tdy_low_pric` | Today's low price | 당일저가 | 20 | Unit: KRW, signed number |

<a id="ka10019"></a>

## `ka10019` · `rapid_price_change()` — Rapid Price Change

가격급등락요청 · `POST /api/dostk/stkinfo`

```python
api.stock_info.rapid_price_change(mrkt_tp=..., flu_tp=..., tm_tp=..., tm=..., trde_qty_tp=..., stk_cnd=..., crd_cnd=..., pric_cnd=..., updown_incls=..., stex_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `mrkt_tp` | Market type | 시장구분 | Y | 3 | 000: all, 001: KOSPI, 101: KOSDAQ, 201: KOSPI200 |
| `flu_tp` | Change type | 등락구분 | Y | 1 | 1: surge, 2: plunge |
| `tm_tp` | Time type | 시간구분 | Y | 1 | 1: minutes ago, 2: days ago |
| `tm` | Time | 시간 | Y | 2 | Enter minutes or days |
| `trde_qty_tp` | Volume type | 거래량구분 | Y | 4 | 00000: query all, 00010: 10,000 shares or more, 00050: 50,000 shares or more, 00100: 100,000 shares or more, 00150: 150,000 shares or more, 00200: 200,000 shares or more, 00300: 300,000 shares or more, 00500: 500,000 shares or more, 01000: 1,000,000 shares or more |
| `stk_cnd` | Stock condition | 종목조건 | Y | 1 | 0: query all, 1: exclude administrative issues, 3: exclude preferred stocks, 5: exclude margin 100%, 6: margin 100% only, 7: margin 40% only, 8: margin 30% only |
| `crd_cnd` | Credit condition | 신용조건 | Y | 1 | 0: query all, 1: credit margin loan group A, 2: credit margin loan group B, 3: credit margin loan group C, 4: credit margin loan group D, 7: credit margin loan group E, 9: all credit margin loans |
| `pric_cnd` | Price condition | 가격조건 | Y | 1 | 0: query all, 1: under 1,000 KRW, 2: 1,000~2,000 KRW, 3: 2,000~3,000 KRW, 4: 5,000~10,000 KRW, 5: 10,000 KRW or more, 8: 1,000 KRW or more |
| `updown_incls` | Include upper/lower limit | 상하한포함 | Y | 1 | 0: exclude, 1: include |
| `stex_tp` | Exchange type | 거래소구분 | Y | 1 | 1: KRX, 2: NXT 3. integrated |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `pric_jmpflu` (list) | Price surge/plunge | 가격급등락 |  |   |
| `pric_jmpflu[].stk_cd` | Stock code | 종목코드 | 20 |   |
| `pric_jmpflu[].stk_cls` | Stock classification | 종목분류 | 20 |   |
| `pric_jmpflu[].stk_nm` | Stock name | 종목명 | 40 |   |
| `pric_jmpflu[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `pric_jmpflu[].pred_pre` | Change from previous day | 전일대비 | 20 | Unit: KRW, signed number |
| `pric_jmpflu[].flu_rt` | Change rate | 등락률 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `pric_jmpflu[].base_pric` | Base price | 기준가 | 20 | Unit: KRW |
| `pric_jmpflu[].cur_prc` | Current price | 현재가 | 20 | Unit: KRW, signed number |
| `pric_jmpflu[].base_pre` | Change vs base | 기준대비 | 20 | Unit: KRW |
| `pric_jmpflu[].trde_qty` | Volume | 거래량 | 20 | Unit: 1 share |
| `pric_jmpflu[].jmp_rt` | Surge rate | 급등률 | 20 | Unit: %, signed percentage formatted to 2 decimal places |

<a id="ka10024"></a>

## `ka10024` · `trading_volume_update()` — Trading Volume Update

거래량갱신요청 · `POST /api/dostk/stkinfo`

```python
api.stock_info.trading_volume_update(mrkt_tp=..., cycle_tp=..., trde_qty_tp=..., stex_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `mrkt_tp` | Market type | 시장구분 | Y | 3 | 000: all, 001: KOSPI, 101: KOSDAQ |
| `cycle_tp` | Period type | 주기구분 | Y | 1 | 5: 5 days, 10: 10 days, 20: 20 days, 60: 60 days, 250: 250 days |
| `trde_qty_tp` | Volume type | 거래량구분 | Y | 1 | 5: 5,000 shares or more, 10: 10,000 shares or more, 50: 50,000 shares or more, 100: 100,000 shares or more, 200: 200,000 shares or more, 300: 300,000 shares or more, 500: 500,000 shares or more, 1000: 1,000,000 shares or more |
| `stex_tp` | Exchange type | 거래소구분 | Y | 1 | 1: KRX, 2: NXT 3. integrated |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `trde_qty_updt` (list) | Volume update | 거래량갱신 |  |   |
| `trde_qty_updt[].stk_cd` | Stock code | 종목코드 | 20 |   |
| `trde_qty_updt[].stk_nm` | Stock name | 종목명 | 40 |   |
| `trde_qty_updt[].cur_prc` | Current price | 현재가 | 20 | Unit: KRW, signed number |
| `trde_qty_updt[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `trde_qty_updt[].pred_pre` | Change from previous day | 전일대비 | 20 | Unit: KRW, signed number |
| `trde_qty_updt[].flu_rt` | Change rate | 등락률 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `trde_qty_updt[].prev_trde_qty` | Previous volume | 이전거래량 | 20 | Unit: 1 share |
| `trde_qty_updt[].now_trde_qty` | Current volume | 현재거래량 | 20 | Unit: 1 share |
| `trde_qty_updt[].sel_bid` | Ask price | 매도호가 | 20 | Unit: KRW, signed number |
| `trde_qty_updt[].buy_bid` | Bid price | 매수호가 | 20 | Unit: KRW, signed number |

<a id="ka10025"></a>

## `ka10025` · `volume_concentration()` — Volume Concentration

매물대집중요청 · `POST /api/dostk/stkinfo`

```python
api.stock_info.volume_concentration(mrkt_tp=..., prps_cnctr_rt=..., cur_prc_entry=..., prpscnt=..., cycle_tp=..., stex_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `mrkt_tp` | Market type | 시장구분 | Y | 3 | 000: all, 001: KOSPI, 101: KOSDAQ |
| `prps_cnctr_rt` | Supply zone concentration ratio | 매물집중비율 | Y | 3 | Enter 0~100 |
| `cur_prc_entry` | Current price entry | 현재가진입 | Y | 1 | 0: exclude current price entering supply zone, 1: include current price entering supply zone |
| `prpscnt` | Supply zone count | 매물대수 | Y | 2 | Enter a number |
| `cycle_tp` | Period type | 주기구분 | Y | 2 | 50: 50 days, 100: 100 days, 150: 150 days, 200: 200 days, 250: 250 days, 300: 300 days |
| `stex_tp` | Exchange type | 거래소구분 | Y | 1 | 1: KRX, 2: NXT 3. integrated |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `prps_cnctr` (list) | Supply zone concentration | 매물대집중 |  |   |
| `prps_cnctr[].stk_cd` | Stock code | 종목코드 | 20 |   |
| `prps_cnctr[].stk_nm` | Stock name | 종목명 | 40 |   |
| `prps_cnctr[].cur_prc` | Current price | 현재가 | 20 | Unit: KRW, signed number |
| `prps_cnctr[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `prps_cnctr[].pred_pre` | Change from previous day | 전일대비 | 20 | Unit: KRW, signed number |
| `prps_cnctr[].flu_rt` | Change rate | 등락률 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `prps_cnctr[].now_trde_qty` | Current volume | 현재거래량 | 20 | Unit: 1 share |
| `prps_cnctr[].pric_strt` | Price range start | 가격대시작 | 20 | Unit: KRW |
| `prps_cnctr[].pric_end` | Price range end | 가격대끝 | 20 | Unit: KRW |
| `prps_cnctr[].prps_qty` | Supply quantity | 매물량 | 20 | Unit: 1 share |
| `prps_cnctr[].prps_rt` | Supply ratio | 매물비 | 20 | Unit: %, signed percentage formatted to 2 decimal places |

<a id="ka10026"></a>

## `ka10026` · `high_low_per()` — High/Low PER

고저PER요청 · `POST /api/dostk/stkinfo`

```python
api.stock_info.high_low_per(pertp=..., stex_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `pertp` | PER type | PER구분 | Y | 1 | 1: low PBR, 2: high PBR, 3: low PER, 4: high PER, 5: low ROE, 6: high ROE |
| `stex_tp` | Exchange type | 거래소구분 | Y | 1 | 1: KRX, 2: NXT 3. integrated |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `high_low_per` (list) | High/low PER | 고저PER |  |   |
| `high_low_per[].stk_cd` | Stock code | 종목코드 | 20 |   |
| `high_low_per[].stk_nm` | Stock name | 종목명 | 40 |   |
| `high_low_per[].per` | PER | PER | 20 |   |
| `high_low_per[].cur_prc` | Current price | 현재가 | 20 | Unit: KRW, signed number |
| `high_low_per[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `high_low_per[].pred_pre` | Change from previous day | 전일대비 | 20 | Unit: KRW, signed number |
| `high_low_per[].flu_rt` | Change rate | 등락률 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `high_low_per[].now_trde_qty` | Current volume | 현재거래량 | 20 | Unit: 1 share |
| `high_low_per[].sel_bid` | Ask price | 매도호가 | 20 | Unit: KRW, signed number |

<a id="ka10028"></a>

## `ka10028` · `change_rate_vs_opening()` — Change Rate vs Opening Price

시가대비등락률요청 · `POST /api/dostk/stkinfo`

```python
api.stock_info.change_rate_vs_opening(sort_tp=..., trde_qty_cnd=..., mrkt_tp=..., updown_incls=..., stk_cnd=..., crd_cnd=..., trde_prica_cnd=..., flu_cnd=..., stex_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `sort_tp` | Sort type | 정렬구분 | Y | 1 | 1: open price, 2: high price, 3: low price, 4: base price |
| `trde_qty_cnd` | Volume condition | 거래량조건 | Y | 4 | 0000: query all, 0010: 10,000 shares or more, 0050: 50,000 shares or more, 0100: 100,000 shares or more, 0500: 500,000 shares or more, 1000: 1,000,000 shares or more |
| `mrkt_tp` | Market type | 시장구분 | Y | 3 | 000: all, 001: KOSPI, 101: KOSDAQ |
| `updown_incls` | Include upper/lower limit | 상하한포함 | Y | 1 | 0: exclude, 1: include |
| `stk_cnd` | Stock condition | 종목조건 | Y | 2 | 0: query all, 1: exclude administrative issues, 4: exclude preferred stocks + administrative issues, 3: exclude preferred stocks, 5: exclude margin 100%, 6: margin 100% only, 7: margin 40% only, 8: margin 30% only, 9: margin 20% only |
| `crd_cnd` | Credit condition | 신용조건 | Y | 1 | 0: query all, 1: credit margin loan group A, 2: credit margin loan group B, 3: credit margin loan group C, 4: credit margin loan group D, 7: credit margin loan group E, 9: all credit margin loans |
| `trde_prica_cnd` | Trading value condition | 거래대금조건 | Y | 4 | 0: query all, 3: 30 million KRW or more, 5: 50 million KRW or more, 10: 100 million KRW or more, 30: 300 million KRW or more, 50: 500 million KRW or more, 100: 1 billion KRW or more, 300: 3 billion KRW or more, 500: 5 billion KRW or more, 1000: 10 billion KRW or more, 3000: 30 billion KRW or more, 5000: 50 billion KRW or more |
| `flu_cnd` | Change condition | 등락조건 | Y | 1 | 1: top, 2: bottom |
| `stex_tp` | Exchange type | 거래소구분 | Y | 1 | 1: KRX, 2: NXT 3. integrated |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `open_pric_pre_flu_rt` (list) | Change rate from open price | 시가대비등락률 |  |   |
| `open_pric_pre_flu_rt[].stk_cd` | Stock code | 종목코드 | 20 |   |
| `open_pric_pre_flu_rt[].stk_nm` | Stock name | 종목명 | 40 |   |
| `open_pric_pre_flu_rt[].cur_prc` | Current price | 현재가 | 20 | Unit: KRW, signed number |
| `open_pric_pre_flu_rt[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `open_pric_pre_flu_rt[].pred_pre` | Change from previous day | 전일대비 | 20 | Unit: KRW, signed number |
| `open_pric_pre_flu_rt[].flu_rt` | Change rate | 등락률 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `open_pric_pre_flu_rt[].open_pric` | Open price | 시가 | 20 | Unit: KRW, signed number |
| `open_pric_pre_flu_rt[].high_pric` | High price | 고가 | 20 | Unit: KRW, signed number |
| `open_pric_pre_flu_rt[].low_pric` | Low price | 저가 | 20 | Unit: KRW, signed number |
| `open_pric_pre_flu_rt[].open_pric_pre` | Change from open price | 시가대비 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `open_pric_pre_flu_rt[].now_trde_qty` | Current volume | 현재거래량 | 20 | Unit: 1 share |
| `open_pric_pre_flu_rt[].cntr_str` | Execution strength | 체결강도 | 20 | Unit: %, percentage formatted to 2 decimal places |

<a id="ka10043"></a>

## `ka10043` · `trading_agent_supply_demand()` — Trading Agent Supply/Demand Trend Analysis

거래원매물대분석요청 · `POST /api/dostk/stkinfo`

```python
api.stock_info.trading_agent_supply_demand(stk_cd=..., strt_dt=..., end_dt=..., qry_dt_tp=..., pot_tp=..., dt=..., sort_base=..., mmcm_cd=..., stex_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stk_cd` | Stock code | 종목코드 | Y | 20 | Exchange-specific stock code (KRX:039490,NXT:039490_NX,SOR:039490_AL) |
| `strt_dt` | Start date | 시작일자 | Y | 8 | YYYYMMDD |
| `end_dt` | End date | 종료일자 | Y | 8 | YYYYMMDD |
| `qry_dt_tp` | Query period type | 조회기간구분 | Y | 1 | 0: query by period, 1: query by start date and end date |
| `pot_tp` | Point-in-time type | 시점구분 | Y | 1 | 0: today, 1: previous day |
| `dt` | Date | 기간 | Y | 4 | 5: 5 days, 10: 10 days, 20: 20 days, 40: 40 days, 60: 60 days, 120: 120 days |
| `sort_base` | Sort basis | 정렬기준 | Y | 1 | 1: by close price, 2: by date |
| `mmcm_cd` | Member firm code | 회원사코드 | Y | 3 | For member firm codes, query ka10102 |
| `stex_tp` | Exchange type | 거래소구분 | Y | 1 | 1: KRX, 2: NXT 3. integrated |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `trde_ori_prps_anly` (list) | Broker supply zone analysis | 거래원매물대분석 |  |   |
| `trde_ori_prps_anly[].dt` | Date | 일자 | 20 | YYYYMMDD |
| `trde_ori_prps_anly[].close_pric` | Close price | 종가 | 20 | Unit: KRW |
| `trde_ori_prps_anly[].pre_sig` | Change sign | 대비기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `trde_ori_prps_anly[].pred_pre` | Change from previous day | 전일대비 | 20 | Unit: KRW, signed number |
| `trde_ori_prps_anly[].sel_qty` | Sell volume | 매도량 | 20 | Unit: 1 share |
| `trde_ori_prps_anly[].buy_qty` | Buy quantity | 매수량 | 20 | Unit: 1 share |
| `trde_ori_prps_anly[].netprps_qty` | Net buying quantity | 순매수수량 | 20 | Unit: 1 share |
| `trde_ori_prps_anly[].trde_qty_sum` | Total volume | 거래량합 | 20 | Unit: 1 share |
| `trde_ori_prps_anly[].trde_wght` | Trading weight | 거래비중 | 20 | Unit: %, signed percentage formatted to 2 decimal places |

<a id="ka10052"></a>

## `ka10052` · `trading_agent_instant_volume()` — Trading Agent Instant Volume

거래원순간거래량요청 · `POST /api/dostk/stkinfo`

```python
api.stock_info.trading_agent_instant_volume(mmcm_cd=..., mrkt_tp=..., qty_tp=..., pric_tp=..., stex_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `mmcm_cd` | Member firm code | 회원사코드 | Y | 3 | For member firm codes, query ka10102 |
| `stk_cd` | Stock code | 종목코드 |  | 20 | Exchange-specific stock code (KRX:039490,NXT:039490_NX,SOR:039490_AL) |
| `mrkt_tp` | Market type | 시장구분 | Y | 1 | 0: all, 1: KOSPI, 2: KOSDAQ, 3: stock |
| `qty_tp` | Quantity type | 수량구분 | Y | 3 | 0: all, 1: 1,000 shares, 2: 2,000 shares, 3:, 5:, 10: 10,000 shares, 30: 30,000 shares, 50: 50,000 shares, 100: 100,000 shares |
| `pric_tp` | Price type | 가격구분 | Y | 1 | 0: all, 1: under 1,000 KRW, 8: 1,000 KRW or more, 2: 1,000 ~ 2,000 KRW, 3: 2,000 ~ 5,000 KRW, 4: 5,000 ~ 10,000 KRW, 5: 10,000 KRW or more |
| `stex_tp` | Exchange type | 거래소구분 | Y | 1 | 1: KRX, 2: NXT 3. integrated |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `trde_ori_mont_trde_qty` (list) | Broker instant volume | 거래원순간거래량 |  |   |
| `trde_ori_mont_trde_qty[].tm` | Time | 시간 | 20 | HHmmss |
| `trde_ori_mont_trde_qty[].stk_cd` | Stock code | 종목코드 | 20 |   |
| `trde_ori_mont_trde_qty[].stk_nm` | Stock name | 종목명 | 20 |   |
| `trde_ori_mont_trde_qty[].trde_ori_nm` | Broker name | 거래원명 | 20 |   |
| `trde_ori_mont_trde_qty[].tp` | Type | 구분 | 20 |   |
| `trde_ori_mont_trde_qty[].mont_trde_qty` | Instantaneous volume | 순간거래량 | 20 | Unit: 1 share |
| `trde_ori_mont_trde_qty[].acc_netprps` | Cumulative net buying | 누적순매수 | 20 | Unit: 1 share |
| `trde_ori_mont_trde_qty[].cur_prc` | Current price | 현재가 | 20 | Unit: KRW, signed number |
| `trde_ori_mont_trde_qty[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `trde_ori_mont_trde_qty[].pred_pre` | Change from previous day | 전일대비 | 20 | Unit: KRW |
| `trde_ori_mont_trde_qty[].flu_rt` | Change rate | 등락율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |

<a id="ka10054"></a>

## `ka10054` · `vi_triggered_stocks()` — VI Triggered Stocks

변동성완화장치발동종목요청 · `POST /api/dostk/stkinfo`

```python
api.stock_info.vi_triggered_stocks(mrkt_tp=..., bf_mkrt_tp=..., motn_tp=..., skip_stk=..., trde_qty_tp=..., min_trde_qty=..., max_trde_qty=..., trde_prica_tp=..., min_trde_prica=..., max_trde_prica=..., motn_drc=..., stex_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `mrkt_tp` | Market type | 시장구분 | Y | 3 | 000: all, 001: KOSPI, 101: KOSDAQ |
| `bf_mkrt_tp` | Pre-market type | 장전구분 | Y | 1 | 0: all, 1: regular market, 2: after-hours single price |
| `stk_cd` | Stock code | 종목코드 |  | 20 | Exchange-specific stock code (KRX:039490,NXT:039490_NX,SOR:039490_AL); if left blank, queries all stocks for the market type set |
| `motn_tp` | Trigger type | 발동구분 | Y | 1 | 0: all, 1: static VI, 2: dynamic VI, 3: dynamic VI + static VI |
| `skip_stk` | Excluded stocks | 제외종목 | Y | 9 | To include all stocks set nine 0s (000000000), to exclude all set nine 1s (111111111); each of the 9 positions is set to include (0) or exclude (1), in the order preferred stock, administrative issues, investment warning/risk, investment caution, alert-designated issues, short-term overheated issues, 100% margin, ETF, ETN. To query only preferred stock set "011111111"", to query only administrative issues set ""101111111""" |
| `trde_qty_tp` | Volume type | 거래량구분 | Y | 1 | 0: not used, 1: used |
| `min_trde_qty` | Minimum volume | 최소거래량 | Y | 12 | 0 shares or more, enter only when volume type is 1 (blank allowed) |
| `max_trde_qty` | Maximum volume | 최대거래량 | Y | 12 | 100000000 shares or less, enter only when volume type is 1 (blank allowed) |
| `trde_prica_tp` | Trading value type | 거래대금구분 | Y | 1 | 0: not used, 1: used |
| `min_trde_prica` | Minimum trading value | 최소거래대금 | Y | 10 | 0 million KRW or more, enter only when trading value type is 1 (blank allowed) |
| `max_trde_prica` | Maximum trading value | 최대거래대금 | Y | 10 | 100000000 million KRW or less, enter only when trading value type is 1 (blank allowed) |
| `motn_drc` | Trigger direction | 발동방향 | Y | 1 | 0: all, 1: rise, 2: fall |
| `stex_tp` | Exchange type | 거래소구분 | Y | 1 | 1: KRX, 2: NXT 3. integrated |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `motn_stk` (list) | Triggered stock | 발동종목 |  |   |
| `motn_stk[].stk_cd` | Stock code | 종목코드 | 20 |   |
| `motn_stk[].stk_nm` | Stock name | 종목명 | 40 |   |
| `motn_stk[].acc_trde_qty` | Cumulative volume | 누적거래량 | 20 | Unit: 1 share |
| `motn_stk[].motn_pric` | Trigger price | 발동가격 | 20 | Unit: KRW |
| `motn_stk[].dynm_dispty_rt` | Dynamic disparity rate | 동적괴리율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `motn_stk[].trde_cntr_proc_time` | Trade execution processing time | 매매체결처리시각 | 20 | HHmmss |
| `motn_stk[].virelis_time` | VI release time | VI해제시각 | 20 | HHmmss |
| `motn_stk[].viaplc_tp` | VI application type | VI적용구분 | 20 |   |
| `motn_stk[].dynm_stdpc` | Dynamic base price | 동적기준가격 | 20 | Unit: KRW |
| `motn_stk[].static_stdpc` | Static base price | 정적기준가격 | 20 | Unit: KRW |
| `motn_stk[].static_dispty_rt` | Static disparity rate | 정적괴리율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `motn_stk[].open_pric_pre_flu_rt` | Change rate from open price | 시가대비등락률 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `motn_stk[].vimotn_cnt` | VI trigger count | VI발동횟수 | 20 |   |
| `motn_stk[].stex_tp` | Exchange type | 거래소구분 | 20 |   |

<a id="ka10055"></a>

## `ka10055` · `today_vs_yesterday_volume()` — Today vs Yesterday Execution Volume

당일전일체결량요청 · `POST /api/dostk/stkinfo`

```python
api.stock_info.today_vs_yesterday_volume(stk_cd=..., tdy_pred=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stk_cd` | Stock code | 종목코드 | Y | 20 | Exchange-specific stock code (KRX:039490,NXT:039490_NX,SOR:039490_AL) |
| `tdy_pred` | Today/previous day | 당일전일 | Y | 1 | 1: today, 2: previous day |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `tdy_pred_cntr_qty` (list) | Today/previous day executed quantity | 당일전일체결량 |  |   |
| `tdy_pred_cntr_qty[].cntr_tm` | Execution time | 체결시간 | 20 | HHmmss |
| `tdy_pred_cntr_qty[].cntr_pric` | Execution price | 체결가 | 20 | Unit: KRW, signed number |
| `tdy_pred_cntr_qty[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `tdy_pred_cntr_qty[].pred_pre` | Change from previous day | 전일대비 | 20 | Unit: KRW, signed number |
| `tdy_pred_cntr_qty[].flu_rt` | Change rate | 등락율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `tdy_pred_cntr_qty[].cntr_qty` | Executed quantity | 체결량 | 20 | Unit: 1 share |
| `tdy_pred_cntr_qty[].acc_trde_qty` | Cumulative volume | 누적거래량 | 20 | Unit: 1 share |
| `tdy_pred_cntr_qty[].acc_trde_prica` | Cumulative trading value | 누적거래대금 | 20 | Unit: KRW 1 million |

<a id="ka10058"></a>

## `ka10058` · `daily_trading_by_investor()` — Daily Trading by Investor

투자자별일별매매종목요청 · `POST /api/dostk/stkinfo`

```python
api.stock_info.daily_trading_by_investor(strt_dt=..., end_dt=..., trde_tp=..., mrkt_tp=..., invsr_tp=..., stex_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `strt_dt` | Start date | 시작일자 | Y | 8 | YYYYMMDD |
| `end_dt` | End date | 종료일자 | Y | 8 | YYYYMMDD |
| `trde_tp` | Trade type | 매매구분 | Y | 1 | Net selling: 1, net buying: 2 |
| `mrkt_tp` | Market type | 시장구분 | Y | 3 | 001: KOSPI, 101: KOSDAQ |
| `invsr_tp` | Investor type | 투자자구분 | Y | 4 | 8000: individuals, 9000: foreign investors, 1000: financial investment, 3000: investment trusts, 3100: private equity funds, 5000: other financial institutions, 4000: banks, 2000: insurance, 6000: pension funds, 7000: government, 7100: other corporations, 9999: institutions total |
| `stex_tp` | Exchange type | 거래소구분 | Y | 1 | 1: KRX, 2: NXT 3. integrated |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `invsr_daly_trde_stk` (list) | Daily traded stocks by investor | 투자자별일별매매종목 |  |   |
| `invsr_daly_trde_stk[].stk_cd` | Stock code | 종목코드 | 20 |   |
| `invsr_daly_trde_stk[].stk_nm` | Stock name | 종목명 | 40 |   |
| `invsr_daly_trde_stk[].netslmt_qty` | Net selling quantity | 순매도수량 | 20 | Unit: 1 share, signed number |
| `invsr_daly_trde_stk[].netslmt_amt` | Net selling amount | 순매도금액 | 20 | Unit: KRW, signed number |
| `invsr_daly_trde_stk[].prsm_avg_pric` | Estimated average price | 추정평균가 | 20 | Unit: KRW |
| `invsr_daly_trde_stk[].cur_prc` | Current price | 현재가 | 20 | Unit: KRW, signed number |
| `invsr_daly_trde_stk[].pre_sig` | Change sign | 대비기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `invsr_daly_trde_stk[].pred_pre` | Change from previous day | 전일대비 | 20 | Unit: KRW, signed number |
| `invsr_daly_trde_stk[].avg_pric_pre` | Change vs average price | 평균가대비 | 20 | Unit: KRW, signed number |
| `invsr_daly_trde_stk[].pre_rt` | Change ratio | 대비율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `invsr_daly_trde_stk[].dt_trde_qty` | Period volume | 기간거래량 | 20 | Unit: 1 share |

<a id="ka10059"></a>

## `ka10059` · `investor_institution_by_stock()` — Investor/Institution by Stock

종목별투자자기관별요청 · `POST /api/dostk/stkinfo`

```python
api.stock_info.investor_institution_by_stock(dt=..., stk_cd=..., amt_qty_tp=..., trde_tp=..., unit_tp=...)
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
| `stk_invsr_orgn` (list) | Investors and institutions by stock | 종목별투자자기관별 |  |   |
| `stk_invsr_orgn[].dt` | Date | 일자 | 20 | YYYYMMDD |
| `stk_invsr_orgn[].cur_prc` | Current price | 현재가 | 20 | Unit: KRW, signed number |
| `stk_invsr_orgn[].pre_sig` | Change sign | 대비기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `stk_invsr_orgn[].pred_pre` | Change from previous day | 전일대비 | 20 | Unit: KRW, signed number |
| `stk_invsr_orgn[].flu_rt` | Change rate | 등락율 | 20 | Rightmost 2 digits are decimal places |
| `stk_invsr_orgn[].acc_trde_qty` | Cumulative volume | 누적거래량 | 20 | Unit: 1 share |
| `stk_invsr_orgn[].acc_trde_prica` | Cumulative trading value | 누적거래대금 | 20 | Unit: KRW 1 million |
| `stk_invsr_orgn[].ind_invsr` | Individual investors | 개인투자자 | 20 | Amount unit: KRW 1 million, quantity unit: 1,000 shares or 1 share (set by unit_tp) |
| `stk_invsr_orgn[].frgnr_invsr` | Foreign investors | 외국인투자자 | 20 | Amount unit: KRW 1 million, quantity unit: 1,000 shares or 1 share (set by unit_tp) |
| `stk_invsr_orgn[].orgn` | Institutions | 기관계 | 20 | Amount unit: KRW 1 million, quantity unit: 1,000 shares or 1 share (set by unit_tp) |
| `stk_invsr_orgn[].fnnc_invt` | Financial investment | 금융투자 | 20 | Amount unit: KRW 1 million, quantity unit: 1,000 shares or 1 share (set by unit_tp) |
| `stk_invsr_orgn[].insrnc` | Insurance | 보험 | 20 | Amount unit: KRW 1 million, quantity unit: 1,000 shares or 1 share (set by unit_tp) |
| `stk_invsr_orgn[].invtrt` | Investment trusts | 투신 | 20 | Amount unit: KRW 1 million, quantity unit: 1,000 shares or 1 share (set by unit_tp) |
| `stk_invsr_orgn[].etc_fnnc` | Other financial institutions | 기타금융 | 20 | Amount unit: KRW 1 million, quantity unit: 1,000 shares or 1 share (set by unit_tp) |
| `stk_invsr_orgn[].bank` | Banks | 은행 | 20 | Amount unit: KRW 1 million, quantity unit: 1,000 shares or 1 share (set by unit_tp) |
| `stk_invsr_orgn[].penfnd_etc` | Pension funds etc. | 연기금등 | 20 | Amount unit: KRW 1 million, quantity unit: 1,000 shares or 1 share (set by unit_tp) |
| `stk_invsr_orgn[].samo_fund` | Private equity funds | 사모펀드 | 20 | Amount unit: KRW 1 million, quantity unit: 1,000 shares or 1 share (set by unit_tp) |
| `stk_invsr_orgn[].natn` | Government | 국가 | 20 |   |
| `stk_invsr_orgn[].etc_corp` | Other corporations | 기타법인 | 20 | Amount unit: KRW 1 million, quantity unit: 1,000 shares or 1 share (set by unit_tp) |
| `stk_invsr_orgn[].natfor` | Domestic/foreign investors | 내외국인 | 20 | Amount unit: KRW 1 million, quantity unit: 1,000 shares or 1 share (set by unit_tp) |

<a id="ka10061"></a>

## `ka10061` · `investor_institution_aggregate()` — Investor/Institution by Stock Aggregate

종목별투자자기관별합계요청 · `POST /api/dostk/stkinfo`

```python
api.stock_info.investor_institution_aggregate(stk_cd=..., strt_dt=..., end_dt=..., amt_qty_tp=..., trde_tp=..., unit_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stk_cd` | Stock code | 종목코드 | Y | 20 | Exchange-specific stock code (KRX:039490,NXT:039490_NX,SOR:039490_AL) |
| `strt_dt` | Start date | 시작일자 | Y | 8 | YYYYMMDD |
| `end_dt` | End date | 종료일자 | Y | 8 | YYYYMMDD |
| `amt_qty_tp` | Amount/quantity type | 금액수량구분 | Y | 1 | 1: amount, 2: quantity |
| `trde_tp` | Trade type | 매매구분 | Y | 1 | 0: net buying |
| `unit_tp` | Unit type | 단위구분 | Y | 4 | 1000: thousand shares, 1: single shares |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `stk_invsr_orgn_tot` (list) | Investor and institution total by stock | 종목별투자자기관별합계 |  |   |
| `stk_invsr_orgn_tot[].ind_invsr` | Individual investors | 개인투자자 | 20 | Amount unit: KRW 1 million, quantity unit: 1,000 shares or 1 share (set by unit_tp) |
| `stk_invsr_orgn_tot[].frgnr_invsr` | Foreign investors | 외국인투자자 | 20 | Amount unit: KRW 1 million, quantity unit: 1,000 shares or 1 share (set by unit_tp) |
| `stk_invsr_orgn_tot[].orgn` | Institutions | 기관계 | 20 | Amount unit: KRW 1 million, quantity unit: 1,000 shares or 1 share (set by unit_tp) |
| `stk_invsr_orgn_tot[].fnnc_invt` | Financial investment | 금융투자 | 20 | Amount unit: KRW 1 million, quantity unit: 1,000 shares or 1 share (set by unit_tp) |
| `stk_invsr_orgn_tot[].insrnc` | Insurance | 보험 | 20 | Amount unit: KRW 1 million, quantity unit: 1,000 shares or 1 share (set by unit_tp) |
| `stk_invsr_orgn_tot[].invtrt` | Investment trusts | 투신 | 20 | Amount unit: KRW 1 million, quantity unit: 1,000 shares or 1 share (set by unit_tp) |
| `stk_invsr_orgn_tot[].etc_fnnc` | Other financial institutions | 기타금융 | 20 | Amount unit: KRW 1 million, quantity unit: 1,000 shares or 1 share (set by unit_tp) |
| `stk_invsr_orgn_tot[].bank` | Banks | 은행 | 20 | Amount unit: KRW 1 million, quantity unit: 1,000 shares or 1 share (set by unit_tp) |
| `stk_invsr_orgn_tot[].penfnd_etc` | Pension funds etc. | 연기금등 | 20 | Amount unit: KRW 1 million, quantity unit: 1,000 shares or 1 share (set by unit_tp) |
| `stk_invsr_orgn_tot[].samo_fund` | Private equity funds | 사모펀드 | 20 | Amount unit: KRW 1 million, quantity unit: 1,000 shares or 1 share (set by unit_tp) |
| `stk_invsr_orgn_tot[].natn` | Government | 국가 | 20 |   |
| `stk_invsr_orgn_tot[].etc_corp` | Other corporations | 기타법인 | 20 | Amount unit: KRW 1 million, quantity unit: 1,000 shares or 1 share (set by unit_tp) |
| `stk_invsr_orgn_tot[].natfor` | Domestic/foreign investors | 내외국인 | 20 | Amount unit: KRW 1 million, quantity unit: 1,000 shares or 1 share (set by unit_tp) |

<a id="ka10084"></a>

## `ka10084` · `today_vs_yesterday_execution()` — Today vs Yesterday Execution

당일전일체결요청 · `POST /api/dostk/stkinfo`

```python
api.stock_info.today_vs_yesterday_execution(stk_cd=..., tdy_pred=..., tic_min=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stk_cd` | Stock code | 종목코드 | Y | 20 | Exchange-specific stock code (KRX:039490,NXT:039490_NX,SOR:039490_AL) |
| `tdy_pred` | Today/previous day | 당일전일 | Y | 1 | Today : 1, previous day : 2 |
| `tic_min` | Tick/minute | 틱분 | Y | 1 | 0: tick, 1: minute |
| `tm` | Time | 시간 |  | 4 | 4-digit query time, 0900 for 9 AM, 1430 for 2:30 PM; entering empty ('') automatically sets the current time |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `tdy_pred_cntr` (list) | Today/previous day execution | 당일전일체결 |  |   |
| `tdy_pred_cntr[].tm` | Time | 시간 | 20 | HHmmss |
| `tdy_pred_cntr[].cur_prc` | Current price | 현재가 | 20 | Unit: KRW, signed number |
| `tdy_pred_cntr[].pred_pre` | Change from previous day | 전일대비 | 20 | Unit: KRW, signed number |
| `tdy_pred_cntr[].pre_rt` | Change ratio | 대비율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `tdy_pred_cntr[].pri_sel_bid_unit` | Priority ask price unit | 우선매도호가단위 | 20 | Unit: KRW, signed number |
| `tdy_pred_cntr[].pri_buy_bid_unit` | Priority bid price unit | 우선매수호가단위 | 20 | Unit: KRW, signed number |
| `tdy_pred_cntr[].cntr_trde_qty` | Execution volume | 체결거래량 | 20 | Unit: 1 share, signed number |
| `tdy_pred_cntr[].sign` | Change sign (vs previous day) | 전일대비기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `tdy_pred_cntr[].acc_trde_qty` | Cumulative volume | 누적거래량 | 20 | Unit: 1 share |
| `tdy_pred_cntr[].acc_trde_prica` | Cumulative trading value | 누적거래대금 | 20 | Unit: KRW 1 million |
| `tdy_pred_cntr[].cntr_str` | Execution strength | 체결강도 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `tdy_pred_cntr[].stex_tp` | Exchange type | 거래소구분 | 20 | KRX , NXT , integrated |

<a id="ka10095"></a>

## `ka10095` · `watchlist_stock_info()` — Watchlist Stock Info

지정종목 정보요청 · `POST /api/dostk/stkinfo`

```python
api.stock_info.watchlist_stock_info(stk_cd=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stk_cd` | Stock code | 종목코드 | Y | 20 | Exchange-specific stock code (KRX:039490,NXT:039490_NX,SOR:039490_AL); separate multiple stock codes with \| |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `atn_stk_infr` (list) | Watchlist stock info | 관심종목정보 |  |   |
| `atn_stk_infr[].stk_cd` | Stock code | 종목코드 | 20 |   |
| `atn_stk_infr[].stk_nm` | Stock name | 종목명 | 40 |   |
| `atn_stk_infr[].cur_prc` | Current price | 현재가 | 20 | Unit: KRW, signed number |
| `atn_stk_infr[].base_pric` | Base price | 기준가 | 20 | Unit: KRW |
| `atn_stk_infr[].pred_pre` | Change from previous day | 전일대비 | 20 | Unit: KRW, signed number |
| `atn_stk_infr[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `atn_stk_infr[].flu_rt` | Change rate | 등락율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `atn_stk_infr[].trde_qty` | Volume | 거래량 | 20 | Unit: 1 share |
| `atn_stk_infr[].trde_prica` | Trading value | 거래대금 | 20 | Unit: KRW 1 million |
| `atn_stk_infr[].cntr_qty` | Executed quantity | 체결량 | 20 | Unit: 1 share, signed number |
| `atn_stk_infr[].cntr_str` | Execution strength | 체결강도 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `atn_stk_infr[].pred_trde_qty_pre` | Change vs previous-day volume | 전일거래량대비 | 20 |   |
| `atn_stk_infr[].sel_bid` | Ask price | 매도호가 | 20 | Unit: KRW, signed number |
| `atn_stk_infr[].buy_bid` | Bid price | 매수호가 | 20 | Unit: KRW, signed number |
| `atn_stk_infr[].sel_1th_bid` | Ask price 1 | 매도1차호가 | 20 | Unit: KRW, signed number |
| `atn_stk_infr[].sel_2th_bid` | Ask price 2 | 매도2차호가 | 20 | Unit: KRW, signed number |
| `atn_stk_infr[].sel_3th_bid` | Ask price 3 | 매도3차호가 | 20 | Unit: KRW, signed number |
| `atn_stk_infr[].sel_4th_bid` | Ask price 4 | 매도4차호가 | 20 | Unit: KRW, signed number |
| `atn_stk_infr[].sel_5th_bid` | Ask price 5 | 매도5차호가 | 20 | Unit: KRW, signed number |
| `atn_stk_infr[].buy_1th_bid` | Bid level 1 price | 매수1차호가 | 20 | Unit: KRW, signed number |
| `atn_stk_infr[].buy_2th_bid` | Bid level 2 price | 매수2차호가 | 20 | Unit: KRW, signed number |
| `atn_stk_infr[].buy_3th_bid` | Bid level 3 price | 매수3차호가 | 20 | Unit: KRW, signed number |
| `atn_stk_infr[].buy_4th_bid` | Bid level 4 price | 매수4차호가 | 20 | Unit: KRW, signed number |
| `atn_stk_infr[].buy_5th_bid` | Bid level 5 price | 매수5차호가 | 20 | Unit: KRW, signed number |
| `atn_stk_infr[].upl_pric` | Upper limit price | 상한가 | 20 | Unit: KRW, signed number |
| `atn_stk_infr[].lst_pric` | Lower limit price | 하한가 | 20 | Unit: KRW, signed number |
| `atn_stk_infr[].open_pric` | Open price | 시가 | 20 | Unit: KRW, signed number |
| `atn_stk_infr[].high_pric` | High price | 고가 | 20 | Unit: KRW, signed number |
| `atn_stk_infr[].low_pric` | Low price | 저가 | 20 | Unit: KRW, signed number |
| `atn_stk_infr[].close_pric` | Close price | 종가 | 20 | Unit: KRW, signed number |
| `atn_stk_infr[].cntr_tm` | Execution time | 체결시간 | 20 | HHmmss |
| `atn_stk_infr[].exp_cntr_pric` | Expected execution price | 예상체결가 | 20 | Unit: KRW, signed number |
| `atn_stk_infr[].exp_cntr_qty` | Expected executed quantity | 예상체결량 | 20 | Unit: 1 share |
| `atn_stk_infr[].cap` | Capital | 자본금 | 20 | Unit: KRW 100 million |
| `atn_stk_infr[].fav` | Par value | 액면가 | 20 | Unit: KRW |
| `atn_stk_infr[].mac` | Market cap | 시가총액 | 20 | Unit: KRW 100 million |
| `atn_stk_infr[].stkcnt` | Number of shares | 주식수 | 20 | Unit: 1 share |
| `atn_stk_infr[].bid_tm` | Quote time | 호가시간 | 20 | HHmmss |
| `atn_stk_infr[].dt` | Date | 일자 | 20 | YYYYMMDD |
| `atn_stk_infr[].pri_sel_req` | Priority sell remaining quantity | 우선매도잔량 | 20 | Unit: 1 share |
| `atn_stk_infr[].pri_buy_req` | Priority buy remaining quantity | 우선매수잔량 | 20 | Unit: 1 share |
| `atn_stk_infr[].pri_sel_cnt` | Priority sell count | 우선매도건수 | 20 |   |
| `atn_stk_infr[].pri_buy_cnt` | Priority buy count | 우선매수건수 | 20 |   |
| `atn_stk_infr[].tot_sel_req` | Total ask remaining quantity | 총매도잔량 | 20 | Unit: 1 share |
| `atn_stk_infr[].tot_buy_req` | Total bid remaining quantity | 총매수잔량 | 20 | Unit: 1 share |
| `atn_stk_infr[].tot_sel_cnt` | Total sell count | 총매도건수 | 20 |   |
| `atn_stk_infr[].tot_buy_cnt` | Total buy count | 총매수건수 | 20 |   |
| `atn_stk_infr[].prty` | Parity | 패리티 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `atn_stk_infr[].gear` | Gearing | 기어링 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `atn_stk_infr[].pl_qutr` | Break-even | 손익분기 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `atn_stk_infr[].cap_support` | Capital support | 자본지지 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `atn_stk_infr[].elwexec_pric` | ELW exercise price | ELW행사가 | 20 | Unit: KRW |
| `atn_stk_infr[].cnvt_rt` | Conversion ratio | 전환비율 | 20 | Unit: %, signed percentage formatted to 4 decimal places |
| `atn_stk_infr[].elwexpr_dt` | ELW expiry date | ELW만기일 | 20 | YYYYMMDD |
| `atn_stk_infr[].cntr_engg` | Open interest | 미결제약정 | 20 |   |
| `atn_stk_infr[].cntr_pred_pre` | Open interest change from previous day | 미결제전일대비 | 20 |   |
| `atn_stk_infr[].theory_pric` | Theoretical price | 이론가 | 20 |   |
| `atn_stk_infr[].innr_vltl` | Implied volatility | 내재변동성 | 20 |   |
| `atn_stk_infr[].delta` | Delta | 델타 | 20 |   |
| `atn_stk_infr[].gam` | Gamma | 감마 | 20 |   |
| `atn_stk_infr[].theta` | Theta | 쎄타 | 20 |   |
| `atn_stk_infr[].vega` | Vega | 베가 | 20 |   |
| `atn_stk_infr[].law` | Rho | 로 | 20 |   |

<a id="ka10099"></a>

## `ka10099` · `stock_info_list()` — Stock Info List

종목정보 리스트 · `POST /api/dostk/stkinfo`

```python
api.stock_info.stock_info_list(mrkt_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `mrkt_tp` | Market type | 시장구분 | Y | 2 | 0: KOSPI, 10: KOSDAQ, 30: K-OTC, 50: KONEX, 60: ETN, 70: loss-limited ETN, 80: physical gold, 90: volatility ETN, 2: infrastructure investment fund, 3: ELW, 4: mutual fund, 5: warrant, 6: REITs, 7: subscription warrant certificate, 8: ETF, 9: high-yield fund |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `list` (list) | Result list | 종목리스트 |  |   |
| `list[].code` | Stock code | 종목코드 | 20 | Short code |
| `list[].name` | Name | 종목명 | 40 |   |
| `list[].listCount` | Listed shares | 상장주식수 | 20 | Unit: 1 share, signed 16-digit number left-padded with 0 |
| `list[].auditInfo` | Surveillance type | 감리구분 | 20 |   |
| `list[].regDay` | Listing date | 상장일 | 20 | YYYYMMDD |
| `list[].lastPrice` | Previous close price | 전일종가 | 20 | Unit: KRW, signed 8-digit number left-padded with 0 |
| `list[].state` | Stock status | 종목상태 | 20 |   |
| `list[].marketCode` | Market type code | 시장구분코드 | 20 |   |
| `list[].marketName` | Market name | 시장명 | 20 |   |
| `list[].upName` | Sector name | 업종명 | 20 |   |
| `list[].upSizeName` | Company size class | 회사크기분류 | 20 |   |
| `list[].orderWarning` | Investment caution stock flag | 투자유의종목여부 | 20 | 0: not applicable, 2: liquidation trading, 3: short-term overheating, 4: investment risk, 5: investment warning, 1: ETF investment caution (sent for ETFs only |
| `list[].companyClassName` | Company classification | 회사분류 | 20 | KOSDAQ only |
| `list[].nxtEnable` | NXT availability flag | NXT가능여부 | 20 | Y: available |

<a id="ka10100"></a>

## `ka10100` · `stock_info_inquiry()` — Stock Info Inquiry

종목정보 조회 · `POST /api/dostk/stkinfo`

```python
api.stock_info.stock_info_inquiry(stk_cd=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stk_cd` | Stock code | 종목코드 | Y | 6 | 6-digit stock code |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `code` | Stock code | 종목코드 |  | Short code |
| `name` | Name | 종목명 | 40 |   |
| `listCount` | Listed shares | 상장주식수 | 16 | Unit: 1 share, signed 16-digit number left-padded with 0 |
| `auditInfo` | Surveillance type | 감리구분 |  |   |
| `regDay` | Listing date | 상장일 | 8 | YYYYMMDD |
| `lastPrice` | Previous close price | 전일종가 | 8 | Unit: KRW, signed 8-digit number left-padded with 0 |
| `state` | Stock status | 종목상태 |  |   |
| `marketCode` | Market type code | 시장구분코드 |  |   |
| `marketName` | Market name | 시장명 |  |   |
| `upName` | Sector name | 업종명 |  |   |
| `upSizeName` | Company size class | 회사크기분류 |  |   |
| `companyClassName` | Company classification | 회사분류 |  | KOSDAQ only |
| `orderWarning` | Investment caution stock flag | 투자유의종목여부 |  | 0: not applicable, 2: liquidation trading, 3: short-term overheating, 4: investment risk, 5: investment warning, 1: ETF investment caution (sent for ETFs only |
| `nxtEnable` | NXT availability flag | NXT가능여부 |  | Y: available |

<a id="ka10101"></a>

## `ka10101` · `industry_code_list()` — Industry Code List

업종코드 리스트 · `POST /api/dostk/stkinfo`

```python
api.stock_info.industry_code_list(mrkt_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `mrkt_tp` | Market type | 시장구분 | Y | 1 | 0: KOSPI (exchange), 1: KOSDAQ, 2: KOSPI200, 4: KOSPI100, 7: KRX100 (integrated index) |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `list` (list) | Result list | 업종코드리스트 |  |   |
| `list[].marketCode` | Market type code | 시장구분코드 |  |   |
| `list[].code` | Stock code | 코드 |  |   |
| `list[].name` | Name | 업종명 |  |   |
| `list[].group` | Group | 그룹 |  |   |

<a id="ka10102"></a>

## `ka10102` · `member_company_list()` — Member Company List

회원사 리스트 · `POST /api/dostk/stkinfo`

```python
api.stock_info.member_company_list()
```

**Request**

No request fields.

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `list` (list) | Result list | 회원사코드리스트 |  |   |
| `list[].code` | Stock code | 코드 |  |   |
| `list[].name` | Name | 업종명 |  |   |
| `list[].gb` | Type | 구분 |  |   |

<a id="ka90003"></a>

## `ka90003` · `program_buy_top50()` — Program Buy Top 50

프로그램순매수상위50요청 · `POST /api/dostk/stkinfo`

```python
api.stock_info.program_buy_top50(trde_upper_tp=..., amt_qty_tp=..., mrkt_tp=..., stex_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `trde_upper_tp` | Top trading type | 매매상위구분 | Y | 1 | 1: top net selling, 2: top net buying |
| `amt_qty_tp` | Amount/quantity type | 금액수량구분 | Y | 2 | 1: amount, 2: quantity |
| `mrkt_tp` | Market type | 시장구분 | Y | 10 | P00101: KOSPI, P10102: KOSDAQ |
| `stex_tp` | Exchange type | 거래소구분 | Y | 1 | 1: KRX, 2: NXT 3. integrated |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `prm_netprps_upper_50` (list) | Top 50 program net buying | 프로그램순매수상위50 |  |   |
| `prm_netprps_upper_50[].rank` | Rank | 순위 | 20 |   |
| `prm_netprps_upper_50[].stk_cd` | Stock code | 종목코드 | 20 |   |
| `prm_netprps_upper_50[].stk_nm` | Stock name | 종목명 | 40 |   |
| `prm_netprps_upper_50[].cur_prc` | Current price | 현재가 | 20 | Unit: KRW, signed number |
| `prm_netprps_upper_50[].flu_sig` | Change sign | 등락기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `prm_netprps_upper_50[].pred_pre` | Change from previous day | 전일대비 | 20 | Unit: KRW, signed number |
| `prm_netprps_upper_50[].flu_rt` | Change rate | 등락율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `prm_netprps_upper_50[].acc_trde_qty` | Cumulative volume | 누적거래량 | 20 | Unit: 1 share |
| `prm_netprps_upper_50[].prm_sell_amt` | Program sell amount | 프로그램매도금액 | 20 | Unit: KRW 1 million |
| `prm_netprps_upper_50[].prm_buy_amt` | Program buy amount | 프로그램매수금액 | 20 | Unit: KRW 1 million |
| `prm_netprps_upper_50[].prm_netprps_amt` | Program net buying amount | 프로그램순매수금액 | 20 | Unit: KRW 1 million |

<a id="ka90004"></a>

## `ka90004` · `program_trading_by_stock()` — Program Trading by Stock

종목별프로그램매매현황요청 · `POST /api/dostk/stkinfo`

```python
api.stock_info.program_trading_by_stock(dt=..., mrkt_tp=..., stex_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `dt` | Date | 일자 | Y | 8 | YYYYMMDD |
| `mrkt_tp` | Market type | 시장구분 | Y | 10 | P00101: KOSPI, P10102: KOSDAQ |
| `stex_tp` | Exchange type | 거래소구분 | Y | 1 | 1: KRX, 2: NXT 3. integrated |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `tot_1` | Total buy executed quantity | 매수체결수량합계 | 20 | Unit: 1,000 shares, total buy executed quantity |
| `tot_2` | Total buy execution amount | 매수체결금액합계 | 20 | Unit: KRW 1 million, total buy execution amount |
| `tot_3` | Total sell executed quantity | 매도체결수량합계 | 20 | Unit: 1,000 shares, total sell executed quantity |
| `tot_4` | Total sell execution amount | 매도체결금액합계 | 20 | Unit: KRW 1 million, total sell execution amount |
| `tot_5` | Total net buying value | 순매수대금합계 | 20 | Unit: KRW 1 million, total net buying amount |
| `tot_6` | Total 6 | 합계6 | 20 |   |
| `stk_prm_trde_prst` (list) | Program trading status by stock | 종목별프로그램매매현황 |  |   |
| `stk_prm_trde_prst[].stk_cd` | Stock code | 종목코드 | 20 |   |
| `stk_prm_trde_prst[].stk_nm` | Stock name | 종목명 | 40 |   |
| `stk_prm_trde_prst[].cur_prc` | Current price | 현재가 | 20 | Unit: KRW, signed number |
| `stk_prm_trde_prst[].flu_sig` | Change sign | 등락기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `stk_prm_trde_prst[].pred_pre` | Change from previous day | 전일대비 | 20 | Unit: KRW, signed number |
| `stk_prm_trde_prst[].buy_cntr_qty` | Buy executed quantity | 매수체결수량 | 20 | Unit: 1,000 shares |
| `stk_prm_trde_prst[].buy_cntr_amt` | Buy execution amount | 매수체결금액 | 20 | Unit: KRW 1 million |
| `stk_prm_trde_prst[].sel_cntr_qty` | Sell executed quantity | 매도체결수량 | 20 | Unit: 1,000 shares |
| `stk_prm_trde_prst[].sel_cntr_amt` | Sell execution amount | 매도체결금액 | 20 | Unit: KRW 1 million |
| `stk_prm_trde_prst[].netprps_prica` | Net buying value | 순매수대금 | 20 | Unit: KRW 1 million |
| `stk_prm_trde_prst[].all_trde_rt` | Total trading ratio | 전체거래비율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |

<a id="kt20016"></a>

## `kt20016` · `margin_loan_available_stocks()` — Margin Loan Available Stocks

신용융자 가능종목요청 · `POST /api/dostk/stkinfo`

```python
api.stock_info.margin_loan_available_stocks(mrkt_deal_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `crd_stk_grde_tp` | Credit stock grade type | 신용종목등급구분 |  | 1 | %: all, A: group A, B: group B, C: group C, D: group D, E: group E |
| `mrkt_deal_tp` | Market type | 시장거래구분 | Y | 1 | %: all, 1: KOSPI, 0: KOSDAQ |
| `stk_cd` | Stock code | 종목코드 |  | 12 | Enter stock code |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `crd_loan_able` | Credit margin loan available flag | 신용융자가능여부 | 40 |   |
| `crd_loan_pos_stk` (list) | Credit margin loan eligible stock | 신용융자가능종목 |  |   |
| `crd_loan_pos_stk[].stk_cd` | Stock code | 종목코드 | 12 |   |
| `crd_loan_pos_stk[].stk_nm` | Stock name | 종목명 | 40 |   |
| `crd_loan_pos_stk[].crd_assr_rt` | Credit deposit rate | 신용보증금율 | 4 | Percentage including % |
| `crd_loan_pos_stk[].repl_pric` | Substitute price | 대용가 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `crd_loan_pos_stk[].pred_close_pric` | Previous-day close price | 전일종가 | 12 | Unit: KRW, signed 12-digit number left-padded with 0 |
| `crd_loan_pos_stk[].crd_limit_over_yn` | Credit limit exceeded flag | 신용한도초과여부 | 1 | Y, N |
| `crd_loan_pos_stk[].crd_limit_over_txt` | Credit limit exceeded | 신용한도초과 | 40 | N: blank,Y: company limit exceeded |

<a id="kt20017"></a>

## `kt20017` · `margin_loan_inquiry()` — Margin Loan Inquiry

신용융자 가능문의 · `POST /api/dostk/stkinfo`

```python
api.stock_info.margin_loan_inquiry(stk_cd=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stk_cd` | Stock code | 종목코드 | Y | 12 | Enter stock code |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `crd_alow_yn` | Credit available flag | 신용가능여부 | 40 |   |
