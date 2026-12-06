---
seo_title: "키움 REST API 미국주식 순위정보 TR 요청·응답 필드 — api.us.ranking"
description: "키움증권 REST API 미국주식 순위정보 TR 35개(usa01980·usa01990·usa20510 등)의 요청·응답 필드 ID·한글명·필수·길이·설명과 kiwoom-client 파이썬 호출 예."
---

<!-- 자동 생성 파일 — 손으로 고치지 마세요. `python scripts/gen_docs.py` 가 TR 카탈로그(kiwoom_client.spec)로 다시 만듭니다. -->

# `api.us.ranking` — 미국주식 순위정보 (US Ranking)

요청·응답 필드는 키움 공식 REST API 명세에서 만든 TR 카탈로그([출처·라이선스](https://github.com/younghwan91/kiwoom-client/blob/main/src/kiwoom_client/spec/SOURCE.md), Apache-2.0)에서 옮긴 필드 ID·한글명·필수·길이·설명입니다. 뜻이 애매하면 [키움 REST API 포털](https://openapi.kiwoom.com)이 기준입니다(자주 쓰는 코드값은 `kiwoom_client.codes`). 값은 모두 문자열로 넘깁니다.

공통 헤더(`api-id`·`cont-yn`·`next-key`·`authorization`)는 라이브러리가 채웁니다 — 연속조회는 메서드의 `cont_yn`·`next_key` 인자나 `request_all()` 을 쓰세요.

> 미국주식(`api.us.*`)은 **실서버 미검증**입니다 (not yet verified against the live server). MCP 서버는 미국주식 엔드포인트를 도구로 내놓지 않습니다.

| api_id | 메서드 | 이름 |
|---|---|---|
| [`usa01980`](#usa01980) | `realtime_lookup_rank()` | 미국주식 실시간 종목 조회 순위 |
| [`usa01990`](#usa01990) | `top_watchlist_registrations()` | 미국주식 관심종목 등록 상위 |
| [`usa20510`](#usa20510) | `top_period_change()` | 미국주식 기간별 등락률상위(주식/업종) |
| [`usa20511`](#usa20511) | `top_period_change_etf()` | 미국주식 기간별 등락률상위(ETF) |
| [`usa20512`](#usa20512) | `top_period_change_watchlist()` | 미국주식 기간별 등락률상위(관심종목) |
| [`usa20530`](#usa20530) | `top_volume_today()` | 미국주식 당일 거래량 상위(주식/업종) |
| [`usa20531`](#usa20531) | `top_volume_today_etf()` | 미국주식 당일 거래량 상위(ETF) |
| [`usa20540`](#usa20540) | `top_trade_value_today()` | 미국주식 당일 거래대금 상위(주식/업종) |
| [`usa20541`](#usa20541) | `top_trade_value_today_etf()` | 미국주식 당일 거래대금 상위(ETF) |
| [`usa20550`](#usa20550) | `top_market_cap()` | 미국주식 시가총액상위(주식/업종) |
| [`usa20551`](#usa20551) | `top_market_cap_etf()` | 미국주식 시가총액상위(ETF) |
| [`usa20880`](#usa20880) | `kiwoom_top_traded()` | 키움 거래 상위 종목(미국주식) |
| [`usa20881`](#usa20881) | `kiwoom_top_traded_etf()` | 키움 거래 상위 종목(미국 ETF) |
| [`usa20910`](#usa20910) | `top_change_vs_prev_close()` | 미국주식 전일대비 등락률상위(주식/업종) |
| [`usa20911`](#usa20911) | `top_change_vs_prev_close_etf()` | 미국주식 전일대비 등락률상위(ETF) |
| [`usa20920`](#usa20920) | `top_change_vs_open()` | 미국주식 시가대비 등락률상위(주식/업종) |
| [`usa20921`](#usa20921) | `top_change_vs_open_etf()` | 미국주식 시가대비 등락률상위(ETF) |
| [`usa20922`](#usa20922) | `top_change_vs_open_watchlist()` | 미국주식 시가대비 등락률상위(관심종목) |
| [`usa20940`](#usa20940) | `top_cumulative_change()` | 미국주식 누적 등락률 상위(주식/업종) |
| [`usa20941`](#usa20941) | `top_cumulative_change_etf()` | 미국주식 누적 등락률 상위(ETF) |
| [`usa20960`](#usa20960) | `top_prev_day_trading()` | 미국주식 전일 거래상위(주식/업종) |
| [`usa20961`](#usa20961) | `top_prev_day_trading_etf()` | 미국주식 전일 거래상위(ETF) |
| [`usa24110`](#usa24110) | `change_vs_high_low()` | 미국주식 최고최저가대비 상승하락(주식/업종) |
| [`usa24111`](#usa24111) | `change_vs_high_low_etf()` | 미국주식 최고최저가대비 상승하락(ETF) |
| [`usa24120`](#usa24120) | `rise_fall_on_date()` | 미국주식 특정일자 상승/하락 (주식/업종) |
| [`usa24121`](#usa24121) | `rise_fall_on_date_etf()` | 미국주식 특정일자 상승/하락(ETF) |
| [`usa24150`](#usa24150) | `top_turnover()` | 미국주식 회전율 상위(주식/업종) |
| [`usa24151`](#usa24151) | `top_turnover_etf()` | 미국주식 회전율 상위(ETF) |
| [`usa24160`](#usa24160) | `consecutive_rise_fall()` | 미국주식 연속상승/하락 순위(주식/업종) |
| [`usa24161`](#usa24161) | `consecutive_rise_fall_etf()` | 미국주식 연속상승/하락 순위(ETF) |
| [`usa24162`](#usa24162) | `consecutive_rise_fall_watchlist()` | 미국주식 연속상승/하락 순위(관심종목) |
| [`usa24200`](#usa24200) | `top_order_book_remaining()` | 미국주식 호가잔량상위(주식/업종) |
| [`usa24201`](#usa24201) | `top_order_book_remaining_etf()` | 미국주식 호가잔량상위(ETF) |
| [`usa24290`](#usa24290) | `top_day_session_disparity()` | 미국주식 주간거래 괴리율 상위(주식/업종) |
| [`usa24291`](#usa24291) | `top_day_session_disparity_etf()` | 미국주식 주간거래 괴리율 상위(ETF) |

<a id="usa01980"></a>

## `usa01980` · `realtime_lookup_rank()` — 미국주식 실시간 종목 조회 순위

미국주식 실시간 종목 조회 순위 (US Real-time Most Viewed Stocks) · `POST /api/us/rkinfo`

```python
api.us.ranking.realtime_lookup_rank()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `svc_type` | 서비스 유형 |  | 4 | B286:30초,B281:1분,B282:10분,B283:1시간,B284:당일 |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `base_date` | 기준날짜 | 8 | YYYYMMDD |
| `base_time` | 기준시간 | 6 | HHmmss |
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].rank` | 종목순위 | 2 |   |
| `result_list[].stk_cd` | 종목코드 | 16 |   |
| `result_list[].stk_nm` | 종목명 | 40 |   |
| `result_list[].sign` | 등락부호 | 1 | +: 상승, -:하락, '': 보합 |
| `result_list[].chg_val` | 직전대비 순위변화값 | 2 |   |
| `result_list[].curr_pric` | 현재가 | 16 | 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].sign_for_gjga` | 기준가대비 부호 | 1 | +: 상승, -:하락, '': 보합 |
| `result_list[].diff_rate_for_gjga` | 기준가대비 등락률 | 10 | 단위: %, 소수점 넷째 자리까지 포맷된 백분율 |
| `result_list[].sign_for_prev` | 직전기준대비 부호 | 1 | +: 상승, -:하락, '': 보합 |
| `result_list[].diff_rate_for_prev` | 직전기준대비 등락률 | 10 | 단위: %, 소수점 넷째 자리까지 포맷된 백분율 |
| `result_list[].stex_tp` | 거래소구분 | 2 | ND:NASDAQ,NY:NYSE,NA:AMEX |

<a id="usa01990"></a>

## `usa01990` · `top_watchlist_registrations()` — 미국주식 관심종목 등록 상위

미국주식 관심종목 등록 상위 (US Top Watchlist Registrations) · `POST /api/us/rkinfo`

```python
api.us.ranking.top_watchlist_registrations()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `dt_unit_tp` | 일,주,월단위구분 |  |  | D:일,W:주,M:월 |
| `stk_tp` | 시장구분 |  |  | A:전체,S:주식,E:ETF |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].rank` | 순위 |  |   |
| `result_list[].rank_flu_sig` | 순위등락부호 |  | +:상승, -:하락, 0:순위변동없음 , N:신규진입 |
| `result_list[].rank_flu` | 순위등락폭 |  | 부호가 포함된 숫자 |
| `result_list[].stex_tp` | 거래소구분 |  | ND:NASDAQ,NY:NYSE,NA:AMEX |
| `result_list[].stk_cd` | 종목코드 |  |   |
| `result_list[].stk_nm` | 종목명 |  |   |
| `result_list[].stk_enm` | 종목영문명 |  |   |
| `result_list[].cur_prc` | 현재가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].pred_pre_sig` | 전일거래량대비 |  | 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락 |
| `result_list[].pred_pre` | 전일대비 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].flu_rt` | 등락률 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |

<a id="usa20510"></a>

## `usa20510` · `top_period_change()` — 미국주식 기간별 등락률상위(주식/업종)

미국주식 기간별 등락률상위(주식/업종) (US Top Change Rate by Period (Stock/Sector)) · `POST /api/us/rkinfo`

```python
api.us.ranking.top_period_change()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `stex_tp` | 거래소구분 |  |  | 0:전체,1:NYSE,2:NASDAQ,3:AMEX |
| `inds_cd` | 업종코드 |  |  | 000:전체, usa10101 API 참고, stk_tp(종목구분) 1일 경우 |
| `stk_tp` | 종목구분 |  |  | 0:전체,1:주식 |
| `stk_cnd` | 종목조건 |  |  | 0:전체,1:증100%,2:증50% |
| `tm` | n일전 구분 |  |  | 1:전일 5:5일 10:10일 30:30일,기본값:1 |
| `trde_qty_tp` | 거래량조건 |  |  | 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만 이상) |
| `pric_cnd` | 가격조건 |  |  | 0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5:20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상 |
| `trde_prica_cnd` | 거래대금조건 |  |  | 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD, 1만단위) 이상 (ex. 50: USD 50만 이상) |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].rank` | 순위 |  |   |
| `result_list[].stex_tp` | 거래소구분 |  | ND:NASDAQ,NY:NYSE,NA:AMEX |
| `result_list[].stk_cd` | 종목코드 |  |   |
| `result_list[].stk_nm` | 종목명 |  |   |
| `result_list[].stk_enm` | 종목영문명 |  |   |
| `result_list[].stdt_base_pric` | 시작일기준가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].endt_base_pric` | 종료일기준가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].pred_pre_sig` | 전일대비기호 |  | 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락 |
| `result_list[].pred_pre` | 전일대비 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].flu_rt` | 등락률 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].stdt_trde_qty` | 시작일거래량 |  | 단위: 1주 |
| `result_list[].endt_trde_qty` | 종료일거래량 |  | 단위: 1주 |

<a id="usa20511"></a>

## `usa20511` · `top_period_change_etf()` — 미국주식 기간별 등락률상위(ETF)

미국주식 기간별 등락률상위(ETF) (US Top Change Rate by Period (ETF)) · `POST /api/us/rkinfo`

```python
api.us.ranking.top_period_change_etf()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `stex_tp` | 거래소구분 |  |  | 0:전체,1:NYSE,2:NASDAQ,3:AMEX |
| `etf_cat1` | ETF코드1 |  |  | ETF 대카테고리코드 (ETF이고 대분류일 경우 사용), usa10105 cate1 속성 참고 |
| `etf_cat2` | ETF코드2 |  |  | ETF 중카테고리코드 (ETF이고 중분류일 경우 사용), usa10105 cate2 속성 참고 |
| `stk_cnd` | 종목조건 |  |  | 0:전체,1:증100%,2:증50% |
| `tm` | n일전 구분 |  |  | 1:전일 5:5일 10:10일 30:30일,기본값:1 |
| `trde_qty_tp` | 거래량조건 |  |  | 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만 이상) |
| `pric_cnd` | 가격조건 |  |  | 0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5:20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상 |
| `trde_prica_cnd` | 거래대금조건 |  |  | 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD, 1만단위) 이상 (ex. 50: USD 50만 이상) |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].rank` | 순위 |  |   |
| `result_list[].stex_tp` | 거래소구분 |  |   |
| `result_list[].stk_cd` | 종목코드 |  |   |
| `result_list[].stk_nm` | 종목명 |  |   |
| `result_list[].stk_enm` | 종목영문명 |  |   |
| `result_list[].stdt_base_pric` | 시작일기준가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].endt_base_pric` | 종료일기준가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].pred_pre_sig` | 전일대비기호 |  | 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락 |
| `result_list[].pred_pre` | 전일대비 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].flu_rt` | 등락률 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].stdt_trde_qty` | 시작일거래량 |  | 단위: 1주 |
| `result_list[].endt_trde_qty` | 종료일거래량 |  | 단위: 1주 |

<a id="usa20512"></a>

## `usa20512` · `top_period_change_watchlist()` — 미국주식 기간별 등락률상위(관심종목)

미국주식 기간별 등락률상위(관심종목) (US Top Change Rate by Period (Watchlist)) · `POST /api/us/rkinfo`

```python
api.us.ranking.top_period_change_watchlist()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `stex_tp` | 거래소구분 |  |  | 0:전체,1:NYSE,2:NASDAQ,3:AMEX |
| `stk_cd` | 종목코드 |  |  | [{'stex_tp':'거래소구분','stk_cd':'종목코드'},...] |
| `tm` | n일전 설정 |  |  | 1:전일 5:5일 10:10일 30:30일,기본값:1 |
| `trde_qty_tp` | 거래량조건 |  |  | 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만 이상) |
| `stk_cnd` | 종목조건 |  |  | 0:전체,1:증100%,2:증50% |
| `pric_cnd` | 가격조건 |  |  | 0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5:20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상 |
| `trde_prica_cnd` | 거래대금조건 |  |  | 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD, 1만단위) 이상 (ex. 50: USD 50만 이상) |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].rank` | 순위 |  |   |
| `result_list[].stex_tp` | 거래소구분 |  | ND:NASDAQ,NY:NYSE,NA:AMEX |
| `result_list[].stk_cd` | 종목코드 |  |   |
| `result_list[].stk_nm` | 종목명 |  |   |
| `result_list[].stk_enm` | 종목영문명 |  |   |
| `result_list[].stdt_base_pric` | 시작일기준가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].endt_base_pric` | 종료일기준가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].pred_pre_sig` | 전일대비기호 |  | 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락 |
| `result_list[].pred_pre` | 전일대비 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].flu_rt` | 등락률 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].stdt_trde_qty` | 시작일거래량 |  | 단위: 1주 |
| `result_list[].endt_trde_qty` | 종료일거래량 |  | 단위: 1주 |

<a id="usa20530"></a>

## `usa20530` · `top_volume_today()` — 미국주식 당일 거래량 상위(주식/업종)

미국주식 당일 거래량 상위(주식/업종) (US Top Volume Today (Stock/Sector)) · `POST /api/us/rkinfo`

```python
api.us.ranking.top_volume_today()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `stex_tp` | 거래소 구분 |  |  | 0:전체,1:NYSE,2:NASDAQ,3:AMEX |
| `inds_cd` | 업종코드 |  |  | 000:전체, usa10101 API 참고, stk_tp(종목구분) 1일 경우 |
| `stk_tp` | 종목 구분 |  |  | 0:전체,1:주식 |
| `trde_qty_tp` | 거래량조건 |  |  | 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만 이상) |
| `qry_tp` | 정렬기준 구분 |  |  | 0:거래량상위,1:거래대금상위,2:거래회전율상위 |
| `stk_cnd` | 종목필터 구분 |  |  | 0:전체,1:증100%만보기,2:증50%만보기 |
| `pric_cnd` | 검색가격대 구분 |  |  | 0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5: 20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상 |
| `trde_prica_cnd` | 거래대금조건 |  |  | 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD, 1만단위) 이상 (ex. 50: USD 50만 이상) |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].rank` | 순위 |  |   |
| `result_list[].stex_tp` | 거래소구분 |  | ND:NASDAQ,NY:NYSE,NA:AMEX |
| `result_list[].stk_cd` | 종목코드 |  |   |
| `result_list[].stk_nm` | 종목명 |  |   |
| `result_list[].stk_enm` | 종목영문명 |  |   |
| `result_list[].cur_prc` | 현재가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].pred_pre_sig` | 전일대비기호 |  | 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락 |
| `result_list[].pred_pre` | 전일대비 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].flu_rt` | 등락률 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].acc_trde_qty` | 거래량 |  | 단위: 1주 |
| `result_list[].pred_rt` | 전일비 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].trde_prica` | 거래대금 |  | 단위: 천USD |

<a id="usa20531"></a>

## `usa20531` · `top_volume_today_etf()` — 미국주식 당일 거래량 상위(ETF)

미국주식 당일 거래량 상위(ETF) (US Top Volume Today (ETF)) · `POST /api/us/rkinfo`

```python
api.us.ranking.top_volume_today_etf()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `stex_tp` | 거래소 구분 |  |  | 0:전체,1:NYSE,2:NASDAQ,3:AMEX |
| `etf_cat1` | ETF카테고리코드1 |  |  | ETF 대카테고리코드 (ETF이고 대분류일 경우 사용), usa10105 cate1 속성 참고 |
| `etf_cat2` | ETF카테고리코드2 |  |  | ETF 중카테고리코드 (ETF이고 중분류일 경우 사용), usa10105 cate2 속성 참고 |
| `trde_qty_tp` | 거래량조건 |  |  | 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만 이상) |
| `qry_tp` | 정렬기준 구분 |  |  | 0:거래량상위,1:거래대금상위,2:거래회전율상위 |
| `stk_cnd` | 종목필터 구분 |  |  | 0:전체,1:증100%만보기,2:증50%만보기 |
| `pric_cnd` | 검색가격대 구분 |  |  | 0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5: 20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상 |
| `trde_prica_cnd` | 거래대금조건 |  |  | 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD, 1만단위) 이상 (ex. 50: USD 50만 이상) |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].rank` | 순위 |  |   |
| `result_list[].stex_tp` | 거래소구분 |  | ND:NASDAQ,NY:NYSE,NA:AMEX |
| `result_list[].stk_cd` | 종목코드 |  |   |
| `result_list[].stk_nm` | 종목명 |  |   |
| `result_list[].stk_enm` | 종목영문명 |  |   |
| `result_list[].cur_prc` | 현재가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].pred_pre_sig` | 전일대비기호 |  | 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락 |
| `result_list[].pred_pre` | 전일대비 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].flu_rt` | 등락률 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].acc_trde_qty` | 거래량 |  | 단위: 1주 |
| `result_list[].pred_rt` | 전일비 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].trde_prica` | 거래대금 |  | 단위: 천USD |

<a id="usa20540"></a>

## `usa20540` · `top_trade_value_today()` — 미국주식 당일 거래대금 상위(주식/업종)

미국주식 당일 거래대금 상위(주식/업종) (US Top Trading Value Today (Stock/Sector)) · `POST /api/us/rkinfo`

```python
api.us.ranking.top_trade_value_today()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `stex_tp` | 거래소 구분 |  |  | 0:전체,1:NYSE,2:NASDAQ,3:AMEX |
| `inds_cd` | 업종코드 |  |  | 000:전체, usa10101 API 참고, stk_tp(종목구분) 1일 경우 |
| `stk_tp` | 종목 구분 |  |  | 0:전체,1:주식 |
| `trde_qty_tp` | 거래량조건 |  |  | 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만 이상) |
| `stk_cnd` | 종목필터 구분 |  |  | 0:전체,1:증100%만보기,2:증50%만보기 |
| `pric_cnd` | 검색가격대 구분 |  |  | 0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5: 20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상 |
| `trde_prica_cnd` | 거래대금조건 |  |  | 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD, 1만단위) 이상 (ex. 50: USD 50만 이상) |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].rank` | 순위 |  |   |
| `result_list[].stex_tp` | 거래소 구분 |  | ND:NASDAQ,NY:NYSE,NA:AMEX |
| `result_list[].stk_cd` | 종목코드 |  |   |
| `result_list[].stk_nm` | 종목명 |  |   |
| `result_list[].stk_enm` | 종목영문명 |  |   |
| `result_list[].cur_prc` | 현재가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].pred_pre_sig` | 전일대비기호 |  | 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락 |
| `result_list[].pred_pre` | 전일대비 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].flu_rt` | 등락률 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].acc_trde_qty` | 거래량 |  | 단위: 1주 |
| `result_list[].pred_trde_qty` | 전일거래량 |  | 단위: 1주 |
| `result_list[].trde_prica` | 거래대금 |  | 단위: 천USD |

<a id="usa20541"></a>

## `usa20541` · `top_trade_value_today_etf()` — 미국주식 당일 거래대금 상위(ETF)

미국주식 당일 거래대금 상위(ETF) (US Top Trading Value Today (ETF)) · `POST /api/us/rkinfo`

```python
api.us.ranking.top_trade_value_today_etf()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `stex_tp` | 거래소 구분 |  |  | 0:전체,1:NYSE,2:NASDAQ,3:AMEX |
| `etf_cat1` | ETF카테고리코드1 |  |  | ETF 대카테고리코드 (ETF이고 대분류일 경우 사용), usa10105 cate1 속성 참고 |
| `etf_cat2` | ETF카테고리코드2 |  |  | ETF 중카테고리코드 (ETF이고 중분류일 경우 사용), usa10105 cate2 속성 참고 |
| `trde_qty_tp` | 거래량조건 |  |  | 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만 이상) |
| `stk_cnd` | 종목필터 구분 |  |  | 0:전체,1:증100%만보기,2:증50%만보기 |
| `pric_cnd` | 검색가격대 구분 |  |  | 0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5: 20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상 |
| `trde_prica_cnd` | 거래대금조건 |  |  | 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD, 1만단위) 이상 (ex. 50: USD 50만 이상) |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].rank` | 순위 |  |   |
| `result_list[].stex_tp` | 거래소 구분 |  |   |
| `result_list[].stk_cd` | 종목코드 |  |   |
| `result_list[].stk_nm` | 종목명 |  |   |
| `result_list[].stk_enm` | 종목영문명 |  |   |
| `result_list[].cur_prc` | 현재가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].pred_pre_sig` | 전일대비기호 |  | 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락 |
| `result_list[].pred_pre` | 전일대비 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].flu_rt` | 등락률 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].acc_trde_qty` | 거래량 |  | 단위: 1주 |
| `result_list[].pred_trde_qty` | 전일거래량 |  | 단위: 1주 |
| `result_list[].trde_prica` | 거래대금 |  | 단위: 천USD |

<a id="usa20550"></a>

## `usa20550` · `top_market_cap()` — 미국주식 시가총액상위(주식/업종)

미국주식 시가총액상위(주식/업종) (US Top Market Cap (Stock/Sector)) · `POST /api/us/rkinfo`

```python
api.us.ranking.top_market_cap()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `stex_tp` | 거래소 구분 |  |  | 0:전체,1:NYSE,2:NASDAQ,3:AMEX |
| `inds_cd` | 업종코드 |  |  | 000:전체, usa10101 API 참고, stk_tp(종목구분) 1일 경우 |
| `stk_tp` | 종목 구분 |  |  | 0:전체,1:주식 |
| `trde_qty_tp` | 거래량조건 |  |  | 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만 이상) |
| `stk_cnd` | 종목필터 구분 |  |  | 0:전체,1:증100%만보기,2:증50%만보기 |
| `pric_cnd` | 검색가격대 구분 |  |  | 0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5: 20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상 |
| `trde_prica_cnd` | 거래대금조건 |  |  | 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD, 1만단위) 이상 (ex. 50: USD 50만 이상) |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].rank` | 순위 |  |   |
| `result_list[].mgn_type` | 증거금률 |  |   |
| `result_list[].stex_tp` | 거래소구분 |  | ND:NASDAQ,NY:NYSE,NA:AMEX |
| `result_list[].stk_cd` | 종목코드 |  |   |
| `result_list[].stk_nm` | 종목명 |  |   |
| `result_list[].stk_enm` | 종목영문명 |  |   |
| `result_list[].mac` | 시가총액 |  | 단위: 천USD |
| `result_list[].trde_pre_rt` | 거래대비율 |  | 소수점 둘째 자리까지 포맷된 숫자 |
| `result_list[].mac_wght` | 시가총액비 |  | 소수점 둘째 자리까지 포맷된 숫자 |
| `result_list[].cur_prc` | 현재가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].pred_pre_sig` | 전일대비기호 |  | 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락 |
| `result_list[].pred_pre` | 전일대비 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].flu_rt` | 등락률 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].acc_trde_qty` | 거래량 |  | 단위: 1주 |

