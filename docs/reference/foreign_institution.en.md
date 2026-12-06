---
seo_title: "Kiwoom REST API Foreign/Institution TR fields — api.foreign_institution"
description: "Fields of 4 Kiwoom REST API Foreign/Institution TRs (ka10008, ka10009, ka10131, ...): field ID, English/Korean name, required, length, description and a Python call."
---

<!-- Generated file — do not edit by hand. `python scripts/gen_docs.py` rebuilds it from the TR catalog (kiwoom_client.spec) and scripts/reference_en/*.json. -->

# `api.foreign_institution` — Foreign/Institution

Request and response fields come from the TR catalog built from Kiwoom's official REST API spec ([source and license](https://github.com/younghwan91/kiwoom-client/blob/main/src/kiwoom_client/spec/SOURCE.md), Apache-2.0): field ID, Korean name, required, length and description. The **Name** column and the English descriptions are this project's own translation; a description still shown in Korean has no translation yet. When a meaning is unclear, the [Kiwoom REST API portal](https://openapi.kiwoom.com) is the reference (common coded values: `kiwoom_client.codes`). Pass every value as a string.

The common headers (`api-id`, `cont-yn`, `next-key`, `authorization`) are filled in by the library — for continuation use the method's `cont_yn` / `next_key` arguments or `request_all()`.

| api_id | Method | Name | Korean name |
|---|---|---|---|
| [`ka10008`](#ka10008) | `foreign_trading_trend()` | Foreign Trading Trend by Stock | 주식외국인종목별매매동향 |
| [`ka10009`](#ka10009) | `institutional_stock()` | Institutional Stock | 주식기관요청 |
| [`ka10131`](#ka10131) | `consecutive_trading_status()` | Institution and Foreign Consecutive Trading Status | 기관외국인연속매매현황요청 |
| [`ka52301`](#ka52301) | `gold_spot_investor_status()` | Gold Spot Investor Status | 금현물투자자현황 |

<a id="ka10008"></a>

## `ka10008` · `foreign_trading_trend()` — Foreign Trading Trend by Stock

주식외국인종목별매매동향 · `POST /api/dostk/frgnistt`

```python
api.foreign_institution.foreign_trading_trend(stk_cd=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stk_cd` | Stock code | 종목코드 | Y | 20 | Exchange-specific stock code (KRX:039490,NXT:039490_NX,SOR:039490_AL) |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `stk_frgnr` (list) | Stock foreign investors | 주식외국인 |  |   |
| `stk_frgnr[].dt` | Date | 일자 | 20 | YYYYMMDD |
| `stk_frgnr[].close_pric` | Close price | 종가 | 20 | Unit: KRW, signed number |
| `stk_frgnr[].pred_pre` | Change from previous day | 전일대비 | 20 | Unit: KRW, signed number |
| `stk_frgnr[].trde_qty` | Volume | 거래량 | 20 | Unit: 1 share |
| `stk_frgnr[].chg_qty` | Changed quantity | 변동수량 | 20 | Unit: 1 share, signed number |
| `stk_frgnr[].poss_stkcnt` | Shares held | 보유주식수 | 20 | Unit: 1 share |
| `stk_frgnr[].wght` | Weight | 비중 | 20 | Unit: %, signed percentage formatted to 2 decimal places |
| `stk_frgnr[].gain_pos_stkcnt` | Acquirable shares | 취득가능주식수 | 20 | Unit: 1 share |
| `stk_frgnr[].frgnr_limit` | Foreign ownership limit | 외국인한도 | 20 | Unit: 1 share |
| `stk_frgnr[].frgnr_limit_irds` | Foreign ownership limit change | 외국인한도증감 | 20 |   |
| `stk_frgnr[].limit_exh_rt` | Limit exhaustion rate | 한도소진률 | 20 | Unit: %, signed percentage formatted to 2 decimal places |

<a id="ka10009"></a>

## `ka10009` · `institutional_stock()` — Institutional Stock

주식기관요청 · `POST /api/dostk/frgnistt`

```python
api.foreign_institution.institutional_stock(stk_cd=...)
```

> Source `repo` (note in Korean): 현재 공식 명세(SOURCE_COMMIT)에 없다. 요청 필드는 tests/integration_api_smoke.py 표 기준이고 응답 필드는 미확인.

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stk_cd` | Stock code | 종목코드 | Y | 20 |   |

**Response**

Response fields not confirmed.

<a id="ka10131"></a>

## `ka10131` · `consecutive_trading_status()` — Institution and Foreign Consecutive Trading Status

기관외국인연속매매현황요청 · `POST /api/dostk/frgnistt`

```python
api.foreign_institution.consecutive_trading_status(dt=..., mrkt_tp=..., netslmt_tp=..., stk_inds_tp=..., amt_qty_tp=..., stex_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `dt` | Date | 기간 | Y | 3 | 1: latest day, 3: 3 days, 5: 5 days, 10: 10 days, 20: 20 days, 120: 120 days, 0: query by start date/end date |
| `strt_dt` | Start date | 시작일자 |  | 8 | YYYYMMDD |
| `end_dt` | End date | 종료일자 |  | 8 | YYYYMMDD |
| `mrkt_tp` | Market type | 장구분 | Y | 3 | 001: KOSPI, 101: KOSDAQ |
| `netslmt_tp` | Net selling/buying type | 순매도수구분 | Y | 1 | 2: net buying (fixed value) |
| `stk_inds_tp` | Stock/sector type | 종목업종구분 | Y | 1 | 0: stock (equity), 1: sector |
| `amt_qty_tp` | Amount/quantity type | 금액수량구분 | Y | 1 | 0: amount, 1: quantity |
| `stex_tp` | Exchange type | 거래소구분 | Y | 1 | 1: KRX, 2: NXT, 3: integrated |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `orgn_frgnr_cont_trde_prst` (list) | Institutions/foreign investors consecutive trading status | 기관외국인연속매매현황 |  |   |
| `orgn_frgnr_cont_trde_prst[].rank` | Rank | 순위 |  |   |
| `orgn_frgnr_cont_trde_prst[].stk_cd` | Stock code | 종목코드 | 6 |   |
| `orgn_frgnr_cont_trde_prst[].stk_nm` | Stock name | 종목명 | 40 |   |
| `orgn_frgnr_cont_trde_prst[].prid_stkpc_flu_rt` | Stock price change rate over period | 기간중주가등락률 |  | Unit: %, signed percentage formatted to 2 decimal places |
| `orgn_frgnr_cont_trde_prst[].orgn_nettrde_amt` | Institutions net trading amount | 기관순매매금액 |  | Unit: KRW 1 million, signed number |
| `orgn_frgnr_cont_trde_prst[].orgn_nettrde_qty` | Institutions net trading quantity | 기관순매매량 |  | Unit: 1 share, signed number |
| `orgn_frgnr_cont_trde_prst[].orgn_cont_netprps_dys` | Institutions consecutive net buying days | 기관계연속순매수일수 |  | Signed number |
| `orgn_frgnr_cont_trde_prst[].orgn_cont_netprps_qty` | Institutions consecutive net buying quantity | 기관계연속순매수량 |  | Unit: 1 share, signed number |
| `orgn_frgnr_cont_trde_prst[].orgn_cont_netprps_amt` | Institutions consecutive net buying amount | 기관계연속순매수금액 |  | Unit: KRW 1 million, signed number |
| `orgn_frgnr_cont_trde_prst[].frgnr_nettrde_qty` | Foreign investors net trading quantity | 외국인순매매량 |  | Unit: 1 share, signed number |
| `orgn_frgnr_cont_trde_prst[].frgnr_nettrde_amt` | Foreign investors net trading amount | 외국인순매매액 |  | Unit: KRW 1 million, signed number |
| `orgn_frgnr_cont_trde_prst[].frgnr_cont_netprps_dys` | Foreign investors consecutive net buying days | 외국인연속순매수일수 |  | Signed number |
| `orgn_frgnr_cont_trde_prst[].frgnr_cont_netprps_qty` | Foreign investors consecutive net buying quantity | 외국인연속순매수량 |  | Unit: 1 share, signed number |
| `orgn_frgnr_cont_trde_prst[].frgnr_cont_netprps_amt` | Foreign investors consecutive net buying amount | 외국인연속순매수금액 |  | Unit: KRW 1 million, signed number |
| `orgn_frgnr_cont_trde_prst[].nettrde_qty` | Net trading quantity | 순매매량 |  | Unit: 1 share, signed number |
| `orgn_frgnr_cont_trde_prst[].nettrde_amt` | Net trading amount | 순매매액 |  | Unit: KRW 1 million, signed number |
| `orgn_frgnr_cont_trde_prst[].tot_cont_netprps_dys` | Total consecutive net buying days | 합계연속순매수일수 |  | Signed number |
| `orgn_frgnr_cont_trde_prst[].tot_cont_nettrde_qty` | Total consecutive net trading quantity | 합계연속순매매수량 |  | Unit: 1 share, signed number |
| `orgn_frgnr_cont_trde_prst[].tot_cont_netprps_amt` | Total consecutive net buying amount | 합계연속순매수금액 |  | Unit: KRW 1 million, signed number |

<a id="ka52301"></a>

## `ka52301` · `gold_spot_investor_status()` — Gold Spot Investor Status

금현물투자자현황 · `POST /api/dostk/frgnistt`

```python
api.foreign_institution.gold_spot_investor_status()
```

**Request**

No request fields.

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `inve_trad_stat` (list) | Gold spot investor status | 금현물투자자현황 |  |   |
| `inve_trad_stat[].all_dfrt_trst_sell_qty` | Total arbitrage consignment sell quantity | 투자자별 매도 수량(천) | 20 | Unit: 1,000 shares |
| `inve_trad_stat[].sell_qty_irds` | Sell quantity change | 투자자별 매도 수량 증감(천) | 20 | Unit: 1,000 shares |
| `inve_trad_stat[].all_dfrt_trst_sell_amt` | Total arbitrage consignment sell amount | 투자자별 매도 금액(억) | 20 | Unit: KRW 100 million |
| `inve_trad_stat[].sell_amt_irds` | Sell amount change | 투자자별 매도 금액 증감(억) | 20 | Unit: KRW 100 million |
| `inve_trad_stat[].all_dfrt_trst_buy_qty` | Total arbitrage consignment buy quantity | 투자자별 매수 수량(천) | 20 | Unit: 1,000 shares |
| `inve_trad_stat[].buy_qty_irds` | Buy quantity change | 투자자별 매수 수량 증감(천) | 20 | Unit: 1,000 shares |
| `inve_trad_stat[].all_dfrt_trst_buy_amt` | Total arbitrage consignment buy amount | 투자자별 매수 금액(억) | 20 | Unit: KRW 100 million |
| `inve_trad_stat[].buy_amt_irds` | Buy amount change | 투자자별 매수 금액 증감(억) | 20 | Unit: KRW 100 million |
| `inve_trad_stat[].all_dfrt_trst_netprps_qty` | Total arbitrage consignment net buying quantity | 투자자별 순매수 수량(천) | 20 | Unit: 1,000 shares |
| `inve_trad_stat[].netprps_qty_irds` | Net buying quantity change | 투자자별 순매수 수량 증감(천) | 20 | Unit: 1,000 shares |
| `inve_trad_stat[].all_dfrt_trst_netprps_amt` | Total arbitrage consignment net buying amount | 투자자별 순매수 금액(억) | 20 | Unit: KRW 100 million |
| `inve_trad_stat[].netprps_amt_irds` | Net buying amount change | 투자자별 순매수 금액 증감(억) | 20 | Unit: KRW 100 million |
| `inve_trad_stat[].sell_uv` | Sell unit price by investor | 투자자별 매도 단가 | 20 |   |
| `inve_trad_stat[].buy_uv` | Purchase unit price | 투자자별 매수 단가 | 20 |   |
| `inve_trad_stat[].stk_nm` | Stock name | 투자자 구분명 | 20 |   |
| `inve_trad_stat[].acc_netprps_amt` | Cumulative net buying amount | 누적 순매수 금액(억) | 20 | Unit: KRW 100 million |
| `inve_trad_stat[].acc_netprps_qty` | Cumulative net buying quantity | 누적 순매수 수량(천) | 20 | Unit: 1,000 shares |
| `inve_trad_stat[].stk_cd` | Stock code | 투자자 코드 | 20 |   |
