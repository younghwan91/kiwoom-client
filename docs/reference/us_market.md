---
seo_title: "키움 REST API 미국주식 시세 TR 요청·응답 필드 — api.us.market"
description: "키움증권 REST API 미국주식 시세 TR 5개(usa20100·usa20101·usa20150 등)의 요청·응답 필드 ID·한글명·필수·길이·설명과 kiwoom-client 파이썬 호출 예."
---

<!-- 자동 생성 파일 — 손으로 고치지 마세요. `python scripts/gen_docs.py` 가 TR 카탈로그(kiwoom_client.spec)로 다시 만듭니다. -->

# `api.us.market` — 미국주식 시세 (US Market)

요청·응답 필드는 키움 공식 REST API 명세에서 만든 TR 카탈로그([출처·라이선스](https://github.com/younghwan91/kiwoom-client/blob/main/src/kiwoom_client/spec/SOURCE.md), Apache-2.0)에서 옮긴 필드 ID·한글명·필수·길이·설명입니다. 뜻이 애매하면 [키움 REST API 포털](https://openapi.kiwoom.com)이 기준입니다(자주 쓰는 코드값은 `kiwoom_client.codes`). 값은 모두 문자열로 넘깁니다.

공통 헤더(`api-id`·`cont-yn`·`next-key`·`authorization`)는 라이브러리가 채웁니다 — 연속조회는 메서드의 `cont_yn`·`next_key` 인자나 `request_all()` 을 쓰세요.

> 미국주식(`api.us.*`)은 **실서버 미검증**입니다 (not yet verified against the live server). MCP 서버는 미국주식 엔드포인트를 도구로 내놓지 않습니다.

| api_id | 메서드 | 이름 |
|---|---|---|
| [`usa20100`](#usa20100) | `current_price()` | 미국주식 현재가 종목정보 |
| [`usa20101`](#usa20101) | `order_book()` | 미국주식 현재가 10호가 |
| [`usa20150`](#usa20150) | `trade_details()` | 미국주식 상세 체결내역 |
| [`usa20151`](#usa20151) | `daily_trades()` | 미국주식 일별 체결내역 |
| [`usa20590`](#usa20590) | `daily_prices()` | 미국주식 일별주가 |

<a id="usa20100"></a>

## `usa20100` · `current_price()` — 미국주식 현재가 종목정보

미국주식 현재가 종목정보 (US Current Price and Stock Info) · `POST /api/us/mrkcond`

```python
api.us.market.current_price(stex_tp=..., stk_cd=...)
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `stex_tp` | 거래소구분 | Y |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `stk_cd` | 종목코드 | Y |  |   |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `stex_tp` | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `stk_cd` | 종목코드 |  |   |
| `stk_nm` | 종목명 |  |   |
| `stk_enm` | 종목영문명 |  |   |
| `52wk_hgst_pric` | 52주 최고가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `52wk_hgst_pric_pre_rt` | 52주 최고가 대비율 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `52wk_hgst_pric_dt` | 52주 최고가일 |  | YYYYMMDD |
| `52wk_lwst_pric` | 52주 최저가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `52wk_lwst_pric_pre_rt` | 52주 최저가 대비율 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `52wk_lwst_pric_dt` | 52주 최저가일 |  | YYYYMMDD |
| `stk_cnt` | 주식수 |  | 단위: 1주 |
| `mac` | 시가총액 |  | 단위: 천USD |
| `setl_mm` | 결산월 |  |   |
| `lg_inds_cd` | 대업종구분 |  |   |
| `sm_inds_cd` | 소업종구분 |  |   |
| `cur_prc` | 현재가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `pred_pre_sig` | 전일대비기호 |  | 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락 |
| `pred_pre` | 전일대비 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `flu_rt` | 등락률 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `acc_trde_qty` | 누적거래량 |  | 단위: 1주 |
| `oyr_hgst` | 연중최고가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `oyr_hgst_dt` | 연중최고가일 |  | YYYYMMDD |
| `oyr_hgst_pre_rt` | 연중최고가 대비율 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `oyr_lwst` | 연중최저가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `oyr_lwst_dt` | 연중최저가일 |  | YYYYMMDD |
| `oyr_lwst_pre_rt` | 연중최저가 대비율 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `pre_open_pric` | 전일시가 |  | 단위: USD, 소수점 넷째 자리까지 포맷된 숫자 |
| `pre_high_pric` | 전일고가 |  | 단위: USD, 소수점 넷째 자리까지 포맷된 숫자 |
| `pre_low_pric` | 전일저가 |  | 단위: USD, 소수점 넷째 자리까지 포맷된 숫자 |
| `base_close_pric` | 전일종가 |  | 단위: USD, 소수점 넷째 자리까지 포맷된 숫자 |
| `upl_pric` | 상한가 |  | 단위: USD, 소수점 넷째 자리까지 포맷된 숫자 |
| `lst_pric` | 하한가 |  | 단위: USD, 소수점 넷째 자리까지 포맷된 숫자 |
| `trde_qty_unit` | 매매수량단위 |  |   |
| `uncert_lv` | 불확실성 |  |   |
| `comp_adv_tp` | 경쟁우위 |  |   |
| `curr_unit` | 통화단위 |  |   |
| `open_pric` | 시가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `high_pric` | 고가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `low_pric` | 저가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `trd_susp_tp` | 거래정지여부 |  |   |
| `base_exrt` | 환율 |  | 소수점 둘째 자리까지 포맷된 숫자 |

<a id="usa20101"></a>

## `usa20101` · `order_book()` — 미국주식 현재가 10호가

미국주식 현재가 10호가 (US 10-Level Order Book) · `POST /api/us/mrkcond`

```python
api.us.market.order_book(stex_tp=..., stk_cd=...)
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `stex_tp` | 거래소구분 | Y |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `stk_cd` | 종목코드 | Y |  |   |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `stex_tp` | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `stk_cd` | 종목코드 |  |   |
| `stk_nm` | 종목명 |  |   |
| `stk_enm` | 종목영문명 |  |   |
| `cur_prc` | 현재가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `pred_pre` | 전일대비 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `flu_rt` | 등락률 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `trde_qty` | 거래량 |  | 단위: 1주 |
| `trde_prica` | 거래대금 |  | 단위: 천USD |
| `open_pric` | 시가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `high_pric` | 고가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `low_pric` | 저가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `bid_tm` | 호가시간 |  | HH:mm |
| `dt` | 일자 |  | YYYYMMDD |
| `pred_pre_sig` | 전일대비기호 |  | 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락 |
| `fpr_sel_bid` | 최우선매도호가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `fpr_buy_bid` | 최우선매수호가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `pre_trde_rt` | 전일거래대비 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `trde_tern_rt` | 거래회전율 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `sel_1bid` | 매도1호가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `sel_2bid` | 매도2호가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `sel_3bid` | 매도3호가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `sel_4bid` | 매도4호가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `sel_5bid` | 매도5호가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `sel_6bid` | 매도6호가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `sel_7bid` | 매도7호가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `sel_8bid` | 매도8호가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `sel_9bid` | 매도9호가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `sel_10bid` | 매도10호가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `buy_1bid` | 매수1호가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `buy_2bid` | 매수2호가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `buy_3bid` | 매수3호가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `buy_4bid` | 매수4호가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `buy_5bid` | 매수5호가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `buy_6bid` | 매수6호가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `buy_7bid` | 매수7호가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `buy_8bid` | 매수8호가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `buy_9bid` | 매수9호가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `buy_10bid` | 매수10호가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `sel_1bid_req` | 매도1호가잔량 |  | 단위: 1주 |
| `sel_2bid_req` | 매도2호가잔량 |  | 단위: 1주 |
| `sel_3bid_req` | 매도3호가잔량 |  | 단위: 1주 |
| `sel_4bid_req` | 매도4호가잔량 |  | 단위: 1주 |
| `sel_5bid_req` | 매도5호가잔량 |  | 단위: 1주 |
| `sel_6bid_req` | 매도6호가잔량 |  | 단위: 1주 |
| `sel_7bid_req` | 매도7호가잔량 |  | 단위: 1주 |
| `sel_8bid_req` | 매도8호가잔량 |  | 단위: 1주 |
| `sel_9bid_req` | 매도9호가잔량 |  | 단위: 1주 |
| `sel_10bid_req` | 매도10호가잔량 |  | 단위: 1주 |
| `buy_1bid_req` | 매수1호가잔량 |  | 단위: 1주 |
| `buy_2bid_req` | 매수2호가잔량 |  | 단위: 1주 |
| `buy_3bid_req` | 매수3호가잔량 |  | 단위: 1주 |
| `buy_4bid_req` | 매수4호가잔량 |  | 단위: 1주 |
| `buy_5bid_req` | 매수5호가잔량 |  | 단위: 1주 |
| `buy_6bid_req` | 매수6호가잔량 |  | 단위: 1주 |
| `buy_7bid_req` | 매수7호가잔량 |  | 단위: 1주 |
| `buy_8bid_req` | 매수8호가잔량 |  | 단위: 1주 |
| `buy_9bid_req` | 매수9호가잔량 |  | 단위: 1주 |
| `buy_10bid_req` | 매수10호가잔량 |  | 단위: 1주 |
| `sel_1bid_jub_pre` | 매도1호가직전대비 |  |   |
| `sel_2bid_jub_pre` | 매도2호가직전대비 |  |   |
| `sel_3bid_jub_pre` | 매도3호가직전대비 |  |   |
| `sel_4bid_jub_pre` | 매도4호가직전대비 |  |   |
| `sel_5bid_jub_pre` | 매도5호가직전대비 |  |   |
| `sel_6bid_jub_pre` | 매도6호가직전대비 |  |   |
| `sel_7bid_jub_pre` | 매도7호가직전대비 |  |   |
| `sel_8bid_jub_pre` | 매도8호가직전대비 |  |   |
| `sel_9bid_jub_pre` | 매도9호가직전대비 |  |   |
| `sel_10bid_jub_pre` | 매도10호가직전대비 |  |   |
| `buy_1th_pre_req_pre` | 매수1차선잔량대비 |  |   |
| `buy_1bid_jub_pre` | 매수1호가직전대비 |  |   |
| `buy_2bid_jub_pre` | 매수2호가직전대비 |  |   |
| `buy_3bid_jub_pre` | 매수3호가직전대비 |  |   |
| `buy_4bid_jub_pre` | 매수4호가직전대비 |  |   |
| `buy_5bid_jub_pre` | 매수5호가직전대비 |  |   |
| `buy_6bid_jub_pre` | 매수6호가직전대비 |  |   |
| `buy_7bid_jub_pre` | 매수7호가직전대비 |  |   |
| `buy_8bid_jub_pre` | 매수8호가직전대비 |  |   |
| `buy_9bid_jub_pre` | 매수9호가직전대비 |  |   |
| `buy_10bid_jub_pre` | 매수10호가직전대비 |  |   |
| `tot_sel_req` | 총매도잔량 |  | 단위: 1주 |
| `sel_bid_tot_req_jub_pre` | 매도호가총잔량직전대비 |  |   |
| `tot_buy_req` | 총매수잔량 |  | 단위: 1주 |
| `buy_bid_tot_req_jub_pre` | 매수호가총잔량직전대비 |  |   |
| `netprps_req` | 순매수잔량 |  | 단위: 1주 |
| `netslmt_req` | 순매도잔량 |  | 단위: 1주 |
| `upl_pric` | 상한가 |  | 단위: USD, 소수점 넷째 자리까지 포맷된 숫자 |
| `base_pric` | 기준가 |  | 단위: USD, 소수점 넷째 자리까지 포맷된 숫자 |

<a id="usa20150"></a>

## `usa20150` · `trade_details()` — 미국주식 상세 체결내역

미국주식 상세 체결내역 (US Detailed Trades) · `POST /api/us/mrkcond`

```python
api.us.market.trade_details(stex_tp=..., stk_cd=...)
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `stex_tp` | 거래소구분 | Y |  | NA:AMEX,ND:NASDAQ,NY:NYSE |
| `stk_cd` | 종목코드 | Y |  |   |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].cur_prc` | 현재가, 종가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].pred_pre` | 전일대비 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].flu_rt` | 등락률 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].trde_qty` | 거래량 |  | 단위: 1주, 부호가 포함된 숫자 |
| `result_list[].cntr_tm` | 체결시간 |  | HHmmss |
| `result_list[].pred_pre_sig` | 전일대비기호 |  | 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락 |

<a id="usa20151"></a>

## `usa20151` · `daily_trades()` — 미국주식 일별 체결내역

미국주식 일별 체결내역 (US Daily Trades) · `POST /api/us/mrkcond`

```python
api.us.market.daily_trades(stex_tp=..., stk_cd=...)
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `stex_tp` | 거래소구분 | Y |  | NA:AMEX,ND:NASDAQ,NY:NYSE |
| `stk_cd` | 종목코드 | Y |  |   |
| `base_dt` | 기준일자 |  |  | 기준일자 이전 내역 조회 |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].dt` | 일자 |  | YYYYMMDD |
| `result_list[].cur_prc` | 현재가, 종가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].pred_pre_sig` | 전일대비기호 |  | 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락 |
| `result_list[].pred_pre` | 전일대비 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].flu_rt` | 등락률 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].acc_trde_qty` | 누적거래량 |  | 단위: 1주 |

<a id="usa20590"></a>

## `usa20590` · `daily_prices()` — 미국주식 일별주가

미국주식 일별주가 (US Daily Prices) · `POST /api/us/mrkcond`

```python
api.us.market.daily_prices()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `stex_tp` | 거래소구분 |  |  | NA:AMEX,ND:NASDAQ,NY:NYSE |
| `stk_cd` | 종목코드 |  |  |   |
| `base_dt` | 기준일자 |  |  | 기준일자 이전 내역 조회 |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].dt` | 일자 |  | YYYYMMDD |
| `result_list[].cur_prc` | 현재가(종가) |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].pred_pre_sig` | 전일대비기호 |  | 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락 |
| `result_list[].pred_pre` | 전일대비 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].flu_rt` | 등락률 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].acc_trde_qty` | 누적거래량 |  | 단위: 1주 |
| `result_list[].trde_prica` | 누적금액 |  | 단위: 천USD |
| `result_list[].open_pric` | 시가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].high_pric` | 고가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].low_pric` | 저가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].base_pric` | 기준가 |  | 단위: USD, 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].base_open_flu_rt` | 기준가대비 시가등락율 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].base_high_flu_rt` | 기준가대비 고가등락율 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].base_low_flu_rt` | 기준가대비 저가등락율 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