<a id="usa20551"></a>

## `usa20551` · `top_market_cap_etf()` — 미국주식 시가총액상위(ETF)

미국주식 시가총액상위(ETF) (US Top Market Cap (ETF)) · `POST /api/us/rkinfo`

```python
api.us.ranking.top_market_cap_etf()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `stex_tp` | 거래소 구분 |  |  | 0:전체,1:NYSE,2:NASDAQ,3:AMEX |
| `etf_cat1` | ETF카테고리코드1 |  |  | ETF 대카테고리코드 (ETF이고 대분류일 경우 사용), usa10105 cate1 속성 참고 |
| `etf_cat2` | ETF카테고리코드2 |  |  | ETF 중카테고리코드 (ETF이고 중분류일 경우 사용), usa10105 cate2 속성 참고 |
| `trde_qty_tp` | 거래량조건 |  |  | 0:전체 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만 이상) |
| `stk_cnd` | 종목필터 구분 |  |  | 0:전체,1:증100%만보기,2:증50%만보기 |
| `pric_cnd` | 검색가격대 구분 |  |  | 0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5: 20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상 |
| `trde_prica_cnd` | 거래대금조건 |  |  | 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD, 1만단위) 이상 (ex. 50: USD 50만 이상) |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].rank` | 순위 |  |   |
| `result_list[].mgn_type` | 증거금률 |  |   |
| `result_list[].stex_tp` | 거래소구분 |  | ND:NASDAQ,NY:NYSE,NA:AMEX |
| `result_list[].stk_cd` | 종목코드 |  |   |
| `result_list[].stk_nm` | 종목명 |  |   |
| `result_list[].stk_enm` | 종목영문명 |  |   |
| `result_list[].mac` | 시가총액 |  | 단위: 천USD |
| `result_list[].trde_pre_rt` | 거래대비율 |  | 소수점 둘째 자리까지 포맷된 숫자 |
| `result_list[].mac_wght` | 시가총액비 |  | 소수점 둘째 자리까지 포맷된 숫자 |
| `result_list[].cur_prc` | 현재가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].pred_pre_sig` | 전일대비기호 |  | 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락 |
| `result_list[].pred_pre` | 전일대비 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].flu_rt` | 등락률 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].acc_trde_qty` | 거래량 |  | 단위: 1주 |

<a id="usa20880"></a>

## `usa20880` · `kiwoom_top_traded()` — 키움 거래 상위 종목(미국주식)

키움 거래 상위 종목(미국주식) (Kiwoom Top Traded (US Stocks)) · `POST /api/us/rkinfo`

```python
api.us.ranking.kiwoom_top_traded()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `qry_tp` | 조회구분 |  |  | 1:매수상위,2:매도상위,3:순매수상위,4:보유잔고상위,5:보유고객상위,6:거래비중상위(미국,미국 ETF 분단위만 존재),7:거래대금상위(미국,미국 ETF 분단위만 존재) |
| `dt_unit_tp` | 일,주,월단위구분 |  |  | 1:일,2:주,3:월,4:년,분단위(5:10분,6:30분,7:60분,8:5분)-미국/미국ETF 만 존재 |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].stex_tp` | 거래소구분 |  |   |
| `result_list[].stk_cd` | 종목코드 |  |   |
| `result_list[].stk_nm` | 종목명 |  |   |
| `result_list[].stk_enm` | 종목영문명 |  |   |
| `result_list[].kw_high_rank` | 키움상위순위 |  |   |
| `result_list[].kw_high_rank_sig` | 키움상위순위등락부호 |  | 0:신규,1:상승,2:하락,3:동일 |
| `result_list[].kw_high_rank_hl` | 키움상위 순위등락폭 |  |   |
| `result_list[].cur_prc` | 현재가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].flu_rt` | 등락률 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |

