---
seo_title: "키움 REST API 미국주식 순위정보 TR 요청·응답 필드 — api.us.ranking"
description: "키움증권 REST API 미국주식 순위정보 TR 35개(usa01980·usa01990·usa20510 등)의 요청·응답 필드 ID·한글명·필수·길이와 kiwoom-client 파이썬 호출 예."
---

<!-- 자동 생성 파일 — 손으로 고치지 마세요. `python scripts/gen_docs.py` 가 TR 카탈로그(kiwoom_client.spec)로 다시 만듭니다. -->

# `api.us.ranking` — 미국주식 순위정보 (US Ranking)

요청·응답 필드는 키움 공식 REST API 명세에서 만든 TR 카탈로그([출처·라이선스](https://github.com/younghwan91/kiwoom-client/blob/main/src/kiwoom_client/spec/SOURCE.md))에서 옮긴 필드 ID·한글명·필수·길이입니다. 필드 설명·코드값은 싣지 않으니 [키움 REST API 포털](https://openapi.kiwoom.com) 문서를 보세요(자주 쓰는 코드값은 `kiwoom_client.codes`). 값은 모두 문자열로 넘깁니다.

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

| 필드 | 한글명 | 필수 | 길이 |
|---|---|:---:|---:|
| `svc_type` | 서비스 유형 |  | 4 |

**응답**

| 필드 | 한글명 | 길이 |
|---|---|---:|
| `base_date` | 기준날짜 | 8 |
| `base_time` | 기준시간 | 6 |
| `result_list` (list) | 결과리스트 |  |
| `result_list[].rank` | 종목순위 | 2 |
| `result_list[].stk_cd` | 종목코드 | 16 |
| `result_list[].stk_nm` | 종목명 | 40 |
| `result_list[].sign` | 등락부호 | 1 |
| `result_list[].chg_val` | 직전대비 순위변화값 | 2 |
| `result_list[].curr_pric` | 현재가 | 16 |
| `result_list[].sign_for_gjga` | 기준가대비 부호 | 1 |
| `result_list[].diff_rate_for_gjga` | 기준가대비 등락률 | 10 |
| `result_list[].sign_for_prev` | 직전기준대비 부호 | 1 |
| `result_list[].diff_rate_for_prev` | 직전기준대비 등락률 | 10 |
| `result_list[].stex_tp` | 거래소구분 | 2 |

<a id="usa01990"></a>

## `usa01990` · `top_watchlist_registrations()` — 미국주식 관심종목 등록 상위

미국주식 관심종목 등록 상위 (US Top Watchlist Registrations) · `POST /api/us/rkinfo`

```python
api.us.ranking.top_watchlist_registrations()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 |
|---|---|:---:|---:|
| `dt_unit_tp` | 일,주,월단위구분 |  |  |
| `stk_tp` | 시장구분 |  |  |

**응답**

| 필드 | 한글명 | 길이 |
|---|---|---:|
| `result_list` (list) | 결과리스트 |  |
| `result_list[].rank` | 순위 |  |
| `result_list[].rank_flu_sig` | 순위등락부호 |  |
| `result_list[].rank_flu` | 순위등락폭 |  |
| `result_list[].stex_tp` | 거래소구분 |  |
| `result_list[].stk_cd` | 종목코드 |  |
| `result_list[].stk_nm` | 종목명 |  |
| `result_list[].stk_enm` | 종목영문명 |  |
| `result_list[].cur_prc` | 현재가 |  |
| `result_list[].pred_pre_sig` | 전일거래량대비 |  |
| `result_list[].pred_pre` | 전일대비 |  |
| `result_list[].flu_rt` | 등락률 |  |

<a id="usa20510"></a>

## `usa20510` · `top_period_change()` — 미국주식 기간별 등락률상위(주식/업종)

미국주식 기간별 등락률상위(주식/업종) (US Top Change Rate by Period (Stock/Sector)) · `POST /api/us/rkinfo`

```python
api.us.ranking.top_period_change()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 |
|---|---|:---:|---:|
| `stex_tp` | 거래소구분 |  |  |
| `inds_cd` | 업종코드 |  |  |
| `stk_tp` | 종목구분 |  |  |
| `stk_cnd` | 종목조건 |  |  |
| `tm` | n일전 구분 |  |  |
| `trde_qty_tp` | 거래량조건 |  |  |
| `pric_cnd` | 가격조건 |  |  |
| `trde_prica_cnd` | 거래대금조건 |  |  |

**응답**

| 필드 | 한글명 | 길이 |
|---|---|---:|
| `result_list` (list) | 결과리스트 |  |
| `result_list[].rank` | 순위 |  |
| `result_list[].stex_tp` | 거래소구분 |  |
| `result_list[].stk_cd` | 종목코드 |  |
| `result_list[].stk_nm` | 종목명 |  |
| `result_list[].stk_enm` | 종목영문명 |  |
| `result_list[].stdt_base_pric` | 시작일기준가 |  |
| `result_list[].endt_base_pric` | 종료일기준가 |  |
| `result_list[].pred_pre_sig` | 전일대비기호 |  |
| `result_list[].pred_pre` | 전일대비 |  |
| `result_list[].flu_rt` | 등락률 |  |
| `result_list[].stdt_trde_qty` | 시작일거래량 |  |
| `result_list[].endt_trde_qty` | 종료일거래량 |  |

<a id="usa20511"></a>

## `usa20511` · `top_period_change_etf()` — 미국주식 기간별 등락률상위(ETF)

미국주식 기간별 등락률상위(ETF) (US Top Change Rate by Period (ETF)) · `POST /api/us/rkinfo`

```python
api.us.ranking.top_period_change_etf()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 |
|---|---|:---:|---:|
| `stex_tp` | 거래소구분 |  |  |
| `etf_cat1` | ETF코드1 |  |  |
| `etf_cat2` | ETF코드2 |  |  |
| `stk_cnd` | 종목조건 |  |  |
| `tm` | n일전 구분 |  |  |
| `trde_qty_tp` | 거래량조건 |  |  |
| `pric_cnd` | 가격조건 |  |  |
| `trde_prica_cnd` | 거래대금조건 |  |  |

**응답**

| 필드 | 한글명 | 길이 |
|---|---|---:|
| `result_list` (list) | 결과리스트 |  |
| `result_list[].rank` | 순위 |  |
| `result_list[].stex_tp` | 거래소구분 |  |
| `result_list[].stk_cd` | 종목코드 |  |
| `result_list[].stk_nm` | 종목명 |  |
| `result_list[].stk_enm` | 종목영문명 |  |
| `result_list[].stdt_base_pric` | 시작일기준가 |  |
| `result_list[].endt_base_pric` | 종료일기준가 |  |
| `result_list[].pred_pre_sig` | 전일대비기호 |  |
| `result_list[].pred_pre` | 전일대비 |  |
| `result_list[].flu_rt` | 등락률 |  |
| `result_list[].stdt_trde_qty` | 시작일거래량 |  |
| `result_list[].endt_trde_qty` | 종료일거래량 |  |

<a id="usa20512"></a>

## `usa20512` · `top_period_change_watchlist()` — 미국주식 기간별 등락률상위(관심종목)

미국주식 기간별 등락률상위(관심종목) (US Top Change Rate by Period (Watchlist)) · `POST /api/us/rkinfo`

```python
api.us.ranking.top_period_change_watchlist()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 |
|---|---|:---:|---:|
| `stex_tp` | 거래소구분 |  |  |
| `stk_cd` | 종목코드 |  |  |
| `tm` | n일전 설정 |  |  |
| `trde_qty_tp` | 거래량조건 |  |  |
| `stk_cnd` | 종목조건 |  |  |
| `pric_cnd` | 가격조건 |  |  |
| `trde_prica_cnd` | 거래대금조건 |  |  |

**응답**

| 필드 | 한글명 | 길이 |
|---|---|---:|
| `result_list` (list) | 결과리스트 |  |
| `result_list[].rank` | 순위 |  |
| `result_list[].stex_tp` | 거래소구분 |  |
| `result_list[].stk_cd` | 종목코드 |  |
| `result_list[].stk_nm` | 종목명 |  |
| `result_list[].stk_enm` | 종목영문명 |  |
| `result_list[].stdt_base_pric` | 시작일기준가 |  |
| `result_list[].endt_base_pric` | 종료일기준가 |  |
| `result_list[].pred_pre_sig` | 전일대비기호 |  |
| `result_list[].pred_pre` | 전일대비 |  |
| `result_list[].flu_rt` | 등락률 |  |
| `result_list[].stdt_trde_qty` | 시작일거래량 |  |
| `result_list[].endt_trde_qty` | 종료일거래량 |  |

<a id="usa20530"></a>

## `usa20530` · `top_volume_today()` — 미국주식 당일 거래량 상위(주식/업종)

미국주식 당일 거래량 상위(주식/업종) (US Top Volume Today (Stock/Sector)) · `POST /api/us/rkinfo`

```python
api.us.ranking.top_volume_today()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 |
|---|---|:---:|---:|
| `stex_tp` | 거래소 구분 |  |  |
| `inds_cd` | 업종코드 |  |  |
| `stk_tp` | 종목 구분 |  |  |
| `trde_qty_tp` | 거래량조건 |  |  |
| `qry_tp` | 정렬기준 구분 |  |  |
| `stk_cnd` | 종목필터 구분 |  |  |
| `pric_cnd` | 검색가격대 구분 |  |  |
| `trde_prica_cnd` | 거래대금조건 |  |  |

**응답**

| 필드 | 한글명 | 길이 |
|---|---|---:|
| `result_list` (list) | 결과리스트 |  |
| `result_list[].rank` | 순위 |  |
| `result_list[].stex_tp` | 거래소구분 |  |
| `result_list[].stk_cd` | 종목코드 |  |
| `result_list[].stk_nm` | 종목명 |  |
| `result_list[].stk_enm` | 종목영문명 |  |
| `result_list[].cur_prc` | 현재가 |  |
| `result_list[].pred_pre_sig` | 전일대비기호 |  |
| `result_list[].pred_pre` | 전일대비 |  |
| `result_list[].flu_rt` | 등락률 |  |
| `result_list[].acc_trde_qty` | 거래량 |  |
| `result_list[].pred_rt` | 전일비 |  |
| `result_list[].trde_prica` | 거래대금 |  |

<a id="usa20531"></a>

## `usa20531` · `top_volume_today_etf()` — 미국주식 당일 거래량 상위(ETF)

미국주식 당일 거래량 상위(ETF) (US Top Volume Today (ETF)) · `POST /api/us/rkinfo`

```python
api.us.ranking.top_volume_today_etf()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 |
|---|---|:---:|---:|
| `stex_tp` | 거래소 구분 |  |  |
| `etf_cat1` | ETF카테고리코드1 |  |  |
| `etf_cat2` | ETF카테고리코드2 |  |  |
| `trde_qty_tp` | 거래량조건 |  |  |
| `qry_tp` | 정렬기준 구분 |  |  |
| `stk_cnd` | 종목필터 구분 |  |  |
| `pric_cnd` | 검색가격대 구분 |  |  |
| `trde_prica_cnd` | 거래대금조건 |  |  |

**응답**

| 필드 | 한글명 | 길이 |
|---|---|---:|
| `result_list` (list) | 결과리스트 |  |
| `result_list[].rank` | 순위 |  |
| `result_list[].stex_tp` | 거래소구분 |  |
| `result_list[].stk_cd` | 종목코드 |  |
| `result_list[].stk_nm` | 종목명 |  |
| `result_list[].stk_enm` | 종목영문명 |  |
| `result_list[].cur_prc` | 현재가 |  |
| `result_list[].pred_pre_sig` | 전일대비기호 |  |
| `result_list[].pred_pre` | 전일대비 |  |
| `result_list[].flu_rt` | 등락률 |  |
| `result_list[].acc_trde_qty` | 거래량 |  |
| `result_list[].pred_rt` | 전일비 |  |
| `result_list[].trde_prica` | 거래대금 |  |

<a id="usa20540"></a>

## `usa20540` · `top_trade_value_today()` — 미국주식 당일 거래대금 상위(주식/업종)

미국주식 당일 거래대금 상위(주식/업종) (US Top Trading Value Today (Stock/Sector)) · `POST /api/us/rkinfo`

```python
api.us.ranking.top_trade_value_today()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 |
|---|---|:---:|---:|
| `stex_tp` | 거래소 구분 |  |  |
| `inds_cd` | 업종코드 |  |  |
| `stk_tp` | 종목 구분 |  |  |
| `trde_qty_tp` | 거래량조건 |  |  |
| `stk_cnd` | 종목필터 구분 |  |  |
| `pric_cnd` | 검색가격대 구분 |  |  |
| `trde_prica_cnd` | 거래대금조건 |  |  |

**응답**

| 필드 | 한글명 | 길이 |
|---|---|---:|
| `result_list` (list) | 결과리스트 |  |
| `result_list[].rank` | 순위 |  |
| `result_list[].stex_tp` | 거래소 구분 |  |
| `result_list[].stk_cd` | 종목코드 |  |
| `result_list[].stk_nm` | 종목명 |  |
| `result_list[].stk_enm` | 종목영문명 |  |
| `result_list[].cur_prc` | 현재가 |  |
| `result_list[].pred_pre_sig` | 전일대비기호 |  |
| `result_list[].pred_pre` | 전일대비 |  |
| `result_list[].flu_rt` | 등락률 |  |
| `result_list[].acc_trde_qty` | 거래량 |  |
| `result_list[].pred_trde_qty` | 전일거래량 |  |
| `result_list[].trde_prica` | 거래대금 |  |

<a id="usa20541"></a>

## `usa20541` · `top_trade_value_today_etf()` — 미국주식 당일 거래대금 상위(ETF)

미국주식 당일 거래대금 상위(ETF) (US Top Trading Value Today (ETF)) · `POST /api/us/rkinfo`

```python
api.us.ranking.top_trade_value_today_etf()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 |
|---|---|:---:|---:|
| `stex_tp` | 거래소 구분 |  |  |
| `etf_cat1` | ETF카테고리코드1 |  |  |
| `etf_cat2` | ETF카테고리코드2 |  |  |
| `trde_qty_tp` | 거래량조건 |  |  |
| `stk_cnd` | 종목필터 구분 |  |  |
| `pric_cnd` | 검색가격대 구분 |  |  |
| `trde_prica_cnd` | 거래대금조건 |  |  |

**응답**

| 필드 | 한글명 | 길이 |
|---|---|---:|
| `result_list` (list) | 결과리스트 |  |
| `result_list[].rank` | 순위 |  |
| `result_list[].stex_tp` | 거래소 구분 |  |
| `result_list[].stk_cd` | 종목코드 |  |
| `result_list[].stk_nm` | 종목명 |  |
| `result_list[].stk_enm` | 종목영문명 |  |
| `result_list[].cur_prc` | 현재가 |  |
| `result_list[].pred_pre_sig` | 전일대비기호 |  |
| `result_list[].pred_pre` | 전일대비 |  |
| `result_list[].flu_rt` | 등락률 |  |
| `result_list[].acc_trde_qty` | 거래량 |  |
| `result_list[].pred_trde_qty` | 전일거래량 |  |
| `result_list[].trde_prica` | 거래대금 |  |

<a id="usa20550"></a>

## `usa20550` · `top_market_cap()` — 미국주식 시가총액상위(주식/업종)

미국주식 시가총액상위(주식/업종) (US Top Market Cap (Stock/Sector)) · `POST /api/us/rkinfo`

```python
api.us.ranking.top_market_cap()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 |
|---|---|:---:|---:|
| `stex_tp` | 거래소 구분 |  |  |
| `inds_cd` | 업종코드 |  |  |
| `stk_tp` | 종목 구분 |  |  |
| `trde_qty_tp` | 거래량조건 |  |  |
| `stk_cnd` | 종목필터 구분 |  |  |
| `pric_cnd` | 검색가격대 구분 |  |  |
| `trde_prica_cnd` | 거래대금조건 |  |  |

**응답**

| 필드 | 한글명 | 길이 |
|---|---|---:|
| `result_list` (list) | 결과리스트 |  |
| `result_list[].rank` | 순위 |  |
| `result_list[].mgn_type` | 증거금률 |  |
| `result_list[].stex_tp` | 거래소구분 |  |
| `result_list[].stk_cd` | 종목코드 |  |
| `result_list[].stk_nm` | 종목명 |  |
| `result_list[].stk_enm` | 종목영문명 |  |
| `result_list[].mac` | 시가총액 |  |
| `result_list[].trde_pre_rt` | 거래대비율 |  |
| `result_list[].mac_wght` | 시가총액비 |  |
| `result_list[].cur_prc` | 현재가 |  |
| `result_list[].pred_pre_sig` | 전일대비기호 |  |
| `result_list[].pred_pre` | 전일대비 |  |
| `result_list[].flu_rt` | 등락률 |  |
| `result_list[].acc_trde_qty` | 거래량 |  |

<a id="usa20551"></a>

## `usa20551` · `top_market_cap_etf()` — 미국주식 시가총액상위(ETF)

미국주식 시가총액상위(ETF) (US Top Market Cap (ETF)) · `POST /api/us/rkinfo`

```python
api.us.ranking.top_market_cap_etf()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 |
|---|---|:---:|---:|
| `stex_tp` | 거래소 구분 |  |  |
| `etf_cat1` | ETF카테고리코드1 |  |  |
| `etf_cat2` | ETF카테고리코드2 |  |  |
| `trde_qty_tp` | 거래량조건 |  |  |
| `stk_cnd` | 종목필터 구분 |  |  |
| `pric_cnd` | 검색가격대 구분 |  |  |
| `trde_prica_cnd` | 거래대금조건 |  |  |

**응답**

| 필드 | 한글명 | 길이 |
|---|---|---:|
| `result_list` (list) | 결과리스트 |  |
| `result_list[].rank` | 순위 |  |
| `result_list[].mgn_type` | 증거금률 |  |
| `result_list[].stex_tp` | 거래소구분 |  |
| `result_list[].stk_cd` | 종목코드 |  |
| `result_list[].stk_nm` | 종목명 |  |
| `result_list[].stk_enm` | 종목영문명 |  |
| `result_list[].mac` | 시가총액 |  |
| `result_list[].trde_pre_rt` | 거래대비율 |  |
| `result_list[].mac_wght` | 시가총액비 |  |
| `result_list[].cur_prc` | 현재가 |  |
| `result_list[].pred_pre_sig` | 전일대비기호 |  |
| `result_list[].pred_pre` | 전일대비 |  |
| `result_list[].flu_rt` | 등락률 |  |
| `result_list[].acc_trde_qty` | 거래량 |  |

<a id="usa20880"></a>

## `usa20880` · `kiwoom_top_traded()` — 키움 거래 상위 종목(미국주식)

키움 거래 상위 종목(미국주식) (Kiwoom Top Traded (US Stocks)) · `POST /api/us/rkinfo`

```python
api.us.ranking.kiwoom_top_traded()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 |
|---|---|:---:|---:|
| `qry_tp` | 조회구분 |  |  |
| `dt_unit_tp` | 일,주,월단위구분 |  |  |

**응답**

| 필드 | 한글명 | 길이 |
|---|---|---:|
| `result_list` (list) | 결과리스트 |  |
| `result_list[].stex_tp` | 거래소구분 |  |
| `result_list[].stk_cd` | 종목코드 |  |
| `result_list[].stk_nm` | 종목명 |  |
| `result_list[].stk_enm` | 종목영문명 |  |
| `result_list[].kw_high_rank` | 키움상위순위 |  |
| `result_list[].kw_high_rank_sig` | 키움상위순위등락부호 |  |
| `result_list[].kw_high_rank_hl` | 키움상위 순위등락폭 |  |
| `result_list[].cur_prc` | 현재가 |  |
| `result_list[].flu_rt` | 등락률 |  |

<a id="usa20881"></a>

## `usa20881` · `kiwoom_top_traded_etf()` — 키움 거래 상위 종목(미국 ETF)

키움 거래 상위 종목(미국 ETF) (Kiwoom Top Traded (US ETF)) · `POST /api/us/rkinfo`

```python
api.us.ranking.kiwoom_top_traded_etf()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 |
|---|---|:---:|---:|
| `qry_tp` | 조회구분 |  |  |
| `dt_unit_tp` | 일,주,월단위구분 |  |  |

**응답**

| 필드 | 한글명 | 길이 |
|---|---|---:|
| `result_list` (list) | 결과리스트 |  |
| `result_list[].stex_tp` | 거래소구분 |  |
| `result_list[].stk_cd` | 종목코드 |  |
| `result_list[].stk_nm` | 종목명 |  |
| `result_list[].stk_enm` | 종목영문명 |  |
| `result_list[].kw_high_rank` | 키움상위순위 |  |
| `result_list[].kw_high_rank_sig` | 키움상위순위등락부호 |  |
| `result_list[].kw_high_rank_hl` | 키움상위 순위등락폭 |  |
| `result_list[].cur_prc` | 현재가 |  |
| `result_list[].flu_rt` | 등락률 |  |

<a id="usa20910"></a>

## `usa20910` · `top_change_vs_prev_close()` — 미국주식 전일대비 등락률상위(주식/업종)

미국주식 전일대비 등락률상위(주식/업종) (US Top Change vs Prev Close (Stock/Sector)) · `POST /api/us/rkinfo`

```python
api.us.ranking.top_change_vs_prev_close()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 |
|---|---|:---:|---:|
| `stex_tp` | 거래소구분 |  |  |
| `inds_cd` | 업종코드 |  |  |
| `inds_cls_tp` | 미국업종구분 |  |  |
| `sort_tp` | 정렬기준 |  |  |
| `stk_tp` | 종목구분 |  |  |
| `stk_cnd` | 종목조건 |  |  |
| `pric_cnd` | 가격조건 |  |  |
| `trde_prica_cnd` | 거래대금조건 |  |  |
| `trde_qty_tp` | 거래량조건 |  |  |

**응답**

| 필드 | 한글명 | 길이 |
|---|---|---:|
| `result_list` (list) | 결과리스트 |  |
| `result_list[].rank` | 순위 |  |
| `result_list[].stex_tp` | 거래소구분 |  |
| `result_list[].stk_cd` | 종목코드 |  |
| `result_list[].stk_nm` | 종목명 |  |
| `result_list[].stk_enm` | 종목영문명 |  |
| `result_list[].cur_prc` | 현재가 |  |
| `result_list[].pred_pre_sig` | 전일대비기호 |  |
| `result_list[].pred_pre` | 전일대비 |  |
| `result_list[].flu_rt` | 등락률 |  |
| `result_list[].sel_req` | 매도잔량 |  |
| `result_list[].buy_req` | 매수잔량 |  |
| `result_list[].trde_qty` | 거래량 |  |
| `result_list[].cnt` | 횟수 |  |

<a id="usa20911"></a>

## `usa20911` · `top_change_vs_prev_close_etf()` — 미국주식 전일대비 등락률상위(ETF)

미국주식 전일대비 등락률상위(ETF) (US Top Change vs Prev Close (ETF)) · `POST /api/us/rkinfo`

```python
api.us.ranking.top_change_vs_prev_close_etf()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 |
|---|---|:---:|---:|
| `stex_tp` | 거래소구분 |  |  |
| `etf_cat1` | ETF카테고리코드1 |  |  |
| `etf_cat2` | ETF카테고리코드2 |  |  |
| `sort_tp` | 정렬기준 |  |  |
| `stk_cnd` | 종목조건 |  |  |
| `pric_cnd` | 가격조건 |  |  |
| `trde_prica_cnd` | 거래대금조건 |  |  |
| `trde_qty_tp` | 거래량조건 |  |  |

**응답**

| 필드 | 한글명 | 길이 |
|---|---|---:|
| `result_list` (list) | 결과리스트 |  |
| `result_list[].rank` | 순위 |  |
| `result_list[].stex_tp` | 거래소구분 |  |
| `result_list[].stk_cd` | 종목코드 |  |
| `result_list[].stk_nm` | 종목명 |  |
| `result_list[].stk_enm` | 종목영문명 |  |
| `result_list[].cur_prc` | 현재가 |  |
| `result_list[].pred_pre_sig` | 전일대비기호 |  |
| `result_list[].pred_pre` | 전일대비 |  |
| `result_list[].flu_rt` | 등락률 |  |
| `result_list[].sel_req` | 매도잔량 |  |
| `result_list[].buy_req` | 매수잔량 |  |
| `result_list[].trde_qty` | 거래량 |  |
| `result_list[].cnt` | 횟수 |  |

<a id="usa20920"></a>

## `usa20920` · `top_change_vs_open()` — 미국주식 시가대비 등락률상위(주식/업종)

미국주식 시가대비 등락률상위(주식/업종) (US Top Change vs Open (Stock/Sector)) · `POST /api/us/rkinfo`

```python
api.us.ranking.top_change_vs_open()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 |
|---|---|:---:|---:|
| `stex_tp` | 거래소구분 |  |  |
| `inds_cd` | 업종코드 |  |  |
| `trde_qty_tp` | 거래량조건 |  |  |
| `stk_tp` | 종목구분 |  |  |
| `stk_cnd` | 종목조건 |  |  |
| `pric_cnd` | 가격조건 |  |  |
| `trde_prica_cnd` | 거래대금조건 |  |  |
| `sort_tp` | 정렬기준 |  |  |

**응답**

| 필드 | 한글명 | 길이 |
|---|---|---:|
| `result_list` (list) | 결과리스트 |  |
| `result_list[].rank` | 순위 |  |
| `result_list[].stex_tp` | 거래소구분 |  |
| `result_list[].stk_cd` | 종목코드 |  |
| `result_list[].stk_nm` | 종목명 |  |
| `result_list[].stk_enm` | 종목영문명 |  |
| `result_list[].cur_prc` | 현재가 |  |
| `result_list[].pred_pre_sig` | 전일대비기호 |  |
| `result_list[].pred_pre` | 전일대비 |  |
| `result_list[].flu_rt` | 등락률 |  |
| `result_list[].high_pric` | 고가 |  |
| `result_list[].low_pric` | 저가 |  |
| `result_list[].open_pric_pre` | 시가대비 등락률 |  |
| `result_list[].acc_trde_qty` | 거래량 |  |
| `result_list[].cntr_tm` | 체결시간 |  |
| `result_list[].open_pric` | 시가 |  |

<a id="usa20921"></a>

## `usa20921` · `top_change_vs_open_etf()` — 미국주식 시가대비 등락률상위(ETF)

미국주식 시가대비 등락률상위(ETF) (US Top Change vs Open (ETF)) · `POST /api/us/rkinfo`

```python
api.us.ranking.top_change_vs_open_etf()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 |
|---|---|:---:|---:|
| `stex_tp` | 거래소구분 |  |  |
| `etf_cat1` | ETF카테고리코드1 |  |  |
| `etf_cat2` | ETF카테고리코드2 |  |  |
| `trde_qty_tp` | 거래량조건 |  |  |
| `stk_cnd` | 종목조건 |  |  |
| `pric_cnd` | 가격조건 |  |  |
| `trde_prica_cnd` | 거래대금조건 |  |  |
| `sort_tp` | 정렬기준 |  |  |

**응답**

| 필드 | 한글명 | 길이 |
|---|---|---:|
| `result_list` (list) | 결과리스트 |  |
| `result_list[].rank` | 순위 |  |
| `result_list[].stex_tp` | 거래소구분 |  |
| `result_list[].stk_cd` | 종목코드 |  |
| `result_list[].stk_nm` | 종목명 |  |
| `result_list[].stk_enm` | 종목영문명 |  |
| `result_list[].cur_prc` | 현재가 |  |
| `result_list[].pred_pre_sig` | 전일대비기호 |  |
| `result_list[].pred_pre` | 전일대비 |  |
| `result_list[].flu_rt` | 등락률 |  |
| `result_list[].high_pric` | 고가 |  |
| `result_list[].low_pric` | 저가 |  |
| `result_list[].open_pric_pre` | 시가대비 등락률 |  |
| `result_list[].acc_trde_qty` | 거래량 |  |
| `result_list[].cntr_tm` | 체결시간 |  |
| `result_list[].open_pric` | 시가 |  |

<a id="usa20922"></a>

## `usa20922` · `top_change_vs_open_watchlist()` — 미국주식 시가대비 등락률상위(관심종목)

미국주식 시가대비 등락률상위(관심종목) (US Top Change vs Open (Watchlist)) · `POST /api/us/rkinfo`

```python
api.us.ranking.top_change_vs_open_watchlist()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 |
|---|---|:---:|---:|
| `stex_tp` | 거래소구분 |  |  |
| `stk_cd` | 관심종목코드 |  |  |
| `sort_tp` | 정렬기준 |  |  |
| `stk_tp` | 종목구분 |  |  |
| `stk_cnd` | 종목조건 |  |  |
| `pric_cnd` | 가격조건 |  |  |
| `trde_prica_cnd` | 거래대금조건 |  |  |
| `trde_qty_tp` | 거래량조건 |  |  |

**응답**

| 필드 | 한글명 | 길이 |
|---|---|---:|
| `result_list` (list) | 결과리스트 |  |
| `result_list[].rank` | 순위 |  |
| `result_list[].stex_tp` | 거래소구분 |  |
| `result_list[].stk_cd` | 종목코드 |  |
| `result_list[].stk_nm` | 종목명 |  |
| `result_list[].stk_enm` | 종목영문명 |  |
| `result_list[].cur_prc` | 현재가 |  |
| `result_list[].pred_pre_sig` | 전일대비기호 |  |
| `result_list[].pred_pre` | 전일대비 |  |
| `result_list[].flu_rt` | 등락률 |  |
| `result_list[].low_pric` | 저가 |  |
| `result_list[].high_pric` | 고가 |  |
| `result_list[].open_pric_pre` | 시가대비 |  |
| `result_list[].acc_trde_qty` | 거래량 |  |
| `result_list[].cntr_tm` | 시간 |  |
| `result_list[].open_pric` | 시가 |  |

<a id="usa20940"></a>

## `usa20940` · `top_cumulative_change()` — 미국주식 누적 등락률 상위(주식/업종)

미국주식 누적 등락률 상위(주식/업종) (US Top Cumulative Change (Stock/Sector)) · `POST /api/us/rkinfo`

```python
api.us.ranking.top_cumulative_change()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 |
|---|---|:---:|---:|
| `stex_tp` | 거래소 구분 |  |  |
| `inds_cd` | 업종코드 |  |  |
| `stk_tp` | 종목구분 |  |  |
| `sort_tp` | 정렬기준구분 |  |  |
| `pric_cnd1` | 가격1 구분 |  |  |
| `pric_cnd2` | 가격2 구분 |  |  |
| `base_dt` | 기준일자 |  |  |
| `stk_cnd` | 종목조건 |  |  |
| `trde_qty_tp` | 거래량조건 |  |  |
| `pric_cnd` | 검색가격대 구분 |  |  |
| `trde_prica_cnd` | 거래대금조건 |  |  |

**응답**

| 필드 | 한글명 | 길이 |
|---|---|---:|
| `result_list` (list) | 결과리스트 |  |
| `result_list[].rank` | 순위 |  |
| `result_list[].mgn_type` | 증거금률 |  |
| `result_list[].stex_tp` | 거래소구분 |  |
| `result_list[].stk_cd` | 종목코드 |  |
| `result_list[].stk_nm` | 종목명 |  |
| `result_list[].stk_enm` | 종목영문명 |  |
| `result_list[].cur_prc` | 현재가 |  |
| `result_list[].pred_pre_sig` | 전일대비기호 |  |
| `result_list[].pred_pre` | 전일대비 |  |
| `result_list[].flu_rt` | 등락률 |  |
| `result_list[].acc_trde_qty` | 거래량 |  |
| `result_list[].hgst_pric` | 최고가 |  |
| `result_list[].stk_high_dt` | 종목최고일자 |  |
| `result_list[].lwst_pric` | 최저가 |  |
| `result_list[].stk_low_dt` | 종목최저일자 |  |
| `result_list[].acc_flu_rt` | 누적등락률 |  |
| `result_list[].acc_flu_amt` | 누적등락폭 |  |

<a id="usa20941"></a>

## `usa20941` · `top_cumulative_change_etf()` — 미국주식 누적 등락률 상위(ETF)

미국주식 누적 등락률 상위(ETF) (US Top Cumulative Change (ETF)) · `POST /api/us/rkinfo`

```python
api.us.ranking.top_cumulative_change_etf()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 |
|---|---|:---:|---:|
| `stex_tp` | 거래소 구분 |  |  |
| `etf_cat1` | ETF카테고리코드1 |  |  |
| `etf_cat2` | ETF카테고리코드2 |  |  |
| `sort_tp` | 정렬기준구분 |  |  |
| `pric_cnd1` | 가격1 구분 |  |  |
| `pric_cnd2` | 가격2 구분 |  |  |
| `base_dt` | 기준일자 |  |  |
| `stk_cnd` | 종목조건 |  |  |
| `trde_qty_tp` | 거래량조건 |  |  |
| `pric_cnd` | 검색가격대 구분 |  |  |
| `trde_prica_cnd` | 거래대금조건 |  |  |

**응답**

| 필드 | 한글명 | 길이 |
|---|---|---:|
| `result_list` (list) | 결과리스트 |  |
| `result_list[].rank` | 순위 |  |
| `result_list[].mgn_type` | 증거금률 |  |
| `result_list[].stex_tp` | 거래소구분 |  |
| `result_list[].stk_cd` | 종목코드 |  |
| `result_list[].stk_nm` | 종목명 |  |
| `result_list[].stk_enm` | 종목영문명 |  |
| `result_list[].cur_prc` | 현재가 |  |
| `result_list[].pred_pre_sig` | 전일대비기호 |  |
| `result_list[].pred_pre` | 전일대비 |  |
| `result_list[].flu_rt` | 등락률 |  |
| `result_list[].acc_trde_qty` | 거래량 |  |
| `result_list[].hgst_pric` | 최고가 |  |
| `result_list[].stk_high_dt` | 종목최고일자 |  |
| `result_list[].lwst_pric` | 최저가 |  |
| `result_list[].stk_low_dt` | 종목최저일자 |  |
| `result_list[].acc_flu_rt` | 누적등락률 |  |
| `result_list[].acc_flu_amt` | 누적등락폭 |  |

<a id="usa20960"></a>

## `usa20960` · `top_prev_day_trading()` — 미국주식 전일 거래상위(주식/업종)

미국주식 전일 거래상위(주식/업종) (US Top Previous-Day Trading (Stock/Sector)) · `POST /api/us/rkinfo`

```python
api.us.ranking.top_prev_day_trading()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 |
|---|---|:---:|---:|
| `stex_tp` | 거래소 구분 |  |  |
| `inds_cd` | 업종코드 |  |  |
| `stk_tp` | 종목 구분 |  |  |
| `qry_tp` | 정렬기준구분 |  |  |

**응답**

| 필드 | 한글명 | 길이 |
|---|---|---:|
| `result_list` (list) | 결과리스트 |  |
| `result_list[].rank` | 순위 |  |
| `result_list[].stex_tp` | 거래소구분 |  |
| `result_list[].stk_cd` | 종목코드 |  |
| `result_list[].stk_nm` | 종목명 |  |
| `result_list[].stk_enm` | 종목영문명 |  |
| `result_list[].cur_prc` | 현재가 |  |
| `result_list[].pred_pre_sig` | 전일대비기호 |  |
| `result_list[].pred_pre` | 전일대비 |  |
| `result_list[].pred_rt` | 전일비 |  |
| `result_list[].acc_trde_qty` | 당일거래량 |  |

<a id="usa20961"></a>

## `usa20961` · `top_prev_day_trading_etf()` — 미국주식 전일 거래상위(ETF)

미국주식 전일 거래상위(ETF) (US Top Previous-Day Trading (ETF)) · `POST /api/us/rkinfo`

```python
api.us.ranking.top_prev_day_trading_etf()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 |
|---|---|:---:|---:|
| `stex_tp` | 거래소 구분 |  |  |
| `etf_cat1` | ETF카테고리코드1 |  |  |
| `etf_cat2` | ETF카테고리코드2 |  |  |
| `qry_tp` | 정렬기준구분 |  |  |

**응답**

| 필드 | 한글명 | 길이 |
|---|---|---:|
| `result_list` (list) | 결과리스트 |  |
| `result_list[].rank` | 순위 |  |
| `result_list[].stex_tp` | 거래소구분 |  |
| `result_list[].stk_cd` | 종목코드 |  |
| `result_list[].stk_nm` | 종목명 |  |
| `result_list[].stk_enm` | 종목영문명 |  |
| `result_list[].cur_prc` | 현재가 |  |
| `result_list[].pred_pre_sig` | 전일대비기호 |  |
| `result_list[].pred_pre` | 전일대비 |  |
| `result_list[].pred_rt` | 전일비 |  |
| `result_list[].acc_trde_qty` | 당일거래량 |  |

<a id="usa24110"></a>

## `usa24110` · `change_vs_high_low()` — 미국주식 최고최저가대비 상승하락(주식/업종)

미국주식 최고최저가대비 상승하락(주식/업종) (US Rise/Fall vs High/Low (Stock/Sector)) · `POST /api/us/rkinfo`

```python
api.us.ranking.change_vs_high_low()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 |
|---|---|:---:|---:|
| `stex_tp` | 거래소 구분 |  |  |
| `inds_cd` | 업종코드 |  |  |
| `stk_tp` | 종목 구분 |  |  |
| `sort_tp` | 정렬기준구분 |  |  |
| `dt_tp` | 기간구분 |  |  |
| `stk_cnd` | 종목조건 |  |  |
| `trde_qty_tp` | 거래량조건 |  |  |
| `pric_cnd` | 가격조건 |  |  |
| `trde_prica_cnd` | 거래대금조건 |  |  |

**응답**

| 필드 | 한글명 | 길이 |
|---|---|---:|
| `result_list` (list) | 결과리스트 |  |
| `result_list[].rank` | 순위 |  |
| `result_list[].mgn_type` | 증거금률 |  |
| `result_list[].stex_tp` | 거래소구분 |  |
| `result_list[].stk_cd` | 종목코드 |  |
| `result_list[].stk_nm` | 종목명 |  |
| `result_list[].stk_enm` | 종목영문명 |  |
| `result_list[].cur_prc` | 현재가 |  |
| `result_list[].pred_pre_sig` | 전일대비기호 |  |
| `result_list[].pred_pre` | 전일대비 |  |
| `result_list[].flu_rt` | 등락률 |  |
| `result_list[].oyr_hgst` | 연중최고가 |  |
| `result_list[].oyr_lwst` | 연중최저가 |  |
| `result_list[].52wk_hgst_pric` | 52주 최고가 |  |
| `result_list[].52wk_lwst_pric` | 52주 최저가 |  |
| `result_list[].hl_pre_sig` | 최저가/최고가 대비기호 |  |
| `result_list[].hl_pre` | 최저가/최고가대비 |  |
| `result_list[].pre_flu_rt` | 대비등락율 |  |
| `result_list[].base_dt` | 최고/최저일시 |  |
| `result_list[].acc_trde_qty` | 누적거래량 |  |

<a id="usa24111"></a>

## `usa24111` · `change_vs_high_low_etf()` — 미국주식 최고최저가대비 상승하락(ETF)

미국주식 최고최저가대비 상승하락(ETF) (US Rise/Fall vs High/Low (ETF)) · `POST /api/us/rkinfo`

```python
api.us.ranking.change_vs_high_low_etf()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 |
|---|---|:---:|---:|
| `stex_tp` | 거래소 구분 |  |  |
| `etf_cat1` | ETF카테고리코드1 |  |  |
| `etf_cat2` | ETF카테고리코드2 |  |  |
| `sort_tp` | 정렬기준구분 |  |  |
| `dt_tp` | 기간구분 |  |  |
| `stk_cnd` | 종목조건 |  |  |
| `trde_qty_tp` | 거래량조건 |  |  |
| `pric_cnd` | 가격조건 |  |  |
| `trde_prica_cnd` | 거래대금조건 |  |  |

**응답**

| 필드 | 한글명 | 길이 |
|---|---|---:|
| `result_list` (list) | 결과리스트 |  |
| `result_list[].rank` | 순위 |  |
| `result_list[].mgn_type` | 증거금률 |  |
| `result_list[].stex_tp` | 거래소구분 |  |
| `result_list[].stk_cd` | 종목코드 |  |
| `result_list[].stk_nm` | 종목명 |  |
| `result_list[].stk_enm` | 종목영문명 |  |
| `result_list[].cur_prc` | 현재가 |  |
| `result_list[].pred_pre_sig` | 전일대비기호 |  |
| `result_list[].pred_pre` | 전일대비 |  |
| `result_list[].flu_rt` | 등락률 |  |
| `result_list[].oyr_hgst` | 연중최고가 |  |
| `result_list[].oyr_lwst` | 연중최저가 |  |
| `result_list[].52wk_hgst_pric` | 52주 최고가 |  |
| `result_list[].52wk_lwst_pric` | 52주 최저가 |  |
| `result_list[].hl_pre_sig` | 최저가/최고가 대비기호 |  |
| `result_list[].hl_pre` | 최저가/최고가대비 |  |
| `result_list[].pre_flu_rt` | 대비등락율 |  |
| `result_list[].base_dt` | 최고/최저일시 |  |
| `result_list[].acc_trde_qty` | 누적거래량 |  |

<a id="usa24120"></a>

## `usa24120` · `rise_fall_on_date()` — 미국주식 특정일자 상승/하락 (주식/업종)

미국주식 특정일자 상승/하락 (주식/업종) (US Rise/Fall on a Date (Stock/Sector)) · `POST /api/us/rkinfo`

```python
api.us.ranking.rise_fall_on_date()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 |
|---|---|:---:|---:|
| `stex_tp` | 거래소구분 |  |  |
| `inds_cd` | 업종코드 |  |  |
| `stk_tp` | 종목구분 |  |  |
| `stk_cnd` | 종목조건 |  |  |
| `pric_cnd` | 가격조건 |  |  |
| `trde_qty_tp` | 거래량조건 |  |  |
| `trde_prica_cnd` | 거래대금조건 |  |  |
| `base_dt` | 기간 |  |  |
| `sort_tp` | 정렬기준 구분 |  |  |

**응답**

| 필드 | 한글명 | 길이 |
|---|---|---:|
| `result_list` (list) | 결과리스트 |  |
| `result_list[].rank` | 순위 |  |
| `result_list[].stex_tp` | 거래소구분 |  |
| `result_list[].stk_cd` | 종목코드 |  |
| `result_list[].stk_nm` | 종목명 |  |
| `result_list[].stk_enm` | 종목영문명 |  |
| `result_list[].base_dt` | 기준일자 |  |
| `result_list[].cur_prc` | 현재가 |  |
| `result_list[].pred_pre_sig` | 전일대비기호 |  |
| `result_list[].pred_pre` | 전일대비 |  |
| `result_list[].acc_trde_qty` | 거래량 |  |
| `result_list[].trde_prica` | 누적거래대금 |  |
| `result_list[].open_pric` | 시가 |  |
| `result_list[].high_pric` | 고가 |  |
| `result_list[].low_pric` | 저가 |  |
| `result_list[].flu_rt` | 등락률 |  |

<a id="usa24121"></a>

## `usa24121` · `rise_fall_on_date_etf()` — 미국주식 특정일자 상승/하락(ETF)

미국주식 특정일자 상승/하락(ETF) (US Rise/Fall on a Date (ETF)) · `POST /api/us/rkinfo`

```python
api.us.ranking.rise_fall_on_date_etf()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 |
|---|---|:---:|---:|
| `stex_tp` | 거래소구분 |  |  |
| `etf_cat1` | ETF카테고리코드1 |  |  |
| `etf_cat2` | ETF카테고리코드2 |  |  |
| `stk_cnd` | 종목조건 |  |  |
| `pric_cnd` | 가격조건 |  |  |
| `trde_qty_tp` | 거래량조건 |  |  |
| `trde_prica_cnd` | 거래대금조건 |  |  |
| `base_dt` | 기간 |  |  |
| `sort_tp` | 정렬기준 구분 |  |  |

**응답**

| 필드 | 한글명 | 길이 |
|---|---|---:|
| `result_list` (list) | 결과리스트 |  |
| `result_list[].rank` | 순위 |  |
| `result_list[].stex_tp` | 거래소구분 |  |
| `result_list[].stk_cd` | 종목코드 |  |
| `result_list[].stk_nm` | 종목명 |  |
| `result_list[].stk_enm` | 종목영문명 |  |
| `result_list[].base_dt` | 기준일자 |  |
| `result_list[].cur_prc` | 현재가 |  |
| `result_list[].pred_pre_sig` | 전일대비기호 |  |
| `result_list[].pred_pre` | 전일대비 |  |
| `result_list[].acc_trde_qty` | 거래량 |  |
| `result_list[].trde_prica` | 누적거래대금 |  |
| `result_list[].open_pric` | 시가 |  |
| `result_list[].high_pric` | 고가 |  |
| `result_list[].low_pric` | 저가 |  |
| `result_list[].flu_rt` | 등락률 |  |

<a id="usa24150"></a>

## `usa24150` · `top_turnover()` — 미국주식 회전율 상위(주식/업종)

미국주식 회전율 상위(주식/업종) (US Top Turnover (Stock/Sector)) · `POST /api/us/rkinfo`

```python
api.us.ranking.top_turnover()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 |
|---|---|:---:|---:|
| `stex_tp` | 거래소구분 |  |  |
| `inds_cd` | 업종코드 |  |  |
| `trde_qty_tp` | 거래량조건 |  |  |
| `stk_tp` | 종목구분 |  |  |
| `stk_cnd` | 종목조건 |  |  |
| `pric_cnd` | 가격조건 |  |  |
| `trde_prica_cnd` | 거래대금조건 |  |  |

**응답**

| 필드 | 한글명 | 길이 |
|---|---|---:|
| `result_list` (list) | 결과리스트 |  |
| `result_list[].rank` | 순위 |  |
| `result_list[].mgn_type` | 증거금률 |  |
| `result_list[].stex_tp` | 거래소구분 |  |
| `result_list[].stk_cd` | 종목코드 |  |
| `result_list[].stk_nm` | 종목명 |  |
| `result_list[].stk_enm` | 종목영문명 |  |
| `result_list[].cur_prc` | 현재가 |  |
| `result_list[].pred_pre_sig` | 전일대비기호 |  |
| `result_list[].pred_pre` | 전일대비 |  |
| `result_list[].flu_rt` | 등락률 |  |
| `result_list[].trde_tern_rt` | 거래회전율 |  |
| `result_list[].2d_avg_tern_rt` | 2일 평균 회전율 |  |
| `result_list[].10d_avg_tern_rt` | 10일 평균 회전율 |  |
| `result_list[].20d_avg_tern_rt` | 20일 평균 회전율 |  |

<a id="usa24151"></a>

## `usa24151` · `top_turnover_etf()` — 미국주식 회전율 상위(ETF)

미국주식 회전율 상위(ETF) (US Top Turnover (ETF)) · `POST /api/us/rkinfo`

```python
api.us.ranking.top_turnover_etf()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 |
|---|---|:---:|---:|
| `stex_tp` | 거래소구분 |  |  |
| `etf_cat1` | ETF카테고리코드1 |  |  |
| `etf_cat2` | ETF카테고리코드2 |  |  |
| `trde_qty_tp` | 거래량조건 |  |  |
| `stk_cnd` | 종목조건 |  |  |
| `pric_cnd` | 가격조건 |  |  |
| `trde_prica_cnd` | 거래대금조건 |  |  |

**응답**

| 필드 | 한글명 | 길이 |
|---|---|---:|
| `result_list` (list) | 결과리스트 |  |
| `result_list[].rank` | 순위 |  |
| `result_list[].mgn_type` | 증거금률 |  |
| `result_list[].stex_tp` | 거래소구분 |  |
| `result_list[].stk_cd` | 종목코드 |  |
| `result_list[].stk_nm` | 종목명 |  |
| `result_list[].stk_enm` | 종목영문명 |  |
| `result_list[].cur_prc` | 현재가 |  |
| `result_list[].pred_pre_sig` | 전일대비기호 |  |
| `result_list[].pred_pre` | 전일대비 |  |
| `result_list[].flu_rt` | 등락률 |  |
| `result_list[].trde_tern_rt` | 거래회전율 |  |
| `result_list[].2d_avg_tern_rt` | 2일 평균 회전율 |  |
| `result_list[].10d_avg_tern_rt` | 10일 평균 회전율 |  |
| `result_list[].20d_avg_tern_rt` | 20일 평균 회전율 |  |

<a id="usa24160"></a>

## `usa24160` · `consecutive_rise_fall()` — 미국주식 연속상승/하락 순위(주식/업종)

미국주식 연속상승/하락 순위(주식/업종) (US Consecutive Rise/Fall (Stock/Sector)) · `POST /api/us/rkinfo`

```python
api.us.ranking.consecutive_rise_fall()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 |
|---|---|:---:|---:|
| `stex_tp` | 거래소구분 |  |  |
| `inds_cd` | 업종코드 |  |  |
| `stk_tp` | 종목구분 |  |  |
| `trde_qty_tp` | 거래량조건 |  |  |
| `stk_cnd` | 종목조건 |  |  |
| `pric_cnd` | 가격조건 |  |  |
| `trde_prica_cnd` | 거래대금조건 |  |  |
| `sort_tp` | 정렬기준 |  |  |

**응답**

| 필드 | 한글명 | 길이 |
|---|---|---:|
| `result_list` (list) | 결과리스트 |  |
| `result_list[].rank` | 순위 |  |
| `result_list[].mgn_type` | 증거금률 |  |
| `result_list[].stex_tp` | 거래소구분 |  |
| `result_list[].stk_cd` | 종목코드 |  |
| `result_list[].stk_nm` | 종목명 |  |
| `result_list[].stk_enm` | 종목영문명 |  |
| `result_list[].cur_prc` | 현재가 |  |
| `result_list[].pred_pre_sig` | 전일대비기호 |  |
| `result_list[].pred_pre` | 전일대비 |  |
| `result_list[].flu_rt` | 등락률 |  |
| `result_list[].acc_trde_qty` | 누적거래량 |  |
| `result_list[].base_close_pric` | 기준일종가 |  |
| `result_list[].base_pre_rt` | 기준일대비율 |  |
| `result_list[].conti_dt` | 연속일수 |  |

<a id="usa24161"></a>

## `usa24161` · `consecutive_rise_fall_etf()` — 미국주식 연속상승/하락 순위(ETF)

미국주식 연속상승/하락 순위(ETF) (US Consecutive Rise/Fall (ETF)) · `POST /api/us/rkinfo`

```python
api.us.ranking.consecutive_rise_fall_etf()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 |
|---|---|:---:|---:|
| `stex_tp` | 거래소구분 |  |  |
| `etf_cat1` | ETF카테고리코드1 |  |  |
| `etf_cat2` | ETF카테고리코드2 |  |  |
| `trde_qty_tp` | 거래량조건 |  |  |
| `stk_cnd` | 종목조건 |  |  |
| `pric_cnd` | 가격조건 |  |  |
| `trde_prica_cnd` | 거래대금조건 |  |  |
| `sort_tp` | 정렬기준 |  |  |

**응답**

| 필드 | 한글명 | 길이 |
|---|---|---:|
| `result_list` (list) | 결과리스트 |  |
| `result_list[].rank` | 순위 |  |
| `result_list[].mgn_type` | 증거금률 |  |
| `result_list[].stex_tp` | 거래소구분 |  |
| `result_list[].stk_cd` | 종목코드 |  |
| `result_list[].stk_nm` | 종목명 |  |
| `result_list[].stk_enm` | 종목영문명 |  |
| `result_list[].cur_prc` | 현재가 |  |
| `result_list[].pred_pre_sig` | 전일대비기호 |  |
| `result_list[].pred_pre` | 전일대비 |  |
| `result_list[].flu_rt` | 등락률 |  |
| `result_list[].acc_trde_qty` | 누적거래량 |  |
| `result_list[].base_close_pric` | 기준일종가 |  |
| `result_list[].base_pre_rt` | 기준일대비율 |  |
| `result_list[].conti_dt` | 연속일수 |  |

<a id="usa24162"></a>

## `usa24162` · `consecutive_rise_fall_watchlist()` — 미국주식 연속상승/하락 순위(관심종목)

미국주식 연속상승/하락 순위(관심종목) (US Consecutive Rise/Fall (Watchlist)) · `POST /api/us/rkinfo`

```python
api.us.ranking.consecutive_rise_fall_watchlist()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 |
|---|---|:---:|---:|
| `stex_tp` | 거래소구분 |  |  |
| `stk_cd` | 관심종목 |  |  |
| `trde_qty_tp` | 거래량조건 |  |  |
| `stk_cnd` | 종목조건 |  |  |
| `pric_cnd` | 가격조건 |  |  |
| `trde_prica_cnd` | 거래대금조건 |  |  |
| `sort_tp` | 정렬기준 |  |  |

**응답**

| 필드 | 한글명 | 길이 |
|---|---|---:|
| `result_list` (list) | 결과리스트 |  |
| `result_list[].rank` | 순위 |  |
| `result_list[].mgn_type` | 증거금률 |  |
| `result_list[].stex_tp` | 거래소구분 |  |
| `result_list[].stk_cd` | 종목코드 |  |
| `result_list[].stk_nm` | 종목명 |  |
| `result_list[].stk_enm` | 종목영문명 |  |
| `result_list[].cur_prc` | 현재가 |  |
| `result_list[].pred_pre_sig` | 전일대비기호 |  |
| `result_list[].pred_pre` | 전일대비 |  |
| `result_list[].flu_rt` | 등락률 |  |
| `result_list[].acc_trde_qty` | 누적거래량 |  |
| `result_list[].base_close_pric` | 기준일종가 |  |
| `result_list[].base_pre_rt` | 기준일대비율 |  |
| `result_list[].conti_dt` | 연속일수 |  |

<a id="usa24200"></a>

## `usa24200` · `top_order_book_remaining()` — 미국주식 호가잔량상위(주식/업종)

미국주식 호가잔량상위(주식/업종) (US Top Order Book Remaining (Stock/Sector)) · `POST /api/us/rkinfo`

```python
api.us.ranking.top_order_book_remaining()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 |
|---|---|:---:|---:|
| `stex_tp` | 거래소구분 |  |  |
| `inds_cd` | 업종코드 |  |  |
| `stk_tp` | 종목구분 |  |  |
| `sort_tp` | 정렬기준 |  |  |
| `stk_cnd` | 종목조건 |  |  |
| `trde_qty_tp` | 거래량조건 |  |  |
| `pric_cnd` | 가격조건 |  |  |
| `trde_prica_cnd` | 거래대금조건 |  |  |

**응답**

| 필드 | 한글명 | 길이 |
|---|---|---:|
| `result_list` (list) | 결과리스트 |  |
| `result_list[].rank` | 순위 |  |
| `result_list[].mgn_type` | 증거금률 |  |
| `result_list[].stex_tp` | 거래소구분 |  |
| `result_list[].stk_cd` | 종목코드 |  |
| `result_list[].stk_nm` | 종목명 |  |
| `result_list[].stk_enm` | 종목영문명 |  |
| `result_list[].cur_prc` | 현재가 |  |
| `result_list[].pred_pre_sig` | 전일대비기호 |  |
| `result_list[].pred_pre` | 전일대비 |  |
| `result_list[].acc_trde_qty` | 거래량 |  |
| `result_list[].tot_sel_req` | 매도호가총잔량 |  |
| `result_list[].tot_buy_req` | 매수호가총잔량 |  |
| `result_list[].buy_req` | 순매수잔량 |  |
| `result_list[].buy_rt` | 매수비율 |  |
| `result_list[].sel_req` | 순매도잔량 |  |
| `result_list[].sel_rt` | 매도비율 |  |
| `result_list[].cntr_tm` | 시간 |  |

<a id="usa24201"></a>

## `usa24201` · `top_order_book_remaining_etf()` — 미국주식 호가잔량상위(ETF)

미국주식 호가잔량상위(ETF) (US Top Order Book Remaining (ETF)) · `POST /api/us/rkinfo`

```python
api.us.ranking.top_order_book_remaining_etf()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 |
|---|---|:---:|---:|
| `stex_tp` | 거래소구분 |  |  |
| `etf_cat1` | ETF카테고리코드1 |  |  |
| `etf_cat2` | ETF카테고리코드2 |  |  |
| `sort_tp` | 정렬기준 |  |  |
| `stk_cnd` | 종목조건 |  |  |
| `trde_qty_tp` | 거래량조건 |  |  |
| `pric_cnd` | 가격조건 |  |  |
| `trde_prica_cnd` | 거래대금조건 |  |  |

**응답**

| 필드 | 한글명 | 길이 |
|---|---|---:|
| `result_list` (list) | 결과리스트 |  |
| `result_list[].rank` | 순위 |  |
| `result_list[].mgn_type` | 증거금률 |  |
| `result_list[].stex_tp` | 거래소구분 |  |
| `result_list[].stk_cd` | 종목코드 |  |
| `result_list[].stk_nm` | 종목명 |  |
| `result_list[].stk_enm` | 종목영문명 |  |
| `result_list[].cur_prc` | 현재가 |  |
| `result_list[].pred_pre_sig` | 전일대비기호 |  |
| `result_list[].pred_pre` | 전일대비 |  |
| `result_list[].acc_trde_qty` | 거래량 |  |
| `result_list[].tot_sel_req` | 매도호가총잔량 |  |
| `result_list[].tot_buy_req` | 매수호가총잔량 |  |
| `result_list[].buy_req` | 순매수잔량 |  |
| `result_list[].buy_rt` | 매수비율 |  |
| `result_list[].sel_req` | 순매도잔량 |  |
| `result_list[].sel_rt` | 매도비율 |  |
| `result_list[].cntr_tm` | 시간 |  |

<a id="usa24290"></a>

## `usa24290` · `top_day_session_disparity()` — 미국주식 주간거래 괴리율 상위(주식/업종)

미국주식 주간거래 괴리율 상위(주식/업종) (US Top Day-Session Disparity (Stock/Sector)) · `POST /api/us/rkinfo`

```python
api.us.ranking.top_day_session_disparity()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 |
|---|---|:---:|---:|
| `stex_tp` | 거래소구분 |  |  |
| `inds_cd` | 업종코드 |  |  |
| `inds_cls_tp` | 해외주식업종분류구분 |  |  |
| `stk_tp` | 종목구분 |  |  |
| `stk_cnd` | 종목조건 |  |  |
| `pric_cnd` | 가격조건 |  |  |
| `trde_qty_tp` | 거래량조건 |  |  |
| `trde_prica_cnd` | 거래대금조건 |  |  |
| `sort_tp` | 정렬기준 구분 |  |  |

**응답**

| 필드 | 한글명 | 길이 |
|---|---|---:|
| `result_list` (list) | 결과리스트 |  |
| `result_list[].rank` | 순위 |  |
| `result_list[].mgn_type` | 증거금률 |  |
| `result_list[].stex_tp` | 거래소구분 |  |
| `result_list[].stk_cd` | 종목코드 |  |
| `result_list[].stk_nm` | 종목명 |  |
| `result_list[].stk_enm` | 종목영문명 |  |
| `result_list[].cur_prc` | 현재가 |  |
| `result_list[].pred_pre_sig` | 전일대비기호 |  |
| `result_list[].pred_pre` | 전일대비 |  |
| `result_list[].flu_rt` | 등락률 |  |
| `result_list[].reg_close_pric` | 정규장종가 |  |
| `result_list[].reg_pre_sig` | 정규장대비기호 |  |
| `result_list[].reg_pre` | 정규장대비 |  |
| `result_list[].dispty_rt` | 괴리율 |  |
| `result_list[].cntr_tm` | 체결시간 |  |
| `result_list[].cntr_str` | 체결강도 |  |
| `result_list[].cnt` | 횟수 |  |

<a id="usa24291"></a>

## `usa24291` · `top_day_session_disparity_etf()` — 미국주식 주간거래 괴리율 상위(ETF)

미국주식 주간거래 괴리율 상위(ETF) (US Top Day-Session Disparity (ETF)) · `POST /api/us/rkinfo`

```python
api.us.ranking.top_day_session_disparity_etf()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 |
|---|---|:---:|---:|
| `stex_tp` | 거래소구분 |  |  |
| `etf_cat1` | ETF카테고리코드1 |  |  |
| `etf_cat2` | ETF카테고리코드2 |  |  |
| `stk_cnd` | 종목조건 |  |  |
| `pric_cnd` | 가격조건 |  |  |
| `trde_qty_tp` | 거래량조건 |  |  |
| `trde_prica_cnd` | 거래대금조건 |  |  |
| `sort_tp` | 정렬기준 구분 |  |  |

**응답**

| 필드 | 한글명 | 길이 |
|---|---|---:|
| `result_list` (list) | 결과리스트 |  |
| `result_list[].rank` | 순위 |  |
| `result_list[].mgn_type` | 증거금률 |  |
| `result_list[].stex_tp` | 거래소구분 |  |
| `result_list[].stk_cd` | 종목코드 |  |
| `result_list[].stk_nm` | 종목명 |  |
| `result_list[].stk_enm` | 종목영문명 |  |
| `result_list[].cur_prc` | 현재가 |  |
| `result_list[].pred_pre_sig` | 전일대비기호 |  |
| `result_list[].pred_pre` | 전일대비 |  |
| `result_list[].flu_rt` | 등락률 |  |
| `result_list[].reg_close_pric` | 정규장종가 |  |
| `result_list[].reg_pre_sig` | 정규장대비기호 |  |
| `result_list[].reg_pre` | 정규장대비 |  |
| `result_list[].sel_bid` | 매도호가 |  |
| `result_list[].buy_bid` | 매수호가 |  |
| `result_list[].dispty_rt` | 괴리율 |  |
| `result_list[].cntr_tm` | 체결시간 |  |
| `result_list[].cntr_str` | 체결강도 |  |
| `result_list[].cnt` | 횟수 |  |
| `result_list[].sel_req` | 매도잔량 |  |
| `result_list[].buy_req` | 매수잔량 |  |
