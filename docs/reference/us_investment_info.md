---
seo_title: "키움 REST API 미국주식 투자정보 TR 요청·응답 필드 — api.us.investment_info"
description: "키움증권 REST API 미국주식 투자정보 TR 1개(usa24300)의 요청·응답 필드 ID·한글명·필수·길이와 kiwoom-client 파이썬 호출 예."
---

<!-- 자동 생성 파일 — 손으로 고치지 마세요. `python scripts/gen_docs.py` 가 TR 카탈로그(kiwoom_client.spec)로 다시 만듭니다. -->

# `api.us.investment_info` — 미국주식 투자정보 (US Investment info)

요청·응답 필드는 키움 공식 REST API 명세에서 만든 TR 카탈로그([출처·라이선스](https://github.com/younghwan91/kiwoom-client/blob/main/src/kiwoom_client/spec/SOURCE.md))에서 옮긴 필드 ID·한글명·필수·길이입니다. 필드 설명·코드값은 싣지 않으니 [키움 REST API 포털](https://openapi.kiwoom.com) 문서를 보세요(자주 쓰는 코드값은 `kiwoom_client.codes`). 값은 모두 문자열로 넘깁니다.

공통 헤더(`api-id`·`cont-yn`·`next-key`·`authorization`)는 라이브러리가 채웁니다 — 연속조회는 메서드의 `cont_yn`·`next_key` 인자나 `request_all()` 을 쓰세요.

> 미국주식(`api.us.*`)은 **실서버 미검증**입니다 (not yet verified against the live server). MCP 서버는 미국주식 엔드포인트를 도구로 내놓지 않습니다.

| api_id | 메서드 | 이름 |
|---|---|---|
| [`usa24300`](#usa24300) | `research()` | 미국주식 리서치(미국주식/ETF) |

<a id="usa24300"></a>

## `usa24300` · `research()` — 미국주식 리서치(미국주식/ETF)

미국주식 리서치(미국주식/ETF) (US Stock/ETF Research) · `POST /api/us/invtinfo`

```python
api.us.investment_info.research()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 |
|---|---|:---:|---:|
| `qry_tp` | 주식/ETF 구분 |  |  |

**응답**

| 필드 | 한글명 | 길이 |
|---|---|---:|
| `result_list` (list) | 결과리스트 |  |
| `result_list[].stex_tp` | 거래소구분 |  |
| `result_list[].stk_cd` | 종목코드 |  |
| `result_list[].stk_nm` | 종목명 |  |
| `result_list[].stk_enm` | 종목영문명 |  |
| `result_list[].cur_prc` | 현재가 |  |
| `result_list[].pred_pre_sig` | 전일대비기호 |  |
| `result_list[].pred_pre` | 전일대비 |  |
| `result_list[].flu_rt` | 등락률 |  |
| `result_list[].acc_trde_qty` | 누적거래량 |  |