<a id="usa20881"></a>

## `usa20881` · `kiwoom_top_traded_etf()` — 키움 거래 상위 종목(미국 ETF)

키움 거래 상위 종목(미국 ETF) (Kiwoom Top Traded (US ETF)) · `POST /api/us/rkinfo`

```python
api.us.ranking.kiwoom_top_traded_etf()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `qry_tp` | 조회구분 |  |  | 1:매수상위,2:매도상위,3:순매수상위,4:보유잔고상위,5:보유고객상위,6:거래비중상위(미국,미국 ETF 분단위만 존재),7:거래대금상위(미국,미국 ETF 분단위만 존재) |
| `dt_unit_tp` | 일,주,월단위구분 |  |  | 1:일,2:주,3:월,4:년,분단위(5:10분,6:30분,7:60분,8:5분)-미국/미국ETF 만 존재 |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].stex_tp` | 거래소구분 |  |   |
| `result_list[].stk_cd` | 종목코드 |  |   |
| `result_list[].stk_nm` | 종목명 |  |   |
| `result_list[].stk_enm` | 종목영문명 |  |   |
| `result_list[].kw_high_rank` | 키움상위순위 |  |   |
| `result_list[].kw_high_rank_sig` | 키움상위순위등락부호 |  | 0:신규,1:상승,2:하락,3:동일 |
| `result_list[].kw_high_rank_hl` | 키움상위 순위등락폭 |  |   |
| `result_list[].cur_prc` | 현재가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].flu_rt` | 등락률 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |

<a id="usa20910"></a>

## `usa20910` · `top_change_vs_prev_close()` — 미국주식 전일대비 등락률상위(주식/업종)

미국주식 전일대비 등락률상위(주식/업종) (US Top Change vs Prev Close (Stock/Sector)) · `POST /api/us/rkinfo`

```python
api.us.ranking.top_change_vs_prev_close()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `stex_tp` | 거래소구분 |  |  | 0:전체,1:NYSE,2:NASDAQ,3:AMEX |
| `inds_cd` | 업종코드 |  |  | 000:전체, usa10101 API 참고, stk_tp(종목구분) 1일 경우 |
| `inds_cls_tp` | 미국업종구분 |  |  | stk_tp(종목구분): 0일경우, 0:전체,1:다우30,2:나스닥100,3:S&P500 |
| `sort_tp` | 정렬기준 |  |  | 1:전일대비 상승률, 2:전일대비 상승폭 3: 보합 4:전일대비 하락률 5:전일대비 하락폭 |
| `stk_tp` | 종목구분 |  |  | 0:전체,1:주식 |
| `stk_cnd` | 종목조건 |  |  | 0:전체,1:증100%,2:증50% |
| `pric_cnd` | 가격조건 |  |  | 0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5:20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상 |
| `trde_prica_cnd` | 거래대금조건 |  |  | 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD, 1만단위) 이상 (ex. 50: USD 50만 이상) |
| `trde_qty_tp` | 거래량조건 |  |  | 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만 이상) |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].rank` | 순위 |  |   |
| `result_list[].stex_tp` | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | 종목코드 |  |   |
| `result_list[].stk_nm` | 종목명 |  |   |
| `result_list[].stk_enm` | 종목영문명 |  |   |
| `result_list[].cur_prc` | 현재가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].pred_pre_sig` | 전일대비기호 |  | 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락 |
| `result_list[].pred_pre` | 전일대비 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].flu_rt` | 등락률 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].sel_req` | 매도잔량 |  | 단위: 1주 |
| `result_list[].buy_req` | 매수잔량 |  | 단위: 1주 |
| `result_list[].trde_qty` | 거래량 |  | 단위: 1주 |
| `result_list[].cnt` | 횟수 |  |   |

