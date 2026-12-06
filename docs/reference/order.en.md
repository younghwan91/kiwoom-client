---
seo_title: "Kiwoom REST API Order TR fields — api.order"
description: "Fields of 8 Kiwoom REST API Order TRs (kt10000, kt10001, kt10002, ...): field ID, English/Korean name, required, length, description and a Python call."
---

<!-- Generated file — do not edit by hand. `python scripts/gen_docs.py` rebuilds it from the TR catalog (kiwoom_client.spec) and scripts/reference_en/*.json. -->

# `api.order` — Order

Request and response fields come from the TR catalog built from Kiwoom's official REST API spec ([source and license](https://github.com/younghwan91/kiwoom-client/blob/main/src/kiwoom_client/spec/SOURCE.md), Apache-2.0): field ID, Korean name, required, length and description. The **Name** column and the English descriptions are this project's own translation; a description still shown in Korean has no translation yet. When a meaning is unclear, the [Kiwoom REST API portal](https://openapi.kiwoom.com) is the reference (common coded values: `kiwoom_client.codes`). Pass every value as a string.

The common headers (`api-id`, `cont-yn`, `next-key`, `authorization`) are filled in by the library — for continuation use the method's `cont_yn` / `next_key` arguments or `request_all()`.

> ⚠️ **This module places real orders.** With `is_mock=False` (the default) orders go to a real account.

| api_id | Method | Name | Korean name |
|---|---|---|---|
| [`kt10000`](#kt10000) | `buy_order()` | Stock Buy Order | 주식 매수주문 |
| [`kt10001`](#kt10001) | `sell_order()` | Stock Sell Order | 주식 매도주문 |
| [`kt10002`](#kt10002) | `modify_order()` | Stock Modify Order | 주식 정정주문 |
| [`kt10003`](#kt10003) | `cancel_order()` | Stock Cancel Order | 주식 취소주문 |
| [`kt50000`](#kt50000) | `gold_spot_buy_order()` | Gold Spot Buy Order | 금현물 매수주문 |
| [`kt50001`](#kt50001) | `gold_spot_sell_order()` | Gold Spot Sell Order | 금현물 매도주문 |
| [`kt50002`](#kt50002) | `gold_spot_modify_order()` | Gold Spot Modify Order | 금현물 정정주문 |
| [`kt50003`](#kt50003) | `gold_spot_cancel_order()` | Gold Spot Cancel Order | 금현물 취소주문 |

<a id="kt10000"></a>

## `kt10000` · `buy_order()` — Stock Buy Order

주식 매수주문 · `POST /api/dostk/ordr`

```python
api.order.buy_order(dmst_stex_tp=..., stk_cd=..., ord_qty=..., trde_tp=...)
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

<a id="kt10001"></a>

## `kt10001` · `sell_order()` — Stock Sell Order

주식 매도주문 · `POST /api/dostk/ordr`

```python
api.order.sell_order(dmst_stex_tp=..., stk_cd=..., ord_qty=..., trde_tp=...)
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

<a id="kt10002"></a>

## `kt10002` · `modify_order()` — Stock Modify Order

주식 정정주문 · `POST /api/dostk/ordr`

```python
api.order.modify_order(dmst_stex_tp=..., orig_ord_no=..., stk_cd=..., mdfy_qty=..., mdfy_uv=...)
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

<a id="kt10003"></a>

## `kt10003` · `cancel_order()` — Stock Cancel Order

주식 취소주문 · `POST /api/dostk/ordr`

```python
api.order.cancel_order(dmst_stex_tp=..., orig_ord_no=..., stk_cd=..., cncl_qty=...)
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

<a id="kt50000"></a>

## `kt50000` · `gold_spot_buy_order()` — Gold Spot Buy Order

금현물 매수주문 · `POST /api/dostk/ordr`

```python
api.order.gold_spot_buy_order(stk_cd=..., ord_qty=..., trde_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stk_cd` | Stock code | 종목코드 | Y | 12 | M04020000 gold 99.99_1kg, M04020100 mini gold 99.99_100g |
| `ord_qty` | Order quantity | 주문수량 | Y | 12 | Unit: 1 share |
| `ord_uv` | Order price | 주문단가 |  | 12 | Unit: KRW |
| `trde_tp` | Trade type | 매매구분 | Y | 2 | 00: regular, 10: regular (IOC), 20: regular (FOK) |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `ord_no` | Order number | 주문번호 | 7 | 7-digit order number |

<a id="kt50001"></a>

## `kt50001` · `gold_spot_sell_order()` — Gold Spot Sell Order

금현물 매도주문 · `POST /api/dostk/ordr`

```python
api.order.gold_spot_sell_order(stk_cd=..., ord_qty=..., trde_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stk_cd` | Stock code | 종목코드 | Y | 12 | M04020000 gold 99.99_1kg, M04020100 mini gold 99.99_100g |
| `ord_qty` | Order quantity | 주문수량 | Y | 12 | Unit: 1 share |
| `ord_uv` | Order price | 주문단가 |  | 12 | Unit: KRW |
| `trde_tp` | Trade type | 매매구분 | Y | 2 | 00: regular, 10: regular (IOC), 20: regular (FOK) |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `ord_no` | Order number | 주문번호 | 7 | 7-digit order number |

<a id="kt50002"></a>

## `kt50002` · `gold_spot_modify_order()` — Gold Spot Modify Order

금현물 정정주문 · `POST /api/dostk/ordr`

```python
api.order.gold_spot_modify_order(stk_cd=..., orig_ord_no=..., mdfy_qty=..., mdfy_uv=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stk_cd` | Stock code | 종목코드 | Y | 12 | M04020000 gold 99.99_1kg, M04020100 mini gold 99.99_100g |
| `orig_ord_no` | Original order number | 원주문번호 | Y | 7 |   |
| `mdfy_qty` | Modification quantity | 정정수량 | Y | 12 | Unit: 1 share, entering '0' modifies the entire remaining quantity |
| `mdfy_uv` | Modified price | 정정단가 | Y | 12 | Unit: KRW |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `ord_no` | Order number | 주문번호 | 7 | New order number |
| `base_orig_ord_no` | Parent order number | 모주문번호 | 7 | Original order number |
| `mdfy_qty` | Modification quantity | 정정수량 | 12 | Unit: 1 share, signed 12-digit number left-padded with 0 |

<a id="kt50003"></a>

## `kt50003` · `gold_spot_cancel_order()` — Gold Spot Cancel Order

금현물 취소주문 · `POST /api/dostk/ordr`

```python
api.order.gold_spot_cancel_order(orig_ord_no=..., stk_cd=..., cncl_qty=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `orig_ord_no` | Original order number | 원주문번호 | Y | 7 | 7-digit order number received in the buy/sell order request response |
| `stk_cd` | Stock code | 종목코드 | Y | 12 | M04020000 gold 99.99_1kg, M04020100 mini gold 99.99_100g |
| `cncl_qty` | Cancel quantity | 취소수량 | Y | 12 | Unit: 1 share, entering '0' cancels the entire remaining quantity |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `ord_no` | Order number | 주문번호 | 7 | New order number |
| `base_orig_ord_no` | Parent order number | 모주문번호 | 7 | Original order number |
| `cncl_qty` | Cancel quantity | 취소수량 | 12 | Unit: 1 share, signed 12-digit number left-padded with 0 |
