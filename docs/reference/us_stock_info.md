---
seo_title: "키움 REST API 미국주식 종목정보 TR 요청·응답 필드 — api.us.stock_info"
description: "키움증권 REST API 미국주식 종목정보 TR 33개(usa10098·usa10099·usa10100 등)의 요청·응답 필드 ID·한글명·필수·길이·설명과 kiwoom-client 파이썬 호출 예."
---

<!-- 자동 생성 파일 — 손으로 고치지 마세요. `python scripts/gen_docs.py` 가 TR 카탈로그(kiwoom_client.spec)로 다시 만듭니다. -->

# `api.us.stock_info` — 미국주식 종목정보 (US Stock info)

요청·응답 필드는 키움 공식 REST API 명세에서 만든 TR 카탈로그([출처·라이선스](https://github.com/younghwan91/kiwoom-client/blob/main/src/kiwoom_client/spec/SOURCE.md), Apache-2.0)에서 옮긴 필드 ID·한글명·필수·길이·설명입니다. 뜻이 애매하면 [키움 REST API 포털](https://openapi.kiwoom.com)이 기준입니다(자주 쓰는 코드값은 `kiwoom_client.codes`). 값은 모두 문자열로 넘깁니다.

공통 헤더(`api-id`·`cont-yn`·`next-key`·`authorization`)는 라이브러리가 채웁니다 — 연속조회는 메서드의 `cont_yn`·`next_key` 인자나 `request_all()` 을 쓰세요.

> 미국주식(`api.us.*`)은 **실서버 미검증**입니다 (not yet verified against the live server). MCP 서버는 미국주식 엔드포인트를 도구로 내놓지 않습니다.

| api_id | 메서드 | 이름 |
|---|---|---|
| [`usa10098`](#usa10098) | `exchange_list()` | 미국주식 거래소구분 조회 |
| [`usa10099`](#usa10099) | `stock_list()` | 미국주식 종목리스트 |
| [`usa10100`](#usa10100) | `stock_lookup()` | 미국주식 종목 조회 |
| [`usa10101`](#usa10101) | `sector_list()` | 미국주식 업종리스트 |
| [`usa10102`](#usa10102) | `index_list()` | 미국지수 리스트 |
| [`usa10104`](#usa10104) | `etf_etn_list()` | 미국 ETF,ETN 리스트 |
| [`usa10105`](#usa10105) | `etf_category_list()` | 미국 ETF 카테고리 리스트 |
| [`usa20520`](#usa20520) | `volume_surge()` | 미국주식 거래량급등락(주식/업종) |
| [`usa20521`](#usa20521) | `volume_surge_etf()` | 미국주식 거래량급등락(ETF) |
| [`usa20570`](#usa20570) | `price_band_stocks()` | 미국주식 가격대별주가(주식/업종) |
| [`usa20571`](#usa20571) | `price_band_stocks_etf()` | 미국주식 가격대별주가(ETF) |
| [`usa20930`](#usa20930) | `price_surge()` | 미국주식 가격급등락(주식/업종) |
| [`usa20931`](#usa20931) | `price_surge_etf()` | 미국주식 가격급등락(ETF) |
| [`usa20932`](#usa20932) | `price_surge_watchlist()` | 미국주식 가격급등락(관심종목) |
| [`usa20970`](#usa20970) | `near_high_low()` | 미국주식 고가/저가 접근(주식/업종) |
| [`usa20971`](#usa20971) | `near_high_low_etf()` | 미국주식 고가/저가 접근(ETF) |
| [`usa20972`](#usa20972) | `near_high_low_watchlist()` | 미국주식 고가/저가 접근(관심종목) |
| [`usa23400`](#usa23400) | `volume_renewal()` | 미국주식 거래량갱신(주식/업종) |
| [`usa23401`](#usa23401) | `volume_renewal_etf()` | 미국주식 거래량갱신(ETF) |
| [`usa23402`](#usa23402) | `volume_renewal_watchlist()` | 미국주식 거래량갱신(관심종목) |
| [`usa24100`](#usa24100) | `new_high_low()` | 미국주식 신고가/신저가(주식/업종) |
| [`usa24101`](#usa24101) | `new_high_low_etf()` | 미국주식 신고가/신저가(ETF) |
| [`usa24140`](#usa24140) | `gap_up_down()` | 미국주식 갭상승/갭하락(주식/업종) |
| [`usa24141`](#usa24141) | `gap_up_down_etf()` | 미국주식 갭상승/갭하락(ETF) |
| [`usa24210`](#usa24210) | `remaining_ratio_surge()` | 미국주식 잔량률급증(주식/업종) |
| [`usa24211`](#usa24211) | `remaining_ratio_surge_etf()` | 미국주식 잔량률급증(ETF) |
| [`usa24220`](#usa24220) | `volume_profile_concentration()` | 미국주식 매물대집중(주식/업종) |
| [`usa24221`](#usa24221) | `volume_profile_concentration_etf()` | 미국주식 매물대집중(ETF) |
| [`usa26410`](#usa26410) | `yearly_change_by_stock()` | 미국주식 연도별 등락률(종목) |
| [`usa26411`](#usa26411) | `yearly_stock_change_by_sector()` | 미국주식 연도별 업종별 종목등락률 |
| [`usa26412`](#usa26412) | `yearly_stock_change_by_etf_category()` | 미국주식 연도별 ETF 카테고리별 종목등락률 |
| [`usa26413`](#usa26413) | `yearly_change_by_sector()` | 미국주식 연도별 등락률(업종) |
| [`usa26414`](#usa26414) | `yearly_change_by_etf()` | 미국주식 연도별 등락률(ETF) |

<a id="usa10098"></a>

## `usa10098` · `exchange_list()` — 미국주식 거래소구분 조회

미국주식 거래소구분 조회 (US Exchange Codes) · `POST /api/us/stkinfo`

```python
api.us.stock_info.exchange_list(stk_cd=...)
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `stk_cd` | 종목코드 | Y |  |   |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `list` (list) | 결과리스트 |  |   |
| `list[].stex_tp` | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `list[].stk_cd` | 종목코드 |  |   |
| `list[].stk_nm` | 종목명 |  |   |
| `list[].stk_enm` | 종목영문명 |  |   |
| `list[].mkgb` | 거래소명 |  |   |
| `list[].upgb` | 업종명 |  |   |
| `list[].isEtf` | ETF 여부 |  |   |

<a id="usa10099"></a>

## `usa10099` · `stock_list()` — 미국주식 종목리스트

미국주식 종목리스트 (US Stock List) · `POST /api/us/stkinfo`

```python
api.us.stock_info.stock_list(stex_tp=...)
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `stex_tp` | 거래소구분 | Y |  | %:전체,NA:AMEX,ND:NASDAQ,NY:NYSE |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `list` (list) | 결과리스트 |  |   |
| `list[].stex_tp` | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `list[].stk_cd` | 종목코드 |  |   |
| `list[].stk_nm` | 종목명 |  |   |
| `list[].stk_enm` | 종목영문명 |  |   |
| `list[].mkgb` | 거래소명 |  |   |
| `list[].upgb` | 업종명 |  |   |
| `list[].isEtf` | ETF 여부 |  |   |

<a id="usa10100"></a>

## `usa10100` · `stock_lookup()` — 미국주식 종목 조회

미국주식 종목 조회 (US Stock Lookup) · `POST /api/us/stkinfo`

```python
api.us.stock_info.stock_lookup(stk_cd=...)
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `stex_tp` | 거래소구분 |  |  |   |
| `stk_cd` | 종목코드 | Y |  |   |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `stex_tp` | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `stk_cd` | 종목코드 |  |   |
| `stk_nm` | 종목명 |  |   |
| `stk_enm` | 종목영문명 |  |   |
| `mkgb` | 거래소명 |  |   |
| `upgb` | 업종명 |  |   |
| `isEtf` | ETF 여부 |  |   |

<a id="usa10101"></a>

## `usa10101` · `sector_list()` — 미국주식 업종리스트

미국주식 업종리스트 (US Sector List) · `POST /api/us/stkinfo`

```python
api.us.stock_info.sector_list()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `gubun` | 구분 |  |  | %:전체, 1:미국 |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `list` (list) | 결과리스트 |  |   |
| `list[].inds_cd` | 업종코드 |  |   |
| `list[].inds_nm` | 업종명 |  |   |
| `list[].inds_enm` | 업종영문명 |  |   |

<a id="usa10102"></a>

## `usa10102` · `index_list()` — 미국지수 리스트

미국지수 리스트 (US Index List) · `POST /api/us/stkinfo`

```python
api.us.stock_info.index_list()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `index_qry_tp` | 업종지수구분 |  |  | %:전체,NQ:나스닥,NS:S&P500,NW:다우 |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `list` (list) | 결과리스트 |  |   |
| `list[].index_cd` | 지수코드 |  |   |
| `list[].index_nm` | 지수명 |  |   |
| `list[].index_enm` | 지수영문명 |  |   |

<a id="usa10104"></a>

## `usa10104` · `etf_etn_list()` — 미국 ETF,ETN 리스트

미국 ETF,ETN 리스트 (US ETF/ETN List) · `POST /api/us/stkinfo`

```python
api.us.stock_info.etf_etn_list()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `stex_tp` | 거래소구분 |  |  | %:전체,NA:AMEX,ND:NASDAQ,NY:NYSE |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `list` (list) | 결과리스트 |  |   |
| `list[].stex_tp` | 거래소구분 |  |   |
| `list[].code` | 종목코드 |  |   |
| `list[].cate1` | 카테고리1 |  |   |
| `list[].cate2` | 카테고리2 |  |   |
| `list[].etn` | ETN여부 |  |   |
| `list[].mkgb` | 거래소명 |  |   |
| `list[].upnm` | 업종명 |  |   |

<a id="usa10105"></a>

## `usa10105` · `etf_category_list()` — 미국 ETF 카테고리 리스트

미국 ETF 카테고리 리스트 (US ETF Category List) · `POST /api/us/stkinfo`

```python
api.us.stock_info.etf_category_list()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `gubun` | 구분 |  |  | %:전체,1:카테고리1차,2:카테고리2차 |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `list` (list) | 결과리스트 |  |   |
| `list[].gubun` | 구분 |  |   |
| `list[].cate1` | 카테고리1차 |  |   |
| `list[].cate1nam` | 카테고리1차명 |  |   |
| `list[].cate2` | 카테고리2차 |  |   |
| `list[].cate2nam` | 카테고리2차명 |  |   |

<a id="usa20520"></a>

## `usa20520` · `volume_surge()` — 미국주식 거래량급등락(주식/업종)

미국주식 거래량급등락(주식/업종) (US Volume Surge/Drop (Stock/Sector)) · `POST /api/us/stkinfo`

```python
api.us.stock_info.volume_surge()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `stex_tp` | 거래소구분 |  |  | 0:전체,1:NYSE,2:NASDAQ,3:AMEX |
| `inds_cd` | 업종코드 |  |  | usa10101 API 참고, stk_tp(종목구분) 1일 경우 |
| `tm` | x일평균대비 |  |  | 5일, 10일, 20일, 30일 |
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
| `result_list[].sdnin_rt` | 급증률 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].sel_bid` | 매도호가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].buy_bid` | 매수호가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |

<a id="usa20521"></a>

## `usa20521` · `volume_surge_etf()` — 미국주식 거래량급등락(ETF)

미국주식 거래량급등락(ETF) (US Volume Surge/Drop (ETF)) · `POST /api/us/stkinfo`

```python
api.us.stock_info.volume_surge_etf()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `stex_tp` | 거래소구분 |  |  | 0:전체,1:NYSE,2:NASDAQ,3:AMEX |
| `tm` | x일평균대비 |  |  | 5일, 10일, 20일, 30일 |
| `etf_cat1` | ETF카테고리코드1 |  |  | ETF 대카테고리코드 (ETF이고 대분류일 경우 사용), usa10105 cate1 속성 참고 |
| `etf_cat2` | ETF카테고리코드2 |  |  | ETF 중카테고리코드 (ETF이고 중분류일 경우 사용), usa10105 cate2 속성 참고 |
| `stk_cnd` | 종목조건 |  |  | 0:전체,1:증100%,2:증50% |
| `pric_cnd` | 가격조건 |  |  | 0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5:20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상 |
| `trde_prica_cnd` | 거래대금조건 |  |  | 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD, 1만단위) 이상 (ex. 50: USD 50만 이상) |
| `trde_qty_tp` | 거래량조건 |  |  | 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만 이상) |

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
| `result_list[].sdnin_rt` | 급증률 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].sel_bid` | 매도호가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].buy_bid` | 매수호가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |

<a id="usa20570"></a>

## `usa20570` · `price_band_stocks()` — 미국주식 가격대별주가(주식/업종)

미국주식 가격대별주가(주식/업종) (US Stocks by Price Band (Stock/Sector)) · `POST /api/us/stkinfo`

```python
api.us.stock_info.price_band_stocks()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `stex_tp` | 거래소구분 |  |  | 0:전체,1:NYSE,2:NASDAQ,3:AMEX |
| `stk_tp` | 종목구분 |  |  | 0:전체, 1:주식 |
| `stk_cnd` | 종목조건 |  |  | 0:전체,1:증100%,2:증50% |
| `inds_cd` | 업종코드 |  |  | 000:전체, usa10101 API 참고, stk_tp(종목구분) 1일 경우 |
| `trde_qty_tp` | 거래량조건 |  |  | 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만 이상) |
| `pric_cnd1` | 가격조건1 |  |  | 최대 999999.99 |
| `pric_cnd2` | 가격조건2 |  |  | 최대 999999.99 |
| `trde_prica_cnd` | 거래대금조건 |  |  | 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD, 1만단위) 이상 (ex. 50: USD 50만 이상) |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `stk_num` | 종목수 |  |   |
| `rising_stk_num` | 상승 |  |   |
| `flat_stk_num` | 보합 |  |   |
| `fall_stk_num` | 하락 |  |   |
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
| `result_list[].sel_bid` | 매도호가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].buy_bid` | 매수호가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].open_pric` | 시가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].high_pric` | 고가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].low_pric` | 저가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |

<a id="usa20571"></a>

## `usa20571` · `price_band_stocks_etf()` — 미국주식 가격대별주가(ETF)

미국주식 가격대별주가(ETF) (US Stocks by Price Band (ETF)) · `POST /api/us/stkinfo`

```python
api.us.stock_info.price_band_stocks_etf()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `stex_tp` | 거래소구분 |  |  | 0:전체,1:NYSE,2:NASDAQ,3:AMEX |
| `stk_cnd` | 종목조건 |  |  | 0:전체,1:증100%,2:증50% |
| `etf_cat1` | ETF카테고리코드1 |  |  | ETF 대카테고리코드 (ETF이고 대분류일 경우 사용), usa10105 cate1 속성 참고 |
| `etf_cat2` | ETF카테고리코드2 |  |  | ETF 중카테고리코드 (ETF이고 중분류일 경우 사용), usa10105 cate2 속성 참고 |
| `trde_qty_tp` | 거래량조건 |  |  | 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만 이상) |
| `pric_cnd1` | 가격조건1 |  |  | 최대 999999.99 |
| `pric_cnd2` | 가격조건2 |  |  | 최대 999999.99 |
| `trde_prica_cnd` | 거래대금조건 |  |  | 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD, 1만단위) 이상 (ex. 50: USD 50만 이상) |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `stk_num` | 종목수 |  |   |
| `rising_stk_num` | 상승 |  |   |
| `flat_stk_num` | 보합 |  |   |
| `fall_stk_num` | 하락 |  |   |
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
| `result_list[].sel_bid` | 매도호가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].buy_bid` | 매수호가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].open_pric` | 시가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].high_pric` | 고가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].low_pric` | 저가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |

<a id="usa20930"></a>

## `usa20930` · `price_surge()` — 미국주식 가격급등락(주식/업종)

미국주식 가격급등락(주식/업종) (US Price Surge/Plunge (Stock/Sector)) · `POST /api/us/stkinfo`

```python
api.us.stock_info.price_surge()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `stex_tp` | 거래소구분 |  |  | 0:전체,1:NYSE,2:NASDAQ,3:AMEX |
| `stk_tp` | 종목구분 |  |  | 0:전체,1:주식 |
| `inds_cd` | 업종코드 |  |  | 000:전체, usa10101 API 참고, stk_tp(종목구분) 1일 경우 |
| `stk_cnd` | 종목조건 |  |  | 0:전체,1:증100%,2:증50% |
| `flu_tp` | 급등.급락 구분 |  |  | 1:급등,2:급락 |
| `tm_tp` | 분전, 전일 구분 |  |  | 1:분전,2:일전,3:지정일 |
| `tm` | 분,일자 설정 |  |  | XX분전(최대30) or XX일전(최대30) or tm_tp :3 입력 시, 기간(1:1일전,2:5일전,3:1개월전,4:3개월전,5:6개월전,6:연중,7:1년전,8:3년전,9:5년전) |
| `pric_cnd` | 가격조건 |  |  | 0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5:20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상 |
| `trde_qty_tp` | 거래량조건 |  |  | 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만 이상) |
| `trde_prica_cnd` | 거래대금조건 |  |  | 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD, 1만단위) 이상 (ex. 50: USD 50만 이상) |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].mgn_type` | 증거금률 |  |   |
| `result_list[].stex_tp` | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | 종목코드 |  |   |
| `result_list[].stk_nm` | 종목명한글 |  |   |
| `result_list[].stk_enm` | 영문종목명 |  |   |
| `result_list[].pred_pre_sig` | 전일대비기호 |  | 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락 |
| `result_list[].pred_pre` | 전일대비 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].flu_rt` | 등락률 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].base_pric` | 기준가 |  | 단위: USD, 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].cur_prc` | 현재가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].base_pre` | 기준대비 |  | 단위: USD, 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].acc_trde_qty` | 거래량 |  | 단위: 1주 |
| `result_list[].sdnin_rt` | 급증률 |  |   |

<a id="usa20931"></a>

## `usa20931` · `price_surge_etf()` — 미국주식 가격급등락(ETF)

미국주식 가격급등락(ETF) (US Price Surge/Plunge (ETF)) · `POST /api/us/stkinfo`

```python
api.us.stock_info.price_surge_etf()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `stex_tp` | 거래소구분 |  |  | 0:전체,1:NYSE,2:NASDAQ,3:AMEX |
| `etf_cat1` | ETF카테고리코드1 |  |  | ETF 대카테고리코드 (ETF이고 대분류일 경우 사용), usa10105 cate1 속성 참고 |
| `etf_cat2` | ETF카테고리코드2 |  |  | ETF 중카테고리코드 (ETF이고 중분류일 경우 사용), usa10105 cate2 속성 참고 |
| `stk_cnd` | 종목조건 |  |  | 0:전체,1:증100%,2:증50% |
| `flu_tp` | 급등.급락 구분 |  |  | 1:급등,2:급락 |
| `tm_tp` | 분전, 전일 구분 |  |  | 1:분전,2:일전,3:지정일 |
| `tm` | 분,일자 설정 |  |  | XX분전(최대30) or XX일전(최대30) or tm_tp :3 입력 시, 기간(1:1일전,2:5일전,3:1개월전,4:3개월전,5:6개월전,6:연중,7:1년전,8:3년전,9:5년전) |
| `pric_cnd` | 가격조건 |  |  | 0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5:20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상 |
| `trde_qty_tp` | 거래량조건 |  |  | 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만 이상) |
| `trde_prica_cnd` | 거래대금조건 |  |  | 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD, 1만단위) 이상 (ex. 50: USD 50만 이상) |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].mgn_type` | 증거금률 |  |   |
| `result_list[].stex_tp` | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | 종목코드 |  |   |
| `result_list[].stk_nm` | 종목명한글 |  |   |
| `result_list[].stk_enm` | 영문종목명 |  |   |
| `result_list[].pred_pre_sig` | 전일대비기호 |  | 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락 |
| `result_list[].pred_pre` | 전일대비 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].flu_rt` | 등락률 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].base_pric` | 기준가 |  | 단위: USD, 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].cur_prc` | 현재가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].base_pre` | 기준대비 |  | 단위: USD, 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].acc_trde_qty` | 거래량 |  |   |
| `result_list[].sdnin_rt` | 급증률 |  |   |

<a id="usa20932"></a>

## `usa20932` · `price_surge_watchlist()` — 미국주식 가격급등락(관심종목)

미국주식 가격급등락(관심종목) (US Price Surge/Plunge (Watchlist)) · `POST /api/us/stkinfo`

```python
api.us.stock_info.price_surge_watchlist()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `stex_tp` | 거래소 구분 |  |  | 0:전체,1:NYSE,2:AMEX,3:NASDAQ |
| `stk_cd` | 관심종목 |  |  | [{'stex_tp':'거래소구분','stk_cd':'종목코드'},...] |
| `flu_tp` | 정렬 구분 |  |  | 1:급등(기본값),2:급락 |
| `tm_tp` | 기준 구분 |  |  | 1:분전(기본값),2:일전,3:지정일 |
| `tm` | 분전 값 |  |  | XX분전(최대30) or XX일전(최대30) or tm_tp :3 입력 시, 기간(1:1일전,2:5일전,3:1개월전,4:3개월전,5:6개월전,6:연중,7:1년전,8:3년전,9:5년전) |
| `stk_cnd` | 종목조건 |  |  | 0:전체,1:증100%,2:증50% |
| `pric_cnd` | 가격조건 |  |  | 0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5:20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상 |
| `trde_qty_tp` | 거래량조건 |  |  | 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만 이상) |
| `trde_prica_cnd` | 거래대금조건 |  |  | 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD, 1만단위) 이상 (ex. 50: USD 50만 이상) |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].stex_tp` | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | 종목코드 |  |   |
| `result_list[].stk_nm` | 종목명 |  |   |
| `result_list[].stk_enm` | 종목영문명 |  |   |
| `result_list[].pred_pre_sig` | 전일대비기호 |  | 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락 |
| `result_list[].pred_pre` | 전일대비 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].flu_rt` | 등락률 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].base_pric` | 기준가 |  | 단위: USD, 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].cur_prc` | 현재가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].base_pre` | 기준가 대비 |  | 단위: USD, 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].acc_trde_qty` | 누적거래량 |  |   |
| `result_list[].sdnin_rt` | 급등락율 |  |   |

<a id="usa20970"></a>

## `usa20970` · `near_high_low()` — 미국주식 고가/저가 접근(주식/업종)

미국주식 고가/저가 접근(주식/업종) (US Near High/Low (Stock/Sector)) · `POST /api/us/stkinfo`

```python
api.us.stock_info.near_high_low()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `stex_tp` | 거래소구분 |  |  | 0:전체,1:NYSE,2:AMEX,3:NASDAQ |
| `inds_cd` | 업종코드 |  |  | 000:전체, usa10101 API 참고, stk_tp(종목구분) 1일 경우 |
| `stk_tp` | 종목구분 |  |  | 0:전체,1:주식 |
| `high_low_tp` | 고가,저가구분 |  |  | 1:고가,2:저가 |
| `alacc_rt` | 근접률 |  |  | 0.5:0.5%, 1.0:1.0%, 1.5:1.5%, 2.0:2.0%, 2.5:2.5%, 3.5:3.5% |
| `stk_cnd` | 종목조건 |  |  | 0:전체,1:증100%,2:증50% |
| `pric_cnd_st` | 가격조건 시작 |  |  | USD, 가격조건 끝으로만 조회할 경우 0 |
| `pric_cnd_ed` | 가격조건 끝 |  |  | USD, 가격조건 시작으로만 조회할 경우 0 |
| `trde_pric_cnd_st` | 거래대금조건 |  |  | 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD, 1만단위) 이상 (ex. 50: USD 50만 이상) |
| `trde_qty_cnd_fr` | 거래량조건 |  |  | 0:전체 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만 이상) |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].mgn_type` | 증거금률 |  |   |
| `result_list[].stex_tp` | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | 종목코드 |  |   |
| `result_list[].stk_nm` | 종목명 |  |   |
| `result_list[].stk_enm` | 종목영문명 |  |   |
| `result_list[].cur_prc` | 현재가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].pred_pre_sig` | 전일대비기호 |  | 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락 |
| `result_list[].pred_pre` | 전일대비 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].flu_rt` | 등락률 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].acc_trde_qty` | 거래량 |  |   |
| `result_list[].sel_bid` | 매도호가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].buy_bid` | 매수호가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].high_pric` | 당일고가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].low_pric` | 당일저가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |

<a id="usa20971"></a>

## `usa20971` · `near_high_low_etf()` — 미국주식 고가/저가 접근(ETF)

미국주식 고가/저가 접근(ETF) (US Near High/Low (ETF)) · `POST /api/us/stkinfo`

```python
api.us.stock_info.near_high_low_etf()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `stex_tp` | 거래소구분 |  |  | 0:전체,1:NYSE,2:AMEX,3:NASDAQ |
| `etf_cat1` | ETF카테고리코드1 |  |  | ETF 대카테고리코드 (ETF이고 대분류일 경우 사용), usa10105 cate1 속성 참고 |
| `etf_cat2` | ETF카테고리코드2 |  |  | ETF 중카테고리코드 (ETF이고 중분류일 경우 사용), usa10105 cate2 속성 참고 |
| `high_low_tp` | 고가,저가구분 |  |  | 1:고가,2:저가 |
| `alacc_rt` | 근접률 |  |  | 0.5:0.5%, 1.0:1.0%, 1.5:1.5%, 2.0:2.0%, 2.5:2.5%, 3.5:3.5% |
| `stk_cnd` | 종목조건 |  |  | 0:전체,1:증100%,2:증50% |
| `pric_cnd_st` | 가격조건 시작 |  |  | USD, 가격조건 끝으로만 조회할 경우 0 |
| `pric_cnd_ed` | 가격조건 끝 |  |  | USD, 가격조건 시작으로만 조회할 경우 0 |
| `trde_pric_cnd_st` | 거래대금조건 |  |  | 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD, 1만단위) 이상 (ex. 50: USD 50만 이상) |
| `trde_qty_cnd_fr` | 거래량조건 |  |  | 0:전체 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만 이상) |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].mgn_type` | 증거금률 |  |   |
| `result_list[].stex_tp` | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | 종목코드 |  |   |
| `result_list[].stk_nm` | 종목명 |  |   |
| `result_list[].stk_enm` | 종목영문명 |  |   |
| `result_list[].cur_prc` | 현재가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].pred_pre_sig` | 전일대비기호 |  | 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락 |
| `result_list[].pred_pre` | 전일대비 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].flu_rt` | 등락률 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].acc_trde_qty` | 거래량 |  |   |
| `result_list[].sel_bid` | 매도호가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].buy_bid` | 매수호가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].high_pric` | 당일고가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].low_pric` | 당일저가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |

<a id="usa20972"></a>

## `usa20972` · `near_high_low_watchlist()` — 미국주식 고가/저가 접근(관심종목)

미국주식 고가/저가 접근(관심종목) (US Near High/Low (Watchlist)) · `POST /api/us/stkinfo`

```python
api.us.stock_info.near_high_low_watchlist()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `stex_tp` | 거래소구분 |  |  | 0:전체,1:NYSE,2:AMEX,3:NASDAQ |
| `stk_cd` | 관심종목코드 |  |  | [{'stex_tp':'거래소구분','stk_cd':'종목코드'},...] |
| `high_low_tp` | 고가,저가구분 |  |  | 1:고가,2:저가 |
| `alacc_rt` | 근접률 |  |  | 0.5:0.5%, 1.0:1.0%, 1.5:1.5%, 2.0:2.0%, 2.5:2.5%, 3.5:3.5% |
| `stk_cnd` | 종목조건 |  |  | 0:전체,1:증100%,2:증50% |
| `pric_cnd_st` | 가격조건 시작 |  |  | USD, 가격조건 끝으로만 조회할 경우 0 |
| `pric_cnd_ed` | 가격조건 끝 |  |  | USD, 가격조건 시작으로만 조회할 경우 0 |
| `trde_pric_cnd_st` | 거래대금조건 |  |  | 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD, 1만단위) 이상 (ex. 50: USD 50만 이상) |
| `trde_qty_cnd_fr` | 거래량조건 |  |  | 0:전체 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만 이상) |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].mgn_type` | 증거금률 |  |   |
| `result_list[].stex_tp` | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | 종목코드 |  |   |
| `result_list[].stk_nm` | 종목명 |  |   |
| `result_list[].stk_enm` | 종목영문명 |  |   |
| `result_list[].cur_prc` | 현재가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].pred_pre_sig` | 전일대비기호 |  | 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락 |
| `result_list[].pred_pre` | 전일대비 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].acc_trde_qty` | 누적거래량 |  |   |
| `result_list[].tp` | 신종목구분자 |  |   |
| `result_list[].flu_rt` | 등락률 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].sel_bid` | (최우선)매도호가 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].buy_bid` | (최우선)매수호가 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].high_pric` | 고가 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].low_pric` | 저가 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |

<a id="usa23400"></a>

## `usa23400` · `volume_renewal()` — 미국주식 거래량갱신(주식/업종)

미국주식 거래량갱신(주식/업종) (US Volume Renewal (Stock/Sector)) · `POST /api/us/stkinfo`

```python
api.us.stock_info.volume_renewal()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `stex_tp` | 거래소구분 |  |  | 0:전체,1:NYSE,2:AMEX,3:NASDAQ |
| `stk_cd` | 업종검색 |  |  | 000:전체, usa10101 API 참고, stk_tp(종목구분) 1일 경우 |
| `trde_qty_tp` | 거래량조건 |  |  | 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만 이상) |
| `stk_tp` | 종목구분 |  |  | 0:전체,1:주식 |
| `stk_cnd` | 종목조건 |  |  | 0:전체,1:증100%,2:증50% |
| `pric_cnd` | 가격조건 |  |  | 0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5:20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상 |
| `trde_prica_cnd` | 거래대금조건 |  |  | 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD, 1만단위) 이상 (ex. 50: USD 50만 이상) |
| `dt_tp` | 일자구분 |  |  | 5:5일,10:10일,20:20일,60:60일,250:250일 |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].mgn_type` | 증거금률 |  |   |
| `result_list[].stex_tp` | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | 종목코드 |  |   |
| `result_list[].stk_nm` | 종목명 |  |   |
| `result_list[].stk_enm` | 종목영문명 |  |   |
| `result_list[].cur_prc` | 현재가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].pred_pre_sig` | 전일대비기호 |  | 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락 |
| `result_list[].pred_pre` | 전일대비 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].flu_rt` | 등락률 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].prev_trde_qty` | 이전거래량 |  |   |
| `result_list[].acc_trde_qty` | 거래량 |  |   |
| `result_list[].sel_bid` | 매도호가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].buy_bid` | 매수호가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |

<a id="usa23401"></a>

## `usa23401` · `volume_renewal_etf()` — 미국주식 거래량갱신(ETF)

미국주식 거래량갱신(ETF) (US Volume Renewal (ETF)) · `POST /api/us/stkinfo`

```python
api.us.stock_info.volume_renewal_etf()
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
| `dt_tp` | 일자구분 |  |  | 5:5일,10:10일,20:20일,60:60일,250:250일 |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].mgn_type` | 증거금률 |  |   |
| `result_list[].stex_tp` | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | 종목코드 |  |   |
| `result_list[].stk_nm` | 종목명 |  |   |
| `result_list[].stk_enm` | 종목영문명 |  |   |
| `result_list[].cur_prc` | 현재가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].pred_pre_sig` | 전일대비기호 |  | 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락 |
| `result_list[].pred_pre` | 전일대비 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].flu_rt` | 등락률 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].prev_trde_qty` | 이전거래량 |  |   |
| `result_list[].acc_trde_qty` | 거래량 |  |   |
| `result_list[].sel_bid` | 매도호가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].buy_bid` | 매수호가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |

<a id="usa23402"></a>

## `usa23402` · `volume_renewal_watchlist()` — 미국주식 거래량갱신(관심종목)

미국주식 거래량갱신(관심종목) (US Volume Renewal (Watchlist)) · `POST /api/us/stkinfo`

```python
api.us.stock_info.volume_renewal_watchlist()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `stex_tp` | 거래소구분 |  |  | 0:전체,1:NYSE,2:NASDAQ,3:AMEX |
| `stk_cd` | 관심종목 |  |  | [{'stex_tp':'거래소구분','stk_cd':'종목코드'},...] |
| `trde_qty_tp` | 거래량조건 |  |  | 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만 이상) |
| `stk_cnd` | 종목조건 |  |  | 0:전체,1:증100%,2:증50% |
| `pric_cnd` | 가격조건 |  |  | 0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5:20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상 |
| `trde_prica_cnd` | 거래대금조건 |  |  | 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD, 1만단위) 이상 (ex. 50: USD 50만 이상) |
| `dt_tp` | 일자구분 |  |  | 5:5일,10:10일,20:20일,60:60일,250:250일 |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].mgn_type` | 증거금률 |  |   |
| `result_list[].stex_tp` | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | 종목코드 |  |   |
| `result_list[].stk_nm` | 종목명 |  |   |
| `result_list[].stk_enm` | 종목영문명 |  |   |
| `result_list[].cur_prc` | 현재가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].pred_pre_sig` | 전일대비기호 |  | 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락 |
| `result_list[].pred_pre` | 전일대비 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].flu_rt` | 등락률 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].prev_trde_qty` | 이전거래량 |  |   |
| `result_list[].acc_trde_qty` | 거래량 |  |   |
| `result_list[].sel_bid` | 매도호가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].buy_bid` | 매수호가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |

