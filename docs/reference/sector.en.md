---
seo_title: "Kiwoom REST API Sector TR fields — api.sector"
description: "Fields of 6 Kiwoom REST API Sector TRs (ka10010, ka10051, ka20001, ...): field ID, English/Korean name, required, length, description and a Python call."
---

<!-- Generated file — do not edit by hand. `python scripts/gen_docs.py` rebuilds it from the TR catalog (kiwoom_client.spec) and scripts/reference_en/*.json. -->

# `api.sector` — Sector

Request and response fields come from the TR catalog built from Kiwoom's official REST API spec ([source and license](https://github.com/younghwan91/kiwoom-client/blob/main/src/kiwoom_client/spec/SOURCE.md), Apache-2.0): field ID, Korean name, required, length and description. The **Name** column and the English descriptions are this project's own translation; a description still shown in Korean has no translation yet. When a meaning is unclear, the [Kiwoom REST API portal](https://openapi.kiwoom.com) is the reference (common coded values: `kiwoom_client.codes`). Pass every value as a string.

The common headers (`api-id`, `cont-yn`, `next-key`, `authorization`) are filled in by the library — for continuation use the method's `cont_yn` / `next_key` arguments or `request_all()`.

| api_id | Method | Name | Korean name |
|---|---|---|---|
| [`ka10010`](#ka10010) | `industry_program_trading()` | Industry Program Trading | 업종프로그램요청 |
| [`ka10051`](#ka10051) | `industry_investor_net_buy()` | Industry Investor Net Buy | 업종별투자자순매수요청 |
| [`ka20001`](#ka20001) | `industry_current_price()` | Industry Current Price | 업종현재가요청 |
| [`ka20002`](#ka20002) | `industry_stock_price()` | Industry Stock Price | 업종별주가요청 |
| [`ka20003`](#ka20003) | `all_industry_index()` | All Industry Index | 전업종지수요청 |
| [`ka20009`](#ka20009) | `industry_daily_price()` | Industry Daily Price | 업종현재가일별요청 |

<a id="ka10010"></a>

## `ka10010` · `industry_program_trading()` — Industry Program Trading

업종프로그램요청 · `POST /api/dostk/sect`

```python
api.sector.industry_program_trading(stk_cd=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stk_cd` | Stock code | 종목코드 | Y | 20 | Exchange-specific stock code (KRX:039490,NXT:039490_NX,SOR:039490_AL) |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `dfrt_trst_sell_qty` | Arbitrage consignment sell quantity | 차익위탁매도수량 | 20 |   |
| `dfrt_trst_sell_amt` | Arbitrage consignment sell amount | 차익위탁매도금액 | 20 |   |
| `dfrt_trst_buy_qty` | Arbitrage consignment buy quantity | 차익위탁매수수량 | 20 |   |
| `dfrt_trst_buy_amt` | Arbitrage consignment buy amount | 차익위탁매수금액 | 20 |   |
| `dfrt_trst_netprps_qty` | Arbitrage consignment net buying quantity | 차익위탁순매수수량 | 20 |   |
| `dfrt_trst_netprps_amt` | Arbitrage consignment net buying amount | 차익위탁순매수금액 | 20 |   |
| `ndiffpro_trst_sell_qty` | Non-arbitrage consignment sell quantity | 비차익위탁매도수량 | 20 |   |
| `ndiffpro_trst_sell_amt` | Non-arbitrage consignment sell amount | 비차익위탁매도금액 | 20 |   |
| `ndiffpro_trst_buy_qty` | Non-arbitrage consignment buy quantity | 비차익위탁매수수량 | 20 |   |
| `ndiffpro_trst_buy_amt` | Non-arbitrage consignment buy amount | 비차익위탁매수금액 | 20 |   |
| `ndiffpro_trst_netprps_qty` | Non-arbitrage consignment net buying quantity | 비차익위탁순매수수량 | 20 |   |
| `ndiffpro_trst_netprps_amt` | Non-arbitrage consignment net buying amount | 비차익위탁순매수금액 | 20 |   |
| `all_dfrt_trst_sell_qty` | Total arbitrage consignment sell quantity | 전체차익위탁매도수량 | 20 |   |
| `all_dfrt_trst_sell_amt` | Total arbitrage consignment sell amount | 전체차익위탁매도금액 | 20 |   |
| `all_dfrt_trst_buy_qty` | Total arbitrage consignment buy quantity | 전체차익위탁매수수량 | 20 |   |
| `all_dfrt_trst_buy_amt` | Total arbitrage consignment buy amount | 전체차익위탁매수금액 | 20 |   |
| `all_dfrt_trst_netprps_qty` | Total arbitrage consignment net buying quantity | 전체차익위탁순매수수량 | 20 |   |
| `all_dfrt_trst_netprps_amt` | Total arbitrage consignment net buying amount | 전체차익위탁순매수금액 | 20 |   |

<a id="ka10051"></a>

## `ka10051` · `industry_investor_net_buy()` — Industry Investor Net Buy

업종별투자자순매수요청 · `POST /api/dostk/sect`

```python
api.sector.industry_investor_net_buy(mrkt_tp=..., amt_qty_tp=..., stex_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `mrkt_tp` | Market type | 시장구분 | Y | 1 | KOSPI: 0, KOSDAQ: 1 |
| `amt_qty_tp` | Amount/quantity type | 금액수량구분 | Y | 1 | Amount: 0, quantity: 1 |
| `base_dt` | Base date | 기준일자 |  | 8 | YYYYMMDD |
| `stex_tp` | Exchange type | 거래소구분 | Y | 1 | 1: KRX, 2: NXT, 3: integrated |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `inds_netprps` (list) | Net buying by sector | 업종별순매수 |  |   |
| `inds_netprps[].inds_cd` | Sector code | 업종코드 | 20 |   |
| `inds_netprps[].inds_nm` | Sector name | 업종명 | 20 |   |
| `inds_netprps[].cur_prc` | Current price | 현재가 | 20 | Unit: KRW, signed number |
| `inds_netprps[].pre_smbol` | Change sign | 대비부호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `inds_netprps[].pred_pre` | Change from previous day | 전일대비 | 20 | Unit: KRW, signed number |
| `inds_netprps[].flu_rt` | Change rate | 등락율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `inds_netprps[].trde_qty` | Volume | 거래량 | 20 | Unit: 1 share |
| `inds_netprps[].sc_netprps` | Securities firm net buying | 증권순매수 | 20 | Unit: KRW 100 million or 1,000 shares, signed number |
| `inds_netprps[].insrnc_netprps` | Insurance net buying | 보험순매수 | 20 | Unit: KRW 100 million or 1,000 shares, signed number |
| `inds_netprps[].invtrt_netprps` | Investment trusts net buying | 투신순매수 | 20 | Unit: KRW 100 million or 1,000 shares, signed number |
| `inds_netprps[].bank_netprps` | Bank net buying | 은행순매수 | 20 | Unit: KRW 100 million or 1,000 shares, signed number |
| `inds_netprps[].jnsinkm_netprps` | Life annuity funds net buying | 종신금순매수 | 20 | Unit: KRW 100 million or 1,000 shares, signed number |
| `inds_netprps[].endw_netprps` | Fund net buying | 기금순매수 | 20 | Unit: KRW 100 million or 1,000 shares, signed number |
| `inds_netprps[].etc_corp_netprps` | Other corporations net buying | 기타법인순매수 | 20 | Unit: KRW 100 million or 1,000 shares, signed number |
| `inds_netprps[].ind_netprps` | Individuals net buying | 개인순매수 | 20 | Unit: KRW 100 million or 1,000 shares, signed number |
| `inds_netprps[].frgnr_netprps` | Foreign investors net buying | 외국인순매수 | 20 | Unit: KRW 100 million or 1,000 shares, signed number |
| `inds_netprps[].native_trmt_frgnr_netprps` | Domestic-treated foreign investors net buying | 내국인대우외국인순매수 | 20 | Unit: KRW 100 million or 1,000 shares, signed number |
| `inds_netprps[].natn_netprps` | Government net buying | 국가순매수 | 20 | Unit: KRW 100 million or 1,000 shares, signed number |
| `inds_netprps[].samo_fund_netprps` | Private equity fund net buying | 사모펀드순매수 | 20 | Unit: KRW 100 million or 1,000 shares, signed number |
| `inds_netprps[].orgn_netprps` | Institutions net buying | 기관계순매수 | 20 | Unit: KRW 100 million or 1,000 shares, signed number |

<a id="ka20001"></a>

## `ka20001` · `industry_current_price()` — Industry Current Price

업종현재가요청 · `POST /api/dostk/sect`

```python
api.sector.industry_current_price(mrkt_tp=..., inds_cd=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `mrkt_tp` | Market type | 시장구분 | Y | 1 | 0: KOSPI, 1: KOSDAQ, 2: KOSPI200 |
| `inds_cd` | Sector code | 업종코드 | Y | 3 | 001: composite (KOSPI), 002: large cap, 003: mid cap, 004: small cap, 101: composite (KOSDAQ), 201: KOSPI200, 302: KOSTAR, 701: KRX100, others: see sector codes |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `cur_prc` | Current price | 현재가 | 20 | Unit: index, signed number |
| `pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `pred_pre` | Change from previous day | 전일대비 | 20 | Unit: index, signed number |
| `flu_rt` | Change rate | 등락률 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `trde_qty` | Volume | 거래량 | 20 | Unit: 1,000 shares |
| `trde_prica` | Trading value | 거래대금 | 20 | Unit: KRW 1 million |
| `trde_frmatn_stk_num` | Number of traded stocks | 거래형성종목수 | 20 | Unit: number of stocks |
| `trde_frmatn_rt` | Trade formation ratio | 거래형성비율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `open_pric` | Open price | 시가 | 20 | Unit: index, signed number |
| `high_pric` | High price | 고가 | 20 | Unit: index, signed number |
| `low_pric` | Low price | 저가 | 20 | Unit: index, signed number |
| `upl` | Upper limit | 상한 | 20 | Unit: number of stocks |
| `rising` | Rise | 상승 | 20 | Unit: number of stocks |
| `stdns` | Unchanged | 보합 | 20 | Unit: number of stocks |
| `fall` | Fall | 하락 | 20 | Unit: number of stocks |
| `lst` | Lower limit | 하한 | 20 | Unit: number of stocks |
| `52wk_hgst_pric` | 52-week high price | 52주최고가 | 20 | Unit: index, signed number |
| `52wk_hgst_pric_dt` | 52-week high date | 52주최고가일 | 20 | YYYYMMDD |
| `52wk_hgst_pric_pre_rt` | Ratio vs 52-week high | 52주최고가대비율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `52wk_lwst_pric` | 52-week low price | 52주최저가 | 20 | Unit: index, signed number |
| `52wk_lwst_pric_dt` | 52-week low date | 52주최저가일 | 20 | YYYYMMDD |
| `52wk_lwst_pric_pre_rt` | Ratio vs 52-week low | 52주최저가대비율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `inds_cur_prc_tm` (list) | Sector current price by time | 업종현재가_시간별 |  |   |
| `inds_cur_prc_tm[].tm_n` | Time n | 시간n | 20 | HHmmss |
| `inds_cur_prc_tm[].cur_prc_n` | Current price n | 현재가n | 20 | Unit: index, signed number |
| `inds_cur_prc_tm[].pred_pre_sig_n` | Change sign (vs previous day) n | 전일대비기호n | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `inds_cur_prc_tm[].pred_pre_n` | Change from previous day n | 전일대비n | 20 | Unit: index, signed number |
| `inds_cur_prc_tm[].flu_rt_n` | Change rate n | 등락률n | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `inds_cur_prc_tm[].trde_qty_n` | Volume n | 거래량n | 20 | Unit: 1,000 shares |
| `inds_cur_prc_tm[].acc_trde_qty_n` | Cumulative volume n | 누적거래량n | 20 | Unit: 1,000 shares |

<a id="ka20002"></a>

## `ka20002` · `industry_stock_price()` — Industry Stock Price

업종별주가요청 · `POST /api/dostk/sect`

```python
api.sector.industry_stock_price(mrkt_tp=..., inds_cd=..., stex_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `mrkt_tp` | Market type | 시장구분 | Y | 1 | 0: KOSPI, 1: KOSDAQ, 2: KOSPI200 |
| `inds_cd` | Sector code | 업종코드 | Y | 3 | 001: composite (KOSPI), 002: large cap, 003: mid cap, 004: small cap, 101: composite (KOSDAQ), 201: KOSPI200, 302: KOSTAR, 701: KRX100, others: see sector codes |
| `stex_tp` | Exchange type | 거래소구분 | Y | 1 | 1: KRX, 2: NXT, 3: integrated |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `inds_stkpc` (list) | Stock price by sector | 업종별주가 |  |   |
| `inds_stkpc[].stk_cd` | Stock code | 종목코드 | 20 |   |
| `inds_stkpc[].stk_nm` | Stock name | 종목명 | 40 |   |
| `inds_stkpc[].cur_prc` | Current price | 현재가 | 20 | Unit: KRW, signed number |
| `inds_stkpc[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `inds_stkpc[].pred_pre` | Change from previous day | 전일대비 | 20 | Unit: KRW, signed number |
| `inds_stkpc[].flu_rt` | Change rate | 등락률 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `inds_stkpc[].now_trde_qty` | Current volume | 현재거래량 | 20 | Unit: 1 share |
| `inds_stkpc[].sel_bid` | Ask price | 매도호가 | 20 | Unit: KRW, signed number |
| `inds_stkpc[].buy_bid` | Bid price | 매수호가 | 20 | Unit: KRW, signed number |
| `inds_stkpc[].open_pric` | Open price | 시가 | 20 | Unit: KRW, signed number |
| `inds_stkpc[].high_pric` | High price | 고가 | 20 | Unit: KRW, signed number |
| `inds_stkpc[].low_pric` | Low price | 저가 | 20 | Unit: KRW, signed number |

<a id="ka20003"></a>

## `ka20003` · `all_industry_index()` — All Industry Index

전업종지수요청 · `POST /api/dostk/sect`

```python
api.sector.all_industry_index(inds_cd=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `inds_cd` | Sector code | 업종코드 | Y | 3 | 001: composite (KOSPI), 101: composite (KOSDAQ) |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `all_inds_idex` (list) | All-sector index | 전업종지수 |  |   |
| `all_inds_idex[].stk_cd` | Stock code | 종목코드 | 20 |   |
| `all_inds_idex[].stk_nm` | Stock name | 종목명 | 40 |   |
| `all_inds_idex[].cur_prc` | Current price | 현재가 | 20 | Unit: index, signed number |
| `all_inds_idex[].pre_sig` | Change sign | 대비기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `all_inds_idex[].pred_pre` | Change from previous day | 전일대비 | 20 | Unit: index, signed number |
| `all_inds_idex[].flu_rt` | Change rate | 등락률 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `all_inds_idex[].trde_qty` | Volume | 거래량 | 20 | Unit: 1,000 shares |
| `all_inds_idex[].wght` | Weight | 비중 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `all_inds_idex[].trde_prica` | Trading value | 거래대금 | 20 | Unit: KRW 1 million |
| `all_inds_idex[].upl` | Upper limit | 상한 | 20 | Unit: number of stocks |
| `all_inds_idex[].rising` | Rise | 상승 | 20 | Unit: number of stocks |
| `all_inds_idex[].stdns` | Unchanged | 보합 | 20 | Unit: number of stocks |
| `all_inds_idex[].fall` | Fall | 하락 | 20 | Unit: number of stocks |
| `all_inds_idex[].lst` | Lower limit | 하한 | 20 | Unit: number of stocks |
| `all_inds_idex[].flo_stk_num` | Listed stocks count | 상장종목수 | 20 | Unit: number of stocks |

<a id="ka20009"></a>

## `ka20009` · `industry_daily_price()` — Industry Daily Price

업종현재가일별요청 · `POST /api/dostk/sect`

```python
api.sector.industry_daily_price(mrkt_tp=..., inds_cd=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `mrkt_tp` | Market type | 시장구분 | Y | 1 | 0: KOSPI, 1: KOSDAQ, 2: KOSPI200 |
| `inds_cd` | Sector code | 업종코드 | Y | 3 | 001: composite (KOSPI), 002: large cap, 003: mid cap, 004: small cap, 101: composite (KOSDAQ), 201: KOSPI200, 302: KOSTAR, 701: KRX100, others: see sector codes |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `cur_prc` | Current price | 현재가 | 20 | Unit: index, signed number |
| `pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `pred_pre` | Change from previous day | 전일대비 | 20 | Unit: index, signed number |
| `flu_rt` | Change rate | 등락률 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `trde_qty` | Volume | 거래량 | 20 | Unit: 1,000 shares |
| `trde_prica` | Trading value | 거래대금 | 20 | Unit: KRW 1 million |
| `trde_frmatn_stk_num` | Number of traded stocks | 거래형성종목수 | 20 | Unit: number of stocks |
| `trde_frmatn_rt` | Trade formation ratio | 거래형성비율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `open_pric` | Open price | 시가 | 20 | Unit: index, signed number |
| `high_pric` | High price | 고가 | 20 | Unit: index, signed number |
| `low_pric` | Low price | 저가 | 20 | Unit: index, signed number |
| `upl` | Upper limit | 상한 | 20 | Unit: number of stocks |
| `rising` | Rise | 상승 | 20 | Unit: number of stocks |
| `stdns` | Unchanged | 보합 | 20 | Unit: number of stocks |
| `fall` | Fall | 하락 | 20 | Unit: number of stocks |
| `lst` | Lower limit | 하한 | 20 | Unit: number of stocks |
| `52wk_hgst_pric` | 52-week high price | 52주최고가 | 20 | Unit: index, signed number |
| `52wk_hgst_pric_dt` | 52-week high date | 52주최고가일 | 20 | YYYYMMDD |
| `52wk_hgst_pric_pre_rt` | Ratio vs 52-week high | 52주최고가대비율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `52wk_lwst_pric` | 52-week low price | 52주최저가 | 20 | Unit: index, signed number |
| `52wk_lwst_pric_dt` | 52-week low date | 52주최저가일 | 20 | YYYYMMDD |
| `52wk_lwst_pric_pre_rt` | Ratio vs 52-week low | 52주최저가대비율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `inds_cur_prc_daly_rept` (list) | Sector current price daily list | 업종현재가_일별반복 |  |   |
| `inds_cur_prc_daly_rept[].dt_n` | Date n | 일자n | 20 | YYYYMMDD |
| `inds_cur_prc_daly_rept[].cur_prc_n` | Current price n | 현재가n | 20 | Unit: index, signed number |
| `inds_cur_prc_daly_rept[].pred_pre_sig_n` | Change sign (vs previous day) n | 전일대비기호n | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `inds_cur_prc_daly_rept[].pred_pre_n` | Change from previous day n | 전일대비n | 20 | Unit: index, signed number |
| `inds_cur_prc_daly_rept[].flu_rt_n` | Change rate n | 등락률n | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `inds_cur_prc_daly_rept[].acc_trde_qty_n` | Cumulative volume n | 누적거래량n | 20 | Unit: 1,000 shares |
