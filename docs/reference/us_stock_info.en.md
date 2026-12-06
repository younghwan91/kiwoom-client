---
seo_title: "Kiwoom REST API US Stock info TR fields — api.us.stock_info"
description: "Fields of 33 Kiwoom REST API US Stock info TRs (usa10098, usa10099, usa10100, ...): field ID, English/Korean name, required, length, description and a Python call."
---

<!-- Generated file — do not edit by hand. `python scripts/gen_docs.py` rebuilds it from the TR catalog (kiwoom_client.spec) and scripts/reference_en/*.json. -->

# `api.us.stock_info` — US Stock info

Request and response fields come from the TR catalog built from Kiwoom's official REST API spec ([source and license](https://github.com/younghwan91/kiwoom-client/blob/main/src/kiwoom_client/spec/SOURCE.md), Apache-2.0): field ID, Korean name, required, length and description. The **Name** column and the English descriptions are this project's own translation; a description still shown in Korean has no translation yet. When a meaning is unclear, the [Kiwoom REST API portal](https://openapi.kiwoom.com) is the reference (common coded values: `kiwoom_client.codes`). Pass every value as a string.

The common headers (`api-id`, `cont-yn`, `next-key`, `authorization`) are filled in by the library — for continuation use the method's `cont_yn` / `next_key` arguments or `request_all()`.

> US stocks (`api.us.*`) are **not yet verified against the live server**. The MCP server does not expose US-stock endpoints as tools.

| api_id | Method | Name | Korean name |
|---|---|---|---|
| [`usa10098`](#usa10098) | `exchange_list()` | US Exchange Codes | 미국주식 거래소구분 조회 |
| [`usa10099`](#usa10099) | `stock_list()` | US Stock List | 미국주식 종목리스트 |
| [`usa10100`](#usa10100) | `stock_lookup()` | US Stock Lookup | 미국주식 종목 조회 |
| [`usa10101`](#usa10101) | `sector_list()` | US Sector List | 미국주식 업종리스트 |
| [`usa10102`](#usa10102) | `index_list()` | US Index List | 미국지수 리스트 |
| [`usa10104`](#usa10104) | `etf_etn_list()` | US ETF/ETN List | 미국 ETF,ETN 리스트 |
| [`usa10105`](#usa10105) | `etf_category_list()` | US ETF Category List | 미국 ETF 카테고리 리스트 |
| [`usa20520`](#usa20520) | `volume_surge()` | US Volume Surge/Drop (Stock/Sector) | 미국주식 거래량급등락(주식/업종) |
| [`usa20521`](#usa20521) | `volume_surge_etf()` | US Volume Surge/Drop (ETF) | 미국주식 거래량급등락(ETF) |
| [`usa20570`](#usa20570) | `price_band_stocks()` | US Stocks by Price Band (Stock/Sector) | 미국주식 가격대별주가(주식/업종) |
| [`usa20571`](#usa20571) | `price_band_stocks_etf()` | US Stocks by Price Band (ETF) | 미국주식 가격대별주가(ETF) |
| [`usa20930`](#usa20930) | `price_surge()` | US Price Surge/Plunge (Stock/Sector) | 미국주식 가격급등락(주식/업종) |
| [`usa20931`](#usa20931) | `price_surge_etf()` | US Price Surge/Plunge (ETF) | 미국주식 가격급등락(ETF) |
| [`usa20932`](#usa20932) | `price_surge_watchlist()` | US Price Surge/Plunge (Watchlist) | 미국주식 가격급등락(관심종목) |
| [`usa20970`](#usa20970) | `near_high_low()` | US Near High/Low (Stock/Sector) | 미국주식 고가/저가 접근(주식/업종) |
| [`usa20971`](#usa20971) | `near_high_low_etf()` | US Near High/Low (ETF) | 미국주식 고가/저가 접근(ETF) |
| [`usa20972`](#usa20972) | `near_high_low_watchlist()` | US Near High/Low (Watchlist) | 미국주식 고가/저가 접근(관심종목) |
| [`usa23400`](#usa23400) | `volume_renewal()` | US Volume Renewal (Stock/Sector) | 미국주식 거래량갱신(주식/업종) |
| [`usa23401`](#usa23401) | `volume_renewal_etf()` | US Volume Renewal (ETF) | 미국주식 거래량갱신(ETF) |
| [`usa23402`](#usa23402) | `volume_renewal_watchlist()` | US Volume Renewal (Watchlist) | 미국주식 거래량갱신(관심종목) |
| [`usa24100`](#usa24100) | `new_high_low()` | US New High/Low (Stock/Sector) | 미국주식 신고가/신저가(주식/업종) |
| [`usa24101`](#usa24101) | `new_high_low_etf()` | US New High/Low (ETF) | 미국주식 신고가/신저가(ETF) |
| [`usa24140`](#usa24140) | `gap_up_down()` | US Gap Up/Down (Stock/Sector) | 미국주식 갭상승/갭하락(주식/업종) |
| [`usa24141`](#usa24141) | `gap_up_down_etf()` | US Gap Up/Down (ETF) | 미국주식 갭상승/갭하락(ETF) |
| [`usa24210`](#usa24210) | `remaining_ratio_surge()` | US Order Book Remaining Ratio Surge (Stock/Sector) | 미국주식 잔량률급증(주식/업종) |
| [`usa24211`](#usa24211) | `remaining_ratio_surge_etf()` | US Order Book Remaining Ratio Surge (ETF) | 미국주식 잔량률급증(ETF) |
| [`usa24220`](#usa24220) | `volume_profile_concentration()` | US Volume Profile Concentration (Stock/Sector) | 미국주식 매물대집중(주식/업종) |
| [`usa24221`](#usa24221) | `volume_profile_concentration_etf()` | US Volume Profile Concentration (ETF) | 미국주식 매물대집중(ETF) |
| [`usa26410`](#usa26410) | `yearly_change_by_stock()` | US Yearly Change Rate (Stock) | 미국주식 연도별 등락률(종목) |
| [`usa26411`](#usa26411) | `yearly_stock_change_by_sector()` | US Yearly Stock Change by Sector | 미국주식 연도별 업종별 종목등락률 |
| [`usa26412`](#usa26412) | `yearly_stock_change_by_etf_category()` | US Yearly Stock Change by ETF Category | 미국주식 연도별 ETF 카테고리별 종목등락률 |
| [`usa26413`](#usa26413) | `yearly_change_by_sector()` | US Yearly Change Rate (Sector) | 미국주식 연도별 등락률(업종) |
| [`usa26414`](#usa26414) | `yearly_change_by_etf()` | US Yearly Change Rate (ETF) | 미국주식 연도별 등락률(ETF) |

<a id="usa10098"></a>

## `usa10098` · `exchange_list()` — US Exchange Codes

미국주식 거래소구분 조회 · `POST /api/us/stkinfo`

```python
api.us.stock_info.exchange_list(stk_cd=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stk_cd` | Stock code | 종목코드 | Y |  |   |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `list` (list) | Result list | 결과리스트 |  |   |
| `list[].stex_tp` | Exchange type | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `list[].stk_cd` | Stock code | 종목코드 |  |   |
| `list[].stk_nm` | Stock name | 종목명 |  |   |
| `list[].stk_enm` | Stock English name | 종목영문명 |  |   |
| `list[].mkgb` | Exchange name | 거래소명 |  |   |
| `list[].upgb` | Sector name | 업종명 |  |   |
| `list[].isEtf` | ETF flag | ETF 여부 |  |   |

<a id="usa10099"></a>

## `usa10099` · `stock_list()` — US Stock List

미국주식 종목리스트 · `POST /api/us/stkinfo`

```python
api.us.stock_info.stock_list(stex_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stex_tp` | Exchange type | 거래소구분 | Y |  | %: all, NA: AMEX, ND: NASDAQ, NY: NYSE |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `list` (list) | Result list | 결과리스트 |  |   |
| `list[].stex_tp` | Exchange type | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `list[].stk_cd` | Stock code | 종목코드 |  |   |
| `list[].stk_nm` | Stock name | 종목명 |  |   |
| `list[].stk_enm` | Stock English name | 종목영문명 |  |   |
| `list[].mkgb` | Exchange name | 거래소명 |  |   |
| `list[].upgb` | Sector name | 업종명 |  |   |
| `list[].isEtf` | ETF flag | ETF 여부 |  |   |

<a id="usa10100"></a>

## `usa10100` · `stock_lookup()` — US Stock Lookup

미국주식 종목 조회 · `POST /api/us/stkinfo`

```python
api.us.stock_info.stock_lookup(stk_cd=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stex_tp` | Exchange type | 거래소구분 |  |  |   |
| `stk_cd` | Stock code | 종목코드 | Y |  |   |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `stex_tp` | Exchange type | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `stk_cd` | Stock code | 종목코드 |  |   |
| `stk_nm` | Stock name | 종목명 |  |   |
| `stk_enm` | Stock English name | 종목영문명 |  |   |
| `mkgb` | Exchange name | 거래소명 |  |   |
| `upgb` | Sector name | 업종명 |  |   |
| `isEtf` | ETF flag | ETF 여부 |  |   |

<a id="usa10101"></a>

## `usa10101` · `sector_list()` — US Sector List

미국주식 업종리스트 · `POST /api/us/stkinfo`

```python
api.us.stock_info.sector_list()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `gubun` | Type | 구분 |  |  | %: all, 1: US |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `list` (list) | Result list | 결과리스트 |  |   |
| `list[].inds_cd` | Sector code | 업종코드 |  |   |
| `list[].inds_nm` | Sector name | 업종명 |  |   |
| `list[].inds_enm` | Sector English name | 업종영문명 |  |   |

<a id="usa10102"></a>

## `usa10102` · `index_list()` — US Index List

미국지수 리스트 · `POST /api/us/stkinfo`

```python
api.us.stock_info.index_list()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `index_qry_tp` | Sector index type | 업종지수구분 |  |  | %: all, NQ: NASDAQ, NS: S&P500, NW: Dow |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `list` (list) | Result list | 결과리스트 |  |   |
| `list[].index_cd` | Index code | 지수코드 |  |   |
| `list[].index_nm` | Index name | 지수명 |  |   |
| `list[].index_enm` | Index English name | 지수영문명 |  |   |

<a id="usa10104"></a>

## `usa10104` · `etf_etn_list()` — US ETF/ETN List

미국 ETF,ETN 리스트 · `POST /api/us/stkinfo`

```python
api.us.stock_info.etf_etn_list()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stex_tp` | Exchange type | 거래소구분 |  |  | %: all, NA: AMEX, ND: NASDAQ, NY: NYSE |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `list` (list) | Result list | 결과리스트 |  |   |
| `list[].stex_tp` | Exchange type | 거래소구분 |  |   |
| `list[].code` | Stock code | 종목코드 |  |   |
| `list[].cate1` | Category 1 | 카테고리1 |  |   |
| `list[].cate2` | Category 2 | 카테고리2 |  |   |
| `list[].etn` | ETN flag | ETN여부 |  |   |
| `list[].mkgb` | Exchange name | 거래소명 |  |   |
| `list[].upnm` | Sector name | 업종명 |  |   |

<a id="usa10105"></a>

## `usa10105` · `etf_category_list()` — US ETF Category List

미국 ETF 카테고리 리스트 · `POST /api/us/stkinfo`

```python
api.us.stock_info.etf_category_list()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `gubun` | Type | 구분 |  |  | %: all, 1: category level 1, 2: category level 2 |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `list` (list) | Result list | 결과리스트 |  |   |
| `list[].gubun` | Type | 구분 |  |   |
| `list[].cate1` | Category 1 | 카테고리1차 |  |   |
| `list[].cate1nam` | Category 1 name | 카테고리1차명 |  |   |
| `list[].cate2` | Category 2 | 카테고리2차 |  |   |
| `list[].cate2nam` | Category 2 name | 카테고리2차명 |  |   |

<a id="usa20520"></a>

## `usa20520` · `volume_surge()` — US Volume Surge/Drop (Stock/Sector)

미국주식 거래량급등락(주식/업종) · `POST /api/us/stkinfo`

```python
api.us.stock_info.volume_surge()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stex_tp` | Exchange type | 거래소구분 |  |  | 0: all, 1: NYSE, 2: NASDAQ, 3: AMEX |
| `inds_cd` | Sector code | 업종코드 |  |  | See the usa10101 API, when stk_tp (stock type) is 1 |
| `tm` | Time | x일평균대비 |  |  | 5 days, 10 days, 20 days, 30 days |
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
| `result_list[].sdnin_rt` | Surge rate | 급증률 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `result_list[].sel_bid` | Ask price | 매도호가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].buy_bid` | Bid price | 매수호가 |  | Unit: USD, signed number formatted to 4 decimal places |

<a id="usa20521"></a>

## `usa20521` · `volume_surge_etf()` — US Volume Surge/Drop (ETF)

미국주식 거래량급등락(ETF) · `POST /api/us/stkinfo`

```python
api.us.stock_info.volume_surge_etf()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stex_tp` | Exchange type | 거래소구분 |  |  | 0: all, 1: NYSE, 2: NASDAQ, 3: AMEX |
| `tm` | Time | x일평균대비 |  |  | 5 days, 10 days, 20 days, 30 days |
| `etf_cat1` | ETF category code 1 | ETF카테고리코드1 |  |  | ETF major category code (used for ETFs at the major classification level), see the cate1 attribute of usa10105 |
| `etf_cat2` | ETF category code 2 | ETF카테고리코드2 |  |  | ETF mid category code (used for ETFs at the mid classification level), see the cate2 attribute of usa10105 |
| `stk_cnd` | Stock condition | 종목조건 |  |  | 0: all, 1: margin 100%, 2: margin 50% |
| `pric_cnd` | Price condition | 가격조건 |  |  | 0: all, 1: under 5, 2: under 10, 3: 10 or more, 4: 10~20, 5: 20~50, 6: 50 or more, 7: 50~100, 8: under 100, 9: 100 or more, 10: 500 or more |
| `trde_prica_cnd` | Trading value condition | 거래대금조건 |  |  | 0: all, 1,3,5,10,30,50,100,300,500,1000,3000,5000 (USD, units of 10,000) or more (ex. 50: USD 500,000 or more) |
| `trde_qty_tp` | Volume type | 거래량조건 |  |  | 0: all, 10,15,20,30,50,100,300,500 (units of 10,000) or more (ex. 50: 500,000 or more) |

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
| `result_list[].sdnin_rt` | Surge rate | 급증률 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `result_list[].sel_bid` | Ask price | 매도호가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].buy_bid` | Bid price | 매수호가 |  | Unit: USD, signed number formatted to 4 decimal places |

<a id="usa20570"></a>

## `usa20570` · `price_band_stocks()` — US Stocks by Price Band (Stock/Sector)

미국주식 가격대별주가(주식/업종) · `POST /api/us/stkinfo`

```python
api.us.stock_info.price_band_stocks()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stex_tp` | Exchange type | 거래소구분 |  |  | 0: all, 1: NYSE, 2: NASDAQ, 3: AMEX |
| `stk_tp` | Stock type | 종목구분 |  |  | 0: all, 1: stocks |
| `stk_cnd` | Stock condition | 종목조건 |  |  | 0: all, 1: margin 100%, 2: margin 50% |
| `inds_cd` | Sector code | 업종코드 |  |  | 000: all, see the usa10101 API, when stk_tp (stock type) is 1 |
| `trde_qty_tp` | Volume type | 거래량조건 |  |  | 0: all, 10,15,20,30,50,100,300,500 (units of 10,000) or more (ex. 50: 500,000 or more) |
| `pric_cnd1` | Price condition 1 | 가격조건1 |  |  | Max 999999.99 |
| `pric_cnd2` | Price condition 2 | 가격조건2 |  |  | Max 999999.99 |
| `trde_prica_cnd` | Trading value condition | 거래대금조건 |  |  | 0: all, 1,3,5,10,30,50,100,300,500,1000,3000,5000 (USD, units of 10,000) or more (ex. 50: USD 500,000 or more) |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `stk_num` | Number of stocks | 종목수 |  |   |
| `rising_stk_num` | Rising stock count | 상승 |  |   |
| `flat_stk_num` | Unchanged | 보합 |  |   |
| `fall_stk_num` | Falling stocks count | 하락 |  |   |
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
| `result_list[].sel_bid` | Ask price | 매도호가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].buy_bid` | Bid price | 매수호가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].open_pric` | Open price | 시가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].high_pric` | High price | 고가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].low_pric` | Low price | 저가 |  | Unit: USD, signed number formatted to 4 decimal places |

<a id="usa20571"></a>

## `usa20571` · `price_band_stocks_etf()` — US Stocks by Price Band (ETF)

미국주식 가격대별주가(ETF) · `POST /api/us/stkinfo`

```python
api.us.stock_info.price_band_stocks_etf()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stex_tp` | Exchange type | 거래소구분 |  |  | 0: all, 1: NYSE, 2: NASDAQ, 3: AMEX |
| `stk_cnd` | Stock condition | 종목조건 |  |  | 0: all, 1: margin 100%, 2: margin 50% |
| `etf_cat1` | ETF category code 1 | ETF카테고리코드1 |  |  | ETF major category code (used for ETFs at the major classification level), see the cate1 attribute of usa10105 |
| `etf_cat2` | ETF category code 2 | ETF카테고리코드2 |  |  | ETF mid category code (used for ETFs at the mid classification level), see the cate2 attribute of usa10105 |
| `trde_qty_tp` | Volume type | 거래량조건 |  |  | 0: all, 10,15,20,30,50,100,300,500 (units of 10,000) or more (ex. 50: 500,000 or more) |
| `pric_cnd1` | Price condition 1 | 가격조건1 |  |  | Max 999999.99 |
| `pric_cnd2` | Price condition 2 | 가격조건2 |  |  | Max 999999.99 |
| `trde_prica_cnd` | Trading value condition | 거래대금조건 |  |  | 0: all, 1,3,5,10,30,50,100,300,500,1000,3000,5000 (USD, units of 10,000) or more (ex. 50: USD 500,000 or more) |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `stk_num` | Number of stocks | 종목수 |  |   |
| `rising_stk_num` | Rising stock count | 상승 |  |   |
| `flat_stk_num` | Unchanged | 보합 |  |   |
| `fall_stk_num` | Falling stocks count | 하락 |  |   |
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
| `result_list[].sel_bid` | Ask price | 매도호가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].buy_bid` | Bid price | 매수호가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].open_pric` | Open price | 시가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].high_pric` | High price | 고가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].low_pric` | Low price | 저가 |  | Unit: USD, signed number formatted to 4 decimal places |

<a id="usa20930"></a>

## `usa20930` · `price_surge()` — US Price Surge/Plunge (Stock/Sector)

미국주식 가격급등락(주식/업종) · `POST /api/us/stkinfo`

```python
api.us.stock_info.price_surge()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stex_tp` | Exchange type | 거래소구분 |  |  | 0: all, 1: NYSE, 2: NASDAQ, 3: AMEX |
| `stk_tp` | Stock type | 종목구분 |  |  | 0: all, 1: stocks |
| `inds_cd` | Sector code | 업종코드 |  |  | 000: all, see the usa10101 API, when stk_tp (stock type) is 1 |
| `stk_cnd` | Stock condition | 종목조건 |  |  | 0: all, 1: margin 100%, 2: margin 50% |
| `flu_tp` | Change type | 급등.급락 구분 |  |  | 1: surge, 2: plunge |
| `tm_tp` | Time type | 분전, 전일 구분 |  |  | 1: minutes ago, 2: days ago, 3: specified date |
| `tm` | Time | 분,일자 설정 |  |  | XX minutes ago (max 30) or XX days ago (max 30) or, when tm_tp is 3, period (1: 1 day ago,2: 5 days ago,3: 1 month ago,4: 3 months ago,5: 6 months ago,6: year to date,7: 1 year ago,8: 3 years ago,9: 5 years ago) |
| `pric_cnd` | Price condition | 가격조건 |  |  | 0: all, 1: under 5, 2: under 10, 3: 10 or more, 4: 10~20, 5: 20~50, 6: 50 or more, 7: 50~100, 8: under 100, 9: 100 or more, 10: 500 or more |
| `trde_qty_tp` | Volume type | 거래량조건 |  |  | 0: all, 10,15,20,30,50,100,300,500 (units of 10,000) or more (ex. 50: 500,000 or more) |
| `trde_prica_cnd` | Trading value condition | 거래대금조건 |  |  | 0: all, 1,3,5,10,30,50,100,300,500,1000,3000,5000 (USD, units of 10,000) or more (ex. 50: USD 500,000 or more) |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].mgn_type` | Margin rate | 증거금률 |  |   |
| `result_list[].stex_tp` | Exchange type | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | Stock code | 종목코드 |  |   |
| `result_list[].stk_nm` | Stock name | 종목명한글 |  |   |
| `result_list[].stk_enm` | Stock English name | 영문종목명 |  |   |
| `result_list[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 |  | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `result_list[].pred_pre` | Change from previous day | 전일대비 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].flu_rt` | Change rate | 등락률 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `result_list[].base_pric` | Base price | 기준가 |  | Unit: USD, number formatted to 4 decimal places |
| `result_list[].cur_prc` | Current price | 현재가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].base_pre` | Change vs base | 기준대비 |  | Unit: USD, number formatted to 4 decimal places |
| `result_list[].acc_trde_qty` | Cumulative volume | 거래량 |  | Unit: 1 share |
| `result_list[].sdnin_rt` | Surge rate | 급증률 |  |   |

<a id="usa20931"></a>

## `usa20931` · `price_surge_etf()` — US Price Surge/Plunge (ETF)

미국주식 가격급등락(ETF) · `POST /api/us/stkinfo`

```python
api.us.stock_info.price_surge_etf()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stex_tp` | Exchange type | 거래소구분 |  |  | 0: all, 1: NYSE, 2: NASDAQ, 3: AMEX |
| `etf_cat1` | ETF category code 1 | ETF카테고리코드1 |  |  | ETF major category code (used for ETFs at the major classification level), see the cate1 attribute of usa10105 |
| `etf_cat2` | ETF category code 2 | ETF카테고리코드2 |  |  | ETF mid category code (used for ETFs at the mid classification level), see the cate2 attribute of usa10105 |
| `stk_cnd` | Stock condition | 종목조건 |  |  | 0: all, 1: margin 100%, 2: margin 50% |
| `flu_tp` | Change type | 급등.급락 구분 |  |  | 1: surge, 2: plunge |
| `tm_tp` | Time type | 분전, 전일 구분 |  |  | 1: minutes ago, 2: days ago, 3: specified date |
| `tm` | Time | 분,일자 설정 |  |  | XX minutes ago (max 30) or XX days ago (max 30) or, when tm_tp is 3, period (1: 1 day ago,2: 5 days ago,3: 1 month ago,4: 3 months ago,5: 6 months ago,6: year to date,7: 1 year ago,8: 3 years ago,9: 5 years ago) |
| `pric_cnd` | Price condition | 가격조건 |  |  | 0: all, 1: under 5, 2: under 10, 3: 10 or more, 4: 10~20, 5: 20~50, 6: 50 or more, 7: 50~100, 8: under 100, 9: 100 or more, 10: 500 or more |
| `trde_qty_tp` | Volume type | 거래량조건 |  |  | 0: all, 10,15,20,30,50,100,300,500 (units of 10,000) or more (ex. 50: 500,000 or more) |
| `trde_prica_cnd` | Trading value condition | 거래대금조건 |  |  | 0: all, 1,3,5,10,30,50,100,300,500,1000,3000,5000 (USD, units of 10,000) or more (ex. 50: USD 500,000 or more) |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].mgn_type` | Margin rate | 증거금률 |  |   |
| `result_list[].stex_tp` | Exchange type | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | Stock code | 종목코드 |  |   |
| `result_list[].stk_nm` | Stock name | 종목명한글 |  |   |
| `result_list[].stk_enm` | Stock English name | 영문종목명 |  |   |
| `result_list[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 |  | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `result_list[].pred_pre` | Change from previous day | 전일대비 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].flu_rt` | Change rate | 등락률 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `result_list[].base_pric` | Base price | 기준가 |  | Unit: USD, number formatted to 4 decimal places |
| `result_list[].cur_prc` | Current price | 현재가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].base_pre` | Change vs base | 기준대비 |  | Unit: USD, number formatted to 4 decimal places |
| `result_list[].acc_trde_qty` | Cumulative volume | 거래량 |  |   |
| `result_list[].sdnin_rt` | Surge rate | 급증률 |  |   |

<a id="usa20932"></a>

## `usa20932` · `price_surge_watchlist()` — US Price Surge/Plunge (Watchlist)

미국주식 가격급등락(관심종목) · `POST /api/us/stkinfo`

```python
api.us.stock_info.price_surge_watchlist()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stex_tp` | Exchange type | 거래소 구분 |  |  | 0: all, 1: NYSE, 2: AMEX, 3: NASDAQ |
| `stk_cd` | Stock code | 관심종목 |  |  | [{'stex_tp':'exchange type','stk_cd':'stock code'},...] |
| `flu_tp` | Change type | 정렬 구분 |  |  | 1: surge (default), 2: plunge |
| `tm_tp` | Time type | 기준 구분 |  |  | 1: minutes ago (default), 2: days ago, 3: specified date |
| `tm` | Time | 분전 값 |  |  | XX minutes ago (max 30) or XX days ago (max 30) or, when tm_tp is 3, period (1: 1 day ago,2: 5 days ago,3: 1 month ago,4: 3 months ago,5: 6 months ago,6: year to date,7: 1 year ago,8: 3 years ago,9: 5 years ago) |
| `stk_cnd` | Stock condition | 종목조건 |  |  | 0: all, 1: margin 100%, 2: margin 50% |
| `pric_cnd` | Price condition | 가격조건 |  |  | 0: all, 1: under 5, 2: under 10, 3: 10 or more, 4: 10~20, 5: 20~50, 6: 50 or more, 7: 50~100, 8: under 100, 9: 100 or more, 10: 500 or more |
| `trde_qty_tp` | Volume type | 거래량조건 |  |  | 0: all, 10,15,20,30,50,100,300,500 (units of 10,000) or more (ex. 50: 500,000 or more) |
| `trde_prica_cnd` | Trading value condition | 거래대금조건 |  |  | 0: all, 1,3,5,10,30,50,100,300,500,1000,3000,5000 (USD, units of 10,000) or more (ex. 50: USD 500,000 or more) |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].stex_tp` | Exchange type | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | Stock code | 종목코드 |  |   |
| `result_list[].stk_nm` | Stock name | 종목명 |  |   |
| `result_list[].stk_enm` | Stock English name | 종목영문명 |  |   |
| `result_list[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 |  | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `result_list[].pred_pre` | Change from previous day | 전일대비 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].flu_rt` | Change rate | 등락률 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `result_list[].base_pric` | Base price | 기준가 |  | Unit: USD, number formatted to 4 decimal places |
| `result_list[].cur_prc` | Current price | 현재가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].base_pre` | Change vs base | 기준가 대비 |  | Unit: USD, number formatted to 4 decimal places |
| `result_list[].acc_trde_qty` | Cumulative volume | 누적거래량 |  |   |
| `result_list[].sdnin_rt` | Surge rate | 급등락율 |  |   |

<a id="usa20970"></a>

## `usa20970` · `near_high_low()` — US Near High/Low (Stock/Sector)

미국주식 고가/저가 접근(주식/업종) · `POST /api/us/stkinfo`

```python
api.us.stock_info.near_high_low()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stex_tp` | Exchange type | 거래소구분 |  |  | 0: all, 1: NYSE, 2: AMEX, 3: NASDAQ |
| `inds_cd` | Sector code | 업종코드 |  |  | 000: all, see the usa10101 API, when stk_tp (stock type) is 1 |
| `stk_tp` | Stock type | 종목구분 |  |  | 0: all, 1: stocks |
| `high_low_tp` | High/low type | 고가,저가구분 |  |  | 1: high price, 2: low price |
| `alacc_rt` | Proximity rate | 근접률 |  |  | 0.5:0.5%, 1.0:1.0%, 1.5:1.5%, 2.0:2.0%, 2.5:2.5%, 3.5:3.5% |
| `stk_cnd` | Stock condition | 종목조건 |  |  | 0: all, 1: margin 100%, 2: margin 50% |
| `pric_cnd_st` | Price condition start | 가격조건 시작 |  |  | USD, 0 when querying with only the end of the price condition |
| `pric_cnd_ed` | Price condition end | 가격조건 끝 |  |  | USD, 0 when querying with only the start of the price condition |
| `trde_pric_cnd_st` | Trading value condition | 거래대금조건 |  |  | 0: all, 1,3,5,10,30,50,100,300,500,1000,3000,5000 (USD, units of 10,000) or more (ex. 50: USD 500,000 or more) |
| `trde_qty_cnd_fr` | Volume condition | 거래량조건 |  |  | 0: all, 10,15,20,30,50,100,300,500 (units of 10,000) or more (ex. 50: 500,000 or more) |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].mgn_type` | Margin rate | 증거금률 |  |   |
| `result_list[].stex_tp` | Exchange type | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | Stock code | 종목코드 |  |   |
| `result_list[].stk_nm` | Stock name | 종목명 |  |   |
| `result_list[].stk_enm` | Stock English name | 종목영문명 |  |   |
| `result_list[].cur_prc` | Current price | 현재가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 |  | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `result_list[].pred_pre` | Change from previous day | 전일대비 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].flu_rt` | Change rate | 등락률 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `result_list[].acc_trde_qty` | Cumulative volume | 거래량 |  |   |
| `result_list[].sel_bid` | Ask price | 매도호가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].buy_bid` | Bid price | 매수호가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].high_pric` | High price | 당일고가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].low_pric` | Low price | 당일저가 |  | Unit: USD, signed number formatted to 4 decimal places |

<a id="usa20971"></a>

## `usa20971` · `near_high_low_etf()` — US Near High/Low (ETF)

미국주식 고가/저가 접근(ETF) · `POST /api/us/stkinfo`

```python
api.us.stock_info.near_high_low_etf()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stex_tp` | Exchange type | 거래소구분 |  |  | 0: all, 1: NYSE, 2: AMEX, 3: NASDAQ |
| `etf_cat1` | ETF category code 1 | ETF카테고리코드1 |  |  | ETF major category code (used for ETFs at the major classification level), see the cate1 attribute of usa10105 |
| `etf_cat2` | ETF category code 2 | ETF카테고리코드2 |  |  | ETF mid category code (used for ETFs at the mid classification level), see the cate2 attribute of usa10105 |
| `high_low_tp` | High/low type | 고가,저가구분 |  |  | 1: high price, 2: low price |
| `alacc_rt` | Proximity rate | 근접률 |  |  | 0.5:0.5%, 1.0:1.0%, 1.5:1.5%, 2.0:2.0%, 2.5:2.5%, 3.5:3.5% |
| `stk_cnd` | Stock condition | 종목조건 |  |  | 0: all, 1: margin 100%, 2: margin 50% |
| `pric_cnd_st` | Price condition start | 가격조건 시작 |  |  | USD, 0 when querying with only the end of the price condition |
| `pric_cnd_ed` | Price condition end | 가격조건 끝 |  |  | USD, 0 when querying with only the start of the price condition |
| `trde_pric_cnd_st` | Trading value condition | 거래대금조건 |  |  | 0: all, 1,3,5,10,30,50,100,300,500,1000,3000,5000 (USD, units of 10,000) or more (ex. 50: USD 500,000 or more) |
| `trde_qty_cnd_fr` | Volume condition | 거래량조건 |  |  | 0: all, 10,15,20,30,50,100,300,500 (units of 10,000) or more (ex. 50: 500,000 or more) |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].mgn_type` | Margin rate | 증거금률 |  |   |
| `result_list[].stex_tp` | Exchange type | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | Stock code | 종목코드 |  |   |
| `result_list[].stk_nm` | Stock name | 종목명 |  |   |
| `result_list[].stk_enm` | Stock English name | 종목영문명 |  |   |
| `result_list[].cur_prc` | Current price | 현재가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 |  | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `result_list[].pred_pre` | Change from previous day | 전일대비 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].flu_rt` | Change rate | 등락률 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `result_list[].acc_trde_qty` | Cumulative volume | 거래량 |  |   |
| `result_list[].sel_bid` | Ask price | 매도호가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].buy_bid` | Bid price | 매수호가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].high_pric` | High price | 당일고가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].low_pric` | Low price | 당일저가 |  | Unit: USD, signed number formatted to 4 decimal places |

<a id="usa20972"></a>

## `usa20972` · `near_high_low_watchlist()` — US Near High/Low (Watchlist)

미국주식 고가/저가 접근(관심종목) · `POST /api/us/stkinfo`

```python
api.us.stock_info.near_high_low_watchlist()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stex_tp` | Exchange type | 거래소구분 |  |  | 0: all, 1: NYSE, 2: AMEX, 3: NASDAQ |
| `stk_cd` | Stock code | 관심종목코드 |  |  | [{'stex_tp':'exchange type','stk_cd':'stock code'},...] |
| `high_low_tp` | High/low type | 고가,저가구분 |  |  | 1: high price, 2: low price |
| `alacc_rt` | Proximity rate | 근접률 |  |  | 0.5:0.5%, 1.0:1.0%, 1.5:1.5%, 2.0:2.0%, 2.5:2.5%, 3.5:3.5% |
| `stk_cnd` | Stock condition | 종목조건 |  |  | 0: all, 1: margin 100%, 2: margin 50% |
| `pric_cnd_st` | Price condition start | 가격조건 시작 |  |  | USD, 0 when querying with only the end of the price condition |
| `pric_cnd_ed` | Price condition end | 가격조건 끝 |  |  | USD, 0 when querying with only the start of the price condition |
| `trde_pric_cnd_st` | Trading value condition | 거래대금조건 |  |  | 0: all, 1,3,5,10,30,50,100,300,500,1000,3000,5000 (USD, units of 10,000) or more (ex. 50: USD 500,000 or more) |
| `trde_qty_cnd_fr` | Volume condition | 거래량조건 |  |  | 0: all, 10,15,20,30,50,100,300,500 (units of 10,000) or more (ex. 50: 500,000 or more) |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].mgn_type` | Margin rate | 증거금률 |  |   |
| `result_list[].stex_tp` | Exchange type | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | Stock code | 종목코드 |  |   |
| `result_list[].stk_nm` | Stock name | 종목명 |  |   |
| `result_list[].stk_enm` | Stock English name | 종목영문명 |  |   |
| `result_list[].cur_prc` | Current price | 현재가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 |  | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `result_list[].pred_pre` | Change from previous day | 전일대비 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].acc_trde_qty` | Cumulative volume | 누적거래량 |  |   |
| `result_list[].tp` | Type | 신종목구분자 |  |   |
| `result_list[].flu_rt` | Change rate | 등락률 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `result_list[].sel_bid` | Ask price | (최우선)매도호가 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `result_list[].buy_bid` | Bid price | (최우선)매수호가 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `result_list[].high_pric` | High price | 고가 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `result_list[].low_pric` | Low price | 저가 |  | Unit: %, signed percentage formatted to 2 decimal places |

<a id="usa23400"></a>

## `usa23400` · `volume_renewal()` — US Volume Renewal (Stock/Sector)

미국주식 거래량갱신(주식/업종) · `POST /api/us/stkinfo`

```python
api.us.stock_info.volume_renewal()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stex_tp` | Exchange type | 거래소구분 |  |  | 0: all, 1: NYSE, 2: AMEX, 3: NASDAQ |
| `stk_cd` | Stock code | 업종검색 |  |  | 000: all, see the usa10101 API, when stk_tp (stock type) is 1 |
| `trde_qty_tp` | Volume type | 거래량조건 |  |  | 0: all, 10,15,20,30,50,100,300,500 (units of 10,000) or more (ex. 50: 500,000 or more) |
| `stk_tp` | Stock type | 종목구분 |  |  | 0: all, 1: stocks |
| `stk_cnd` | Stock condition | 종목조건 |  |  | 0: all, 1: margin 100%, 2: margin 50% |
| `pric_cnd` | Price condition | 가격조건 |  |  | 0: all, 1: under 5, 2: under 10, 3: 10 or more, 4: 10~20, 5: 20~50, 6: 50 or more, 7: 50~100, 8: under 100, 9: 100 or more, 10: 500 or more |
| `trde_prica_cnd` | Trading value condition | 거래대금조건 |  |  | 0: all, 1,3,5,10,30,50,100,300,500,1000,3000,5000 (USD, units of 10,000) or more (ex. 50: USD 500,000 or more) |
| `dt_tp` | Date type | 일자구분 |  |  | 5: 5 days,10: 10 days,20: 20 days,60: 60 days,250: 250 days |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].mgn_type` | Margin rate | 증거금률 |  |   |
| `result_list[].stex_tp` | Exchange type | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | Stock code | 종목코드 |  |   |
| `result_list[].stk_nm` | Stock name | 종목명 |  |   |
| `result_list[].stk_enm` | Stock English name | 종목영문명 |  |   |
| `result_list[].cur_prc` | Current price | 현재가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 |  | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `result_list[].pred_pre` | Change from previous day | 전일대비 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].flu_rt` | Change rate | 등락률 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `result_list[].prev_trde_qty` | Previous volume | 이전거래량 |  |   |
| `result_list[].acc_trde_qty` | Cumulative volume | 거래량 |  |   |
| `result_list[].sel_bid` | Ask price | 매도호가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].buy_bid` | Bid price | 매수호가 |  | Unit: USD, signed number formatted to 4 decimal places |

<a id="usa23401"></a>

## `usa23401` · `volume_renewal_etf()` — US Volume Renewal (ETF)

미국주식 거래량갱신(ETF) · `POST /api/us/stkinfo`

```python
api.us.stock_info.volume_renewal_etf()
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
| `dt_tp` | Date type | 일자구분 |  |  | 5: 5 days,10: 10 days,20: 20 days,60: 60 days,250: 250 days |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].mgn_type` | Margin rate | 증거금률 |  |   |
| `result_list[].stex_tp` | Exchange type | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | Stock code | 종목코드 |  |   |
| `result_list[].stk_nm` | Stock name | 종목명 |  |   |
| `result_list[].stk_enm` | Stock English name | 종목영문명 |  |   |
| `result_list[].cur_prc` | Current price | 현재가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 |  | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `result_list[].pred_pre` | Change from previous day | 전일대비 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].flu_rt` | Change rate | 등락률 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `result_list[].prev_trde_qty` | Previous volume | 이전거래량 |  |   |
| `result_list[].acc_trde_qty` | Cumulative volume | 거래량 |  |   |
| `result_list[].sel_bid` | Ask price | 매도호가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].buy_bid` | Bid price | 매수호가 |  | Unit: USD, signed number formatted to 4 decimal places |

<a id="usa23402"></a>

## `usa23402` · `volume_renewal_watchlist()` — US Volume Renewal (Watchlist)

미국주식 거래량갱신(관심종목) · `POST /api/us/stkinfo`

```python
api.us.stock_info.volume_renewal_watchlist()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stex_tp` | Exchange type | 거래소구분 |  |  | 0: all, 1: NYSE, 2: NASDAQ, 3: AMEX |
| `stk_cd` | Stock code | 관심종목 |  |  | [{'stex_tp':'exchange type','stk_cd':'stock code'},...] |
| `trde_qty_tp` | Volume type | 거래량조건 |  |  | 0: all, 10,15,20,30,50,100,300,500 (units of 10,000) or more (ex. 50: 500,000 or more) |
| `stk_cnd` | Stock condition | 종목조건 |  |  | 0: all, 1: margin 100%, 2: margin 50% |
| `pric_cnd` | Price condition | 가격조건 |  |  | 0: all, 1: under 5, 2: under 10, 3: 10 or more, 4: 10~20, 5: 20~50, 6: 50 or more, 7: 50~100, 8: under 100, 9: 100 or more, 10: 500 or more |
| `trde_prica_cnd` | Trading value condition | 거래대금조건 |  |  | 0: all, 1,3,5,10,30,50,100,300,500,1000,3000,5000 (USD, units of 10,000) or more (ex. 50: USD 500,000 or more) |
| `dt_tp` | Date type | 일자구분 |  |  | 5: 5 days,10: 10 days,20: 20 days,60: 60 days,250: 250 days |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].mgn_type` | Margin rate | 증거금률 |  |   |
| `result_list[].stex_tp` | Exchange type | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | Stock code | 종목코드 |  |   |
| `result_list[].stk_nm` | Stock name | 종목명 |  |   |
| `result_list[].stk_enm` | Stock English name | 종목영문명 |  |   |
| `result_list[].cur_prc` | Current price | 현재가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 |  | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `result_list[].pred_pre` | Change from previous day | 전일대비 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].flu_rt` | Change rate | 등락률 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `result_list[].prev_trde_qty` | Previous volume | 이전거래량 |  |   |
| `result_list[].acc_trde_qty` | Cumulative volume | 거래량 |  |   |
| `result_list[].sel_bid` | Ask price | 매도호가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].buy_bid` | Bid price | 매수호가 |  | Unit: USD, signed number formatted to 4 decimal places |

<a id="usa24100"></a>

## `usa24100` · `new_high_low()` — US New High/Low (Stock/Sector)

미국주식 신고가/신저가(주식/업종) · `POST /api/us/stkinfo`

```python
api.us.stock_info.new_high_low()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stex_tp` | Exchange type | 거래소구분 |  |  | 0: all, 1: NYSE, 2: NASDAQ, 3: AMEX |
| `stk_tp` | Stock type | 종목구분 |  |  | 0: all, 1: stocks |
| `inds_cd` | Sector code | 업종코드 |  |  | 000: all, see the usa10101 API, when stk_tp (stock type) is 1 |
| `stk_cnd` | Stock condition | 종목조건 |  |  | 0: all, 1: margin 100%, 2: margin 50% |
| `ntl_tp` | New high/low type | 신고가신저가구분 |  |  | 1: new high, 2: new low |
| `high_low_tp` | High/low type | 고저기준 |  |  | 1: based on high/low price, 2: based on close price |
| `dt` | Date | 기간입력 |  |  | n-day period (max 250), cannot be used together with the date type |
| `pric_cnd` | Price condition | 가격조건 |  |  | 0: all, 1: under 5, 2: under 10, 3: 10 or more, 4: 10~20, 5: 20~50, 6: 50 or more, 7: 50~100, 8: under 100, 9: 100 or more, 10: 500 or more |
| `trde_qty_tp` | Volume type | 거래량조건 |  |  | 0: all, 10,15,20,30,50,100,300,500 (units of 10,000) or more (ex. 50: 500,000 or more) |
| `trde_prica_cnd` | Trading value condition | 거래대금조건 |  |  | 0: all, 1,3,5,10,30,50,100,300,500,1000,3000,5000 (USD, units of 10,000) or more (ex. 50: USD 500,000 or more) |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].mgn_type` | Margin rate | 증거금률 |  |   |
| `result_list[].stex_tp` | Exchange type | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | Stock code | 종목코드 |  |   |
| `result_list[].stk_nm` | Stock name | 종목명 |  |   |
| `result_list[].stk_enm` | Stock English name | 종목영문명 |  |   |
| `result_list[].cur_prc` | Current price | 현재가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 |  | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `result_list[].pred_pre` | Change from previous day | 전일대비 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].flu_rt` | Change rate | 등락률 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `result_list[].acc_trde_qty` | Cumulative volume | 거래량 |  |   |
| `result_list[].pre_trde_rt` | Trading ratio vs previous day | 전일거래대비 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `result_list[].sel_bid` | Ask price | 매도호가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].buy_bid` | Bid price | 매수호가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].high_pric` | High price | 250일고가 |  | Unit: USD, number formatted to 4 decimal places |
| `result_list[].low_pric` | Low price | 250일저가 |  | Unit: USD, number formatted to 4 decimal places |
| `result_list[].pred_trde_qty` | Previous-day volume | 전일거래량 |  |   |

<a id="usa24101"></a>

## `usa24101` · `new_high_low_etf()` — US New High/Low (ETF)

미국주식 신고가/신저가(ETF) · `POST /api/us/stkinfo`

```python
api.us.stock_info.new_high_low_etf()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stex_tp` | Exchange type | 거래소구분 |  |  | 0: all, 1: NYSE, 2: NASDAQ, 3: AMEX |
| `etf_cat1` | ETF category code 1 | ETF카테고리코드1 |  |  | ETF major category code (used for ETFs at the major classification level), see the cate1 attribute of usa10105 |
| `etf_cat2` | ETF category code 2 | ETF카테고리코드2 |  |  | ETF mid category code (used for ETFs at the mid classification level), see the cate2 attribute of usa10105 |
| `stk_cnd` | Stock condition | 종목조건 |  |  | 0: all, 1: margin 100%, 2: margin 50% |
| `ntl_tp` | New high/low type | 신고가신저가구분 |  |  | 1: new high, 2: new low |
| `high_low_tp` | High/low type | 고저기준 |  |  | 1: based on high/low price, 2: based on close price |
| `dt` | Date | 기간입력 |  |  | n-day period (max 250), cannot be used together with the date type |
| `pric_cnd` | Price condition | 가격조건 |  |  | 0: all, 1: under 5, 2: under 10, 3: 10 or more, 4: 10~20, 5: 20~50, 6: 50 or more, 7: 50~100, 8: under 100, 9: 100 or more, 10: 500 or more |
| `trde_qty_tp` | Volume type | 거래량조건 |  |  | 0: all, 10,15,20,30,50,100,300,500 (units of 10,000) or more (ex. 50: 500,000 or more) |
| `trde_prica_cnd` | Trading value condition | 거래대금조건 |  |  | 0: all, 1,3,5,10,30,50,100,300,500,1000,3000,5000 (USD, units of 10,000) or more (ex. 50: USD 500,000 or more) |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].mgn_type` | Margin rate | 증거금률 |  |   |
| `result_list[].stex_tp` | Exchange type | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | Stock code | 종목코드 |  |   |
| `result_list[].stk_nm` | Stock name | 종목명 |  |   |
| `result_list[].stk_enm` | Stock English name | 종목영문명 |  |   |
| `result_list[].cur_prc` | Current price | 현재가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 |  | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `result_list[].pred_pre` | Change from previous day | 전일대비 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].flu_rt` | Change rate | 등락률 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `result_list[].acc_trde_qty` | Cumulative volume | 거래량 |  |   |
| `result_list[].pre_trde_rt` | Trading ratio vs previous day | 전일거래대비 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `result_list[].sel_bid` | Ask price | 매도호가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].buy_bid` | Bid price | 매수호가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].high_pric` | High price | 250일고가 |  | Unit: USD, number formatted to 4 decimal places |
| `result_list[].low_pric` | Low price | 250일저가 |  | Unit: USD, number formatted to 4 decimal places |
| `result_list[].pred_trde_qty` | Previous-day volume | 전일거래량 |  |   |

<a id="usa24140"></a>

## `usa24140` · `gap_up_down()` — US Gap Up/Down (Stock/Sector)

미국주식 갭상승/갭하락(주식/업종) · `POST /api/us/stkinfo`

```python
api.us.stock_info.gap_up_down()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stex_tp` | Exchange type | 거래소구분 |  |  | 0: all, 1: NYSE, 2: NASDAQ, 3: AMEX |
| `inds_cd` | Sector code | 업종코드 |  |  | 000: all, see the usa10101 API, when stk_tp (stock type) is 1 |
| `stk_tp` | Stock type | 종목구분 |  |  | 0: all, 1: stocks |
| `sort_tp` | Sort type | 정렬기준 |  |  | 1: gap ratio, 2: change from previous day |
| `updown_tp` | Change type | 등락구분 |  |  | 1: gap up, 2: gap down |
| `alacc_rt` | Proximity rate | 비율1(근접율) |  |  | Gap ratio value (3: 3% or more,5: 5% or more,10: 10% or more,10: 10% or more,50: 50% or more,100: 100% or more,150: 150% or more,200: 200% or more) |
| `stk_cnd` | Stock condition | 종목조건 |  |  | 0: all, 1: margin 100%, 2: margin 50% |
| `pric_cnd` | Price condition | 가격조건 |  |  | USD 0: all,1: under 5,2: under 10,3: 10 or more,4: 10~20,5: 20~50,6: 50 or more,7: 50~100,8: under 100,9: 100 or more,10: 500 or more |
| `trde_prica_cnd` | Trading value condition | 거래대금조건 |  |  | 0: all, 1,3,5,10,30,50,100,300,500,1000,3000,5000 (USD, units of 10,000) or more (ex. 50: USD 500,000 or more) |
| `trde_qty_tp` | Volume type | 거래량조건 |  |  | 0: all, 10,15,20,30,50,100,300,500 (units of 10,000) or more (ex. 50: 500,000 or more) |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].mgn_type` | Margin rate | 증거금률 |  |   |
| `result_list[].stex_tp` | Exchange type | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | Stock code | 종목코드 |  |   |
| `result_list[].stk_nm` | Stock name | 종목명 |  |   |
| `result_list[].stk_enm` | Stock English name | 종목영문명 |  |   |
| `result_list[].cur_prc` | Current price | 현재가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 |  | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `result_list[].pred_pre` | Change from previous day | 전일대비 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].flu_rt` | Change rate | 등락률 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `result_list[].acc_trde_qty` | Cumulative volume | 거래량 |  |   |
| `result_list[].open_pric` | Open price | 시가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].base_close_pric` | Base close price | 전일종가 |  | Unit: USD, number formatted to 4 decimal places |
| `result_list[].gap_rt` | Gap ratio | 갭비율 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `result_list[].pre_high_pric` | Previous-day high price | 전일고가 |  |   |
| `result_list[].pred_trde_qty` | Previous-day volume | 전일거래량 |  |   |

<a id="usa24141"></a>

## `usa24141` · `gap_up_down_etf()` — US Gap Up/Down (ETF)

미국주식 갭상승/갭하락(ETF) · `POST /api/us/stkinfo`

```python
api.us.stock_info.gap_up_down_etf()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stex_tp` | Exchange type | 거래소구분 |  |  | 0: all, 1: NYSE, 2: NASDAQ, 3: AMEX |
| `etf_cat1` | ETF category code 1 | ETF카테고리코드1 |  |  | ETF major category code (used for ETFs at the major classification level), see the cate1 attribute of usa10105 |
| `etf_cat2` | ETF category code 2 | ETF카테고리코드2 |  |  | ETF mid category code (used for ETFs at the mid classification level), see the cate2 attribute of usa10105 |
| `sort_tp` | Sort type | 정렬기준 |  |  | 1: gap ratio, 2: change from previous day |
| `updown_tp` | Change type | 등락구분 |  |  | 1: gap up, 2: gap down |
| `alacc_rt` | Proximity rate | 비율1(근접율) |  |  | Gap ratio value (3: 3% or more,5: 5% or more,10: 10% or more,10: 10% or more,50: 50% or more,100: 100% or more,150: 150% or more,200: 200% or more) |
| `stk_cnd` | Stock condition | 종목조건 |  |  | 0: all, 1: margin 100%, 2: margin 50% |
| `pric_cnd` | Price condition | 가격조건 |  |  | USD 0: all,1: under 5,2: under 10,3: 10 or more,4: 10~20,5: 20~50,6: 50 or more,7: 50~100,8: under 100,9: 100 or more,10: 500 or more |
| `trde_prica_cnd` | Trading value condition | 거래대금조건 |  |  | 0: all, 1,3,5,10,30,50,100,300,500,1000,3000,5000 (USD, units of 10,000) or more (ex. 50: USD 500,000 or more) |
| `trde_qty_tp` | Volume type | 거래량조건 |  |  | 0: all, 10,15,20,30,50,100,300,500 (units of 10,000) or more (ex. 50: 500,000 or more) |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].mgn_type` | Margin rate | 증거금률 |  |   |
| `result_list[].stex_tp` | Exchange type | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | Stock code | 종목코드 |  |   |
| `result_list[].stk_nm` | Stock name | 종목명 |  |   |
| `result_list[].stk_enm` | Stock English name | 종목영문명 |  |   |
| `result_list[].cur_prc` | Current price | 현재가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 |  | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `result_list[].pred_pre` | Change from previous day | 전일대비 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].flu_rt` | Change rate | 등락률 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `result_list[].acc_trde_qty` | Cumulative volume | 거래량 |  |   |
| `result_list[].open_pric` | Open price | 시가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].base_close_pric` | Base close price | 전일종가 |  | Unit: USD, number formatted to 4 decimal places |
| `result_list[].gap_rt` | Gap ratio | 갭비율 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `result_list[].pre_high_pric` | Previous-day high price | 전일고가 |  |   |
| `result_list[].pred_trde_qty` | Previous-day volume | 전일거래량 |  |   |

<a id="usa24210"></a>

## `usa24210` · `remaining_ratio_surge()` — US Order Book Remaining Ratio Surge (Stock/Sector)

미국주식 잔량률급증(주식/업종) · `POST /api/us/stkinfo`

```python
api.us.stock_info.remaining_ratio_surge()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stex_tp` | Exchange type | 거래소 구분 |  |  | 0: all, 1: NYSE, 2: AMEX, 3: NASDAQ |
| `inds_cd` | Sector code | 업종코드 |  |  | 000: all, see the usa10101 API, when stk_tp (stock type) is 1 |
| `rt_tp` | Ratio type | 비율 구분 |  |  | 0: buy/sell 1: sell/buy |
| `stk_tp` | Stock type | 종목 구분 |  |  | 0: all, 1: stocks |
| `tm` | Time | xxx분전 설정 |  |  | 0-30 minutes before, max 30 minutes |
| `stk_cnd` | Stock condition | 종목조건 |  |  | 0: all, 1: margin 100% only, 2: margin 50% only |
| `trde_qty_tp` | Volume type | 거래량조건 |  |  | 0: all, 10,15,20,30,50,100,300,500 (units of 10,000) or more (ex. 50: 500,000 or more) |
| `pric_cnd` | Price condition | 가격조건 |  |  | USD 0: all,1: under 5,2: under 10,3: 10 or more,4: 10~20,5: 20~50,6: 50 or more,7: 50~100,8: under 100,9: 100 or more,10: 500 or more |
| `trde_prica_cnd` | Trading value condition | 거래대금조건 |  |  | 0: all, 1,3,5,10,30,50,100,300,500,1000,3000,5000 (USD, units of 10,000) or more (ex. 50: USD 500,000 or more) |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].mgn_type` | Margin rate | 증거금률 |  |   |
| `result_list[].stex_tp` | Exchange type | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | Stock code | 종목코드 |  |   |
| `result_list[].stk_nm` | Stock name | 종목명 |  |   |
| `result_list[].stk_enm` | Stock English name | 종목영문명 |  |   |
| `result_list[].cur_prc` | Current price | 현재가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 |  | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `result_list[].pred_pre` | Change from previous day | 전일대비 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].int` | Base ratio | 기준비율 |  | Unit: %, percentage formatted to 2 decimal places |
| `result_list[].now_rt` | Current ratio | 현재비율 |  | Unit: %, percentage formatted to 2 decimal places |
| `result_list[].sdnin_rt` | Surge rate | 급증률 |  | Unit: %, percentage formatted to 2 decimal places |
| `result_list[].tot_sel_req` | Total ask remaining quantity | 총매도잔량 |  |   |
| `result_list[].tot_buy_req` | Total bid remaining quantity | 총매수잔량 |  |   |

<a id="usa24211"></a>

## `usa24211` · `remaining_ratio_surge_etf()` — US Order Book Remaining Ratio Surge (ETF)

미국주식 잔량률급증(ETF) · `POST /api/us/stkinfo`

```python
api.us.stock_info.remaining_ratio_surge_etf()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stex_tp` | Exchange type | 거래소 구분 |  |  | 0: all, 1: NYSE, 2: AMEX, 3: NASDAQ |
| `rt_tp` | Ratio type | 비율 구분 |  |  | 0: buy/sell 1: sell/buy |
| `etf_cat1` | ETF category code 1 | ETF카테고리코드1 |  |  | ETF major category code (used for ETFs at the major classification level), see the cate1 attribute of usa10105 |
| `etf_cat2` | ETF category code 2 | ETF카테고리코드2 |  |  | ETF mid category code (used for ETFs at the mid classification level), see the cate2 attribute of usa10105 |
| `tm` | Time | xxx분전 설정 |  |  | 0-30 minutes before, max 30 minutes |
| `stk_cnd` | Stock condition | 종목조건 |  |  | 0: all, 1: margin 100% only, 2: margin 50% only |
| `trde_qty_tp` | Volume type | 거래량조건 |  |  | 0: all, 10,15,20,30,50,100,300,500 (units of 10,000) or more (ex. 50: 500,000 or more) |
| `pric_cnd` | Price condition | 가격조건 |  |  | USD 0: all,1: under 5,2: under 10,3: 10 or more,4: 10~20,5: 20~50,6: 50 or more,7: 50~100,8: under 100,9: 100 or more,10: 500 or more |
| `trde_prica_cnd` | Trading value condition | 거래대금조건 |  |  | 0: all, 1,3,5,10,30,50,100,300,500,1000,3000,5000 (USD, units of 10,000) or more (ex. 50: USD 500,000 or more) |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].mgn_type` | Margin rate | 증거금률 |  |   |
| `result_list[].stex_tp` | Exchange type | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | Stock code | 종목코드 |  |   |
| `result_list[].stk_nm` | Stock name | 종목명 |  |   |
| `result_list[].stk_enm` | Stock English name | 종목영문명 |  |   |
| `result_list[].cur_prc` | Current price | 현재가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 |  | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `result_list[].pred_pre` | Change from previous day | 전일대비 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].int` | Base ratio | 기준비율 |  | Unit: %, percentage formatted to 2 decimal places |
| `result_list[].now_rt` | Current ratio | 현재비율 |  | Unit: %, percentage formatted to 2 decimal places |
| `result_list[].sdnin_rt` | Surge rate | 급증률 |  | Unit: %, percentage formatted to 2 decimal places |
| `result_list[].tot_sel_req` | Total ask remaining quantity | 총매도잔량 |  |   |
| `result_list[].tot_buy_req` | Total bid remaining quantity | 총매수잔량 |  |   |

<a id="usa24220"></a>

## `usa24220` · `volume_profile_concentration()` — US Volume Profile Concentration (Stock/Sector)

미국주식 매물대집중(주식/업종) · `POST /api/us/stkinfo`

```python
api.us.stock_info.volume_profile_concentration()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stex_tp` | Exchange type | 거래소구분 |  |  | 0: all, 1: NYSE, 2: NASDAQ, 3: AMEX |
| `inds_cd` | Sector code | 업종코드 |  |  | 000: all, see the usa10101 API, when stk_tp (stock type) is 1 |
| `stk_tp` | Stock type | 종목구분 |  |  | 0: all, 1: stocks |
| `dt` | Date | 기간 |  |  | n days, max 300 days |
| `prps_cnctr_rt` | Supply zone concentration ratio | 매물대 집중비율 |  |  | n%, max 100% |
| `cond` | Condition | 조건 |  |  | 0: all, 1: current price entering supply zone, 2: current price above supply zone, 3: current price below supply zone |
| `prpscnt` | Supply zone count | 매물대수 |  |  | n number of supply zones, max 99 |
| `trde_qty_tp` | Volume type | 거래량조건 |  |  | 0: all, 10,15,20,30,50,100,300,500 (units of 10,000) or more (ex. 50: 500,000 or more) |
| `pric_cnd` | Price condition | 가격조건 |  |  | 0: all, 1: under 5, 2: under 10, 3: 10 or more, 4: 10~20, 5: 20~50, 6: 50 or more, 7: 50~100, 8: under 100, 9: 100 or more, 10: 500 or more |
| `trde_prica_cnd` | Trading value condition | 거래대금조건 |  |  | 0: all, 1,3,5,10,30,50,100,300,500,1000,3000,5000 (USD, units of 10,000) or more (ex. 50: USD 500,000 or more) |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].mgn_type` | Margin rate | 증거금률 |  |   |
| `result_list[].stex_tp` | Exchange type | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | Stock code | 종목코드 |  |   |
| `result_list[].stk_nm` | Stock name | 종목명 |  |   |
| `result_list[].stk_enm` | Stock English name | 종목영문명 |  |   |
| `result_list[].cur_prc` | Current price | 현재가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 |  | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `result_list[].pred_pre` | Change from previous day | 전일대비 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].flu_rt` | Change rate | 등락률 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `result_list[].acc_trde_qty` | Cumulative volume | 거래량 |  |   |
| `result_list[].pric_cnd_st` | Price condition start | 가격대시작 |  |   |
| `result_list[].pric_cnd_ed` | Price condition end | 가격대끝 |  |   |
| `result_list[].prps_qty` | Supply quantity | 매물량 |  |   |
| `result_list[].prps_rt` | Supply ratio | 매물비 |  |   |

<a id="usa24221"></a>

## `usa24221` · `volume_profile_concentration_etf()` — US Volume Profile Concentration (ETF)

미국주식 매물대집중(ETF) · `POST /api/us/stkinfo`

```python
api.us.stock_info.volume_profile_concentration_etf()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stex_tp` | Exchange type | 거래소구분 |  |  | 0: all, 1: NYSE, 2: NASDAQ, 3: AMEX |
| `etf_cat1` | ETF category code 1 | ETF카테고리코드1 |  |  | ETF major category code (used for ETFs at the major classification level), see the cate1 attribute of usa10105 |
| `etf_cat2` | ETF category code 2 | ETF카테고리코드2 |  |  | ETF mid category code (used for ETFs at the mid classification level), see the cate2 attribute of usa10105 |
| `dt` | Date | 기간 |  |  | n days, max 300 days |
| `prps_cnctr_rt` | Supply zone concentration ratio | 매물대 집중비율 |  |  | n%, max 100% |
| `cond` | Condition | 조건 |  |  | 0: all, 1: current price entering supply zone, 2: current price above supply zone, 3: current price below supply zone |
| `prpscnt` | Supply zone count | 매물대수 |  |  | n number of supply zones, max 99 |
| `trde_qty_tp` | Volume type | 거래량조건 |  |  | 0: all, 10,15,20,30,50,100,300,500 (units of 10,000) or more (ex. 50: 500,000 or more) |
| `pric_cnd` | Price condition | 가격조건 |  |  | 0: all, 1: under 5, 2: under 10, 3: 10 or more, 4: 10~20, 5: 20~50, 6: 50 or more, 7: 50~100, 8: under 100, 9: 100 or more, 10: 500 or more |
| `trde_prica_cnd` | Trading value condition | 거래대금조건 |  |  | 0: all, 1,3,5,10,30,50,100,300,500,1000,3000,5000 (USD, units of 10,000) or more (ex. 50: USD 500,000 or more) |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].mgn_type` | Margin rate | 증거금률 |  |   |
| `result_list[].stex_tp` | Exchange type | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | Stock code | 종목코드 |  |   |
| `result_list[].stk_nm` | Stock name | 종목명 |  |   |
| `result_list[].stk_enm` | Stock English name | 종목영문명 |  |   |
| `result_list[].cur_prc` | Current price | 현재가 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 |  | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `result_list[].pred_pre` | Change from previous day | 전일대비 |  | Unit: USD, signed number formatted to 4 decimal places |
| `result_list[].flu_rt` | Change rate | 등락률 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `result_list[].acc_trde_qty` | Cumulative volume | 거래량 |  |   |
| `result_list[].pric_cnd_st` | Price condition start | 가격대시작 |  |   |
| `result_list[].pric_cnd_ed` | Price condition end | 가격대끝 |  |   |
| `result_list[].prps_qty` | Supply quantity | 매물량 |  |   |
| `result_list[].prps_rt` | Supply ratio | 매물비 |  |   |

<a id="usa26410"></a>

## `usa26410` · `yearly_change_by_stock()` — US Yearly Change Rate (Stock)

미국주식 연도별 등락률(종목) · `POST /api/us/stkinfo`

```python
api.us.stock_info.yearly_change_by_stock(stex_tp=..., stk_cd=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stex_tp` | Exchange type | 거래소구분 | Y |  |   |
| `stk_cd` | Stock code | 종목코드 | Y |  |   |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].dt` | Date | 연도 |  | 0: average, YYYY: year |
| `result_list[].m01_prft_rt` | January return rate | 1월 수익률 |  |   |
| `result_list[].m02_prft_rt` | February return rate | 2월 수익률 |  |   |
| `result_list[].m03_prft_rt` | March return rate | 3월 수익률 |  |   |
| `result_list[].m04_prft_rt` | April return rate | 4월 수익률 |  |   |
| `result_list[].m05_prft_rt` | May return rate | 5월 수익률 |  |   |
| `result_list[].m06_prft_rt` | June return rate | 6월 수익률 |  |   |
| `result_list[].m07_prft_rt` | July return rate | 7월 수익률 |  |   |
| `result_list[].m08_prft_rt` | August return rate | 8월 수익률 |  |   |
| `result_list[].m09_prft_rt` | September return rate | 9월 수익률 |  |   |
| `result_list[].m10_prft_rt` | October return rate | 10월 수익률 |  |   |
| `result_list[].m11_prft_rt` | November return rate | 11월 수익률 |  |   |
| `result_list[].m12_prft_rt` | December return rate | 12월 수익률 |  |   |

<a id="usa26411"></a>

## `usa26411` · `yearly_stock_change_by_sector()` — US Yearly Stock Change by Sector

미국주식 연도별 업종별 종목등락률 · `POST /api/us/stkinfo`

```python
api.us.stock_info.yearly_stock_change_by_sector()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `inds_cd` | Sector code | 업종코드 |  |  | 000: all, see usa10101 |
| `srch_yr` | Query year | 조회연도 |  |  | YYYY |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].stex_tp` | Exchange type | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | Stock code | 종목코드 |  |   |
| `result_list[].stk_nm` | Stock name | 종목명 |  |   |
| `result_list[].stk_enm` | Stock English name | 종목영문명 |  |   |
| `result_list[].m01_prft_rt` | January return rate | 1월 수익률 |  |   |
| `result_list[].m02_prft_rt` | February return rate | 2월 수익률 |  |   |
| `result_list[].m03_prft_rt` | March return rate | 3월 수익률 |  |   |
| `result_list[].m04_prft_rt` | April return rate | 4월 수익률 |  |   |
| `result_list[].m05_prft_rt` | May return rate | 5월 수익률 |  |   |
| `result_list[].m06_prft_rt` | June return rate | 6월 수익률 |  |   |
| `result_list[].m07_prft_rt` | July return rate | 7월 수익률 |  |   |
| `result_list[].m08_prft_rt` | August return rate | 8월 수익률 |  |   |
| `result_list[].m09_prft_rt` | September return rate | 9월 수익률 |  |   |
| `result_list[].m10_prft_rt` | October return rate | 10월 수익률 |  |   |
| `result_list[].m11_prft_rt` | November return rate | 11월 수익률 |  |   |
| `result_list[].m12_prft_rt` | December return rate | 12월 수익률 |  |   |

<a id="usa26412"></a>

## `usa26412` · `yearly_stock_change_by_etf_category()` — US Yearly Stock Change by ETF Category

미국주식 연도별 ETF 카테고리별 종목등락률 · `POST /api/us/stkinfo`

```python
api.us.stock_info.yearly_stock_change_by_etf_category()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `etf_cat1` | ETF category code 1 | ETF카테고리코드1 |  |  | When stk_tp (stock type) is 2, ETF major category code (used for ETFs at the major classification level), see the cate1 attribute of usa10105 |
| `etf_cat2` | ETF category code 2 | ETF카테고리코드2 |  |  | When stk_tp (stock type) is 2, ETF mid category code (used for ETFs at the mid classification level), see the cate2 attribute of usa10105 |
| `srch_yr` | Query year | 조회연도 |  |  | YYYY |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].stex_tp` | Exchange type | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | Stock code | 종목코드 |  |   |
| `result_list[].stk_nm` | Stock name | 종목명 |  |   |
| `result_list[].stk_enm` | Stock English name | 종목영문명 |  |   |
| `result_list[].m01_prft_rt` | January return rate | 1월 수익률 |  |   |
| `result_list[].m02_prft_rt` | February return rate | 2월 수익률 |  |   |
| `result_list[].m03_prft_rt` | March return rate | 3월 수익률 |  |   |
| `result_list[].m04_prft_rt` | April return rate | 4월 수익률 |  |   |
| `result_list[].m05_prft_rt` | May return rate | 5월 수익률 |  |   |
| `result_list[].m06_prft_rt` | June return rate | 6월 수익률 |  |   |
| `result_list[].m07_prft_rt` | July return rate | 7월 수익률 |  |   |
| `result_list[].m08_prft_rt` | August return rate | 8월 수익률 |  |   |
| `result_list[].m09_prft_rt` | September return rate | 9월 수익률 |  |   |
| `result_list[].m10_prft_rt` | October return rate | 10월 수익률 |  |   |
| `result_list[].m11_prft_rt` | November return rate | 11월 수익률 |  |   |
| `result_list[].m12_prft_rt` | December return rate | 12월 수익률 |  |   |

<a id="usa26413"></a>

## `usa26413` · `yearly_change_by_sector()` — US Yearly Change Rate (Sector)

미국주식 연도별 등락률(업종) · `POST /api/us/stkinfo`

```python
api.us.stock_info.yearly_change_by_sector()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `inds_cd` | Sector code | 업종코드 |  |  | 000: all, see usa10101 |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].dt` | Date | 연도 |  | 0: average, YYYY: year |
| `result_list[].m01_prft_rt` | January return rate | 1월 수익률 |  |   |
| `result_list[].m02_prft_rt` | February return rate | 2월 수익률 |  |   |
| `result_list[].m03_prft_rt` | March return rate | 3월 수익률 |  |   |
| `result_list[].m04_prft_rt` | April return rate | 4월 수익률 |  |   |
| `result_list[].m05_prft_rt` | May return rate | 5월 수익률 |  |   |
| `result_list[].m06_prft_rt` | June return rate | 6월 수익률 |  |   |
| `result_list[].m07_prft_rt` | July return rate | 7월 수익률 |  |   |
| `result_list[].m08_prft_rt` | August return rate | 8월 수익률 |  |   |
| `result_list[].m09_prft_rt` | September return rate | 9월 수익률 |  |   |
| `result_list[].m10_prft_rt` | October return rate | 10월 수익률 |  |   |
| `result_list[].m11_prft_rt` | November return rate | 11월 수익률 |  |   |
| `result_list[].m12_prft_rt` | December return rate | 12월 수익률 |  |   |

<a id="usa26414"></a>

## `usa26414` · `yearly_change_by_etf()` — US Yearly Change Rate (ETF)

미국주식 연도별 등락률(ETF) · `POST /api/us/stkinfo`

```python
api.us.stock_info.yearly_change_by_etf()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `etf_cat1` | ETF category code 1 | ETF카테고리코드1 |  |  | ETF major category code (used for ETFs at the major classification level), see the cate1 attribute of usa10105 |
| `etf_cat2` | ETF category code 2 | ETF카테고리코드2 |  |  | ETF mid category code (used for ETFs at the mid classification level), see the cate2 attribute of usa10105 |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `result_list` (list) | Result list | 결과리스트 |  |   |
| `result_list[].dt` | Date | 연도 |  | 0: average, YYYY: year |
| `result_list[].m01_prft_rt` | January return rate | 1월 수익률 |  |   |
| `result_list[].m02_prft_rt` | February return rate | 2월 수익률 |  |   |
| `result_list[].m03_prft_rt` | March return rate | 3월 수익률 |  |   |
| `result_list[].m04_prft_rt` | April return rate | 4월 수익률 |  |   |
| `result_list[].m05_prft_rt` | May return rate | 5월 수익률 |  |   |
| `result_list[].m06_prft_rt` | June return rate | 6월 수익률 |  |   |
| `result_list[].m07_prft_rt` | July return rate | 7월 수익률 |  |   |
| `result_list[].m08_prft_rt` | August return rate | 8월 수익률 |  |   |
| `result_list[].m09_prft_rt` | September return rate | 9월 수익률 |  |   |
| `result_list[].m10_prft_rt` | October return rate | 10월 수익률 |  |   |
| `result_list[].m11_prft_rt` | November return rate | 11월 수익률 |  |   |
| `result_list[].m12_prft_rt` | December return rate | 12월 수익률 |  |   |