<a id="usa24100"></a>

## `usa24100` · `new_high_low()` — 미국주식 신고가/신저가(주식/업종)

미국주식 신고가/신저가(주식/업종) (US New High/Low (Stock/Sector)) · `POST /api/us/stkinfo`

```python
api.us.stock_info.new_high_low()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `stex_tp` | 거래소구분 |  |  | 0:전체,1:NYSE,2:NASDAQ,3:AMEX |
| `stk_tp` | 종목구분 |  |  | 0:전체, 1:주식 |
| `inds_cd` | 업종코드 |  |  | 000:전체, usa10101 API 참고, stk_tp(종목구분) 1일 경우 |
| `stk_cnd` | 종목조건 |  |  | 0:전체,1:증100%,2:증50% |
| `ntl_tp` | 신고가신저가구분 |  |  | 1:신고가, 2:신저가 |
| `high_low_tp` | 고저기준 |  |  | 1:고가저가기준,2:종가기준 |
| `dt` | 기간입력 |  |  | n일 기간(최대250), 일자구분과 동시사용 안됨 |
| `pric_cnd` | 가격조건 |  |  | 0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5:20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상 |
| `trde_qty_tp` | 거래량조건 |  |  | 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만 이상) |
| `trde_prica_cnd` | 거래대금조건 |  |  | 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD, 1만단위) 이상 (ex. 50: USD 50만 이상) |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].mgn_type` | 증거금률 |  |   |
| `result_list[].stex_tp` | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | 종목코드 |  |   |
| `result_list[].stk_nm` | 종목명 |  |   |
| `result_list[].stk_enm` | 종목영문명 |  |   |
| `result_list[].cur_prc` | 현재가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].pred_pre_sig` | 전일대비기호 |  | 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락 |
| `result_list[].pred_pre` | 전일대비 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].flu_rt` | 등락률 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].acc_trde_qty` | 거래량 |  |   |
| `result_list[].pre_trde_rt` | 전일거래대비 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].sel_bid` | 매도호가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].buy_bid` | 매수호가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].high_pric` | 250일고가 |  | 단위: USD, 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].low_pric` | 250일저가 |  | 단위: USD, 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].pred_trde_qty` | 전일거래량 |  |   |

