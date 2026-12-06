---
seo_title: "Kiwoom REST API US Currency exchange TR fields — api.us.currency_exchange"
description: "Fields of 3 Kiwoom REST API US Currency exchange TRs (ust31300, ust31301, ust31302): field ID, English/Korean name, required, length, description and a Python call."
---

<!-- Generated file — do not edit by hand. `python scripts/gen_docs.py` rebuilds it from the TR catalog (kiwoom_client.spec) and scripts/reference_en/*.json. -->

# `api.us.currency_exchange` — US Currency exchange

Request and response fields come from the TR catalog built from Kiwoom's official REST API spec ([source and license](https://github.com/younghwan91/kiwoom-client/blob/main/src/kiwoom_client/spec/SOURCE.md), Apache-2.0): field ID, Korean name, required, length and description. The **Name** column and the English descriptions are this project's own translation; a description still shown in Korean has no translation yet. When a meaning is unclear, the [Kiwoom REST API portal](https://openapi.kiwoom.com) is the reference (common coded values: `kiwoom_client.codes`). Pass every value as a string.

The common headers (`api-id`, `cont-yn`, `next-key`, `authorization`) are filled in by the library — for continuation use the method's `cont_yn` / `next_key` arguments or `request_all()`.

> ⚠️ `ust31302` really exchanges currency on a real account when `is_mock=False` (the default).

> US stocks (`api.us.*`) are **not yet verified against the live server**. The MCP server does not expose US-stock endpoints as tools.

| api_id | Method | Name | Korean name |
|---|---|---|---|
| [`ust31300`](#ust31300) | `estimated_exchange_amount()` | Estimated Exchange Amount | 환전 예상 금액 조회 |
| [`ust31301`](#ust31301) | `exchange_rate()` | Exchange Rate | 환율 조회 |
| [`ust31302`](#ust31302) | `request_exchange()` | Currency Exchange Request | 환전 신청 |

<a id="ust31300"></a>

## `ust31300` · `estimated_exchange_amount()` — Estimated Exchange Amount

환전 예상 금액 조회 · `POST /api/us/exchange`

```python
api.us.currency_exchange.estimated_exchange_amount(exch_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `exch_tp` | Currency exchange type | 환전구분 | Y | 1 | 1: KRW -> dollar (USD), 2: dollar (USD) -> KRW |
| `fc_exmn_amt` | Exchange amount in sell currency | 매도통화기준 환전금액 |  | 12 | (When EXCH_TP = 1, the sell currency is KRW and the entered KRW amount is exchanged into dollars) (When EXCH_TP = 2, the sell currency is USD and the entered dollar amount is exchanged into KRW) |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `sell_aplc_exrt` | Applied sell exchange rate | 매도적용환율 | 12 | Number formatted to 2 decimal places |
| `buy_aplc_exrt` | Buy applied exchange rate | 매수적용환율 | 12 | Number formatted to 2 decimal places |
| `aplc_exrt` | Applied exchange rate | 적용환율 | 12 | Number formatted to 6 decimal places |
| `sell_crnc_entra_nowrm` | Sell currency deposit balance | 매도통화예수금금잔 | 17 | Number formatted to 2 decimal places |
| `sell_crnc_ch_uncla_nowrm` | Sell currency cash receivable balance | 매도통화현금미수금금잔 | 17 | Number formatted to 2 decimal places |
| `sell_crnc_etc_loana_nowrm` | Sell currency other loan balance | 매도통화기타대여금금잔 | 17 | Number formatted to 2 decimal places |
| `sell_crnc_exmn_alow_amt` | Sell currency exchangeable amount | 매도통화환전가능금액 | 17 | Number formatted to 2 decimal places |
| `buy_crnc_entra_nowrm` | Buy currency deposit current balance | 매수통화예수금금잔 | 17 | Number formatted to 2 decimal places |
| `buy_crnc_ch_uncla_nowrm` | Buy currency cash receivable current balance | 매수통화현금미수금금잔 | 17 | Number formatted to 2 decimal places |
| `buy_crnc_etc_loana_nowrm` | Buy currency other loan current balance | 매수통화기타대여금금잔 | 17 | Number formatted to 2 decimal places |
| `buy_crnc_exmn_alow_amt` | Buy currency exchangeable amount | 매수통화환전가능금액 | 17 | Number formatted to 2 decimal places |
| `krw_uncl_amt` | KRW receivable amount | 원화미수금액 | 15 | Unit: KRW, 15-digit number left-padded with 0 |
| `sell_expc_amt` | Expected sell amount | 매도예상금액 | 17 | Number formatted to 2 decimal places |
| `buy_expc_amt` | Expected buy amount | 매수예상금액 | 17 | Number formatted to 2 decimal places |

<a id="ust31301"></a>

## `ust31301` · `exchange_rate()` — Exchange Rate

환율 조회 · `POST /api/us/exchange`

```python
api.us.currency_exchange.exchange_rate(exch_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `exch_tp` | Currency exchange type | 환전구분 | Y | 1 | 1: KRW -> dollar (USD), 2: dollar (USD) -> KRW |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `sell_aplc_exrt` | Applied sell exchange rate | 매도적용환율 | 12 | Number formatted to 2 decimal places |
| `buy_aplc_exrt` | Buy applied exchange rate | 매수적용환율 | 12 | Number formatted to 2 decimal places |
| `aplc_exrt` | Applied exchange rate | 적용환율 | 12 | The exchange rate actually applied to the currency exchange. However, the queried rate and the applied rate may differ due to rate fluctuations at the time of exchange, so be sure to check the rate before requesting the exchange |
| `exrt_tp_nm` | Exchange rate type name | 환율구분명 | 40 |   |
| `spcl_bf_exrt` | Exchange rate before preferential rate | 우대율 적용 전 환율 | 12 | The exchange rate before the preferential rate is applied. The actual exchange is processed at aplc_exrt (applied exchange rate) |
| `exrt_spcl_rt` | Exchange rate preferential rate | 환율우대율 | 12 |   |

<a id="ust31302"></a>

## `ust31302` · `request_exchange()` — Currency Exchange Request

환전 신청 · `POST /api/us/exchange`

```python
api.us.currency_exchange.request_exchange(exch_tp=..., fc_exmn_amt=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `exch_tp` | Currency exchange type | 환전구분 | Y | 1 | 1: KRW -> dollar (USD), 2: dollar (USD) -> KRW |
| `fc_exmn_amt` | Exchange amount in sell currency | 매도통화기준 환전금액 | Y | 12 | Exchange amount based on the sell currency (when EXCH_TP = 1, the sell currency is KRW and the entered KRW amount is converted to USD) (when EXCH_TP = 2, the sell currency is USD and the entered USD amount is converted to KRW.) |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `sell_aplc_exrt` | Applied sell exchange rate | 매도적용환율 | 12 |   |
| `buy_aplc_exrt` | Buy applied exchange rate | 매수적용환율 | 12 |   |
| `aplc_exrt` | Applied exchange rate | 적용환율 | 12 |   |
| `entra_prerm` | Deposit previous balance | 예수금전잔 | 15 |   |
| `ch_uncla_prerm` | Cash receivable previous balance | 현금미수금전잔 | 15 |   |
| `etc_loana_prerm` | Other loans previous balance | 기타대여금전잔 | 15 |   |
| `entra_nowrm` | Deposit current balance | 예수금금잔 | 15 |   |
| `ch_uncla_nowrm` | Cash receivable current balance | 현금미수금금잔 | 15 |   |
| `etc_loana_nowrm` | Other loans current balance | 기타대여금금잔 | 15 |   |
| `krw_exmn_alow_amt` | KRW exchangeable amount | 원화환전가능금액 | 15 |   |
| `ch_uncl_rpym_amt` | Cash receivable repayment amount | 현금미수변제금 | 15 |   |
| `ch_uncl_dlfe` | Cash receivable late fee | 현금미수연체료 | 15 |   |
| `etc_loan_npay_rpym_amt` | Other loans unpaid repayment amount | 기타대여미납변제금 | 15 |   |
| `etc_loan_npay_dlfe` | Other loans unpaid overdue fee | 기타대여미납연체료 | 15 |   |
| `fc_entra_prerm` | Foreign currency deposit previous balance | 외화예수금전잔 | 12 |   |
| `fc_ch_uncla_prerm` | Foreign currency cash receivable previous balance | 외화현금미수금전잔 | 12 |   |
| `fc_etc_loana_prerm` | Foreign currency other loans previous balance | 외화기타대여금전잔 | 12 |   |
| `fc_entra_nowrm` | Foreign currency deposit current balance | 외화예수금금잔 | 12 |   |
| `fc_ch_uncla_nowrm` | Foreign currency cash receivable current balance | 외화현금미수금금잔 | 12 |   |
| `fc_etc_loana_nowrm` | Foreign currency other loans current balance | 외화기타대여금금잔 | 12 |   |
| `fc_exmn_alow_amt` | Foreign currency exchangeable amount | 외화환전가능금액 | 12 |   |
| `fc_ch_uncl_rpym_amt` | Foreign currency cash receivable repayment | 외화현금미수변제금 | 12 |   |
| `fc_ch_uncl_dlfe` | Foreign currency cash receivable overdue fee | 외화현금미수연체료 | 12 |   |
| `fc_etc_loan_npay_rpym_amt` | Foreign currency other loans unpaid repayment | 외화기타대여미납변제금 | 12 |   |
| `fc_etc_loan_npay_dlfe` | Foreign currency other loans unpaid overdue fee | 외화기타대여미납연체료 | 12 |   |
| `krw_exmn_amt` | KRW exchange amount | 원화환전금액 | 15 |   |
| `sell_fc_amt` | Sell foreign currency amount | 매도외화금액 | 17 |   |
| `buy_fc_amt` | Buy foreign currency amount | 매수외화금액 | 17 |   |
