---
seo_title: "Kiwoom REST API US Order TR fields — api.us.order"
description: "Fields of 5 Kiwoom REST API US Order TRs (ust20000, ust20001, ust20002, ...): field ID, English/Korean name, required, length, description and a Python call."
---

<!-- Generated file — do not edit by hand. `python scripts/gen_docs.py` rebuilds it from the TR catalog (kiwoom_client.spec) and scripts/reference_en/*.json. -->

# `api.us.order` — US Order

Request and response fields come from the TR catalog built from Kiwoom's official REST API spec ([source and license](https://github.com/younghwan91/kiwoom-client/blob/main/src/kiwoom_client/spec/SOURCE.md), Apache-2.0): field ID, Korean name, required, length and description. The **Name** column and the English descriptions are this project's own translation; a description still shown in Korean has no translation yet. When a meaning is unclear, the [Kiwoom REST API portal](https://openapi.kiwoom.com) is the reference (common coded values: `kiwoom_client.codes`). Pass every value as a string.

The common headers (`api-id`, `cont-yn`, `next-key`, `authorization`) are filled in by the library — for continuation use the method's `cont_yn` / `next_key` arguments or `request_all()`.

> ⚠️ **This module places real orders.** With `is_mock=False` (the default) orders go to a real account.

> US stocks (`api.us.*`) are **not yet verified against the live server**. The MCP server does not expose US-stock endpoints as tools.

| api_id | Method | Name | Korean name |
|---|---|---|---|
| [`ust20000`](#ust20000) | `buy_order()` | US Stock Buy Order | 미국주식 매수 주문 |
| [`ust20001`](#ust20001) | `sell_order()` | US Stock Sell Order | 미국주식 매도 주문 |
| [`ust20002`](#ust20002) | `modify_order()` | US Stock Modify Order | 미국주식 정정 주문 |
| [`ust20003`](#ust20003) | `cancel_order()` | US Stock Cancel Order | 미국주식 취소 주문 |
| [`ust31490`](#ust31490) | `orderable_quantity()` | US Orderable Quantity (by Stock/Margin Rate) | 미국주식 주문가능수량(종목/증거금률별) |

<a id="ust20000"></a>

## `ust20000` · `buy_order()` — US Stock Buy Order

미국주식 매수 주문 · `POST /api/us/ordr`

```python
api.us.order.buy_order(stex_tp=..., stk_cd=..., ord_qty=..., trde_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stex_tp` | Exchange type | 거래소구분 | Y |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `stk_cd` | Stock code | 종목코드 | Y | 12 |   |
| `ord_qty` | Order quantity | 주문수량 | Y | 12 |   |
| `ord_uv` | Order price | 주문단가 |  | 12 | Required when trde_tp is 00 (limit), 30 (LOC)...; for other market-order trade types the input value is treated as empty |
| `trde_tp` | Trade type | 해외매매구분 | Y | 2 | 00: limit 03 market 26: VWAP limit 27: TWAP limit 30: LOC 36: VWAP market 37: TWAP market |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `stk_nm` | Stock name | 종목명 | 50 |   |
| `ord_no` | Order number | 주문번호 | 9 | Used for cancel or modify orders |
| `fc_entra` | Foreign currency deposit | 외화예수금 | 12 |   |
| `tdy_rebuy_useda` | Today's rebuy used amount | 금일재매수사용금액 | 12 |   |
| `pred_rebuy_useda` | Previous-day rebuy used amount | 전일재매수사용금액 | 12 |   |
| `trst_prof_ch` | Used margin | 사용증거금 | 12 |   |

<a id="ust20001"></a>

## `ust20001` · `sell_order()` — US Stock Sell Order

미국주식 매도 주문 · `POST /api/us/ordr`

```python
api.us.order.sell_order(stk_cd=..., stex_tp=..., ord_qty=..., trde_tp=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stk_cd` | Stock code | 종목코드 | Y | 12 |   |
| `stex_tp` | Exchange type | 거래소구분 | Y |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `ord_qty` | Order quantity | 주문수량 | Y | 12 |   |
| `ord_uv` | Order price | 주문단가 |  | 12 | Required when trde_tp is 00 (limit), 30 (LOC)...; for other market-order trade types the input value is treated as empty |
| `stop_pric` | Stop price | STOP가격 |  | 12 | Required when trde_tp is 34 (STOP LIMIT) or 35 (STOP); for other trade types (limit, market, etc.) the input value is ignored or treated as empty. |
| `trde_tp` | Trade type | 매매구분 | Y | 2 | 00: limit 03 market 26: VWAP limit 27: TWAP limit 30: LOC 33: MOC 36: VWAP market 37: TWAP market 35: STOP 34: STOP LIMIT |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `stk_nm` | Stock name | 종목명 | 50 |   |
| `ord_no` | Order number | 주문번호 | 9 | Used for cancel or modify orders |
| `poss_qty` | Holding quantity | 보유수량 | 12 |   |
| `tdy_resel_usedq` | Today's resell used quantity | 금일재매도사용수량 | 12 |   |
| `pred_resel_usedq` | Previous-day resell used quantity | 전일재매도사용수량 | 12 |   |

<a id="ust20002"></a>

## `ust20002` · `modify_order()` — US Stock Modify Order

미국주식 정정 주문 · `POST /api/us/ordr`

```python
api.us.order.modify_order(orig_ord_no=..., stex_tp=..., stk_cd=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `orig_ord_no` | Original order number | 원주문번호 | Y | 9 | Set the ord_no received in the order request response |
| `stex_tp` | Exchange type | 거래소구분 | Y |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `stk_cd` | Stock code | 종목코드 | Y | 12 |   |
| `mdfy_uv` | Modified price | 정정단가 |  | 12 |   |
| `stop_pric` | Stop price | STOP가격 |  | 12 | Required when the original order's trde_tp is 34 (STOP LIMIT) or 35 (STOP); for other trade types (limit, etc.) the input value is ignored or treated as empty. |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `stk_nm` | Stock name | 종목명 | 50 |   |
| `ord_no` | Order number | 주문번호 | 9 | Used for cancel or modify orders |
| `fc_entra` | Foreign currency deposit | 외화예수금 | 12 |   |
| `tdy_rebuy_useda` | Today's rebuy used amount | 금일재매수사용금액 | 12 |   |
| `pred_rebuy_useda` | Previous-day rebuy used amount | 전일재매수사용금액 | 12 |   |
| `trst_prof_ch` | Used margin | 사용증거금 | 12 |   |
| `mdfy_ord_qty` | Modified order quantity | 정정주문수량 | 12 |   |

<a id="ust20003"></a>

## `ust20003` · `cancel_order()` — US Stock Cancel Order

미국주식 취소 주문 · `POST /api/us/ordr`

```python
api.us.order.cancel_order(orig_ord_no=..., stex_tp=..., stk_cd=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `orig_ord_no` | Original order number | 원주문번호 | Y | 9 | Set the ord_no received in the order request response |
| `stex_tp` | Exchange type | 거래소구분 | Y |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `stk_cd` | Stock code | 종목코드 | Y | 12 |   |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `stk_nm` | Stock name | 종목명 | 50 |   |
| `ord_no` | Order number | 주문번호 | 9 |   |
| `cncl_ord_qty` | Canceled order quantity | 취소주문수량 | 12 |   |

<a id="ust31490"></a>

## `ust31490` · `orderable_quantity()` — US Orderable Quantity (by Stock/Margin Rate)

미국주식 주문가능수량(종목/증거금률별) · `POST /api/us/ordr`

```python
api.us.order.orderable_quantity(stk_cd=..., uv=...)
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `stex_tp` | Exchange type | 거래소구분 |  | 2 | NA :AMEX, ND :NASDAQ, NY:NYSE |
| `stk_cd` | Stock code | 종목코드 | Y | 12 |   |
| `uv` | Buy price | 매수가격 | Y | 12 |   |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `stk_profa_rt` | Stock margin rate | 종목증거금율 | 15 |   |
| `profa_rt` | Account margin rate | 계좌증거금율 | 15 |   |
| `aplc_rt` | Applied margin rate | 적용증거금율 | 15 |   |
| `krw_ord_rqst_yn` | KRW order request flag | 원화주문신청여부 | 1 | Y, N |
| `krw_ord_alowa_50` | KRW orderable amount for 50% margin stocks | 증거금50%종목 원화주문가능금액 | 12 | Number formatted to 2 decimal places |
| `krw_ord_alowq_50` | KRW orderable quantity for 50% margin stocks | 증거금50%종목 원화주문가능수량 | 12 | Unit: 1 share, 12-digit number left-padded with 0 |
| `ord_alowa_50` | Orderable amount for 50% margin stocks | 증거금50%종목 주문가능금액 | 12 | Number formatted to 2 decimal places |
| `ord_alowq_50` | Orderable quantity for 50% margin stocks | 증거금50%종목 주문가능수량 | 12 | Unit: 1 share, 12-digit number left-padded with 0 |
| `pred_rebuy_alowa_50` | Previous-day reuse amount for 50% margin stocks | 증거금50%종목 전일재사용금액 | 12 | Number formatted to 2 decimal places |
| `tdy_rebuy_alowa_50` | Today's reusable amount (50% margin stocks) | 증거금50%종목 금일재사용금액 | 12 | Unit: 1 share, 12-digit number left-padded with 0 |
| `krw_ord_alowa_100` | KRW orderable amount for 100% margin stocks | 증거금100%종목원화주문가능금액 | 12 | Number formatted to 2 decimal places |
| `krw_ord_alowq_100` | KRW orderable quantity for 100% margin stocks | 증거금100%종목원화주문가능수량 | 12 | Unit: 1 share, 12-digit number left-padded with 0 |
| `ord_alowa_100` | Orderable amount for 100% margin stocks | 증거금100%종목 주문가능금액 | 12 | Number formatted to 2 decimal places |
| `ord_alowq_100` | Orderable quantity for 100% margin stocks | 증거금100%종목 주문가능수량 | 12 | Unit: 1 share, 12-digit number left-padded with 0 |
| `pred_rebuy_alowa_100` | Previous-day reuse amount for 100% margin stocks | 증거금100%종목 전일재사용금액 | 12 | Number formatted to 2 decimal places |
| `tdy_rebuy_alowa_100` | Today's reusable amount (100% margin stocks) | 증거금100%종목 금일재사용금액 | 12 | Unit: 1 share, 12-digit number left-padded with 0 |
| `min_krw_ord_alowa` | No-uncollected KRW orderable amount | 미수불가 원화주문가능금액 | 12 | Number formatted to 2 decimal places |
| `min_krw_ord_alowq` | No-uncollected KRW orderable quantity | 미수불가 원화주문가능수량 | 12 | Unit: 1 share, 12-digit number left-padded with 0 |
| `min_ord_alowa` | No-uncollected orderable amount | 미수불가 주문가능금액 | 12 | Number formatted to 2 decimal places |
| `min_ord_alowq` | No-uncollected orderable quantity | 미수불가 주문가능수량 | 12 | Unit: 1 share, 12-digit number left-padded with 0 |
| `min_pred_rebuy_alowa` | No-uncollected previous-day reuse amount | 미수불가 전일재사용금액 | 12 | Number formatted to 2 decimal places |
| `min_tdy_rebuy_alowa` | No-uncollected same-day reuse amount | 미수불가 금일재사용금액 | 12 | Number formatted to 2 decimal places |
| `krw_entra` | KRW deposit | 원화예수금 | 12 | Unit: KRW, 12-digit number left-padded with 0 |
| `fc_entra` | Foreign currency deposit | 외화예수금 | 12 | Number formatted to 2 decimal places |
| `fc_uncl_amt` | Foreign currency receivable | 외화미수금 | 12 | Number formatted to 2 decimal places |
| `ord_alowa` | Orderable cash | 주문가능현금 | 12 | Number formatted to 2 decimal places |
| `krw_ord_set_amt` | Overseas KRW order set amount | 해외원화주문설정금 | 12 | Unit: KRW, 12-digit number left-padded with 0 |
| `krw_ord_evlt_amt` | Overseas KRW order valuation amount | 해외원화주문평가금 | 12 | Number formatted to 2 decimal places |
| `crnc_code` | Currency code | 통화 | 3 |   |