<a id="usa24101"></a>

## `usa24101` · `new_high_low_etf()` — 미국주식 신고가/신저가(ETF)

미국주식 신고가/신저가(ETF) (US New High/Low (ETF)) · `POST /api/us/stkinfo`

```python
api.us.stock_info.new_high_low_etf()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `stex_tp` | 거래소구분 |  |  | 0:전체,1:NYSE,2:NASDAQ,3:AMEX |
| `etf_cat1` | ETF카테고리코드1 |  |  | ETF 대카테고리코드 (ETF이고 대분류일 경우 사용), usa10105 cate1 속성 참고 |
| `etf_cat2` | ETF카테고리코드2 |  |  | ETF 중카테고리코드 (ETF이고 중분류일 경우 사용), usa10105 cate2 속성 참고 |
| `stk_cnd` | 종목조건 |  |  | 0:전체,1:증100%,2:증50% |
| `ntl_tp` | 신고가신저가구분 |  |  | 1:신고가, 2:신저가 |
| `high_low_tp` | 고저기준 |  |  | 1:고가저가기준,2:종가기준 |
| `dt` | 기간입력 |  |  | n일 기간(최대250), 일자구분과 동시사용 안됨 |
| `pric_cnd` | 가격조건 |  |  | 0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5:20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상 |
| `trde_qty_tp` | 거래량조건 |  |  | 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만 이상) |
| `trde_prica_cnd` | 거래대금조건 |  |  | 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD, 1만단위) 이상 (ex. 50: USD 50만 이상) |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].mgn_type` | 증거금률 |  |   |
| `result_list[].stex_tp` | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | 종목코드 |  |   |
| `result_list[].stk_nm` | 종목명 |  |   |
| `result_list[].stk_enm` | 종목영문명 |  |   |
| `result_list[].cur_prc` | 현재가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].pred_pre_sig` | 전일대비기호 |  | 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락 |
| `result_list[].pred_pre` | 전일대비 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].flu_rt` | 등락률 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].acc_trde_qty` | 거래량 |  |   |
| `result_list[].pre_trde_rt` | 전일거래대비 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].sel_bid` | 매도호가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].buy_bid` | 매수호가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].high_pric` | 250일고가 |  | 단위: USD, 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].low_pric` | 250일저가 |  | 단위: USD, 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].pred_trde_qty` | 전일거래량 |  |   |

