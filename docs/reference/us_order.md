---
seo_title: "키움 REST API 미국주식 주문 TR 요청·응답 필드 — api.us.order"
description: "키움증권 REST API 미국주식 주문 TR 5개(ust20000·ust20001·ust20002 등)의 요청·응답 필드 ID·한글명·필수·길이·설명과 kiwoom-client 파이썬 호출 예."
---

<!-- 자동 생성 파일 — 손으로 고치지 마세요. `python scripts/gen_docs.py` 가 TR 카탈로그(kiwoom_client.spec)로 다시 만듭니다. -->

# `api.us.order` — 미국주식 주문 (US Order)

요청·응답 필드는 키움 공식 REST API 명세에서 만든 TR 카탈로그([출처·라이선스](https://github.com/younghwan91/kiwoom-client/blob/main/src/kiwoom_client/spec/SOURCE.md), Apache-2.0)에서 옮긴 필드 ID·한글명·필수·길이·설명입니다. 뜻이 애매하면 [키움 REST API 포털](https://openapi.kiwoom.com)이 기준입니다(자주 쓰는 코드값은 `kiwoom_client.codes`). 값은 모두 문자열로 넘깁니다.

공통 헤더(`api-id`·`cont-yn`·`next-key`·`authorization`)는 라이브러리가 채웁니다 — 연속조회는 메서드의 `cont_yn`·`next_key` 인자나 `request_all()` 을 쓰세요.

> ⚠️ **실주문 모듈입니다.** `is_mock=False`(기본값)면 실계좌에 주문이 나갑니다.

> 미국주식(`api.us.*`)은 **실서버 미검증**입니다 (not yet verified against the live server). MCP 서버는 미국주식 엔드포인트를 도구로 내놓지 않습니다.

| api_id | 메서드 | 이름 |
|---|---|---|
| [`ust20000`](#ust20000) | `buy_order()` | 미국주식 매수 주문 |
| [`ust20001`](#ust20001) | `sell_order()` | 미국주식 매도 주문 |
| [`ust20002`](#ust20002) | `modify_order()` | 미국주식 정정 주문 |
| [`ust20003`](#ust20003) | `cancel_order()` | 미국주식 취소 주문 |
| [`ust31490`](#ust31490) | `orderable_quantity()` | 미국주식 주문가능수량(종목/증거금률별) |

<a id="ust20000"></a>

## `ust20000` · `buy_order()` — 미국주식 매수 주문

미국주식 매수 주문 (US Stock Buy Order) · `POST /api/us/ordr`

```python
api.us.order.buy_order(stex_tp=..., stk_cd=..., ord_qty=..., trde_tp=...)
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `stex_tp` | 거래소구분 | Y |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `stk_cd` | 종목코드 | Y | 12 |   |
| `ord_qty` | 주문수량 | Y | 12 |   |
| `ord_uv` | 주문단가 |  | 12 | trde_tp가 00(지정가),30(LOC)...인 경우 필수 입력, 그 외 시장가 거래유형 설정 시 입력 값은 빈 값 처리 |
| `trde_tp` | 해외매매구분 | Y | 2 | 00:지정가 03시장가 26:VWAP지정가 27:TWAP지정가 30:LOC 36:VWAP시장가 37:TWAP시장가 |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `stk_nm` | 종목명 | 50 |   |
| `ord_no` | 주문번호 | 9 | 취소 혹은 정정 주문 시 사용 |
| `fc_entra` | 외화예수금 | 12 |   |
| `tdy_rebuy_useda` | 금일재매수사용금액 | 12 |   |
| `pred_rebuy_useda` | 전일재매수사용금액 | 12 |   |
| `trst_prof_ch` | 사용증거금 | 12 |   |

<a id="ust20001"></a>

## `ust20001` · `sell_order()` — 미국주식 매도 주문

미국주식 매도 주문 (US Stock Sell Order) · `POST /api/us/ordr`

```python
api.us.order.sell_order(stk_cd=..., stex_tp=..., ord_qty=..., trde_tp=...)
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `stk_cd` | 종목코드 | Y | 12 |   |
| `stex_tp` | 거래소구분 | Y |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `ord_qty` | 주문수량 | Y | 12 |   |
| `ord_uv` | 주문단가 |  | 12 | trde_tp가 00(지정가),30(LOC)...인 경우 필수 입력, 그 외 시장가 거래유형 설정 시 입력 값은 빈 값 처리 |
| `stop_pric` | STOP가격 |  | 12 | trde_tp가 34(STOP LIMIT) 또는 35(STOP)인 경우 필수 입력, 그 외 거래유형(지정가,시장가 등) 설정 시 입력 값은 무시되거나 빈 값처리. |
| `trde_tp` | 매매구분 | Y | 2 | 00:지정가 03시장가 26:VWAP지정가 27:TWAP지정가 30:LOC 33:MOC 36:VWAP시장가 37:TWAP시장가 35:STOP 34:STOP LIMIT |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `stk_nm` | 종목명 | 50 |   |
| `ord_no` | 주문번호 | 9 | 취소 혹은 정정 주문 시 사용 |
| `poss_qty` | 보유수량 | 12 |   |
| `tdy_resel_usedq` | 금일재매도사용수량 | 12 |   |
| `pred_resel_usedq` | 전일재매도사용수량 | 12 |   |

<a id="ust20002"></a>

## `ust20002` · `modify_order()` — 미국주식 정정 주문

미국주식 정정 주문 (US Stock Modify Order) · `POST /api/us/ordr`

```python
api.us.order.modify_order(orig_ord_no=..., stex_tp=..., stk_cd=...)
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `orig_ord_no` | 원주문번호 | Y | 9 | 주문 요청 응답 결과로 받은 ord_no를 설정 |
| `stex_tp` | 거래소구분 | Y |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `stk_cd` | 종목코드 | Y | 12 |   |
| `mdfy_uv` | 정정단가 |  | 12 |   |
| `stop_pric` | STOP가격 |  | 12 | 원주문 trde_tp가 34(STOP LIMIT) 또는 35(STOP)인 경우 필수 입력, 그 외 거래유형(지정가 등) 설정 시 입력 값은 무시되거나 빈 값처리. |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `stk_nm` | 종목명 | 50 |   |
| `ord_no` | 주문번호 | 9 | 취소 혹은 정정 주문 시 사용 |
| `fc_entra` | 외화예수금 | 12 |   |
| `tdy_rebuy_useda` | 금일재매수사용금액 | 12 |   |
| `pred_rebuy_useda` | 전일재매수사용금액 | 12 |   |
| `trst_prof_ch` | 사용증거금 | 12 |   |
| `mdfy_ord_qty` | 정정주문수량 | 12 |   |

<a id="ust20003"></a>

## `ust20003` · `cancel_order()` — 미국주식 취소 주문

미국주식 취소 주문 (US Stock Cancel Order) · `POST /api/us/ordr`

```python
api.us.order.cancel_order(orig_ord_no=..., stex_tp=..., stk_cd=...)
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `orig_ord_no` | 원주문번호 | Y | 9 | 주문 요청 응답 결과로 받은 ord_no를 설정 |
| `stex_tp` | 거래소구분 | Y |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `stk_cd` | 종목코드 | Y | 12 |   |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `stk_nm` | 종목명 | 50 |   |
| `ord_no` | 주문번호 | 9 |   |
| `cncl_ord_qty` | 취소주문수량 | 12 |   |

<a id="ust31490"></a>

## `ust31490` · `orderable_quantity()` — 미국주식 주문가능수량(종목/증거금률별)

미국주식 주문가능수량(종목/증거금률별) (US Orderable Quantity (by Stock/Margin Rate)) · `POST /api/us/ordr`

```python
api.us.order.orderable_quantity(stk_cd=..., uv=...)
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `stex_tp` | 거래소구분 |  | 2 | NA :AMEX, ND :NASDAQ, NY:NYSE |
| `stk_cd` | 종목코드 | Y | 12 |   |
| `uv` | 매수가격 | Y | 12 |   |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `stk_profa_rt` | 종목증거금율 | 15 |   |
| `profa_rt` | 계좌증거금율 | 15 |   |
| `aplc_rt` | 적용증거금율 | 15 |   |
| `krw_ord_rqst_yn` | 원화주문신청여부 | 1 | Y, N |
| `krw_ord_alowa_50` | 증거금50%종목 원화주문가능금액 | 12 | 소수점 둘째 자리까지 포맷된 숫자 |
| `krw_ord_alowq_50` | 증거금50%종목 원화주문가능수량 | 12 | 단위: 1주, 좌측 0-padding 처리된 12자리 숫자 |
| `ord_alowa_50` | 증거금50%종목 주문가능금액 | 12 | 소수점 둘째 자리까지 포맷된 숫자 |
| `ord_alowq_50` | 증거금50%종목 주문가능수량 | 12 | 단위: 1주, 좌측 0-padding 처리된 12자리 숫자 |
| `pred_rebuy_alowa_50` | 증거금50%종목 전일재사용금액 | 12 | 소수점 둘째 자리까지 포맷된 숫자 |
| `tdy_rebuy_alowa_50` | 증거금50%종목 금일재사용금액 | 12 | 단위: 1주, 좌측 0-padding 처리된 12자리 숫자 |
| `krw_ord_alowa_100` | 증거금100%종목원화주문가능금액 | 12 | 소수점 둘째 자리까지 포맷된 숫자 |
| `krw_ord_alowq_100` | 증거금100%종목원화주문가능수량 | 12 | 단위: 1주, 좌측 0-padding 처리된 12자리 숫자 |
| `ord_alowa_100` | 증거금100%종목 주문가능금액 | 12 | 소수점 둘째 자리까지 포맷된 숫자 |
| `ord_alowq_100` | 증거금100%종목 주문가능수량 | 12 | 단위: 1주, 좌측 0-padding 처리된 12자리 숫자 |
| `pred_rebuy_alowa_100` | 증거금100%종목 전일재사용금액 | 12 | 소수점 둘째 자리까지 포맷된 숫자 |
| `tdy_rebuy_alowa_100` | 증거금100%종목 금일재사용금액 | 12 | 단위: 1주, 좌측 0-padding 처리된 12자리 숫자 |
| `min_krw_ord_alowa` | 미수불가 원화주문가능금액 | 12 | 소수점 둘째 자리까지 포맷된 숫자 |
| `min_krw_ord_alowq` | 미수불가 원화주문가능수량 | 12 | 단위: 1주, 좌측 0-padding 처리된 12자리 숫자 |
| `min_ord_alowa` | 미수불가 주문가능금액 | 12 | 소수점 둘째 자리까지 포맷된 숫자 |
| `min_ord_alowq` | 미수불가 주문가능수량 | 12 | 단위: 1주, 좌측 0-padding 처리된 12자리 숫자 |
| `min_pred_rebuy_alowa` | 미수불가 전일재사용금액 | 12 | 소수점 둘째 자리까지 포맷된 숫자 |
| `min_tdy_rebuy_alowa` | 미수불가 금일재사용금액 | 12 | 소수점 둘째 자리까지 포맷된 숫자 |
| `krw_entra` | 원화예수금 | 12 | 단위: 원, 좌측 0-padding 처리된 12자리 숫자 |
| `fc_entra` | 외화예수금 | 12 | 소수점 둘째 자리까지 포맷된 숫자 |
| `fc_uncl_amt` | 외화미수금 | 12 | 소수점 둘째 자리까지 포맷된 숫자 |
| `ord_alowa` | 주문가능현금 | 12 | 소수점 둘째 자리까지 포맷된 숫자 |
| `krw_ord_set_amt` | 해외원화주문설정금 | 12 | 단위: 원, 좌측 0-padding 처리된 12자리 숫자 |
| `krw_ord_evlt_amt` | 해외원화주문평가금 | 12 | 소수점 둘째 자리까지 포맷된 숫자 |
| `crnc_code` | 통화 | 3 |   |
