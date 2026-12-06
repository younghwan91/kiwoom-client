---
seo_title: "Kiwoom REST API Credit Order TR fields — api.credit_order"
description: "Fields of 4 Kiwoom REST API Credit Order TRs (kt10006, kt10007, kt10008, ...): field ID, English/Korean name, required, length, description and a Python call."
---

<!-- Generated file — do not edit by hand. `python scripts/gen_docs.py` rebuilds it from the TR catalog (kiwoom_client.spec) and scripts/reference_en/*.json. -->

# `api.credit_order` — Credit Order

Request and response fields come from the TR catalog built from Kiwoom's official REST API spec ([source and license](https://github.com/younghwan91/kiwoom-client/blob/main/src/kiwoom_client/spec/SOURCE.md), Apache-2.0): field ID, Korean name, required, length and description. The **Name** column and the English descriptions are this project's own translation; a description still shown in Korean has no translation yet. When a meaning is unclear, the [Kiwoom REST API portal](https://openapi.kiwoom.com) is the reference (common coded values: `kiwoom_client.codes`). Pass every value as a string.

The common headers (`api-id`, `cont-yn`, `next-key`, `authorization`) are filled in by the library — for continuation use the method's `cont_yn` / `next_key` arguments or `request_all()`.

> ⚠️ **This module places real orders.** With `is_mock=False` (the default) orders go to a real account.

| api_id | Method | Name | Korean name |
|---|---|---|---|
| [`kt10006`](#kt10006) | `margin_buy_order()` | Credit Margin Buy Order | 신용 매수주문 |
| [`kt10007`](#kt10007) | `margin_sell_order()` | Credit Margin Sell Order | 신용 매도주문 |
| [`kt10008`](#kt10008) | `margin_modify_order()` | Credit Margin Modify Order | 신용 정정주문 |
| [`kt10009`](#kt10009) | `margin_cancel_order()` | Credit Margin Cancel Order | 신용 취소주문 |

<a id="kt10006"></a>

## `kt10006` · `margin_buy_order()` — Credit Margin Buy Order

신용 매수주문 · `POST /api/dostk/crdordr`

```python
api.credit_order.margin_buy_order(dmst_stex_tp=..., stk_cd=..., ord_qty=..., trde_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `dmst_stex_tp` | Domestic exchange type | 국내거래소구분 | Y | 3 | KRX,NXT,SOR |
| `stk_cd` | Stock code | 종목코드 | Y | 12 |   |
| `ord_qty` | Order quantity | 주문수량 | Y | 12 | Unit: 1 share |
| `ord_uv` | Order price | 주문단가 |  | 12 | Unit: KRW |
| `trde_tp` | Trade type | 매매구분 | Y | 2 | 0: regular, 3: market, 5: conditional limit, 81: after-hours (post-close), 61: pre-market after-hours, 62: after-hours single price, 6: best limit, 7: top-priority limit, 10: regular (IOC), 13: market (IOC), 16: best (IOC), 20: regular (FOK), 23: market (FOK), 26: best (FOK), 28: stop limit, 29: mid price, 30: mid price (IOC), 31: mid price (FOK) |
| `cond_uv` | Stop price | 조건단가 |  | 12 | Unit: KRW |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `ord_no` | Order number | 주문번호 | 7 | 7-digit order number |
| `dmst_stex_tp` | Domestic exchange type | 국내거래소구분 | 6 | KRX, NXT, SOR |

<a id="kt10007"></a>

## `kt10007` · `margin_sell_order()` — Credit Margin Sell Order

신용 매도주문 · `POST /api/dostk/crdordr`

```python
api.credit_order.margin_sell_order(dmst_stex_tp=..., stk_cd=..., ord_qty=..., trde_tp=..., crd_deal_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `dmst_stex_tp` | Domestic exchange type | 국내거래소구분 | Y | 3 | KRX,NXT,SOR |
| `stk_cd` | Stock code | 종목코드 | Y | 12 |   |
| `ord_qty` | Order quantity | 주문수량 | Y | 12 | Unit: 1 share |
| `ord_uv` | Order price | 주문단가 |  | 12 | Unit: KRW |
| `trde_tp` | Trade type | 매매구분 | Y | 2 | 0: regular, 3: market, 5: conditional limit, 81: after-hours (post-close), 61: pre-market after-hours, 62: after-hours single price, 6: best limit, 7: top-priority limit, 10: regular (IOC), 13: market (IOC), 16: best (IOC), 20: regular (FOK), 23: market (FOK), 26: best (FOK), 28: stop limit, 29: mid price, 30: mid price (IOC), 31: mid price (FOK) |
| `crd_deal_tp` | Credit trade type | 신용거래구분 | Y | 2 | 33: margin loan, 99: margin loan total |
| `crd_loan_dt` | Loan date | 대출일 |  | 8 | YYYYMMDD (required for margin loans) |
| `cond_uv` | Stop price | 조건단가 |  | 12 | Unit: KRW |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `ord_no` | Order number | 주문번호 | 7 | 7-digit order number |
| `dmst_stex_tp` | Domestic exchange type | 국내거래소구분 | 6 | KRX, NXT, SOR |

<a id="kt10008"></a>

## `kt10008` · `margin_modify_order()` — Credit Margin Modify Order

신용 정정주문 · `POST /api/dostk/crdordr`

```python
api.credit_order.margin_modify_order(dmst_stex_tp=..., orig_ord_no=..., stk_cd=..., mdfy_qty=..., mdfy_uv=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `dmst_stex_tp` | Domestic exchange type | 국내거래소구분 | Y | 3 | KRX,NXT,SOR |
| `orig_ord_no` | Original order number | 원주문번호 | Y | 7 | 7-digit order number received in the buy/sell order request response |
| `stk_cd` | Stock code | 종목코드 | Y | 12 |   |
| `mdfy_qty` | Modification quantity | 정정수량 | Y | 12 | Unit: 1 share, entering '0' modifies the entire remaining quantity |
| `mdfy_uv` | Modified price | 정정단가 | Y | 12 | Unit: KRW |
| `mdfy_cond_uv` | Modified condition price | 정정조건단가 |  | 12 | Unit: KRW |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `ord_no` | Order number | 주문번호 | 7 | New order number |
| `base_orig_ord_no` | Parent order number | 모주문번호 | 7 | Original order number |
| `mdfy_qty` | Modification quantity | 정정수량 | 12 | Unit: 1 share, signed 12-digit number left-padded with 0 |
| `dmst_stex_tp` | Domestic exchange type | 국내거래소구분 | 6 | KRX, NXT, SOR |

<a id="kt10009"></a>

## `kt10009` · `margin_cancel_order()` — Credit Margin Cancel Order

신용 취소주문 · `POST /api/dostk/crdordr`

```python
api.credit_order.margin_cancel_order(dmst_stex_tp=..., orig_ord_no=..., stk_cd=..., cncl_qty=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `dmst_stex_tp` | Domestic exchange type | 국내거래소구분 | Y | 3 | KRX,NXT,SOR |
| `orig_ord_no` | Original order number | 원주문번호 | Y | 7 | 7-digit order number received in the buy/sell order request response |
| `stk_cd` | Stock code | 종목코드 | Y | 12 |   |
| `cncl_qty` | Cancel quantity | 취소수량 | Y | 12 | Unit: 1 share, entering '0' cancels the entire remaining quantity |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `ord_no` | Order number | 주문번호 | 7 | New order number |
| `base_orig_ord_no` | Parent order number | 모주문번호 | 7 | Original order number |
| `cncl_qty` | Cancel quantity | 취소수량 | 12 | Unit: 1 share, signed 12-digit number left-padded with 0 |