<a id="usa24140"></a>

## `usa24140` · `gap_up_down()` — 미국주식 갭상승/갭하락(주식/업종)

미국주식 갭상승/갭하락(주식/업종) (US Gap Up/Down (Stock/Sector)) · `POST /api/us/stkinfo`

```python
api.us.stock_info.gap_up_down()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `stex_tp` | 거래소구분 |  |  | 0:전체,1:NYSE,2:NASDAQ,3:AMEX |
| `inds_cd` | 업종코드 |  |  | 000:전체, usa10101 API 참고, stk_tp(종목구분) 1일 경우 |
| `stk_tp` | 종목구분 |  |  | 0:전체,1:주식 |
| `sort_tp` | 정렬기준 |  |  | 1:갭비율, 2:전일대비 |
| `updown_tp` | 등락구분 |  |  | 1:갭상승, 2:갭하락 |
| `alacc_rt` | 비율1(근접율) |  |  | 갭비율 값(3:3%이상,5:5%이상,10:10%이상,10:10%이상,50:50%이상,100:100%이상,150:150%이상,200:200%이상) |
| `stk_cnd` | 종목조건 |  |  | 0:전체,1:증거금100%,2:증거금50% |
| `pric_cnd` | 가격조건 |  |  | USD 0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5:20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상 |
| `trde_prica_cnd` | 거래대금조건 |  |  | 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD, 1만단위) 이상 (ex. 50: USD 50만 이상) |
| `trde_qty_tp` | 거래량조건 |  |  | 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만 이상) |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].mgn_type` | 증거금률 |  |   |
| `result_list[].stex_tp` | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | 종목코드 |  |   |
| `result_list[].stk_nm` | 종목명 |  |   |
| `result_list[].stk_enm` | 종목영문명 |  |   |
| `result_list[].cur_prc` | 현재가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].pred_pre_sig` | 전일대비기호 |  | 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락 |
| `result_list[].pred_pre` | 전일대비 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].flu_rt` | 등락률 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].acc_trde_qty` | 거래량 |  |   |
| `result_list[].open_pric` | 시가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].base_close_pric` | 전일종가 |  | 단위: USD, 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].gap_rt` | 갭비율 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].pre_high_pric` | 전일고가 |  |   |
| `result_list[].pred_trde_qty` | 전일거래량 |  |   |

