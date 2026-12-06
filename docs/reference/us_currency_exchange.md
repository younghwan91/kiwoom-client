---
seo_title: "키움 REST API 미국주식 환전 TR 요청·응답 필드 — api.us.currency_exchange"
description: "키움증권 REST API 미국주식 환전 TR 3개(ust31300·ust31301·ust31302)의 요청·응답 필드 ID·한글명·필수·길이와 kiwoom-client 파이썬 호출 예."
---

<!-- 자동 생성 파일 — 손으로 고치지 마세요. `python scripts/gen_docs.py` 가 TR 카탈로그(kiwoom_client.spec)로 다시 만듭니다. -->

# `api.us.currency_exchange` — 미국주식 환전 (US Currency exchange)

요청·응답 필드는 키움 공식 REST API 명세에서 만든 TR 카탈로그([출처·라이선스](https://github.com/younghwan91/kiwoom-client/blob/main/src/kiwoom_client/spec/SOURCE.md))에서 옮긴 필드 ID·한글명·필수·길이입니다. 필드 설명·코드값은 싣지 않으니 [키움 REST API 포털](https://openapi.kiwoom.com) 문서를 보세요(자주 쓰는 코드값은 `kiwoom_client.codes`). 값은 모두 문자열로 넘깁니다.

공통 헤더(`api-id`·`cont-yn`·`next-key`·`authorization`)는 라이브러리가 채웁니다 — 연속조회는 메서드의 `cont_yn`·`next_key` 인자나 `request_all()` 을 쓰세요.

> ⚠️ `ust31302` 는 `is_mock=False`(기본값)면 실계좌에서 실제로 환전합니다.

> 미국주식(`api.us.*`)은 **실서버 미검증**입니다 (not yet verified against the live server). MCP 서버는 미국주식 엔드포인트를 도구로 내놓지 않습니다.

| api_id | 메서드 | 이름 |
|---|---|---|
| [`ust31300`](#ust31300) | `estimated_exchange_amount()` | 환전 예상 금액 조회 |
| [`ust31301`](#ust31301) | `exchange_rate()` | 환율 조회 |
| [`ust31302`](#ust31302) | `request_exchange()` | 환전 신청 |

<a id="ust31300"></a>

## `ust31300` · `estimated_exchange_amount()` — 환전 예상 금액 조회

환전 예상 금액 조회 (Estimated Exchange Amount) · `POST /api/us/exchange`

```python
api.us.currency_exchange.estimated_exchange_amount(exch_tp=...)
```

**요청**

| 필드 | 한글명 | 필수 | 길이 |
|---|---|:---:|---:|
| `exch_tp` | 환전구분 | Y | 1 |
| `fc_exmn_amt` | 매도통화기준 환전금액 |  | 12 |

**응답**

| 필드 | 한글명 | 길이 |
|---|---|---:|
| `sell_aplc_exrt` | 매도적용환율 | 12 |
| `buy_aplc_exrt` | 매수적용환율 | 12 |
| `aplc_exrt` | 적용환율 | 12 |
| `sell_crnc_entra_nowrm` | 매도통화예수금금잔 | 17 |
| `sell_crnc_ch_uncla_nowrm` | 매도통화현금미수금금잔 | 17 |
| `sell_crnc_etc_loana_nowrm` | 매도통화기타대여금금잔 | 17 |
| `sell_crnc_exmn_alow_amt` | 매도통화환전가능금액 | 17 |
| `buy_crnc_entra_nowrm` | 매수통화예수금금잔 | 17 |
| `buy_crnc_ch_uncla_nowrm` | 매수통화현금미수금금잔 | 17 |
| `buy_crnc_etc_loana_nowrm` | 매수통화기타대여금금잔 | 17 |
| `buy_crnc_exmn_alow_amt` | 매수통화환전가능금액 | 17 |
| `krw_uncl_amt` | 원화미수금액 | 15 |
| `sell_expc_amt` | 매도예상금액 | 17 |
| `buy_expc_amt` | 매수예상금액 | 17 |

<a id="ust31301"></a>

## `ust31301` · `exchange_rate()` — 환율 조회

환율 조회 (Exchange Rate) · `POST /api/us/exchange`

```python
api.us.currency_exchange.exchange_rate(exch_tp=...)
```

**요청**

| 필드 | 한글명 | 필수 | 길이 |
|---|---|:---:|---:|
| `exch_tp` | 환전구분 | Y | 1 |

**응답**

| 필드 | 한글명 | 길이 |
|---|---|---:|
| `sell_aplc_exrt` | 매도적용환율 | 12 |
| `buy_aplc_exrt` | 매수적용환율 | 12 |
| `aplc_exrt` | 적용환율 | 12 |
| `exrt_tp_nm` | 환율구분명 | 40 |
| `spcl_bf_exrt` | 우대율 적용 전 환율 | 12 |
| `exrt_spcl_rt` | 환율우대율 | 12 |

<a id="ust31302"></a>

## `ust31302` · `request_exchange()` — 환전 신청

환전 신청 (Currency Exchange Request) · `POST /api/us/exchange`

```python
api.us.currency_exchange.request_exchange(exch_tp=..., fc_exmn_amt=...)
```

**요청**

| 필드 | 한글명 | 필수 | 길이 |
|---|---|:---:|---:|
| `exch_tp` | 환전구분 | Y | 1 |
| `fc_exmn_amt` | 매도통화기준 환전금액 | Y | 12 |

**응답**

| 필드 | 한글명 | 길이 |
|---|---|---:|
| `sell_aplc_exrt` | 매도적용환율 | 12 |
| `buy_aplc_exrt` | 매수적용환율 | 12 |
| `aplc_exrt` | 적용환율 | 12 |
| `entra_prerm` | 예수금전잔 | 15 |
| `ch_uncla_prerm` | 현금미수금전잔 | 15 |
| `etc_loana_prerm` | 기타대여금전잔 | 15 |
| `entra_nowrm` | 예수금금잔 | 15 |
| `ch_uncla_nowrm` | 현금미수금금잔 | 15 |
| `etc_loana_nowrm` | 기타대여금금잔 | 15 |
| `krw_exmn_alow_amt` | 원화환전가능금액 | 15 |
| `ch_uncl_rpym_amt` | 현금미수변제금 | 15 |
| `ch_uncl_dlfe` | 현금미수연체료 | 15 |
| `etc_loan_npay_rpym_amt` | 기타대여미납변제금 | 15 |
| `etc_loan_npay_dlfe` | 기타대여미납연체료 | 15 |
| `fc_entra_prerm` | 외화예수금전잔 | 12 |
| `fc_ch_uncla_prerm` | 외화현금미수금전잔 | 12 |
| `fc_etc_loana_prerm` | 외화기타대여금전잔 | 12 |
| `fc_entra_nowrm` | 외화예수금금잔 | 12 |
| `fc_ch_uncla_nowrm` | 외화현금미수금금잔 | 12 |
| `fc_etc_loana_nowrm` | 외화기타대여금금잔 | 12 |
| `fc_exmn_alow_amt` | 외화환전가능금액 | 12 |
| `fc_ch_uncl_rpym_amt` | 외화현금미수변제금 | 12 |
| `fc_ch_uncl_dlfe` | 외화현금미수연체료 | 12 |
| `fc_etc_loan_npay_rpym_amt` | 외화기타대여미납변제금 | 12 |
| `fc_etc_loan_npay_dlfe` | 외화기타대여미납연체료 | 12 |
| `krw_exmn_amt` | 원화환전금액 | 15 |
| `sell_fc_amt` | 매도외화금액 | 17 |
| `buy_fc_amt` | 매수외화금액 | 17 |