<a id="usa20911"></a>

## `usa20911` · `top_change_vs_prev_close_etf()` — 미국주식 전일대비 등락률상위(ETF)

미국주식 전일대비 등락률상위(ETF) (US Top Change vs Prev Close (ETF)) · `POST /api/us/rkinfo`

```python
api.us.ranking.top_change_vs_prev_close_etf()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `stex_tp` | 거래소구분 |  |  | 0:전체,1:NYSE,2:NASDAQ,3:AMEX |
| `etf_cat1` | ETF카테고리코드1 |  |  | ETF 대카테고리코드 (ETF이고 대분류일 경우 사용), usa10105 cate1 속성 참고 |
| `etf_cat2` | ETF카테고리코드2 |  |  | ETF 중카테고리코드 (ETF이고 중분류일 경우 사용), usa10105 cate2 속성 참고 |
| `sort_tp` | 정렬기준 |  |  | 1:전일대비 상승률, 2:전일대비 상승폭 3: 보합 4:전일대비 하락률 5:전일대비 하락폭 |
| `stk_cnd` | 종목조건 |  |  | 0:전체,1:증100%,2:증50% |
| `pric_cnd` | 가격조건 |  |  | 0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5:20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상 |
| `trde_prica_cnd` | 거래대금조건 |  |  | 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD, 1만단위) 이상 (ex. 50: USD 50만 이상) |
| `trde_qty_tp` | 거래량조건 |  |  | 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만 이상) |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].rank` | 순위 |  |   |
| `result_list[].stex_tp` | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | 종목코드 |  |   |
| `result_list[].stk_nm` | 종목명 |  |   |
| `result_list[].stk_enm` | 종목영문명 |  |   |
| `result_list[].cur_prc` | 현재가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].pred_pre_sig` | 전일대비기호 |  | 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락 |
| `result_list[].pred_pre` | 전일대비 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].flu_rt` | 등락률 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].sel_req` | 매도잔량 |  | 단위: 1주 |
| `result_list[].buy_req` | 매수잔량 |  | 단위: 1주 |
| `result_list[].trde_qty` | 거래량 |  | 단위: 1주 |
| `result_list[].cnt` | 횟수 |  |   |

<a id="usa20920"></a>

## `usa20920` · `top_change_vs_open()` — 미국주식 시가대비 등락률상위(주식/업종)

미국주식 시가대비 등락률상위(주식/업종) (US Top Change vs Open (Stock/Sector)) · `POST /api/us/rkinfo`

```python
api.us.ranking.top_change_vs_open()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `stex_tp` | 거래소구분 |  |  | 0:전체,1:NYSE,2:NASDAQ,3:AMEX |
| `inds_cd` | 업종코드 |  |  | 000:전체, usa10101 API 참고, stk_tp(종목구분) 1일 경우 |
| `trde_qty_tp` | 거래량조건 |  |  | 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만 이상) |
| `stk_tp` | 종목구분 |  |  | 0:전체,1:주식 |
| `stk_cnd` | 종목조건 |  |  | 0:전체,1:증100%,2:증50% |
| `pric_cnd` | 가격조건 |  |  | 0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5:20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상 |
| `trde_prica_cnd` | 거래대금조건 |  |  | 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD, 1만단위) 이상 (ex. 50: USD 50만 이상) |
| `sort_tp` | 정렬기준 |  |  | 1:상승률,2:하락률 |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].rank` | 순위 |  |   |
| `result_list[].stex_tp` | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | 종목코드 |  |   |
| `result_list[].stk_nm` | 종목명 |  |   |
| `result_list[].stk_enm` | 종목영문명 |  |   |
| `result_list[].cur_prc` | 현재가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].pred_pre_sig` | 전일대비기호 |  | 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락 |
| `result_list[].pred_pre` | 전일대비 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].flu_rt` | 등락률 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].high_pric` | 고가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].low_pric` | 저가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].open_pric_pre` | 시가대비 등락률 |  | 단위: %, 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].acc_trde_qty` | 거래량 |  | 단위: 1주 |
| `result_list[].cntr_tm` | 체결시간 |  | HH:mm |
| `result_list[].open_pric` | 시가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |

<a id="usa20921"></a>

## `usa20921` · `top_change_vs_open_etf()` — 미국주식 시가대비 등락률상위(ETF)

미국주식 시가대비 등락률상위(ETF) (US Top Change vs Open (ETF)) · `POST /api/us/rkinfo`

```python
api.us.ranking.top_change_vs_open_etf()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `stex_tp` | 거래소구분 |  |  | 0:전체,1:NYSE,2:NASDAQ,3:AMEX |
| `etf_cat1` | ETF카테고리코드1 |  |  | ETF 대카테고리코드 (ETF이고 대분류일 경우 사용), usa10105 cate1 속성 참고 |
| `etf_cat2` | ETF카테고리코드2 |  |  | ETF 중카테고리코드 (ETF이고 중분류일 경우 사용), usa10105 cate2 속성 참고 |
| `trde_qty_tp` | 거래량조건 |  |  | 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만 이상) |
| `stk_cnd` | 종목조건 |  |  | 0:전체,1:증100%,2:증50% |
| `pric_cnd` | 가격조건 |  |  | 0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5:20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상 |
| `trde_prica_cnd` | 거래대금조건 |  |  | 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD, 1만단위) 이상 (ex. 50: USD 50만 이상) |
| `sort_tp` | 정렬기준 |  |  | 1:상승률,2:하락률 |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].rank` | 순위 |  |   |
| `result_list[].stex_tp` | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | 종목코드 |  |   |
| `result_list[].stk_nm` | 종목명 |  |   |
| `result_list[].stk_enm` | 종목영문명 |  |   |
| `result_list[].cur_prc` | 현재가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].pred_pre_sig` | 전일대비기호 |  | 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락 |
| `result_list[].pred_pre` | 전일대비 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].flu_rt` | 등락률 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].high_pric` | 고가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].low_pric` | 저가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].open_pric_pre` | 시가대비 등락률 |  | 단위: %, 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].acc_trde_qty` | 거래량 |  | 단위: 1주 |
| `result_list[].cntr_tm` | 체결시간 |  | HH:mm |
| `result_list[].open_pric` | 시가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |

<a id="usa20922"></a>

## `usa20922` · `top_change_vs_open_watchlist()` — 미국주식 시가대비 등락률상위(관심종목)

미국주식 시가대비 등락률상위(관심종목) (US Top Change vs Open (Watchlist)) · `POST /api/us/rkinfo`

```python
api.us.ranking.top_change_vs_open_watchlist()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `stex_tp` | 거래소구분 |  |  | 0:전체,1:NYSE,2:NASDAQ,3:AMEX |
| `stk_cd` | 관심종목코드 |  |  | [{'stex_tp':'거래소구분','stk_cd':'종목코드'},...] |
| `sort_tp` | 정렬기준 |  |  | 1:상승률, 2:하락률 |
| `stk_tp` | 종목구분 |  |  | 0:전체,1:주식,2:ETF |
| `stk_cnd` | 종목조건 |  |  | 0:전체,1:증100%,2:증50% |
| `pric_cnd` | 가격조건 |  |  | 0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5:20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상 |
| `trde_prica_cnd` | 거래대금조건 |  |  | 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD, 1만단위) 이상 (ex. 50: USD 50만 이상) |
| `trde_qty_tp` | 거래량조건 |  |  | 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만 이상) |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].rank` | 순위 |  |   |
| `result_list[].stex_tp` | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | 종목코드 |  |   |
| `result_list[].stk_nm` | 종목명 |  |   |
| `result_list[].stk_enm` | 종목영문명 |  |   |
| `result_list[].cur_prc` | 현재가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].pred_pre_sig` | 전일대비기호 |  | 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락 |
| `result_list[].pred_pre` | 전일대비 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].flu_rt` | 등락률 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].low_pric` | 저가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].high_pric` | 고가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].open_pric_pre` | 시가대비 |  | 단위: %, 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].acc_trde_qty` | 거래량 |  | 단위: 1주 |
| `result_list[].cntr_tm` | 시간 |  | HH:mm |
| `result_list[].open_pric` | 시가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |

<a id="usa20940"></a>

## `usa20940` · `top_cumulative_change()` — 미국주식 누적 등락률 상위(주식/업종)

미국주식 누적 등락률 상위(주식/업종) (US Top Cumulative Change (Stock/Sector)) · `POST /api/us/rkinfo`

```python
api.us.ranking.top_cumulative_change()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `stex_tp` | 거래소 구분 |  |  | 0:전체,1:NYSE,2:AMEX,3:NASDAQ |
| `inds_cd` | 업종코드 |  |  | 000:전체, usa10101 API 참고, stk_tp(종목구분) 1일 경우 |
| `stk_tp` | 종목구분 |  |  | 0:전체,1:주식 |
| `sort_tp` | 정렬기준구분 |  |  | 0:상승률,1:상승폭,3:하락률,4:하락폭 |
| `pric_cnd1` | 가격1 구분 |  |  |   |
| `pric_cnd2` | 가격2 구분 |  |  |   |
| `base_dt` | 기준일자 |  |  | YYYYMMDD |
| `stk_cnd` | 종목조건 |  |  | 0:전체 |
| `trde_qty_tp` | 거래량조건 |  |  | 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만 이상) |
| `pric_cnd` | 검색가격대 구분 |  |  | 0:전체 1:5미만,2:10미만,3:10이상,4:10~20,5: 20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상 |
| `trde_prica_cnd` | 거래대금조건 |  |  | 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD, 1만단위) 이상 (ex. 50: USD 50만 이상) |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].rank` | 순위 |  |   |
| `result_list[].mgn_type` | 증거금률 |  |   |
| `result_list[].stex_tp` | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | 종목코드 |  |   |
| `result_list[].stk_nm` | 종목명 |  |   |
| `result_list[].stk_enm` | 종목영문명 |  |   |
| `result_list[].cur_prc` | 현재가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].pred_pre_sig` | 전일대비기호 |  | 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락 |
| `result_list[].pred_pre` | 전일대비 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].flu_rt` | 등락률 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].acc_trde_qty` | 거래량 |  | 단위: 1주 |
| `result_list[].hgst_pric` | 최고가 |  | 단위: USD, 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].stk_high_dt` | 종목최고일자 |  | YYYYMMDD |
| `result_list[].lwst_pric` | 최저가 |  | 단위: USD, 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].stk_low_dt` | 종목최저일자 |  | YYYYMMDD |
| `result_list[].acc_flu_rt` | 누적등락률 |  | 단위: %, 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].acc_flu_amt` | 누적등락폭 |  | 단위: USD, 소수점 넷째 자리까지 포맷된 숫자 |

<a id="usa20941"></a>

## `usa20941` · `top_cumulative_change_etf()` — 미국주식 누적 등락률 상위(ETF)

미국주식 누적 등락률 상위(ETF) (US Top Cumulative Change (ETF)) · `POST /api/us/rkinfo`

```python
api.us.ranking.top_cumulative_change_etf()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `stex_tp` | 거래소 구분 |  |  | 0:전체,1:NYSE,2:AMEX,3:NASDAQ |
| `etf_cat1` | ETF카테고리코드1 |  |  | ETF 대카테고리코드 (ETF이고 대분류일 경우 사용), usa10105 cate1 속성 참고 |
| `etf_cat2` | ETF카테고리코드2 |  |  | ETF 중카테고리코드 (ETF이고 중분류일 경우 사용), usa10105 cate2 속성 참고 |
| `sort_tp` | 정렬기준구분 |  |  | 0:상승률,1:상승폭,3:하락률,4:하락폭 |
| `pric_cnd1` | 가격1 구분 |  |  |   |
| `pric_cnd2` | 가격2 구분 |  |  |   |
| `base_dt` | 기준일자 |  |  | YYYYMMDD |
| `stk_cnd` | 종목조건 |  |  | 0:전체 |
| `trde_qty_tp` | 거래량조건 |  |  | 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만 이상) |
| `pric_cnd` | 검색가격대 구분 |  |  | 0:전체 1:5미만,2:10미만,3:10이상,4:10~20,5: 20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상 |
| `trde_prica_cnd` | 거래대금조건 |  |  | 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD, 1만단위) 이상 (ex. 50: USD 50만 이상) |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].rank` | 순위 |  |   |
| `result_list[].mgn_type` | 증거금률 |  |   |
| `result_list[].stex_tp` | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | 종목코드 |  |   |
| `result_list[].stk_nm` | 종목명 |  |   |
| `result_list[].stk_enm` | 종목영문명 |  |   |
| `result_list[].cur_prc` | 현재가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].pred_pre_sig` | 전일대비기호 |  | 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락 |
| `result_list[].pred_pre` | 전일대비 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].flu_rt` | 등락률 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].acc_trde_qty` | 거래량 |  | 단위: 1주 |
| `result_list[].hgst_pric` | 최고가 |  | 단위: USD, 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].stk_high_dt` | 종목최고일자 |  | YYYYMMDD |
| `result_list[].lwst_pric` | 최저가 |  | 단위: USD, 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].stk_low_dt` | 종목최저일자 |  | YYYYMMDD |
| `result_list[].acc_flu_rt` | 누적등락률 |  | 단위: %, 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].acc_flu_amt` | 누적등락폭 |  | 단위: USD, 소수점 넷째 자리까지 포맷된 숫자 |

<a id="usa20960"></a>

## `usa20960` · `top_prev_day_trading()` — 미국주식 전일 거래상위(주식/업종)

미국주식 전일 거래상위(주식/업종) (US Top Previous-Day Trading (Stock/Sector)) · `POST /api/us/rkinfo`

```python
api.us.ranking.top_prev_day_trading()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `stex_tp` | 거래소 구분 |  |  | 0:전체,1:NYSE,2:AMEX,3:NASDAQ |
| `inds_cd` | 업종코드 |  |  | 000:전체, usa10101 API 참고, stk_tp(종목구분) 1일 경우 |
| `stk_tp` | 종목 구분 |  |  | 0:전체,1:주식 |
| `qry_tp` | 정렬기준구분 |  |  | 0:전일거래량상위,1:전일거래대금상위 |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].rank` | 순위 |  |   |
| `result_list[].stex_tp` | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | 종목코드 |  |   |
| `result_list[].stk_nm` | 종목명 |  |   |
| `result_list[].stk_enm` | 종목영문명 |  |   |
| `result_list[].cur_prc` | 현재가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].pred_pre_sig` | 전일대비기호 |  | 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락 |
| `result_list[].pred_pre` | 전일대비 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].pred_rt` | 전일비 |  | 단위: %, 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].acc_trde_qty` | 당일거래량 |  | 단위: 1주 |