<a id="usa24141"></a>

## `usa24141` · `gap_up_down_etf()` — 미국주식 갭상승/갭하락(ETF)

미국주식 갭상승/갭하락(ETF) (US Gap Up/Down (ETF)) · `POST /api/us/stkinfo`

```python
api.us.stock_info.gap_up_down_etf()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `stex_tp` | 거래소구분 |  |  | 0:전체,1:NYSE,2:NASDAQ,3:AMEX |
| `etf_cat1` | ETF카테고리코드1 |  |  | ETF 대카테고리코드 (ETF이고 대분류일 경우 사용), usa10105 cate1 속성 참고 |
| `etf_cat2` | ETF카테고리코드2 |  |  | ETF 중카테고리코드 (ETF이고 중분류일 경우 사용), usa10105 cate2 속성 참고 |
| `sort_tp` | 정렬기준 |  |  | 1:갭비율, 2:전일대비 |
| `updown_tp` | 등락구분 |  |  | 1:갭상승, 2:갭하락 |
| `alacc_rt` | 비율1(근접율) |  |  | 갭비율 값(3:3%이상,5:5%이상,10:10%이상,10:10%이상,50:50%이상,100:100%이상,150:150%이상,200:200%이상) |
| `stk_cnd` | 종목조건 |  |  | 0:전체,1:증거금100%,2:증거금50% |
| `pric_cnd` | 가격조건 |  |  | USD 0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5:20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상 |
| `trde_prica_cnd` | 거래대금조건 |  |  | 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD, 1만단위) 이상 (ex. 50: USD 50만 이상) |
| `trde_qty_tp` | 거래량조건 |  |  | 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만 이상) |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].mgn_type` | 증거금률 |  |   |
| `result_list[].stex_tp` | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | 종목코드 |  |   |
| `result_list[].stk_nm` | 종목명 |  |   |
| `result_list[].stk_enm` | 종목영문명 |  |   |
| `result_list[].cur_prc` | 현재가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].pred_pre_sig` | 전일대비기호 |  | 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락 |
| `result_list[].pred_pre` | 전일대비 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].flu_rt` | 등락률 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].acc_trde_qty` | 거래량 |  |   |
| `result_list[].open_pric` | 시가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].base_close_pric` | 전일종가 |  | 단위: USD, 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].gap_rt` | 갭비율 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].pre_high_pric` | 전일고가 |  |   |
| `result_list[].pred_trde_qty` | 전일거래량 |  |   |

