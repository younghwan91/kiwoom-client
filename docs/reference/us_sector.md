---
seo_title: "키움 REST API 미국주식 업종 TR 요청·응답 필드 — api.us.sector"
description: "키움증권 REST API 미국주식 업종 TR 2개(usa23000·usa23100)의 요청·응답 필드 ID·한글명·필수·길이·설명과 kiwoom-client 파이썬 호출 예."
---

<!-- 자동 생성 파일 — 손으로 고치지 마세요. `python scripts/gen_docs.py` 가 TR 카탈로그(kiwoom_client.spec)로 다시 만듭니다. -->

# `api.us.sector` — 미국주식 업종 (US Sector)

요청·응답 필드는 키움 공식 REST API 명세에서 만든 TR 카탈로그([출처·라이선스](https://github.com/younghwan91/kiwoom-client/blob/main/src/kiwoom_client/spec/SOURCE.md), Apache-2.0)에서 옮긴 필드 ID·한글명·필수·길이·설명입니다. 뜻이 애매하면 [키움 REST API 포털](https://openapi.kiwoom.com)이 기준입니다(자주 쓰는 코드값은 `kiwoom_client.codes`). 값은 모두 문자열로 넘깁니다.

공통 헤더(`api-id`·`cont-yn`·`next-key`·`authorization`)는 라이브러리가 채웁니다 — 연속조회는 메서드의 `cont_yn`·`next_key` 인자나 `request_all()` 을 쓰세요.

> 미국주식(`api.us.*`)은 **실서버 미검증**입니다 (not yet verified against the live server). MCP 서버는 미국주식 엔드포인트를 도구로 내놓지 않습니다.

| api_id | 메서드 | 이름 |
|---|---|---|
| [`usa23000`](#usa23000) | `sector_period_return()` | 미국주식 업종별 기간별 수익률 조회 |
| [`usa23100`](#usa23100) | `sector_top_bottom_change()` | 미국주식 업종별 등락률 상위/하위 조회 |

<a id="usa23000"></a>

## `usa23000` · `sector_period_return()` — 미국주식 업종별 기간별 수익률 조회

미국주식 업종별 기간별 수익률 조회 (US Sector Return by Period) · `POST /api/us/sect`

```python
api.us.sector.sector_period_return()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `stex_tp` | 거래소 구분 |  |  | 0:전체,1:NYSE,2:AMEX,3:NASDAQ |
| `inds_cd` | 업종 코드 |  |  | 0:전체, usa10101 참고 |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].inds_cd` | 업종코드 |  |   |
| `result_list[].inds_nm` | 업종명 |  |   |
| `result_list[].perf_1d` | 1일 수익률 |  | 소수점 둘째 자리까지 포맷된 숫자 |
| `result_list[].perf_5d` | 5일 수익률 |  | 소수점 둘째 자리까지 포맷된 숫자 |
| `result_list[].perf_1m` | 1개월 수익률 |  | 소수점 둘째 자리까지 포맷된 숫자 |
| `result_list[].perf_3m` | 3개월 수익률 |  | 소수점 둘째 자리까지 포맷된 숫자 |
| `result_list[].perf_6m` | 6개월 수익률 |  | 소수점 둘째 자리까지 포맷된 숫자 |
| `result_list[].perf_ytd` | 연중 수익률 |  | 소수점 둘째 자리까지 포맷된 숫자 |
| `result_list[].perf_1y` | 1년 수익률 |  | 소수점 둘째 자리까지 포맷된 숫자 |

<a id="usa23100"></a>

## `usa23100` · `sector_top_bottom_change()` — 미국주식 업종별 등락률 상위/하위 조회

미국주식 업종별 등락률 상위/하위 조회 (US Sector Top/Bottom Change Rate) · `POST /api/us/sect`

```python
api.us.sector.sector_top_bottom_change()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `stex_tp` | 거래소 구분 |  |  | 0:전체,1:NY(NYSE),2:NA(AMEX),3:ND(NASDAQ) |
| `sort_tp` | 정렬기준구분 |  |  | 1:등락율상위,2:등락율하위 |
| `inds_cd` | 업종코드 |  |  | 000:전체(기본값), usa10101 참고 |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].stex_tp` | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | 종목코드 |  |   |
| `result_list[].stk_nm` | 한글종목명 |  |   |
| `result_list[].stk_enm` | 영문종목명 |  |   |
| `result_list[].cur_prc` | 현재가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].pred_pre_sig` | 전일대비기호 |  | 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락 |
| `result_list[].pred_pre` | 전일대비 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].flu_rt` | 등락률 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].acc_trde_qty` | 거래량 |  |   |
| `result_list[].sel_bid` | 매도호가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].buy_bid` | 매수호가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].open_pric` | 시가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].high_pric` | 고가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].low_pric` | 저가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].cntr_tm` | 시간 |  | HH:mm |