<a id="usa20961"></a>

## `usa20961` · `top_prev_day_trading_etf()` — 미국주식 전일 거래상위(ETF)

미국주식 전일 거래상위(ETF) (US Top Previous-Day Trading (ETF)) · `POST /api/us/rkinfo`

```python
api.us.ranking.top_prev_day_trading_etf()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `stex_tp` | 거래소 구분 |  |  | 0:전체,1:NYSE,2:AMEX,3:NASDAQ |
| `etf_cat1` | ETF카테고리코드1 |  |  | ETF 대카테고리코드 (ETF이고 대분류일 경우 사용), usa10105 cate1 속성 참고 |
| `etf_cat2` | ETF카테고리코드2 |  |  | ETF 중카테고리코드 (ETF이고 중분류일 경우 사용), usa10105 cate2 속성 참고 |
| `qry_tp` | 정렬기준구분 |  |  | 0:전일거래량상위,1:전일거래대금상위 |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].rank` | 순위 |  |   |
| `result_list[].stex_tp` | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | 종목코드 |  |   |
| `result_list[].stk_nm` | 종목명 |  |   |
| `result_list[].stk_enm` | 종목영문명 |  |   |
| `result_list[].cur_prc` | 현재가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].pred_pre_sig` | 전일대비기호 |  | 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락 |
| `result_list[].pred_pre` | 전일대비 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].pred_rt` | 전일비 |  | 단위: %, 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].acc_trde_qty` | 당일거래량 |  | 단위: 1주 |

<a id="usa24110"></a>

## `usa24110` · `change_vs_high_low()` — 미국주식 최고최저가대비 상승하락(주식/업종)

미국주식 최고최저가대비 상승하락(주식/업종) (US Rise/Fall vs High/Low (Stock/Sector)) · `POST /api/us/rkinfo`

```python
api.us.ranking.change_vs_high_low()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `stex_tp` | 거래소 구분 |  |  | 0:전체,1:NYSE,2:AMEX,3:NASDAQ |
| `inds_cd` | 업종코드 |  |  | 000:전체, usa10101 API 참고, stk_tp(종목구분) 1일 경우 |
| `stk_tp` | 종목 구분 |  |  | 0:전체,1:주식 |
| `sort_tp` | 정렬기준구분 |  |  | 0:저가대비상승,1:고가대비하락 |
| `dt_tp` | 기간구분 |  |  | 0:연중,1:52주 |
| `stk_cnd` | 종목조건 |  |  | 0:전체,1:증100%,2:증50% |
| `trde_qty_tp` | 거래량조건 |  |  | 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만 이상) |
| `pric_cnd` | 가격조건 |  |  | 0:전체 1:5미만,2:10미만,3:10이상,4:10~20,5: 20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상 |
| `trde_prica_cnd` | 거래대금조건 |  |  | 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD, 1만단위) 이상 (ex. 50: USD 50만 이상) |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].rank` | 순위 |  |   |
| `result_list[].mgn_type` | 증거금률 |  |   |
| `result_list[].stex_tp` | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | 종목코드 |  |   |
| `result_list[].stk_nm` | 종목명 |  |   |
| `result_list[].stk_enm` | 종목영문명 |  |   |
| `result_list[].cur_prc` | 현재가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].pred_pre_sig` | 전일대비기호 |  | 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락 |
| `result_list[].pred_pre` | 전일대비 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].flu_rt` | 등락률 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].oyr_hgst` | 연중최고가 |  | 단위: USD, 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].oyr_lwst` | 연중최저가 |  | 단위: USD, 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].52wk_hgst_pric` | 52주 최고가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].52wk_lwst_pric` | 52주 최저가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].hl_pre_sig` | 최저가/최고가 대비기호 |  | 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락 |
| `result_list[].hl_pre` | 최저가/최고가대비 |  |   |
| `result_list[].pre_flu_rt` | 대비등락율 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].base_dt` | 최고/최저일시 |  | YYYYMMDD |
| `result_list[].acc_trde_qty` | 누적거래량 |  |   |

<a id="usa24111"></a>

## `usa24111` · `change_vs_high_low_etf()` — 미국주식 최고최저가대비 상승하락(ETF)

미국주식 최고최저가대비 상승하락(ETF) (US Rise/Fall vs High/Low (ETF)) · `POST /api/us/rkinfo`

```python
api.us.ranking.change_vs_high_low_etf()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `stex_tp` | 거래소 구분 |  |  | 0:전체,1:NYSE,2:AMEX,3:NASDAQ |
| `etf_cat1` | ETF카테고리코드1 |  |  | ETF 대카테고리코드 (ETF이고 대분류일 경우 사용), usa10105 cate1 속성 참고 |
| `etf_cat2` | ETF카테고리코드2 |  |  | ETF 중카테고리코드 (ETF이고 중분류일 경우 사용), usa10105 cate2 속성 참고 |
| `sort_tp` | 정렬기준구분 |  |  | 0:저가대비상승,1:고가대비하락 |
| `dt_tp` | 기간구분 |  |  | 0:연중,1:52주 |
| `stk_cnd` | 종목조건 |  |  | 0:전체,1:증100%,2:증50% |
| `trde_qty_tp` | 거래량조건 |  |  | 0:전체 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만 이상) |
| `pric_cnd` | 가격조건 |  |  | 0:전체 1:5미만,2:10미만,3:10이상,4:10~20,5: 20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상 |
| `trde_prica_cnd` | 거래대금조건 |  |  | 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD, 1만단위) 이상 (ex. 50: USD 50만 이상) |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].rank` | 순위 |  |   |
| `result_list[].mgn_type` | 증거금률 |  |   |
| `result_list[].stex_tp` | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | 종목코드 |  |   |
| `result_list[].stk_nm` | 종목명 |  |   |
| `result_list[].stk_enm` | 종목영문명 |  |   |
| `result_list[].cur_prc` | 현재가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].pred_pre_sig` | 전일대비기호 |  | 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락 |
| `result_list[].pred_pre` | 전일대비 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].flu_rt` | 등락률 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].oyr_hgst` | 연중최고가 |  | 단위: USD, 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].oyr_lwst` | 연중최저가 |  | 단위: USD, 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].52wk_hgst_pric` | 52주 최고가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].52wk_lwst_pric` | 52주 최저가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].hl_pre_sig` | 최저가/최고가 대비기호 |  | 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락 |
| `result_list[].hl_pre` | 최저가/최고가대비 |  |   |
| `result_list[].pre_flu_rt` | 대비등락율 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].base_dt` | 최고/최저일시 |  | YYYYMMDD |
| `result_list[].acc_trde_qty` | 누적거래량 |  |   |

<a id="usa24120"></a>

## `usa24120` · `rise_fall_on_date()` — 미국주식 특정일자 상승/하락 (주식/업종)

미국주식 특정일자 상승/하락 (주식/업종) (US Rise/Fall on a Date (Stock/Sector)) · `POST /api/us/rkinfo`

```python
api.us.ranking.rise_fall_on_date()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `stex_tp` | 거래소구분 |  |  | 0:전체,1:NYSE,2:AMEX,3:NASDAQ |
| `inds_cd` | 업종코드 |  |  | 000:전체, usa10101 API 참고, stk_tp(종목구분) 1일 경우 |
| `stk_tp` | 종목구분 |  |  | 0:전체,1:주식 |
| `stk_cnd` | 종목조건 |  |  | 0:전체,1:증100%,2:증50% |
| `pric_cnd` | 가격조건 |  |  | 0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5:20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상 |
| `trde_qty_tp` | 거래량조건 |  |  | 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만 이상) |
| `trde_prica_cnd` | 거래대금조건 |  |  | 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD, 1만단위) 이상 (ex. 50: USD 50만 이상) |
| `base_dt` | 기간 |  |  | YYYYMMDD |
| `sort_tp` | 정렬기준 구분 |  |  | 0:상승,2:하락 |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].rank` | 순위 |  |   |
| `result_list[].stex_tp` | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | 종목코드 |  |   |
| `result_list[].stk_nm` | 종목명 |  |   |
| `result_list[].stk_enm` | 종목영문명 |  |   |
| `result_list[].base_dt` | 기준일자 |  | YYYYMMDD |
| `result_list[].cur_prc` | 현재가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].pred_pre_sig` | 전일대비기호 |  | 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락 |
| `result_list[].pred_pre` | 전일대비 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].acc_trde_qty` | 거래량 |  | 단위: 1주 |
| `result_list[].trde_prica` | 누적거래대금 |  |   |
| `result_list[].open_pric` | 시가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].high_pric` | 고가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].low_pric` | 저가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].flu_rt` | 등락률 |  | 단위: %, 소수점 다섯째 자리까지 포맷된 백분율 |