<a id="usa24210"></a>

## `usa24210` · `remaining_ratio_surge()` — 미국주식 잔량률급증(주식/업종)

미국주식 잔량률급증(주식/업종) (US Order Book Remaining Ratio Surge (Stock/Sector)) · `POST /api/us/stkinfo`

```python
api.us.stock_info.remaining_ratio_surge()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `stex_tp` | 거래소 구분 |  |  | 0:전체,1:NYSE,2:AMEX,3:NASDAQ |
| `inds_cd` | 업종코드 |  |  | 000:전체, usa10101 API 참고, stk_tp(종목구분) 1일 경우 |
| `rt_tp` | 비율 구분 |  |  | 0:매수/매도 1:매도/매수 |
| `stk_tp` | 종목 구분 |  |  | 0:전체,1:주식 |
| `tm` | xxx분전 설정 |  |  | 0-30분전 설정, 최대 30분 |
| `stk_cnd` | 종목조건 |  |  | 0:전체,1:증100%만보기,2:증50%만보기 |
| `trde_qty_tp` | 거래량조건 |  |  | 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만 이상) |
| `pric_cnd` | 가격조건 |  |  | USD 0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5:20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상 |
| `trde_prica_cnd` | 거래대금조건 |  |  | 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD, 1만단위) 이상 (ex. 50: USD 50만 이상) |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].mgn_type` | 증거금률 |  |   |
| `result_list[].stex_tp` | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | 종목코드 |  |   |
| `result_list[].stk_nm` | 종목명 |  |   |
| `result_list[].stk_enm` | 종목영문명 |  |   |
| `result_list[].cur_prc` | 현재가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].pred_pre_sig` | 전일대비기호 |  | 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락 |
| `result_list[].pred_pre` | 전일대비 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].int` | 기준비율 |  | 단위: %, 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].now_rt` | 현재비율 |  | 단위: %, 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].sdnin_rt` | 급증률 |  | 단위: %, 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].tot_sel_req` | 총매도잔량 |  |   |
| `result_list[].tot_buy_req` | 총매수잔량 |  |   |

<a id="usa24211"></a>

## `usa24211` · `remaining_ratio_surge_etf()` — 미국주식 잔량률급증(ETF)

미국주식 잔량률급증(ETF) (US Order Book Remaining Ratio Surge (ETF)) · `POST /api/us/stkinfo`

```python
api.us.stock_info.remaining_ratio_surge_etf()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `stex_tp` | 거래소 구분 |  |  | 0:전체,1:NYSE,2:AMEX,3:NASDAQ |
| `rt_tp` | 비율 구분 |  |  | 0:매수/매도 1:매도/매수 |
| `etf_cat1` | ETF카테고리코드1 |  |  | ETF 대카테고리코드 (ETF이고 대분류일 경우 사용), usa10105 cate1 속성 참고 |
| `etf_cat2` | ETF카테고리코드2 |  |  | ETF 중카테고리코드 (ETF이고 중분류일 경우 사용), usa10105 cate2 속성 참고 |
| `tm` | xxx분전 설정 |  |  | 0-30분전 설정, 최대 30분 |
| `stk_cnd` | 종목조건 |  |  | 0:전체,1:증100%만보기,2:증50%만보기 |
| `trde_qty_tp` | 거래량조건 |  |  | 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만 이상) |
| `pric_cnd` | 가격조건 |  |  | USD 0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5:20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상 |
| `trde_prica_cnd` | 거래대금조건 |  |  | 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD, 1만단위) 이상 (ex. 50: USD 50만 이상) |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].mgn_type` | 증거금률 |  |   |
| `result_list[].stex_tp` | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | 종목코드 |  |   |
| `result_list[].stk_nm` | 종목명 |  |   |
| `result_list[].stk_enm` | 종목영문명 |  |   |
| `result_list[].cur_prc` | 현재가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].pred_pre_sig` | 전일대비기호 |  | 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락 |
| `result_list[].pred_pre` | 전일대비 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].int` | 기준비율 |  | 단위: %, 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].now_rt` | 현재비율 |  | 단위: %, 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].sdnin_rt` | 급증률 |  | 단위: %, 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].tot_sel_req` | 총매도잔량 |  |   |
| `result_list[].tot_buy_req` | 총매수잔량 |  |   |

