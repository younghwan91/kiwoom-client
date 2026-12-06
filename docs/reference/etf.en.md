---
seo_title: "Kiwoom REST API ETF TR fields — api.etf"
description: "Fields of 9 Kiwoom REST API ETF TRs (ka40001, ka40002, ka40003, ...): field ID, English/Korean name, required, length, description and a Python call."
---

<!-- Generated file — do not edit by hand. `python scripts/gen_docs.py` rebuilds it from the TR catalog (kiwoom_client.spec) and scripts/reference_en/*.json. -->

# `api.etf` — ETF

Request and response fields come from the TR catalog built from Kiwoom's official REST API spec ([source and license](https://github.com/younghwan91/kiwoom-client/blob/main/src/kiwoom_client/spec/SOURCE.md), Apache-2.0): field ID, Korean name, required, length and description. The **Name** column and the English descriptions are this project's own translation; a description still shown in Korean has no translation yet. When a meaning is unclear, the [Kiwoom REST API portal](https://openapi.kiwoom.com) is the reference (common coded values: `kiwoom_client.codes`). Pass every value as a string.

The common headers (`api-id`, `cont-yn`, `next-key`, `authorization`) are filled in by the library — for continuation use the method's `cont_yn` / `next_key` arguments or `request_all()`.

| api_id | Method | Name | Korean name |
|---|---|---|---|
| [`ka40001`](#ka40001) | `return_rate()` | ETF Return Rate | ETF수익율요청 |
| [`ka40002`](#ka40002) | `stock_info()` | ETF Stock Info | ETF종목정보요청 |
| [`ka40003`](#ka40003) | `daily_trend()` | ETF Daily Trend | ETF일별추이요청 |
| [`ka40004`](#ka40004) | `overall_market_price()` | ETF Overall Market Price | ETF전체시세요청 |
| [`ka40006`](#ka40006) | `time_segment_trend()` | ETF Time Segment Trend | ETF시간대별추이요청 |
| [`ka40007`](#ka40007) | `time_segment_execution()` | ETF Time Segment Execution | ETF시간대별체결요청 |
| [`ka40008`](#ka40008) | `daily_execution()` | ETF Daily Execution | ETF일자별체결요청 |
| [`ka40009`](#ka40009) | `time_nav()` | ETF Time NAV | ETF시간대별NAV현황 |
| [`ka40010`](#ka40010) | `time_trend()` | ETF Time Trend | ETF시간대별수급현황 |

<a id="ka40001"></a>

## `ka40001` · `return_rate()` — ETF Return Rate

ETF수익율요청 · `POST /api/dostk/etf`

```python
api.etf.return_rate(stk_cd=..., etfobjt_idex_cd=..., dt=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stk_cd` | Stock code | 종목코드 | Y | 6 |   |
| `etfobjt_idex_cd` | ETF underlying index code | ETF대상지수코드 | Y | 3 |   |
| `dt` | Date | 기간 | Y | 1 | 0: 1 week, 1: 1 month, 2: 6 months, 3: 1 year |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `etfprft_rt_lst` (list) | ETF return rate list | ETF수익율 |  |   |
| `etfprft_rt_lst[].etfprft_rt` | ETF return rate | ETF수익률 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `etfprft_rt_lst[].cntr_prft_rt` | Execution return rate | 체결수익률 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `etfprft_rt_lst[].for_netprps_qty` | Foreign net buying quantity | 외인순매수수량 | 20 |   |
| `etfprft_rt_lst[].orgn_netprps_qty` | Institutions net buying quantity | 기관순매수수량 | 20 |   |

<a id="ka40002"></a>

## `ka40002` · `stock_info()` — ETF Stock Info

ETF종목정보요청 · `POST /api/dostk/etf`

```python
api.etf.stock_info(stk_cd=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stk_cd` | Stock code | 종목코드 | Y | 6 |   |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `stk_nm` | Stock name | 종목명 | 40 |   |
| `etfobjt_idex_nm` | ETF underlying index name | ETF대상지수명 | 20 |   |
| `wonju_pric` | Underlying stock price | 원주가격 | 20 |   |
| `etftxon_type` | ETF taxation type | ETF과세유형 | 20 |   |
| `etntxon_type` | ETN taxation type | ETN과세유형 | 20 |   |

<a id="ka40003"></a>

## `ka40003` · `daily_trend()` — ETF Daily Trend

ETF일별추이요청 · `POST /api/dostk/etf`

```python
api.etf.daily_trend(stk_cd=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stk_cd` | Stock code | 종목코드 | Y | 6 |   |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `etfdaly_trnsn` (list) | ETF daily trend | ETF일별추이 |  |   |
| `etfdaly_trnsn[].cntr_dt` | Execution date | 체결일자 | 20 | YYYYMMDD |
| `etfdaly_trnsn[].cur_prc` | Current price | 현재가 | 20 | Unit: KRW, signed number |
| `etfdaly_trnsn[].pre_sig` | Change sign | 대비기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `etfdaly_trnsn[].pred_pre` | Change from previous day | 전일대비 | 20 | Unit: KRW, signed number |
| `etfdaly_trnsn[].pre_rt` | Change ratio | 대비율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `etfdaly_trnsn[].trde_qty` | Volume | 거래량 | 20 | Unit: 1 share |
| `etfdaly_trnsn[].nav` | NAV | NAV | 20 | Signed number formatted to 2 decimal places |
| `etfdaly_trnsn[].acc_trde_prica` | Cumulative trading value | 누적거래대금 | 20 | Unit: 1 share |
| `etfdaly_trnsn[].navidex_dispty_rt` | NAV/index deviation rate | NAV/지수괴리율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `etfdaly_trnsn[].navetfdispty_rt` | NAV/ETF deviation rate | NAV/ETF괴리율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `etfdaly_trnsn[].trace_eor_rt` | Tracking error rate | 추적오차율 | 20 | Provided multiplied by 100 with the decimal point removed, e.g. "2658" means 26.58. |
| `etfdaly_trnsn[].trace_cur_prc` | Tracking current price | 추적현재가 | 20 | Provided multiplied by 100 with the decimal point removed, e.g. "2658" means 26.58. |
| `etfdaly_trnsn[].trace_pred_pre` | Tracking change from previous day | 추적전일대비 | 20 | Provided multiplied by 100 with the decimal point removed, e.g. "2658" means 26.58. |
| `etfdaly_trnsn[].trace_pre_sig` | Tracking change sign | 추적대비기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |

<a id="ka40004"></a>

## `ka40004` · `overall_market_price()` — ETF Overall Market Price

ETF전체시세요청 · `POST /api/dostk/etf`

```python
api.etf.overall_market_price(txon_type=..., navpre=..., mngmcomp=..., txon_yn=..., trace_idex=..., stex_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `txon_type` | Taxation type | 과세유형 | Y | 1 | 0: all, 1: tax-exempt, 2: holding-period taxation, 3: corporate type, 4: foreign, 5: tax-exempt overseas (holding-period taxation) |
| `navpre` | NAV vs previous close | NAV대비 | Y | 1 | 0: all, 1: NAV > previous-day close price, 2: NAV < previous-day close price |
| `mngmcomp` | Asset manager | 운용사 | Y | 4 | 0000: all, 3020: KODEX (Samsung), 3027: KOSEF (Kiwoom), 3191: TIGER (Mirae Asset), 3228: KINDEX (Korea Investment), 3023: KStar (KB), 3022: ARIRANG (Hanwha), 9999: other asset managers |
| `txon_yn` | Taxation flag | 과세여부 | Y | 1 | 0: all, 1: taxable, 2: tax-exempt |
| `trace_idex` | Tracking index | 추적지수 | Y | 1 | 0: all |
| `stex_tp` | Exchange type | 거래소구분 | Y | 1 | 1: KRX, 2: NXT, 3: integrated |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `etfall_mrpr` (list) | ETF full quotes | ETF전체시세 |  |   |
| `etfall_mrpr[].stk_cd` | Stock code | 종목코드 | 20 |   |
| `etfall_mrpr[].stk_cls` | Stock classification | 종목분류 | 20 |   |
| `etfall_mrpr[].stk_nm` | Stock name | 종목명 | 40 |   |
| `etfall_mrpr[].close_pric` | Close price | 종가 | 20 | Unit: KRW, signed number |
| `etfall_mrpr[].pre_sig` | Change sign | 대비기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `etfall_mrpr[].pred_pre` | Change from previous day | 전일대비 | 20 | Unit: KRW, signed number |
| `etfall_mrpr[].pre_rt` | Change ratio | 대비율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `etfall_mrpr[].trde_qty` | Volume | 거래량 | 20 | Unit: 1 share |
| `etfall_mrpr[].nav` | NAV | NAV | 20 | Signed number formatted to 2 decimal places |
| `etfall_mrpr[].trace_eor_rt` | Tracking error rate | 추적오차율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `etfall_mrpr[].txbs` | Tax base | 과표기준 | 20 |   |
| `etfall_mrpr[].dvid_bf_base` | Pre-dividend base | 배당전기준 | 20 |   |
| `etfall_mrpr[].pred_dvida` | Previous-day dividend | 전일배당금 | 20 |   |
| `etfall_mrpr[].trace_idex_nm` | Tracking index name | 추적지수명 | 20 |   |
| `etfall_mrpr[].drng` | Multiple | 배수 | 20 |   |
| `etfall_mrpr[].trace_idex_cd` | Tracking index code | 추적지수코드 | 20 |   |
| `etfall_mrpr[].trace_idex` | Tracking index | 추적지수 | 20 |   |
| `etfall_mrpr[].trace_flu_rt` | Tracking change rate | 추적등락율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |

<a id="ka40006"></a>

## `ka40006` · `time_segment_trend()` — ETF Time Segment Trend

ETF시간대별추이요청 · `POST /api/dostk/etf`

```python
api.etf.time_segment_trend(stk_cd=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stk_cd` | Stock code | 종목코드 | Y | 6 |   |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `stk_nm` | Stock name | 종목명 | 40 |   |
| `etfobjt_idex_nm` | ETF underlying index name | ETF대상지수명 | 20 |   |
| `wonju_pric` | Underlying stock price | 원주가격 | 20 |   |
| `etftxon_type` | ETF taxation type | ETF과세유형 | 20 |   |
| `etntxon_type` | ETN taxation type | ETN과세유형 | 20 |   |
| `etftisl_trnsn` (list) | ETF trend by time | ETF시간대별추이 |  |   |
| `etftisl_trnsn[].tm` | Time | 시간 | 20 | HHmmss |
| `etftisl_trnsn[].close_pric` | Close price | 종가 | 20 | Unit: KRW, signed number |
| `etftisl_trnsn[].pre_sig` | Change sign | 대비기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `etftisl_trnsn[].pred_pre` | Change from previous day | 전일대비 | 20 | Unit: KRW, signed number |
| `etftisl_trnsn[].flu_rt` | Change rate | 등락율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `etftisl_trnsn[].trde_qty` | Volume | 거래량 | 20 | Unit: 1 share |
| `etftisl_trnsn[].nav` | NAV | NAV | 20 | Signed number formatted to 2 decimal places |
| `etftisl_trnsn[].trde_prica` | Trading value | 거래대금 | 20 | Unit: KRW 1 million |
| `etftisl_trnsn[].navidex` | NAV index | NAV지수 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `etftisl_trnsn[].navetf` | Tracking deviation | 괴리율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `etftisl_trnsn[].trace` | Tracking error rate | 추적오차율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `etftisl_trnsn[].trace_idex` | Tracking index | 추적지수 | 20 | Provided multiplied by 100 with the decimal point removed, e.g. "2658" means 26.58. |
| `etftisl_trnsn[].trace_idex_pred_pre` | Tracking index change from previous day | 추적지수전일대비 | 20 | Provided multiplied by 100 with the decimal point removed, e.g. "2658" means 26.58. |
| `etftisl_trnsn[].trace_idex_pred_pre_sig` | Tracking index change sign | 추적지수전일대비기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |

<a id="ka40007"></a>

## `ka40007` · `time_segment_execution()` — ETF Time Segment Execution

ETF시간대별체결요청 · `POST /api/dostk/etf`

```python
api.etf.time_segment_execution(stk_cd=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stk_cd` | Stock code | 종목코드 | Y | 6 |   |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `stk_cls` | Stock classification | 종목분류 | 20 |   |
| `stk_nm` | Stock name | 종목명 | 40 |   |
| `etfobjt_idex_nm` | ETF underlying index name | ETF대상지수명 | 20 |   |
| `etfobjt_idex_cd` | ETF underlying index code | ETF대상지수코드 | 20 |   |
| `objt_idex_pre_rt` | Change ratio vs underlying index | 대상지수대비율 | 20 | Number formatted to 2 decimal places |
| `wonju_pric` | Underlying stock price | 원주가격 | 20 |   |
| `etftisl_cntr_array` (list) | ETF execution by time array | ETF시간대별체결배열 |  |   |
| `etftisl_cntr_array[].cntr_tm` | Execution time | 체결시간 | 20 | HHmmss |
| `etftisl_cntr_array[].cur_prc` | Current price | 현재가 | 20 | Unit: KRW, signed number |
| `etftisl_cntr_array[].pre_sig` | Change sign | 대비기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `etftisl_cntr_array[].pred_pre` | Change from previous day | 전일대비 | 20 | Unit: KRW, signed number |
| `etftisl_cntr_array[].trde_qty` | Volume | 거래량 | 20 | Unit: 1 share, signed number |
| `etftisl_cntr_array[].stex_tp` | Exchange type | 거래소구분 | 20 | KRX , NXT , integrated |

<a id="ka40008"></a>

## `ka40008` · `daily_execution()` — ETF Daily Execution

ETF일자별체결요청 · `POST /api/dostk/etf`

```python
api.etf.daily_execution(stk_cd=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stk_cd` | Stock code | 종목코드 | Y | 6 |   |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `cntr_tm` | Execution time | 체결시간 | 20 | HHmmss |
| `cur_prc` | Current price | 현재가 | 20 | Unit: KRW, signed number |
| `pre_sig` | Change sign | 대비기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `pred_pre` | Change from previous day | 전일대비 | 20 | Unit: KRW, signed number |
| `trde_qty` | Volume | 거래량 | 20 | Unit: 1 share, signed number |
| `etfnetprps_qty_array` (list) | ETF net buying quantity array | ETF순매수수량배열 |  |   |
| `etfnetprps_qty_array[].dt` | Date | 일자 | 20 | YYYYMMDD |
| `etfnetprps_qty_array[].cur_prc_n` | Current price n | 현재가n | 20 | Unit: KRW, signed number |
| `etfnetprps_qty_array[].pre_sig_n` | Change sign n | 대비기호n | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `etfnetprps_qty_array[].pred_pre_n` | Change from previous day n | 전일대비n | 20 | Unit: KRW, signed number |
| `etfnetprps_qty_array[].acc_trde_qty` | Cumulative volume | 누적거래량 | 20 | Unit: 1 share |
| `etfnetprps_qty_array[].for_netprps_qty` | Foreign net buying quantity | 외인순매수수량 | 20 | Unit: 1 share, signed number |
| `etfnetprps_qty_array[].orgn_netprps_qty` | Institutions net buying quantity | 기관순매수수량 | 20 | Unit: 1 share, signed number |

<a id="ka40009"></a>

## `ka40009` · `time_nav()` — ETF Time NAV

ETF시간대별NAV현황 · `POST /api/dostk/etf`

```python
api.etf.time_nav(stk_cd=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stk_cd` | Stock code | 종목코드 | Y | 6 |   |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `etfnavarray` (list) | ETF NAV array | ETFNAV배열 |  |   |
| `etfnavarray[].nav` | NAV | NAV | 20 |   |
| `etfnavarray[].navpred_pre` | NAV change from previous day | NAV전일대비 | 20 |   |
| `etfnavarray[].navflu_rt` | NAV change rate | NAV등락율 | 20 |   |
| `etfnavarray[].trace_eor_rt` | Tracking error rate | 추적오차율 | 20 |   |
| `etfnavarray[].dispty_rt` | Disparity rate | 괴리율 | 20 |   |
| `etfnavarray[].stkcnt` | Number of shares | 주식수 | 20 |   |
| `etfnavarray[].base_pric` | Base price | 기준가 | 20 |   |
| `etfnavarray[].for_rmnd_qty` | Foreign holding quantity | 외인보유수량 | 20 |   |
| `etfnavarray[].repl_pric` | Substitute price | 대용가 | 20 |   |
| `etfnavarray[].conv_pric` | Converted price | 환산가격 | 20 |   |
| `etfnavarray[].drstk` | DR per share | DR/주 | 20 |   |
| `etfnavarray[].wonju_pric` | Underlying stock price | 원주가격 | 20 |   |

<a id="ka40010"></a>

## `ka40010` · `time_trend()` — ETF Time Trend

ETF시간대별수급현황 · `POST /api/dostk/etf`

```python
api.etf.time_trend(stk_cd=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stk_cd` | Stock code | 종목코드 | Y | 6 |   |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `etftisl_trnsn` (list) | ETF trend by time | ETF시간대별추이 |  |   |
| `etftisl_trnsn[].cur_prc` | Current price | 현재가 | 20 | Unit: KRW, signed number |
| `etftisl_trnsn[].pre_sig` | Change sign | 대비기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `etftisl_trnsn[].pred_pre` | Change from previous day | 전일대비 | 20 | Unit: KRW, signed number |
| `etftisl_trnsn[].trde_qty` | Volume | 거래량 | 20 | Unit: 1 share |
| `etftisl_trnsn[].for_netprps` | Foreign net buying | 외인순매수 | 20 | Unit: 1 share, signed number |