<a id="usa24121"></a>

## `usa24121` · `rise_fall_on_date_etf()` — 미국주식 특정일자 상승/하락(ETF)

미국주식 특정일자 상승/하락(ETF) (US Rise/Fall on a Date (ETF)) · `POST /api/us/rkinfo`

```python
api.us.ranking.rise_fall_on_date_etf()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `stex_tp` | 거래소구분 |  |  | 0:전체,1:NYSE,2:AMEX,3:NASDAQ |
| `etf_cat1` | ETF카테고리코드1 |  |  | ETF 대카테고리코드 (ETF이고 대분류일 경우 사용), usa10105 cate1 속성 참고 |
| `etf_cat2` | ETF카테고리코드2 |  |  | ETF 중카테고리코드 (ETF이고 중분류일 경우 사용), usa10105 cate2 속성 참고 |
| `stk_cnd` | 종목조건 |  |  | 0:전체,1:증100%,2:증50% |
| `pric_cnd` | 가격조건 |  |  | 0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5:20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상 |
| `trde_qty_tp` | 거래량조건 |  |  | 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만 이상) |
| `trde_prica_cnd` | 거래대금조건 |  |  | 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD, 1만단위) 이상 (ex. 50: USD 50만 이상) |
| `base_dt` | 기간 |  |  | YYYYMMDD |
| `sort_tp` | 정렬기준 구분 |  |  | 0:상승,2:하락 |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].rank` | 순위 |  |   |
| `result_list[].stex_tp` | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | 종목코드 |  |   |
| `result_list[].stk_nm` | 종목명 |  |   |
| `result_list[].stk_enm` | 종목영문명 |  |   |
| `result_list[].base_dt` | 기준일자 |  | YYYYMMDD |
| `result_list[].cur_prc` | 현재가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].pred_pre_sig` | 전일대비기호 |  | 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락 |
| `result_list[].pred_pre` | 전일대비 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].acc_trde_qty` | 거래량 |  | 단위: 1주 |
| `result_list[].trde_prica` | 누적거래대금 |  |   |
| `result_list[].open_pric` | 시가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].high_pric` | 고가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].low_pric` | 저가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].flu_rt` | 등락률 |  | 단위: %, 소수점 다섯째 자리까지 포맷된 백분율 |

<a id="usa24150"></a>

## `usa24150` · `top_turnover()` — 미국주식 회전율 상위(주식/업종)

미국주식 회전율 상위(주식/업종) (US Top Turnover (Stock/Sector)) · `POST /api/us/rkinfo`

```python
api.us.ranking.top_turnover()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `stex_tp` | 거래소구분 |  |  | 0:전체,1:NYSE,2:NASDAQ,3:AMEX |
| `inds_cd` | 업종코드 |  |  | 000:전체, usa10101 API 참고, stk_tp(종목구분) 1일 경우 |
| `trde_qty_tp` | 거래량조건 |  |  | 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만 이상) |
| `stk_tp` | 종목구분 |  |  | 0:전체,1:주식 |
| `stk_cnd` | 종목조건 |  |  | 0:전체,1:증100%,2:증50% |
| `pric_cnd` | 가격조건 |  |  | 0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5:20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상 |
| `trde_prica_cnd` | 거래대금조건 |  |  | 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD, 1만단위) 이상 (ex. 50: USD 50만 이상) |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].rank` | 순위 |  |   |
| `result_list[].mgn_type` | 증거금률 |  |   |
| `result_list[].stex_tp` | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | 종목코드 |  |   |
| `result_list[].stk_nm` | 종목명 |  |   |
| `result_list[].stk_enm` | 종목영문명 |  |   |
| `result_list[].cur_prc` | 현재가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].pred_pre_sig` | 전일대비기호 |  | 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락 |
| `result_list[].pred_pre` | 전일대비 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].flu_rt` | 등락률 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].trde_tern_rt` | 거래회전율 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].2d_avg_tern_rt` | 2일 평균 회전율 |  | 단위: %, 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].10d_avg_tern_rt` | 10일 평균 회전율 |  | 단위: %, 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].20d_avg_tern_rt` | 20일 평균 회전율 |  | 단위: %, 소수점 둘째 자리까지 포맷된 백분율 |

<a id="usa24151"></a>

## `usa24151` · `top_turnover_etf()` — 미국주식 회전율 상위(ETF)

미국주식 회전율 상위(ETF) (US Top Turnover (ETF)) · `POST /api/us/rkinfo`

```python
api.us.ranking.top_turnover_etf()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `stex_tp` | 거래소구분 |  |  | 0:전체,1:NYSE,2:NASDAQ,3:AMEX |
| `etf_cat1` | ETF카테고리코드1 |  |  | ETF 대카테고리코드 (ETF이고 대분류일 경우 사용), usa10105 cate1 속성 참고 |
| `etf_cat2` | ETF카테고리코드2 |  |  | ETF 중카테고리코드 (ETF이고 중분류일 경우 사용), usa10105 cate2 속성 참고 |
| `trde_qty_tp` | 거래량조건 |  |  | 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만 이상) |
| `stk_cnd` | 종목조건 |  |  | 0:전체,1:증100%,2:증50% |
| `pric_cnd` | 가격조건 |  |  | 0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5:20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상 |
| `trde_prica_cnd` | 거래대금조건 |  |  | 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD, 1만단위) 이상 (ex. 50: USD 50만 이상) |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].rank` | 순위 |  |   |
| `result_list[].mgn_type` | 증거금률 |  |   |
| `result_list[].stex_tp` | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | 종목코드 |  |   |
| `result_list[].stk_nm` | 종목명 |  |   |
| `result_list[].stk_enm` | 종목영문명 |  |   |
| `result_list[].cur_prc` | 현재가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].pred_pre_sig` | 전일대비기호 |  | 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락 |
| `result_list[].pred_pre` | 전일대비 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].flu_rt` | 등락률 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].trde_tern_rt` | 거래회전율 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].2d_avg_tern_rt` | 2일 평균 회전율 |  | 단위: %, 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].10d_avg_tern_rt` | 10일 평균 회전율 |  | 단위: %, 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].20d_avg_tern_rt` | 20일 평균 회전율 |  | 단위: %, 소수점 둘째 자리까지 포맷된 백분율 |

<a id="usa24160"></a>

## `usa24160` · `consecutive_rise_fall()` — 미국주식 연속상승/하락 순위(주식/업종)

미국주식 연속상승/하락 순위(주식/업종) (US Consecutive Rise/Fall (Stock/Sector)) · `POST /api/us/rkinfo`

```python
api.us.ranking.consecutive_rise_fall()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `stex_tp` | 거래소구분 |  |  | 0:전체,1:NYSE,2:AMEX,3:NASDAQ |
| `inds_cd` | 업종코드 |  |  | 000:전체, usa10101 API 참고, stk_tp(종목구분) 1일 경우 |
| `stk_tp` | 종목구분 |  |  | 0:전체,1:주식 |
| `trde_qty_tp` | 거래량조건 |  |  | 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만 이상) |
| `stk_cnd` | 종목조건 |  |  | 0:전체,1:증100%,2:증50% |
| `pric_cnd` | 가격조건 |  |  | 0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5:20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상 |
| `trde_prica_cnd` | 거래대금조건 |  |  | 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD, 1만단위) 이상 (ex. 50: USD 50만 이상) |
| `sort_tp` | 정렬기준 |  |  | 0:연속일수상승,1:연속일수보합,2:연속일수하락,3:기준일대비상승,4:기준일대비보합,5:기준일대비 하락 |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].rank` | 순위 |  |   |
| `result_list[].mgn_type` | 증거금률 |  |   |
| `result_list[].stex_tp` | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | 종목코드 |  |   |
| `result_list[].stk_nm` | 종목명 |  |   |
| `result_list[].stk_enm` | 종목영문명 |  |   |
| `result_list[].cur_prc` | 현재가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].pred_pre_sig` | 전일대비기호 |  | 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락 |
| `result_list[].pred_pre` | 전일대비 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].flu_rt` | 등락률 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].acc_trde_qty` | 누적거래량 |  |   |
| `result_list[].base_close_pric` | 기준일종가 |  | 단위: USD, 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].base_pre_rt` | 기준일대비율 |  | 단위: %, 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].conti_dt` | 연속일수 |  |   |