<a id="usa24220"></a>

## `usa24220` · `volume_profile_concentration()` — 미국주식 매물대집중(주식/업종)

미국주식 매물대집중(주식/업종) (US Volume Profile Concentration (Stock/Sector)) · `POST /api/us/stkinfo`

```python
api.us.stock_info.volume_profile_concentration()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `stex_tp` | 거래소구분 |  |  | 0:전체,1:NYSE,2:NASDAQ,3:AMEX |
| `inds_cd` | 업종코드 |  |  | 000:전체, usa10101 API 참고, stk_tp(종목구분) 1일 경우 |
| `stk_tp` | 종목구분 |  |  | 0:전체,1:주식 |
| `dt` | 기간 |  |  | n일, 최대 300일 |
| `prps_cnctr_rt` | 매물대 집중비율 |  |  | n%, 최대 100% |
| `cond` | 조건 |  |  | 0:전체,1:현재가 매물대 진입,2:현재가 매물대 위,3:현재가 매물대 아래 |
| `prpscnt` | 매물대수 |  |  | n 매물대수, 최대 99 |
| `trde_qty_tp` | 거래량조건 |  |  | 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만 이상) |
| `pric_cnd` | 가격조건 |  |  | 0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5:20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상 |
| `trde_prica_cnd` | 거래대금조건 |  |  | 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD, 1만단위) 이상 (ex. 50: USD 50만 이상) |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].mgn_type` | 증거금률 |  |   |
| `result_list[].stex_tp` | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | 종목코드 |  |   |
| `result_list[].stk_nm` | 종목명 |  |   |
| `result_list[].stk_enm` | 종목영문명 |  |   |
| `result_list[].cur_prc` | 현재가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].pred_pre_sig` | 전일대비기호 |  | 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락 |
| `result_list[].pred_pre` | 전일대비 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].flu_rt` | 등락률 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].acc_trde_qty` | 거래량 |  |   |
| `result_list[].pric_cnd_st` | 가격대시작 |  |   |
| `result_list[].pric_cnd_ed` | 가격대끝 |  |   |
| `result_list[].prps_qty` | 매물량 |  |   |
| `result_list[].prps_rt` | 매물비 |  |   |

<a id="usa24221"></a>

## `usa24221` · `volume_profile_concentration_etf()` — 미국주식 매물대집중(ETF)

미국주식 매물대집중(ETF) (US Volume Profile Concentration (ETF)) · `POST /api/us/stkinfo`

```python
api.us.stock_info.volume_profile_concentration_etf()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `stex_tp` | 거래소구분 |  |  | 0:전체,1:NYSE,2:NASDAQ,3:AMEX |
| `etf_cat1` | ETF카테고리코드1 |  |  | ETF 대카테고리코드 (ETF이고 대분류일 경우 사용), usa10105 cate1 속성 참고 |
| `etf_cat2` | ETF카테고리코드2 |  |  | ETF 중카테고리코드 (ETF이고 중분류일 경우 사용), usa10105 cate2 속성 참고 |
| `dt` | 기간 |  |  | n일, 최대 300일 |
| `prps_cnctr_rt` | 매물대 집중비율 |  |  | n%, 최대 100% |
| `cond` | 조건 |  |  | 0:전체,1:현재가 매물대 진입,2:현재가 매물대 위,3:현재가 매물대 아래 |
| `prpscnt` | 매물대수 |  |  | n 매물대수, 최대 99 |
| `trde_qty_tp` | 거래량조건 |  |  | 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만 이상) |
| `pric_cnd` | 가격조건 |  |  | 0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5:20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상 |
| `trde_prica_cnd` | 거래대금조건 |  |  | 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD, 1만단위) 이상 (ex. 50: USD 50만 이상) |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].mgn_type` | 증거금률 |  |   |
| `result_list[].stex_tp` | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | 종목코드 |  |   |
| `result_list[].stk_nm` | 종목명 |  |   |
| `result_list[].stk_enm` | 종목영문명 |  |   |
| `result_list[].cur_prc` | 현재가 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].pred_pre_sig` | 전일대비기호 |  | 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락 |
| `result_list[].pred_pre` | 전일대비 |  | 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자 |
| `result_list[].flu_rt` | 등락률 |  | 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율 |
| `result_list[].acc_trde_qty` | 거래량 |  |   |
| `result_list[].pric_cnd_st` | 가격대시작 |  |   |
| `result_list[].pric_cnd_ed` | 가격대끝 |  |   |
| `result_list[].prps_qty` | 매물량 |  |   |
| `result_list[].prps_rt` | 매물비 |  |   |

<a id="usa26410"></a>

## `usa26410` · `yearly_change_by_stock()` — 미국주식 연도별 등락률(종목)

미국주식 연도별 등락률(종목) (US Yearly Change Rate (Stock)) · `POST /api/us/stkinfo`

