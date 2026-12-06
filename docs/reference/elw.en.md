---
seo_title: "Kiwoom REST API ELW TR fields — api.elw"
description: "Fields of 11 Kiwoom REST API ELW TRs (ka10048, ka10050, ka30001, ...): field ID, English/Korean name, required, length, description and a Python call."
---

<!-- Generated file — do not edit by hand. `python scripts/gen_docs.py` rebuilds it from the TR catalog (kiwoom_client.spec) and scripts/reference_en/*.json. -->

# `api.elw` — ELW

Request and response fields come from the TR catalog built from Kiwoom's official REST API spec ([source and license](https://github.com/younghwan91/kiwoom-client/blob/main/src/kiwoom_client/spec/SOURCE.md), Apache-2.0): field ID, Korean name, required, length and description. The **Name** column and the English descriptions are this project's own translation; a description still shown in Korean has no translation yet. When a meaning is unclear, the [Kiwoom REST API portal](https://openapi.kiwoom.com) is the reference (common coded values: `kiwoom_client.codes`). Pass every value as a string.

The common headers (`api-id`, `cont-yn`, `next-key`, `authorization`) are filled in by the library — for continuation use the method's `cont_yn` / `next_key` arguments or `request_all()`.

| api_id | Method | Name | Korean name |
|---|---|---|---|
| [`ka10048`](#ka10048) | `daily_sensitivity_indicator()` | ELW Daily Sensitivity Indicator | ELW일별민감도지표요청 |
| [`ka10050`](#ka10050) | `sensitivity_indicator()` | ELW Sensitivity Indicator | ELW민감도지표요청 |
| [`ka30001`](#ka30001) | `price_spike()` | ELW Price Spike | ELW가격급등락요청 |
| [`ka30002`](#ka30002) | `top_net_buying_by_broker()` | ELW Top Net Buying by Broker | 거래원별ELW순매매상위요청 |
| [`ka30003`](#ka30003) | `lp_daily_holding_trend()` | ELW LP Daily Holding Trend | ELWLP보유일별추이요청 |
| [`ka30004`](#ka30004) | `premium_rate()` | ELW Premium Rate | ELW괴리율요청 |
| [`ka30005`](#ka30005) | `condition_search()` | ELW Condition Search | ELW조건검색요청 |
| [`ka30009`](#ka30009) | `change_rate_ranking()` | ELW Change Rate Ranking | ELW등락율순위요청 |
| [`ka30010`](#ka30010) | `order_volume_ranking()` | ELW Order Volume Ranking | ELW잔량순위요청 |
| [`ka30011`](#ka30011) | `proximity_rate()` | ELW Proximity Rate | ELW근접율요청 |
| [`ka30012`](#ka30012) | `detailed_stock_info()` | ELW Detailed Stock Info | ELW종목상세정보요청 |

<a id="ka10048"></a>

## `ka10048` · `daily_sensitivity_indicator()` — ELW Daily Sensitivity Indicator

ELW일별민감도지표요청 · `POST /api/dostk/elw`

```python
api.elw.daily_sensitivity_indicator(stk_cd=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stk_cd` | Stock code | 종목코드 | Y | 6 |   |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `elwdaly_snst_ix` (list) | ELW daily sensitivity indicators | ELW일별민감도지표 |  |   |
| `elwdaly_snst_ix[].dt` | Date | 일자 | 20 |   |
| `elwdaly_snst_ix[].iv` | IV | IV | 20 | Provided multiplied by 100 with the decimal point removed, e.g. "2658" means 26.58. |
| `elwdaly_snst_ix[].delta` | Delta | 델타 | 20 | Provided with the decimal point removed, e.g. "590470" means 0.590470. |
| `elwdaly_snst_ix[].gam` | Gamma | 감마 | 20 | Provided with the decimal point removed, e.g. "167" means 0.000167. |
| `elwdaly_snst_ix[].theta` | Theta | 쎄타 | 20 | Provided with the decimal point removed, e.g. "-991554" means -0.991554. |
| `elwdaly_snst_ix[].vega` | Vega | 베가 | 20 | Provided with the decimal point removed, e.g. "-991554" means -0.991554. |
| `elwdaly_snst_ix[].law` | Rho | 로 | 20 | Provided with the decimal point removed, e.g. "76850" means 0.076850. |
| `elwdaly_snst_ix[].lp` | LP | LP | 20 | Provided multiplied by 100 with the decimal point removed, e.g. "6197" means 61.87. |

<a id="ka10050"></a>

## `ka10050` · `sensitivity_indicator()` — ELW Sensitivity Indicator

ELW민감도지표요청 · `POST /api/dostk/elw`

```python
api.elw.sensitivity_indicator(stk_cd=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stk_cd` | Stock code | 종목코드 | Y | 6 |   |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `elwsnst_ix_array` (list) | ELW sensitivity indicator array | ELW민감도지표배열 |  |   |
| `elwsnst_ix_array[].cntr_tm` | Execution time | 체결시간 | 20 | HHmmss |
| `elwsnst_ix_array[].cur_prc` | Current price | 현재가 | 20 | Unit: KRW |
| `elwsnst_ix_array[].elwtheory_pric` | ELW theoretical price | ELW이론가 | 20 | Provided multiplied by 100 with the decimal point removed, e.g. "2658" means 26.58. |
| `elwsnst_ix_array[].iv` | IV | IV | 20 | Provided multiplied by 100 with the decimal point removed, e.g. "2658" means 26.58. |
| `elwsnst_ix_array[].delta` | Delta | 델타 | 20 | Provided with the decimal point removed, e.g. "590470" means 0.590470. |
| `elwsnst_ix_array[].gam` | Gamma | 감마 | 20 | Provided with the decimal point removed, e.g. "163" means 0.000163. |
| `elwsnst_ix_array[].theta` | Theta | 쎄타 | 20 | Provided with the decimal point removed, e.g. "-1057402" means -1.057402. |
| `elwsnst_ix_array[].vega` | Vega | 베가 | 20 | Provided with the decimal point removed, e.g. "290965" means 0.290965. |
| `elwsnst_ix_array[].law` | Rho | 로 | 20 | Provided with the decimal point removed, e.g. "73629" means 0.073629. |
| `elwsnst_ix_array[].lp` | LP | LP | 20 | Provided multiplied by 100 with the decimal point removed, e.g. "2658" means 26.58. |

<a id="ka30001"></a>

## `ka30001` · `price_spike()` — ELW Price Spike

ELW가격급등락요청 · `POST /api/dostk/elw`

```python
api.elw.price_spike(flu_tp=..., tm_tp=..., tm=..., trde_qty_tp=..., isscomp_cd=..., bsis_aset_cd=..., rght_tp=..., lpcd=..., trde_end_elwskip=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `flu_tp` | Change type | 등락구분 | Y | 1 | 1: surge, 2: plunge |
| `tm_tp` | Time type | 시간구분 | Y | 1 | 1: minutes ago, 2: days ago |
| `tm` | Time | 시간 | Y | 2 | Enter minutes or days (e.g. 1, 3, 5) |
| `trde_qty_tp` | Volume type | 거래량구분 | Y | 4 | 0: all, 10: 10,000 shares or more, 50: 50,000 shares or more, 100: 100,000 shares or more, 300: 300,000 shares or more, 500: 500,000 shares or more, 1000: 1,000,000 shares or more |
| `isscomp_cd` | Issuer code | 발행사코드 | Y | 12 | All:000000000000, Korea Investment & Securities:3, Mirae Daewoo:5, Shinyoung:6, NK Investment & Securities:12, KB Securities:17 |
| `bsis_aset_cd` | Underlying asset code | 기초자산코드 | Y | 12 | All:000000000000, KOSPI200:201, KOSDAQ150:150, Samsung Electronics:005930, KT:030200.. |
| `rght_tp` | Right type | 권리구분 | Y | 3 | 000: all, 001: call, 002: put, 003: DC, 004: DP, 005: EX, 006: early-termination call, 007: early-termination put |
| `lpcd` | LP code | LP코드 | Y | 12 | All:000000000000, Korea Investment & Securities:3, Mirae Daewoo:5, Shinyoung:6, NK Investment & Securities:12, KB Securities:17 |
| `trde_end_elwskip` | Exclude ELWs ending trading | 거래종료ELW제외 | Y | 1 | 0: include, 1: exclude |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `base_pric_tm` | Base price time | 기준가시간 | 20 |   |
| `elwpric_jmpflu` (list) | ELW price surge/plunge | ELW가격급등락 |  |   |
| `elwpric_jmpflu[].stk_cd` | Stock code | 종목코드 | 20 |   |
| `elwpric_jmpflu[].rank` | Rank | 순위 | 20 |   |
| `elwpric_jmpflu[].stk_nm` | Stock name | 종목명 | 40 |   |
| `elwpric_jmpflu[].pre_sig` | Change sign | 대비기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `elwpric_jmpflu[].pred_pre` | Change from previous day | 전일대비 | 20 | Unit: KRW, signed number |
| `elwpric_jmpflu[].trde_end_elwbase_pric` | ELW base price at trading end | 거래종료ELW기준가 | 20 | Unit: KRW |
| `elwpric_jmpflu[].cur_prc` | Current price | 현재가 | 20 | Unit: KRW, signed number |
| `elwpric_jmpflu[].base_pre` | Change vs base | 기준대비 | 20 | Unit: KRW |
| `elwpric_jmpflu[].trde_qty` | Volume | 거래량 | 20 | Unit: 1 share |
| `elwpric_jmpflu[].jmp_rt` | Surge rate | 급등율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |

<a id="ka30002"></a>

## `ka30002` · `top_net_buying_by_broker()` — ELW Top Net Buying by Broker

거래원별ELW순매매상위요청 · `POST /api/dostk/elw`

```python
api.elw.top_net_buying_by_broker(isscomp_cd=..., trde_qty_tp=..., trde_tp=..., dt=..., trde_end_elwskip=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `isscomp_cd` | Issuer code | 발행사코드 | Y | 3 | 3 digits, see screen 0273 in Yeongwoongmun 4 (Kyobo: 001, Shinhan Investment: 002, Korea Investment & Securities: 003, Daishin: 004, Mirae Daewoo: 005, ,,,) |
| `trde_qty_tp` | Volume type | 거래량구분 | Y | 4 | 0: all, 5: 5,000 shares, 10: 10,000 shares, 50: 50,000 shares, 100: 100,000 shares, 500: 500,000 shares, 1000: 1,000,000 shares |
| `trde_tp` | Trade type | 매매구분 | Y | 1 | 1: net buying, 2: net selling |
| `dt` | Date | 기간 | Y | 2 | 1: previous day, 5: 5 days, 10: 10 days, 40: 40 days, 60: 60 days |
| `trde_end_elwskip` | Exclude ELWs ending trading | 거래종료ELW제외 | Y | 1 | 0: include, 1: exclude |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `trde_ori_elwnettrde_upper` (list) | Top ELW net trading by broker | 거래원별ELW순매매상위 |  |   |
| `trde_ori_elwnettrde_upper[].stk_cd` | Stock code | 종목코드 | 20 |   |
| `trde_ori_elwnettrde_upper[].stk_nm` | Stock name | 종목명 | 40 |   |
| `trde_ori_elwnettrde_upper[].stkpc_flu` | Stock price change | 주가등락 | 20 | Signed number |
| `trde_ori_elwnettrde_upper[].flu_rt` | Change rate | 등락율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `trde_ori_elwnettrde_upper[].trde_qty` | Volume | 거래량 | 20 | Unit: 1 share |
| `trde_ori_elwnettrde_upper[].netprps` | Net buying | 순매수 | 20 | Unit: 1 share, signed number |
| `trde_ori_elwnettrde_upper[].buy_trde_qty` | Buy volume | 매수거래량 | 20 | Unit: 1 share |
| `trde_ori_elwnettrde_upper[].sel_trde_qty` | Sell volume | 매도거래량 | 20 | Unit: 1 share |

<a id="ka30003"></a>

## `ka30003` · `lp_daily_holding_trend()` — ELW LP Daily Holding Trend

ELWLP보유일별추이요청 · `POST /api/dostk/elw`

```python
api.elw.lp_daily_holding_trend(bsis_aset_cd=..., base_dt=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `bsis_aset_cd` | Underlying asset code | 기초자산코드 | Y | 12 |   |
| `base_dt` | Base date | 기준일자 | Y | 8 | YYYYMMDD |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `elwlpposs_daly_trnsn` (list) | ELW LP holdings daily trend | ELWLP보유일별추이 |  |   |
| `elwlpposs_daly_trnsn[].dt` | Date | 일자 | 20 | YYYYMMDD |
| `elwlpposs_daly_trnsn[].cur_prc` | Current price | 현재가 | 20 | Unit: KRW, signed number |
| `elwlpposs_daly_trnsn[].pre_tp` | Change type | 대비구분 | 20 |   |
| `elwlpposs_daly_trnsn[].pred_pre` | Change from previous day | 전일대비 | 20 | Unit: KRW, signed number |
| `elwlpposs_daly_trnsn[].flu_rt` | Change rate | 등락율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `elwlpposs_daly_trnsn[].trde_qty` | Volume | 거래량 | 20 | Unit: 1 share |
| `elwlpposs_daly_trnsn[].trde_prica` | Trading value | 거래대금 | 20 | Unit: KRW 1 million |
| `elwlpposs_daly_trnsn[].chg_qty` | Changed quantity | 변동수량 | 20 | Unit: 1 share |
| `elwlpposs_daly_trnsn[].lprmnd_qty` | LP holding quantity | LP보유수량 | 20 | Unit: 1 share |
| `elwlpposs_daly_trnsn[].wght` | Weight | 비중 | 20 | Unit: %, signed percentage formatted to 2 decimal places |

<a id="ka30004"></a>

## `ka30004` · `premium_rate()` — ELW Premium Rate

ELW괴리율요청 · `POST /api/dostk/elw`

```python
api.elw.premium_rate(isscomp_cd=..., bsis_aset_cd=..., rght_tp=..., lpcd=..., trde_end_elwskip=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `isscomp_cd` | Issuer code | 발행사코드 | Y | 12 | All:000000000000, Korea Investment & Securities:3, Mirae Daewoo:5, Shinyoung:6, NK Investment & Securities:12, KB Securities:17 |
| `bsis_aset_cd` | Underlying asset code | 기초자산코드 | Y | 12 | All:000000000000, KOSPI200:201, KOSDAQ150:150, Samsung Electronics:005930, KT:030200.. |
| `rght_tp` | Right type | 권리구분 | Y | 3 | 000: all, 001: call, 002: put, 003: DC, 004: DP, 005: EX, 006: early-termination call, 007: early-termination put |
| `lpcd` | LP code | LP코드 | Y | 12 | All:000000000000, Korea Investment & Securities:3, Mirae Daewoo:5, Shinyoung:6, NK Investment & Securities:12, KB Securities:17 |
| `trde_end_elwskip` | Exclude ELWs ending trading | 거래종료ELW제외 | Y | 1 | 1: exclude trading-ended ELW, 0: include trading-ended ELW |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `elwdispty_rt` (list) | ELW disparity rate | ELW괴리율 |  |   |
| `elwdispty_rt[].stk_cd` | Stock code | 종목코드 | 20 |   |
| `elwdispty_rt[].isscomp_nm` | Issuer name | 발행사명 | 20 |   |
| `elwdispty_rt[].sqnc` | Round | 회차 | 20 |   |
| `elwdispty_rt[].base_aset_nm` | Underlying asset name | 기초자산명 | 20 |   |
| `elwdispty_rt[].rght_tp` | Right type | 권리구분 | 20 |   |
| `elwdispty_rt[].dispty_rt` | Disparity rate | 괴리율 | 20 | Provided multiplied by 100 with the decimal point removed, e.g. "2658" means 26.58. |
| `elwdispty_rt[].basis` | Basis | 베이시스 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `elwdispty_rt[].srvive_dys` | Remaining days | 잔존일수 | 20 |   |
| `elwdispty_rt[].theory_pric` | Theoretical price | 이론가 | 20 | Provided multiplied by 100 with the decimal point removed, e.g. "2658" means 26.58. |
| `elwdispty_rt[].cur_prc` | Current price | 현재가 | 20 | Unit: KRW, signed number |
| `elwdispty_rt[].pre_tp` | Change type | 대비구분 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `elwdispty_rt[].pred_pre` | Change from previous day | 전일대비 | 20 | Unit: KRW, signed number |
| `elwdispty_rt[].flu_rt` | Change rate | 등락율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `elwdispty_rt[].trde_qty` | Volume | 거래량 | 20 | Unit: 1 share |
| `elwdispty_rt[].stk_nm` | Stock name | 종목명 | 40 |   |

<a id="ka30005"></a>

## `ka30005` · `condition_search()` — ELW Condition Search

ELW조건검색요청 · `POST /api/dostk/elw`

```python
api.elw.condition_search(isscomp_cd=..., bsis_aset_cd=..., rght_tp=..., lpcd=..., sort_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `isscomp_cd` | Issuer code | 발행사코드 | Y | 12 | Enter 12 digits (all: 000000000000, Korea Investment & Securities: 000,,,3, Mirae Daewoo: 000,,,5, Shinyoung: 000,,,6, NK Investment & Securities: 000,,,12, KB Securities: 000,,,17) |
| `bsis_aset_cd` | Underlying asset code | 기초자산코드 | Y | 12 | Enter 12 digits only for all (All:000000000000, KOSPI200:201, KOSDAQ150:150, Samsung Electronics:005930, KT:030200,,) |
| `rght_tp` | Right type | 권리구분 | Y | 1 | 0: all, 1: call, 2: put, 3: DC, 4: DP, 5: EX, 6: early-termination call, 7: early-termination put |
| `lpcd` | LP code | LP코드 | Y | 12 | Enter 12 digits only for all (All:000000000000, Korea Investment & Securities:003, Mirae Daewoo:005, Shinyoung:006, NK Investment & Securities:012, KB Securities:017) |
| `sort_tp` | Sort type | 정렬구분 | Y | 1 | 0: no sort, 1: by rise rate, 2: by rise amount, 3: by fall rate, 4: by fall amount, 5: by volume, 6: by trading value, 7: by days remaining |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `elwcnd_qry` (list) | ELW condition search | ELW조건검색 |  |   |
| `elwcnd_qry[].stk_cd` | Stock code | 종목코드 | 20 |   |
| `elwcnd_qry[].isscomp_nm` | Issuer name | 발행사명 | 20 |   |
| `elwcnd_qry[].sqnc` | Round | 회차 | 20 |   |
| `elwcnd_qry[].base_aset_nm` | Underlying asset name | 기초자산명 | 20 |   |
| `elwcnd_qry[].rght_tp` | Right type | 권리구분 | 20 |   |
| `elwcnd_qry[].expr_dt` | Expiry date | 만기일 | 20 | YYYYMMDD |
| `elwcnd_qry[].cur_prc` | Current price | 현재가 | 20 | Unit: KRW, signed number |
| `elwcnd_qry[].pre_tp` | Change type | 대비구분 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `elwcnd_qry[].pred_pre` | Change from previous day | 전일대비 | 20 | Unit: KRW, signed number |
| `elwcnd_qry[].flu_rt` | Change rate | 등락율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `elwcnd_qry[].trde_qty` | Volume | 거래량 | 20 | Unit: 1 share |
| `elwcnd_qry[].trde_qty_pre` | Volume change | 거래량대비 | 20 | Unit: 1 share, signed number |
| `elwcnd_qry[].trde_prica` | Trading value | 거래대금 | 20 | Unit: KRW 1 million |
| `elwcnd_qry[].pred_trde_qty` | Previous-day volume | 전일거래량 | 20 | Unit: 1 share |
| `elwcnd_qry[].sel_bid` | Ask price | 매도호가 | 20 | Unit: KRW, signed number |
| `elwcnd_qry[].buy_bid` | Bid price | 매수호가 | 20 | Unit: KRW, signed number |
| `elwcnd_qry[].prty` | Parity | 패리티 | 20 | Number formatted to 2 decimal places |
| `elwcnd_qry[].gear_rt` | Gearing ratio | 기어링비율 | 20 | Unit: %, percentage formatted to 2 decimal places |
| `elwcnd_qry[].pl_qutr_rt` | Break-even rate | 손익분기율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `elwcnd_qry[].cfp` | Capital support point | 자본지지점 | 20 |   |
| `elwcnd_qry[].theory_pric` | Theoretical price | 이론가 | 20 |   |
| `elwcnd_qry[].innr_vltl` | Implied volatility | 내재변동성 | 20 |   |
| `elwcnd_qry[].delta` | Delta | 델타 | 20 |   |
| `elwcnd_qry[].lvrg` | Leverage | 레버리지 | 20 |   |
| `elwcnd_qry[].exec_pric` | Exercise price | 행사가격 | 20 | Unit: KRW |
| `elwcnd_qry[].cnvt_rt` | Conversion ratio | 전환비율 | 20 | Number formatted to 4 decimal places |
| `elwcnd_qry[].lpposs_rt` | LP holding ratio | LP보유비율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `elwcnd_qry[].pl_qutr_pt` | Break-even point | 손익분기점 | 20 |   |
| `elwcnd_qry[].fin_trde_dt` | Last trading date | 최종거래일 | 20 | YYYYMMDD |
| `elwcnd_qry[].flo_dt` | Listing date | 상장일 | 20 | YYYYMMDD |
| `elwcnd_qry[].lpinitlast_suply_dt` | LP first/last supply date | LP초종공급일 | 20 | YYYYMMDD |
| `elwcnd_qry[].stk_nm` | Stock name | 종목명 | 40 |   |
| `elwcnd_qry[].srvive_dys` | Remaining days | 잔존일수 | 20 |   |
| `elwcnd_qry[].dispty_rt` | Disparity rate | 괴리율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `elwcnd_qry[].lpmmcm_nm` | LP member firm name | LP회원사명 | 20 |   |
| `elwcnd_qry[].lpmmcm_nm_1` | LP member firm name 1 | LP회원사명1 | 20 |   |
| `elwcnd_qry[].lpmmcm_nm_2` | LP member firm name 2 | LP회원사명2 | 20 |   |
| `elwcnd_qry[].xraymont_cntr_qty_arng_trde_tp` | X-ray instant executed quantity liquidation trade type | Xray순간체결량정리매매구분 | 20 |   |
| `elwcnd_qry[].xraymont_cntr_qty_profa_100tp` | X-ray instant executed quantity 100% margin type | Xray순간체결량증거금100구분 | 20 |   |

<a id="ka30009"></a>

## `ka30009` · `change_rate_ranking()` — ELW Change Rate Ranking

ELW등락율순위요청 · `POST /api/dostk/elw`

```python
api.elw.change_rate_ranking(sort_tp=..., rght_tp=..., trde_end_skip=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `sort_tp` | Sort type | 정렬구분 | Y | 1 | 1: rise rate, 2: rise amount, 3: fall rate, 4: fall amount |
| `rght_tp` | Right type | 권리구분 | Y | 3 | 000: all, 001: call, 002: put, 003: DC, 004: DP, 006: early-termination call, 007: early-termination put |
| `trde_end_skip` | Exclude stocks ending trading | 거래종료제외 | Y | 1 | 1: exclude trading ended, 0: include trading ended |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `elwflu_rt_rank` (list) | ELW change rate ranking | ELW등락율순위 |  |   |
| `elwflu_rt_rank[].rank` | Rank | 순위 | 20 |   |
| `elwflu_rt_rank[].stk_cd` | Stock code | 종목코드 | 20 |   |
| `elwflu_rt_rank[].stk_nm` | Stock name | 종목명 | 40 |   |
| `elwflu_rt_rank[].cur_prc` | Current price | 현재가 | 20 | Unit: KRW, signed number |
| `elwflu_rt_rank[].pre_sig` | Change sign | 대비기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `elwflu_rt_rank[].pred_pre` | Change from previous day | 전일대비 | 20 | Unit: KRW, signed number |
| `elwflu_rt_rank[].flu_rt` | Change rate | 등락률 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `elwflu_rt_rank[].sel_req` | Sell remaining quantity | 매도잔량 | 20 | Unit: 1 share |
| `elwflu_rt_rank[].buy_req` | Bid remaining quantity | 매수잔량 | 20 | Unit: 1 share |
| `elwflu_rt_rank[].trde_qty` | Volume | 거래량 | 20 | Unit: 1 share |
| `elwflu_rt_rank[].trde_prica` | Trading value | 거래대금 | 20 | Unit: KRW 1 million |

<a id="ka30010"></a>

## `ka30010` · `order_volume_ranking()` — ELW Order Volume Ranking

ELW잔량순위요청 · `POST /api/dostk/elw`

```python
api.elw.order_volume_ranking(sort_tp=..., rght_tp=..., trde_end_skip=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `sort_tp` | Sort type | 정렬구분 | Y | 1 | 1: top net buy remaining quantity, 2: top net sell remaining quantity |
| `rght_tp` | Right type | 권리구분 | Y | 3 | 000: all, 001: call, 002: put, 003: DC, 004: DP, 006: early-termination call, 007: early-termination put |
| `trde_end_skip` | Exclude stocks ending trading | 거래종료제외 | Y | 1 | 1: exclude trading ended, 0: include trading ended |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `elwreq_rank` (list) | ELW remaining quantity ranking | ELW잔량순위 |  |   |
| `elwreq_rank[].stk_cd` | Stock code | 종목코드 | 20 |   |
| `elwreq_rank[].rank` | Rank | 순위 | 20 |   |
| `elwreq_rank[].stk_nm` | Stock name | 종목명 | 40 |   |
| `elwreq_rank[].cur_prc` | Current price | 현재가 | 20 | Unit: KRW, signed number |
| `elwreq_rank[].pre_sig` | Change sign | 대비기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `elwreq_rank[].pred_pre` | Change from previous day | 전일대비 | 20 | Unit: KRW, signed number |
| `elwreq_rank[].flu_rt` | Change rate | 등락률 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `elwreq_rank[].trde_qty` | Volume | 거래량 | 20 | Unit: 1 share |
| `elwreq_rank[].sel_req` | Sell remaining quantity | 매도잔량 | 20 | Unit: 1 share |
| `elwreq_rank[].buy_req` | Bid remaining quantity | 매수잔량 | 20 | Unit: 1 share |
| `elwreq_rank[].netprps_req` | Net buying remaining quantity | 순매수잔량 | 20 | Unit: 1 share |
| `elwreq_rank[].trde_prica` | Trading value | 거래대금 | 20 | Unit: KRW 1 million |

<a id="ka30011"></a>

## `ka30011` · `proximity_rate()` — ELW Proximity Rate

ELW근접율요청 · `POST /api/dostk/elw`

```python
api.elw.proximity_rate(stk_cd=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stk_cd` | Stock code | 종목코드 | Y | 6 |   |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `elwalacc_rt` (list) | ELW proximity rate | ELW근접율 |  |   |
| `elwalacc_rt[].stk_cd` | Stock code | 종목코드 | 20 |   |
| `elwalacc_rt[].stk_nm` | Stock name | 종목명 | 40 |   |
| `elwalacc_rt[].cur_prc` | Current price | 현재가 | 20 | Unit: KRW, signed number |
| `elwalacc_rt[].pre_sig` | Change sign | 대비기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `elwalacc_rt[].pred_pre` | Change from previous day | 전일대비 | 20 | Unit: KRW, signed number |
| `elwalacc_rt[].flu_rt` | Change rate | 등락율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `elwalacc_rt[].acc_trde_qty` | Cumulative volume | 누적거래량 | 20 | Unit: 1 share |
| `elwalacc_rt[].alacc_rt` | Proximity rate | 근접율 | 20 | Unit: %, percentage formatted to 2 decimal places |

<a id="ka30012"></a>

## `ka30012` · `detailed_stock_info()` — ELW Detailed Stock Info

ELW종목상세정보요청 · `POST /api/dostk/elw`

```python
api.elw.detailed_stock_info(stk_cd=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stk_cd` | Stock code | 종목코드 | Y | 6 |   |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `aset_cd` | Asset code | 자산코드 | 20 |   |
| `cur_prc` | Current price | 현재가 | 20 | Unit: KRW, signed number |
| `pred_pre_sig` | Change sign (vs previous day) | 전일대비기호 | 20 | 1: upper limit, 2: rise, 3: unchanged, 4: lower limit, 5: fall |
| `pred_pre` | Change from previous day | 전일대비 | 20 | Unit: KRW, signed number |
| `flu_rt` | Change rate | 등락율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `lpmmcm_nm` | LP member firm name | LP회원사명 | 20 |   |
| `lpmmcm_nm_1` | LP member firm name 1 | LP회원사명1 | 20 |   |
| `lpmmcm_nm_2` | LP member firm name 2 | LP회원사명2 | 20 |   |
| `elwrght_cntn` | ELW rights details | ELW권리내용 | 20 |   |
| `elwexpr_evlt_pric` | ELW expiry valuation price | ELW만기평가가격 | 20 |   |
| `elwtheory_pric` | ELW theoretical price | ELW이론가 | 20 | Provided multiplied by 100 with the decimal point removed, e.g. "4234322" means 42,344.22. |
| `dispty_rt` | Disparity rate | 괴리율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `elwinnr_vltl` | ELW implied volatility | ELW내재변동성 | 20 |   |
| `exp_rght_pric` | Expected ex-rights price | 예상권리가 | 20 |   |
| `elwpl_qutr_rt` | ELW break-even rate | ELW손익분기율 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `elwexec_pric` | ELW exercise price | ELW행사가 | 20 |   |
| `elwcnvt_rt` | ELW conversion ratio | ELW전환비율 | 20 | Number formatted to 4 decimal places |
| `elwcmpn_rt` | ELW compensation rate | ELW보상율 | 20 | Unit: %, percentage formatted to 2 decimal places |
| `elwpric_rising_part_rt` | ELW price participation rate | ELW가격상승참여율 | 20 | Unit: %, percentage formatted to 2 decimal places |
| `elwrght_type` | ELW rights type | ELW권리유형 | 20 |   |
| `elwsrvive_dys` | ELW days to expiry | ELW잔존일수 | 20 |   |
| `stkcnt` | Number of shares | 상장주식수 | 20 | Unit: KRW 1,000 |
| `elwlpord_pos` | ELW LP orderable | ELWLP주문가능 | 20 |   |
| `lpposs_rt` | LP holding ratio | LP보유비율 | 20 | Unit: %, percentage formatted to 2 decimal places |
| `lprmnd_qty` | LP holding quantity | LP보유수량 | 20 | Unit: 1 share |
| `elwspread` | ELW spread | ELW스프레드 | 20 | Number formatted to 2 decimal places |
| `elwprty` | ELW parity | ELW패리티 | 20 | Number formatted to 2 decimal places |
| `elwgear` | ELW gearing | ELW기어링 | 20 | Number formatted to 2 decimal places |
| `elwflo_dt` | ELW listing date | ELW상장일 | 20 | YYYYMMDD |
| `elwfin_trde_dt` | ELW last trading date | ELW최종거래일 | 20 | YYYYMMDD |
| `expr_dt` | Expiry date | 만기일 | 20 | YYYYMMDD |
| `exec_dt` | Exercise date | 행사일 | 20 | YYYYMMDD |
| `lpsuply_end_dt` | LP supply end date | LP공급종료일 | 20 | YYYYMMDD |
| `elwpay_dt` | ELW payment date | ELW지급일 | 20 | YYYYMMDD |
| `elwinvt_ix_comput` | ELW investment indicator calculation | ELW투자지표산출 |  |   |
| `elwpay_agnt` | ELW paying agent | ELW지급대리인 |  |   |
| `elwappr_way` | ELW settlement method | ELW결재방법 |  |   |
| `elwrght_exec_way` | ELW exercise style | ELW권리행사방식 |  |   |
| `elwpblicte_orgn` | ELW issuer | ELW발행기관 |  |   |
| `dcsn_pay_amt` | Confirmed payment amount | 확정지급액 |  | Number formatted to 3 decimal places |
| `kobarr` | KO barrier | KO베리어 |  |   |
| `iv` | IV | IV |  | Number formatted to 3 decimal places |
| `clsprd_end_elwocr` | ELW nearing expiry | 종기종료ELW발생 |  |   |
| `bsis_aset_1` | Underlying asset 1 | 기초자산1 |  |   |
| `bsis_aset_comp_rt_1` | Underlying asset composition ratio 1 | 기초자산구성비율1 |  | Number formatted to 3 decimal places |
| `bsis_aset_2` | Underlying asset 2 | 기초자산2 |  |   |
| `bsis_aset_comp_rt_2` | Underlying asset composition ratio 2 | 기초자산구성비율2 |  | Number formatted to 3 decimal places |
| `bsis_aset_3` | Underlying asset 3 | 기초자산3 |  |   |
| `bsis_aset_comp_rt_3` | Underlying asset composition ratio 3 | 기초자산구성비율3 |  | Number formatted to 3 decimal places |
| `bsis_aset_4` | Underlying asset 4 | 기초자산4 |  |   |
| `bsis_aset_comp_rt_4` | Underlying asset composition ratio 4 | 기초자산구성비율4 |  | Number formatted to 3 decimal places |
| `bsis_aset_5` | Underlying asset 5 | 기초자산5 |  |   |
| `bsis_aset_comp_rt_5` | Underlying asset composition ratio 5 | 기초자산구성비율5 |  | Number formatted to 3 decimal places |
| `fr_dt` | Start date | 평가시작일자 |  |   |
| `to_dt` | End date | 평가종료일자 |  |   |
| `fr_tm` | Valuation start time | 평가시작시간 |  |   |
| `evlt_end_tm` | Valuation end time | 평가종료시간 |  |   |
| `evlt_pric` | Valuation price | 평가가격 |  |   |
| `evlt_fnsh_yn` | Valuation completed flag | 평가완료여부 |  |   |
| `all_hgst_pric` | Overall high price | 전체최고가 |  |   |
| `all_lwst_pric` | Overall low price | 전체최저가 |  |   |
| `imaf_hgst_pric` | Subsequent highest price | 직후최고가 |  |   |
| `imaf_lwst_pric` | Subsequent lowest price | 직후최저가 |  |   |
| `sndhalf_mrkt_hgst_pric` | Second-half session high | 후반장최고가 |  |   |
| `sndhalf_mrkt_lwst_pric` | Second-half session low | 후반장최저가 |  |   |