<a id="usa24161"></a>

## `usa24161` · `consecutive_rise_fall_etf()` — 미국주식 연속상승/하락 순위(ETF)

미국주식 연속상승/하락 순위(ETF) (US Consecutive Rise/Fall (ETF)) · `POST /api/us/rkinfo`

```python
api.us.ranking.consecutive_rise_fall_etf()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `stex_tp` | 거래소구분 |  |  | 0:전체,1:NYSE,2:AMEX,3:NASDAQ |
| `etf_cat1` | ETF카테고리코드1 |  |  | ETF 대카테고리코드 (ETF이고 대분류일 경우 사용), usa10105 cate1 속성 참고 |
| `etf_cat2` | ETF카테고리코드2 |  |  | ETF 중카테고리코드 (ETF이고 중분류일 경우 사용), usa10105 cate2 속성 참고 |
| `trde_qty_tp` | 거래량조건 |  |  | 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만 이상) |
| `stk_cnd` | 종목조건 |  |  | 0:전체,1:증100%,2:증50% |
| `pric_cnd` | 가격조건 |  |  | 0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5:20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상 |
| `trde_prica_cnd` | 거래대금조건 |  |  | 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD, 1만단위) 이상 (ex. 50: USD 50만 이상) |
| `sort_tp` | 정렬기준 |  |  | 0:연속일수상승,1:연속일수보합,2:연속일수하락,3:기준일대비상승,4:기준일대비보합,5:기준일대비 하락 |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].rank` | 순위 |  |   |
| `result_list[].mgn_type` | 증거금률 |  |   |
| `result_list[].stex_tp` | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | 종목코드 |  |   |
| `result_list[].stk_nm` | 종목명 |  |   |
| `result_list[].stk_enm` | 종목영문명 |  |   |
| `result_list[].cur_prc` | 현재가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].pred_pre_sig` | 전일대비기호 |  | 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락 |
| `result_list[].pred_pre` | 전일대비 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].flu_rt` | 등락률 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].acc_trde_qty` | 누적거래량 |  |   |
| `result_list[].base_close_pric` | 기준일종가 |  | 단위: USD, 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].base_pre_rt` | 기준일대비율 |  | 단위: %, 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].conti_dt` | 연속일수 |  |   |

<a id="usa24162"></a>

## `usa24162` · `consecutive_rise_fall_watchlist()` — 미국주식 연속상승/하락 순위(관심종목)

미국주식 연속상승/하락 순위(관심종목) (US Consecutive Rise/Fall (Watchlist)) · `POST /api/us/rkinfo`

```python
api.us.ranking.consecutive_rise_fall_watchlist()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `stex_tp` | 거래소구분 |  |  | 0:전체,1:NYSE,2:AMEX,3:NASDAQ |
| `stk_cd` | 관심종목 |  |  | [{'stex_tp':'거래소구분','stk_cd':'종목코드'},...] |
| `trde_qty_tp` | 거래량조건 |  |  | 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만 이상) |
| `stk_cnd` | 종목조건 |  |  | 0:전체,1:증100%,2:증50% |
| `pric_cnd` | 가격조건 |  |  | 0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5:20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상 |
| `trde_prica_cnd` | 거래대금조건 |  |  | 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD, 1만단위) 이상 (ex. 50: USD 50만 이상) |
| `sort_tp` | 정렬기준 |  |  | 0:연속일수상승,1:연속일수보합,2:연속일수하락,3:기준일대비상승,4:기준일대비보합,5:기준일대비 하락 |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].rank` | 순위 |  |   |
| `result_list[].mgn_type` | 증거금률 |  |   |
| `result_list[].stex_tp` | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | 종목코드 |  |   |
| `result_list[].stk_nm` | 종목명 |  |   |
| `result_list[].stk_enm` | 종목영문명 |  |   |
| `result_list[].cur_prc` | 현재가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].pred_pre_sig` | 전일대비기호 |  | 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락 |
| `result_list[].pred_pre` | 전일대비 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].flu_rt` | 등락률 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].acc_trde_qty` | 누적거래량 |  |   |
| `result_list[].base_close_pric` | 기준일종가 |  | 단위: USD, 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].base_pre_rt` | 기준일대비율 |  | 단위: %, 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].conti_dt` | 연속일수 |  |   |

<a id="usa24200"></a>

## `usa24200` · `top_order_book_remaining()` — 미국주식 호가잔량상위(주식/업종)

미국주식 호가잔량상위(주식/업종) (US Top Order Book Remaining (Stock/Sector)) · `POST /api/us/rkinfo`