```python
api.us.stock_info.yearly_change_by_stock(stex_tp=..., stk_cd=...)
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `stex_tp` | 거래소구분 | Y |  |   |
| `stk_cd` | 종목코드 | Y |  |   |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].dt` | 연도 |  | 0:평균, YYYY:년도 |
| `result_list[].m01_prft_rt` | 1월 수익률 |  |   |
| `result_list[].m02_prft_rt` | 2월 수익률 |  |   |
| `result_list[].m03_prft_rt` | 3월 수익률 |  |   |
| `result_list[].m04_prft_rt` | 4월 수익률 |  |   |
| `result_list[].m05_prft_rt` | 5월 수익률 |  |   |
| `result_list[].m06_prft_rt` | 6월 수익률 |  |   |
| `result_list[].m07_prft_rt` | 7월 수익률 |  |   |
| `result_list[].m08_prft_rt` | 8월 수익률 |  |   |
| `result_list[].m09_prft_rt` | 9월 수익률 |  |   |
| `result_list[].m10_prft_rt` | 10월 수익률 |  |   |
| `result_list[].m11_prft_rt` | 11월 수익률 |  |   |
| `result_list[].m12_prft_rt` | 12월 수익률 |  |   |

<a id="usa26411"></a>

## `usa26411` · `yearly_stock_change_by_sector()` — 미국주식 연도별 업종별 종목등락률

미국주식 연도별 업종별 종목등락률 (US Yearly Stock Change by Sector) · `POST /api/us/stkinfo`

```python
api.us.stock_info.yearly_stock_change_by_sector()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `inds_cd` | 업종코드 |  |  | 000:전체, usa10101 참고 |
| `srch_yr` | 조회연도 |  |  | YYYY |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].stex_tp` | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | 종목코드 |  |   |
| `result_list[].stk_nm` | 종목명 |  |   |
| `result_list[].stk_enm` | 종목영문명 |  |   |
| `result_list[].m01_prft_rt` | 1월 수익률 |  |   |
| `result_list[].m02_prft_rt` | 2월 수익률 |  |   |
| `result_list[].m03_prft_rt` | 3월 수익률 |  |   |
| `result_list[].m04_prft_rt` | 4월 수익률 |  |   |
| `result_list[].m05_prft_rt` | 5월 수익률 |  |   |
| `result_list[].m06_prft_rt` | 6월 수익률 |  |   |
| `result_list[].m07_prft_rt` | 7월 수익률 |  |   |
| `result_list[].m08_prft_rt` | 8월 수익률 |  |   |
| `result_list[].m09_prft_rt` | 9월 수익률 |  |   |
| `result_list[].m10_prft_rt` | 10월 수익률 |  |   |
| `result_list[].m11_prft_rt` | 11월 수익률 |  |   |
| `result_list[].m12_prft_rt` | 12월 수익률 |  |   |

<a id="usa26412"></a>

## `usa26412` · `yearly_stock_change_by_etf_category()` — 미국주식 연도별 ETF 카테고리별 종목등락률

미국주식 연도별 ETF 카테고리별 종목등락률 (US Yearly Stock Change by ETF Category) · `POST /api/us/stkinfo`

```python
api.us.stock_info.yearly_stock_change_by_etf_category()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `etf_cat1` | ETF카테고리코드1 |  |  | stk_tp(종목구분) 2일 경우 ETF 대카테고리코드 (ETF이고 대분류일 경우 사용), usa10105 cate1 속성 참고 |
| `etf_cat2` | ETF카테고리코드2 |  |  | stk_tp(종목구분) 2일 경우 ETF 중카테고리코드 (ETF이고 중분류일 경우 사용), usa10105 cate2 속성 참고 |
| `srch_yr` | 조회연도 |  |  | YYYY |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].stex_tp` | 거래소구분 |  | NA: AMEX, ND: NASDAQ, NY: NYSE |
| `result_list[].stk_cd` | 종목코드 |  |   |
| `result_list[].stk_nm` | 종목명 |  |   |
| `result_list[].stk_enm` | 종목영문명 |  |   |
| `result_list[].m01_prft_rt` | 1월 수익률 |  |   |
| `result_list[].m02_prft_rt` | 2월 수익률 |  |   |
| `result_list[].m03_prft_rt` | 3월 수익률 |  |   |
| `result_list[].m04_prft_rt` | 4월 수익률 |  |   |
| `result_list[].m05_prft_rt` | 5월 수익률 |  |   |
| `result_list[].m06_prft_rt` | 6월 수익률 |  |   |
| `result_list[].m07_prft_rt` | 7월 수익률 |  |   |
| `result_list[].m08_prft_rt` | 8월 수익률 |  |   |
| `result_list[].m09_prft_rt` | 9월 수익률 |  |   |
| `result_list[].m10_prft_rt` | 10월 수익률 |  |   |
| `result_list[].m11_prft_rt` | 11월 수익률 |  |   |
| `result_list[].m12_prft_rt` | 12월 수익률 |  |   |

<a id="usa26413"></a>

## `usa26413` · `yearly_change_by_sector()` — 미국주식 연도별 등락률(업종)

미국주식 연도별 등락률(업종) (US Yearly Change Rate (Sector)) · `POST /api/us/stkinfo`

```python
api.us.stock_info.yearly_change_by_sector()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `inds_cd` | 업종코드 |  |  | 000:전체, usa10101 참고 |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].dt` | 연도 |  | 0:평균, YYYY:년도 |
| `result_list[].m01_prft_rt` | 1월 수익률 |  |   |
| `result_list[].m02_prft_rt` | 2월 수익률 |  |   |
| `result_list[].m03_prft_rt` | 3월 수익률 |  |   |
| `result_list[].m04_prft_rt` | 4월 수익률 |  |   |
| `result_list[].m05_prft_rt` | 5월 수익률 |  |   |
| `result_list[].m06_prft_rt` | 6월 수익률 |  |   |
| `result_list[].m07_prft_rt` | 7월 수익률 |  |   |
| `result_list[].m08_prft_rt` | 8월 수익률 |  |   |
| `result_list[].m09_prft_rt` | 9월 수익률 |  |   |
| `result_list[].m10_prft_rt` | 10월 수익률 |  |   |
| `result_list[].m11_prft_rt` | 11월 수익률 |  |   |
| `result_list[].m12_prft_rt` | 12월 수익률 |  |   |

<a id="usa26414"></a>

## `usa26414` · `yearly_change_by_etf()` — 미국주식 연도별 등락률(ETF)

미국주식 연도별 등락률(ETF) (US Yearly Change Rate (ETF)) · `POST /api/us/stkinfo`

```python
api.us.stock_info.yearly_change_by_etf()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `etf_cat1` | ETF카테고리코드1 |  |  | ETF 대카테고리코드 (ETF이고 대분류일 경우 사용), usa10105 cate1 속성 참고 |
| `etf_cat2` | ETF카테고리코드2 |  |  | ETF 중카테고리코드 (ETF이고 중분류일 경우 사용), usa10105 cate2 속성 참고 |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `result_list` (list) | 결과리스트 |  |   |
| `result_list[].dt` | 연도 |  | 0:평균, YYYY:년도 |
| `result_list[].m01_prft_rt` | 1월 수익률 |  |   |
| `result_list[].m02_prft_rt` | 2월 수익률 |  |   |
| `result_list[].m03_prft_rt` | 3월 수익률 |  |   |
| `result_list[].m04_prft_rt` | 4월 수익률 |  |   |
| `result_list[].m05_prft_rt` | 5월 수익률 |  |   |
| `result_list[].m06_prft_rt` | 6월 수익률 |  |   |
| `result_list[].m07_prft_rt` | 7월 수익률 |  |   |
| `result_list[].m08_prft_rt` | 8월 수익률 |  |   |
| `result_list[].m09_prft_rt` | 9월 수익률 |  |   |
| `result_list[].m10_prft_rt` | 10월 수익률 |  |   |
| `result_list[].m11_prft_rt` | 11월 수익률 |  |   |
| `result_list[].m12_prft_rt` | 12월 수익률 |  |   |
