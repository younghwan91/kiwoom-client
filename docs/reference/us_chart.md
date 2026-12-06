---
seo_title: "키움 REST API 미국주식 차트 TR 요청·응답 필드 — api.us.chart"
description: "키움증권 REST API 미국주식 차트 TR 7개(usa06010·usa06011·usa06012 등)의 요청·응답 필드 ID·한글명·필수·길이와 kiwoom-client 파이썬 호출 예."
---

<!-- 자동 생성 파일 — 손으로 고치지 마세요. `python scripts/gen_docs.py` 가 TR 카탈로그(kiwoom_client.spec)로 다시 만듭니다. -->

# `api.us.chart` — 미국주식 차트 (US Chart)

요청·응답 필드는 키움 공식 REST API 명세에서 만든 TR 카탈로그([출처·라이선스](https://github.com/younghwan91/kiwoom-client/blob/main/src/kiwoom_client/spec/SOURCE.md))에서 옮긴 필드 ID·한글명·필수·길이입니다. 필드 설명·코드값은 싣지 않으니 [키움 REST API 포털](https://openapi.kiwoom.com) 문서를 보세요(자주 쓰는 코드값은 `kiwoom_client.codes`). 값은 모두 문자열로 넘깁니다.

공통 헤더(`api-id`·`cont-yn`·`next-key`·`authorization`)는 라이브러리가 채웁니다 — 연속조회는 메서드의 `cont_yn`·`next_key` 인자나 `request_all()` 을 쓰세요.

> 미국주식(`api.us.*`)은 **실서버 미검증**입니다 (not yet verified against the live server). MCP 서버는 미국주식 엔드포인트를 도구로 내놓지 않습니다.

| api_id | 메서드 | 이름 |
|---|---|---|
| [`usa06010`](#usa06010) | `tick_chart()` | 미국주식 틱 차트 |
| [`usa06011`](#usa06011) | `minute_chart()` | 미국주식 분 차트 |
| [`usa06012`](#usa06012) | `daily_chart()` | 미국주식 일 차트 |
| [`usa06013`](#usa06013) | `weekly_chart()` | 미국주식 주 차트 |
| [`usa06014`](#usa06014) | `monthly_chart()` | 미국주식 월 차트 |
| [`usa06015`](#usa06015) | `yearly_chart()` | 미국주식 년 차트 |
| [`usa06016`](#usa06016) | `quarterly_chart()` | 미국주식 분기 차트 |

<a id="usa06010"></a>

## `usa06010` · `tick_chart()` — 미국주식 틱 차트

미국주식 틱 차트 (US Tick Chart) · `POST /api/us/chart`

```python
api.us.chart.tick_chart(stex_tp=..., stk_cd=...)
```

**요청**

| 필드 | 한글명 | 필수 | 길이 |
|---|---|:---:|---:|
| `stex_tp` | 거래소구분 | Y |  |
| `stk_cd` | 종목코드 | Y |  |
| `tic_scope` | 틱범위 |  |  |
| `upd_stkpc_tp` | 수정주가구분 |  |  |
| `exrt_appl_tp` | 환율적용구분 |  |  |

**응답**

| 필드 | 한글명 | 길이 |
|---|---|---:|
| `result_list` (list) | 결과리스트 |  |
| `result_list[].cur_prc` | 현재가(종가) |  |
| `result_list[].trde_qty` | 거래량 |  |
| `result_list[].open_pric` | 시가 |  |
| `result_list[].high_pric` | 고가 |  |
| `result_list[].low_pric` | 저가 |  |
| `result_list[].cntr_tm` | 체결시간 |  |
| `result_list[].bus_dt` | 영업일자 |  |
| `result_list[].upd_stkpc_tp` | 수정주가구분 |  |
| `result_list[].upd_rt` | 수정비율 |  |

<a id="usa06011"></a>

## `usa06011` · `minute_chart()` — 미국주식 분 차트

미국주식 분 차트 (US Minute Chart) · `POST /api/us/chart`

```python
api.us.chart.minute_chart(stex_tp=...)
```

**요청**

| 필드 | 한글명 | 필수 | 길이 |
|---|---|:---:|---:|
| `stex_tp` | 거래소구분 | Y |  |
| `stk_cd` | 종목코드 |  |  |
| `strt_dt` | 시작일자 |  |  |
| `tic_scope` | XX분봉 |  |  |
| `upd_stkpc_tp` | 수정주가구분 |  |  |
| `exrt_appl_tp` | 환율적용구분 |  |  |

**응답**

| 필드 | 한글명 | 길이 |
|---|---|---:|
| `result_list` (list) | 결과리스트 |  |
| `result_list[].cur_prc` | 현재가(종가) |  |
| `result_list[].trde_qty` | 거래량 |  |
| `result_list[].open_pric` | 시가 |  |
| `result_list[].high_pric` | 고가 |  |
| `result_list[].low_pric` | 저가 |  |
| `result_list[].cntr_tm` | 체결시간 |  |
| `result_list[].bus_dt` | 영업일자 |  |
| `result_list[].upd_stkpc_tp` | 수정주가구분 |  |
| `result_list[].upd_rt` | 수정비율 |  |

<a id="usa06012"></a>

## `usa06012` · `daily_chart()` — 미국주식 일 차트

미국주식 일 차트 (US Daily Chart) · `POST /api/us/chart`

```python
api.us.chart.daily_chart(stex_tp=...)
```

**요청**

| 필드 | 한글명 | 필수 | 길이 |
|---|---|:---:|---:|
| `stex_tp` | 거래소구분 | Y |  |
| `stk_cd` | 종목코드 |  |  |
| `strt_dt` | 시작일자 |  |  |
| `upd_stkpc_tp` | 수정주가구분 |  |  |
| `exrt_appl_tp` | 환율적용구분 |  |  |

**응답**

| 필드 | 한글명 | 길이 |
|---|---|---:|
| `result_list` (list) | 결과리스트 |  |
| `result_list[].cur_prc` | 현재가(종가) |  |
| `result_list[].pred_pre` | 전일대비 |  |
| `result_list[].flu_rt` | 등락률 |  |
| `result_list[].acc_trde_qty` | 누적거래량 |  |
| `result_list[].acc_trde_prica` | 누적거래대금 |  |
| `result_list[].open_pric` | 시가 |  |
| `result_list[].high_pric` | 고가 |  |
| `result_list[].low_pric` | 저가 |  |
| `result_list[].dt` | 일자 |  |
| `result_list[].upd_stkpc_tp` | 수정주가구분 |  |
| `result_list[].upd_rt` | 수정비율 |  |

<a id="usa06013"></a>

## `usa06013` · `weekly_chart()` — 미국주식 주 차트

미국주식 주 차트 (US Weekly Chart) · `POST /api/us/chart`

```python
api.us.chart.weekly_chart(stex_tp=...)
```

**요청**

| 필드 | 한글명 | 필수 | 길이 |
|---|---|:---:|---:|
| `stex_tp` | 거래소구분 | Y |  |
| `stk_cd` | 종목코드 |  |  |
| `strt_dt` | 시작일자 |  |  |
| `upd_stkpc_tp` | 수정주가구분 |  |  |
| `exrt_appl_tp` | 환율적용구분 |  |  |

**응답**

| 필드 | 한글명 | 길이 |
|---|---|---:|
| `result_list` (list) | 결과리스트 |  |
| `result_list[].cur_prc` | 현재가(종가) |  |
| `result_list[].acc_trde_qty` | 누적거래량 |  |
| `result_list[].acc_trde_prica` | 누적거래대금 |  |
| `result_list[].open_pric` | 시가 |  |
| `result_list[].high_pric` | 고가 |  |
| `result_list[].low_pric` | 저가 |  |
| `result_list[].dt` | 일자 |  |
| `result_list[].upd_stkpc_tp` | 수정주가구분 |  |
| `result_list[].upd_rt` | 수정비율 |  |

<a id="usa06014"></a>

## `usa06014` · `monthly_chart()` — 미국주식 월 차트

미국주식 월 차트 (US Monthly Chart) · `POST /api/us/chart`

```python
api.us.chart.monthly_chart(stex_tp=...)
```

**요청**

| 필드 | 한글명 | 필수 | 길이 |
|---|---|:---:|---:|
| `stex_tp` | 거래소구분 | Y |  |
| `stk_cd` | 종목코드 |  |  |
| `strt_dt` | 시작일자 |  |  |
| `upd_stkpc_tp` | 수정주가구분 |  |  |
| `exrt_appl_tp` | 환율적용구분 |  |  |

**응답**

| 필드 | 한글명 | 길이 |
|---|---|---:|
| `result_list` (list) | 결과리스트 |  |
| `result_list[].cur_prc` | 현재가(종가) |  |
| `result_list[].acc_trde_qty` | 누적거래량 |  |
| `result_list[].acc_trde_prica` | 누적거래대금 |  |
| `result_list[].open_pric` | 시가 |  |
| `result_list[].high_pric` | 고가 |  |
| `result_list[].low_pric` | 저가 |  |
| `result_list[].dt` | 일자 |  |
| `result_list[].upd_stkpc_tp` | 수정주가구분 |  |
| `result_list[].upd_rt` | 수정비율 |  |

<a id="usa06015"></a>

## `usa06015` · `yearly_chart()` — 미국주식 년 차트

미국주식 년 차트 (US Yearly Chart) · `POST /api/us/chart`

```python
api.us.chart.yearly_chart(stex_tp=...)
```

**요청**

| 필드 | 한글명 | 필수 | 길이 |
|---|---|:---:|---:|
| `stex_tp` | 거래소구분 | Y |  |
| `stk_cd` | 종목코드 |  |  |
| `strt_dt` | 시작일자 |  |  |
| `upd_stkpc_tp` | 수정주가구분 |  |  |
| `exrt_appl_tp` | 환율적용구분 |  |  |

**응답**

| 필드 | 한글명 | 길이 |
|---|---|---:|
| `result_list` (list) | 결과리스트 |  |
| `result_list[].cur_prc` | 현재가(종가) |  |
| `result_list[].acc_trde_qty` | 누적거래량 |  |
| `result_list[].acc_trde_prica` | 누적거래대금 |  |
| `result_list[].open_pric` | 시가 |  |
| `result_list[].high_pric` | 고가 |  |
| `result_list[].low_pric` | 저가 |  |
| `result_list[].dt` | 일자 |  |
| `result_list[].upd_stkpc_tp` | 수정주가구분 |  |
| `result_list[].upd_rt` | 수정비율 |  |

<a id="usa06016"></a>

## `usa06016` · `quarterly_chart()` — 미국주식 분기 차트

미국주식 분기 차트 (US Quarterly Chart) · `POST /api/us/chart`

```python
api.us.chart.quarterly_chart(stex_tp=...)
```

**요청**

| 필드 | 한글명 | 필수 | 길이 |
|---|---|:---:|---:|
| `stex_tp` | 거래소구분 | Y |  |
| `stk_cd` | 종목코드 |  |  |
| `strt_dt` | 시작일자 |  |  |
| `upd_stkpc_tp` | 수정주가구분 |  |  |
| `exrt_appl_tp` | 환율적용구분 |  |  |

**응답**

| 필드 | 한글명 | 길이 |
|---|---|---:|
| `result_list` (list) | 결과리스트 |  |
| `result_list[].cur_prc` | 현재가(종가) |  |
| `result_list[].acc_trde_qty` | 누적거래량 |  |
| `result_list[].acc_trde_prica` | 누적거래대금 |  |
| `result_list[].open_pric` | 시가 |  |
| `result_list[].high_pric` | 고가 |  |
| `result_list[].low_pric` | 저가 |  |
| `result_list[].dt` | 일자 |  |
| `result_list[].upd_stkpc_tp` | 수정주가구분 |  |
| `result_list[].upd_rt` | 수정비율 |  |