```python
api.us.ranking.top_order_book_remaining()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `stex_tp` | 거래소구분 |  |  | 0:전체,1:NYSE,2:NASDAQ,3:AMEX |
| `inds_cd` | 업종코드 |  |  | 000:전체, usa10101 API 참고, stk_tp(종목구분) 1일 경우 |
| `stk_tp` | 종목구분 |  |  | 0:전체,1:주식 |
| `sort_tp` | 정렬기준 |  |  | 1:순매수잔량순,2:순매도잔량순,3:순매수비율순,4: 순매도비율순 |
| `stk_cnd` | 종목조건 |  |  | 0:전체,1:증100%,2:증50% |
| `trde_qty_tp` | 거래량조건 |  |  | 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만 이상) |
| `pric_cnd` | 가격조건 |  |  | 0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5:20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상 |
| `trde_prica_cnd` | 거래대금조건 |  |  | 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD, 1만단위) 이상 (ex. 50: USD 50만 이상) |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].rank` | 순위 |  |   |
| `result_list[].mgn_type` | 증거금률 |  |   |
| `result_list[].stex_tp` | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | 종목코드 |  |   |
| `result_list[].stk_nm` | 종목명 |  |   |
| `result_list[].stk_enm` | 종목영문명 |  |   |
| `result_list[].cur_prc` | 현재가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].pred_pre_sig` | 전일대비기호 |  | 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락 |
| `result_list[].pred_pre` | 전일대비 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].acc_trde_qty` | 거래량 |  | 단위: 1주 |
| `result_list[].tot_sel_req` | 매도호가총잔량 |  | 단위: 1주 |
| `result_list[].tot_buy_req` | 매수호가총잔량 |  | 단위: 1주 |
| `result_list[].buy_req` | 순매수잔량 |  | 순매수잔량/매수비율 검색일 경우 |
| `result_list[].buy_rt` | 매수비율 |  | 소수점 제거 된 100배 값으로 제공 예) "2658"는 26.58를 의미합니다. |
| `result_list[].sel_req` | 순매도잔량 |  | 순매도잔량/매도비율 검색일 경우 |
| `result_list[].sel_rt` | 매도비율 |  | 소수점 제거 된 100배 값으로 제공 예) "2658"는 26.58를 의미합니다. |
| `result_list[].cntr_tm` | 시간 |  | HH:mm |

<a id="usa24201"></a>

## `usa24201` · `top_order_book_remaining_etf()` — 미국주식 호가잔량상위(ETF)

미국주식 호가잔량상위(ETF) (US Top Order Book Remaining (ETF)) · `POST /api/us/rkinfo`

```python
api.us.ranking.top_order_book_remaining_etf()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `stex_tp` | 거래소구분 |  |  | 0:전체,1:NYSE,2:NASDAQ,3:AMEX |
| `etf_cat1` | ETF카테고리코드1 |  |  | ETF 대카테고리코드 (ETF이고 대분류일 경우 사용), usa10105 cate1 속성 참고 |
| `etf_cat2` | ETF카테고리코드2 |  |  | ETF 중카테고리코드 (ETF이고 중분류일 경우 사용), usa10105 cate2 속성 참고 |
| `sort_tp` | 정렬기준 |  |  | 1:순매수잔량순,2:순매도잔량순,3:순매수비율순,4: 순매도비율순 |
| `stk_cnd` | 종목조건 |  |  | 0:전체,1:증100%,2:증50% |
| `trde_qty_tp` | 거래량조건 |  |  | 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만 이상) |
| `pric_cnd` | 가격조건 |  |  | 0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5:20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상 |
| `trde_prica_cnd` | 거래대금조건 |  |  | 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD, 1만단위) 이상 (ex. 50: USD 50만 이상) |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].rank` | 순위 |  |   |
| `result_list[].mgn_type` | 증거금률 |  |   |
| `result_list[].stex_tp` | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | 종목코드 |  |   |
| `result_list[].stk_nm` | 종목명 |  |   |
| `result_list[].stk_enm` | 종목영문명 |  |   |
| `result_list[].cur_prc` | 현재가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].pred_pre_sig` | 전일대비기호 |  | 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락 |
| `result_list[].pred_pre` | 전일대비 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].acc_trde_qty` | 거래량 |  | 단위: 1주 |
| `result_list[].tot_sel_req` | 매도호가총잔량 |  | 단위: 1주 |
| `result_list[].tot_buy_req` | 매수호가총잔량 |  | 단위: 1주 |
| `result_list[].buy_req` | 순매수잔량 |  | 순매수잔량/매수비율 검색일 경우 |
| `result_list[].buy_rt` | 매수비율 |  | 소수점 제거 된 100배 값으로 제공 예) "2658"는 26.58를 의미합니다. |
| `result_list[].sel_req` | 순매도잔량 |  | 순매도잔량/매도비율 검색일 경우 |
| `result_list[].sel_rt` | 매도비율 |  | 소수점 제거 된 100배 값으로 제공 예) "2658"는 26.58를 의미합니다. |
| `result_list[].cntr_tm` | 시간 |  | HH:mm |

<a id="usa24290"></a>

## `usa24290` · `top_day_session_disparity()` — 미국주식 주간거래 괴리율 상위(주식/업종)

미국주식 주간거래 괴리율 상위(주식/업종) (US Top Day-Session Disparity (Stock/Sector)) · `POST /api/us/rkinfo`

```python
api.us.ranking.top_day_session_disparity()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `stex_tp` | 거래소구분 |  |  | 0:전체,1:NYSE,2:AMEX,3:NASDAQ |
| `inds_cd` | 업종코드 |  |  | 000:전체, usa10101 API 참고, stk_tp(종목구분) 1일 경우 |
| `inds_cls_tp` | 해외주식업종분류구분 |  |  | stk_tp(종목구분):0일 경우, 0:전체,1:다우30,2:나스닥100,3:S&P500 |
| `stk_tp` | 종목구분 |  |  | 0:전체,1:주식 |
| `stk_cnd` | 종목조건 |  |  | 0:전체,1:증100%,2:증50% |
| `pric_cnd` | 가격조건 |  |  | 0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5:20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상 |
| `trde_qty_tp` | 거래량조건 |  |  | 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만 이상) |
| `trde_prica_cnd` | 거래대금조건 |  |  | 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD, 1만단위) 이상 (ex. 50: USD 50만 이상) |
| `sort_tp` | 정렬기준 구분 |  |  | 0:상승률,1:상승폭,2:보합,3:하락율,4:하락폭 |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].rank` | 순위 |  |   |
| `result_list[].mgn_type` | 증거금률 |  |   |
| `result_list[].stex_tp` | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | 종목코드 |  |   |
| `result_list[].stk_nm` | 종목명 |  |   |
| `result_list[].stk_enm` | 종목영문명 |  |   |
| `result_list[].cur_prc` | 현재가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].pred_pre_sig` | 전일대비기호 |  | 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락 |
| `result_list[].pred_pre` | 전일대비 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].flu_rt` | 등락률 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].reg_close_pric` | 정규장종가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].reg_pre_sig` | 정규장대비기호 |  | 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락 |
| `result_list[].reg_pre` | 정규장대비 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].dispty_rt` | 괴리율 |  |   |
| `result_list[].cntr_tm` | 체결시간 |  |   |
| `result_list[].cntr_str` | 체결강도 |  |   |
| `result_list[].cnt` | 횟수 |  |   |

<a id="usa24291"></a>

## `usa24291` · `top_day_session_disparity_etf()` — 미국주식 주간거래 괴리율 상위(ETF)

미국주식 주간거래 괴리율 상위(ETF) (US Top Day-Session Disparity (ETF)) · `POST /api/us/rkinfo`

```python
api.us.ranking.top_day_session_disparity_etf()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `stex_tp` | 거래소구분 |  |  | 0:전체,1:NYSE,2:AMEX,3:NASDAQ |
| `etf_cat1` | ETF카테고리코드1 |  |  | ETF 대카테고리코드 (ETF이고 대분류일 경우 사용), usa10105 cate1 속성 참고 |
| `etf_cat2` | ETF카테고리코드2 |  |  | ETF 중카테고리코드 (ETF이고 중분류일 경우 사용), usa10105 cate2 속성 참고 |
| `stk_cnd` | 종목조건 |  |  | 0:전체,1:증100%,2:증50% |
| `pric_cnd` | 가격조건 |  |  | 0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5:20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상 |
| `trde_qty_tp` | 거래량조건 |  |  | 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만 이상) |
| `trde_prica_cnd` | 거래대금조건 |  |  | 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD, 1만단위) 이상 (ex. 50: USD 50만 이상) |
| `sort_tp` | 정렬기준 구분 |  |  | 0:상승률,1:상승폭,2:보합,3:하락율,4:하락폭 |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].rank` | 순위 |  |   |
| `result_list[].mgn_type` | 증거금률 |  |   |
| `result_list[].stex_tp` | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | 종목코드 |  |   |
| `result_list[].stk_nm` | 종목명 |  |   |
| `result_list[].stk_enm` | 종목영문명 |  |   |
| `result_list[].cur_prc` | 현재가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].pred_pre_sig` | 전일대비기호 |  | 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락 |
| `result_list[].pred_pre` | 전일대비 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].flu_rt` | 등락률 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].reg_close_pric` | 정규장종가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].reg_pre_sig` | 정규장대비기호 |  | 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락 |
| `result_list[].reg_pre` | 정규장대비 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].sel_bid` | 매도호가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].buy_bid` | 매수호가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].dispty_rt` | 괴리율 |  |   |
| `result_list[].cntr_tm` | 체결시간 |  |   |
| `result_list[].cntr_str` | 체결강도 |  |   |
| `result_list[].cnt` | 횟수 |  |   |
| `result_list[].sel_req` | 매도잔량 |  | 단위: 1주 |
| `result_list[].buy_req` | 매수잔량 |  | 단위: 1주 |
