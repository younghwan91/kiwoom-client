---
seo_title: "키움 REST API 미국주식 관심종목 TR 요청·응답 필드 — api.us.watchlist"
description: "키움증권 REST API 미국주식 관심종목 TR 2개(usa20200·usa20201)의 요청·응답 필드 ID·한글명·필수·길이·설명과 kiwoom-client 파이썬 호출 예."
---

<!-- 자동 생성 파일 — 손으로 고치지 마세요. `python scripts/gen_docs.py` 가 TR 카탈로그(kiwoom_client.spec)로 다시 만듭니다. -->

# `api.us.watchlist` — 미국주식 관심종목 (US Watchlist)

요청·응답 필드는 키움 공식 REST API 명세에서 만든 TR 카탈로그([출처·라이선스](https://github.com/younghwan91/kiwoom-client/blob/main/src/kiwoom_client/spec/SOURCE.md), Apache-2.0)에서 옮긴 필드 ID·한글명·필수·길이·설명입니다. 뜻이 애매하면 [키움 REST API 포털](https://openapi.kiwoom.com)이 기준입니다(자주 쓰는 코드값은 `kiwoom_client.codes`). 값은 모두 문자열로 넘깁니다.

공통 헤더(`api-id`·`cont-yn`·`next-key`·`authorization`)는 라이브러리가 채웁니다 — 연속조회는 메서드의 `cont_yn`·`next_key` 인자나 `request_all()` 을 쓰세요.

> 미국주식(`api.us.*`)은 **실서버 미검증**입니다 (not yet verified against the live server). MCP 서버는 미국주식 엔드포인트를 도구로 내놓지 않습니다.

| api_id | 메서드 | 이름 |
|---|---|---|
| [`usa20200`](#usa20200) | `group_list()` | 미국주식 관심종목 그룹 리스트 조회 |
| [`usa20201`](#usa20201) | `group_detail()` | 미국주식 관심종목 그룹 상세 조회 |

<a id="usa20200"></a>

## `usa20200` · `group_list()` — 미국주식 관심종목 그룹 리스트 조회

미국주식 관심종목 그룹 리스트 조회 (US Watchlist Group List) · `POST /api/us/watchlist`

```python
api.us.watchlist.group_list()
```

**요청**

요청 필드 없음.

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `rtcd` | 처리결과 | 1 | S:성공 F:실패 |
| `nofi` (list) | 그룹갯수 |  |   |
| `nofi[].gcod` | 그룹코드 | 3 |   |
| `nofi[].name` | 그룹명 | 20 |   |

<a id="usa20201"></a>

## `usa20201` · `group_detail()` — 미국주식 관심종목 그룹 상세 조회

미국주식 관심종목 그룹 상세 조회 (US Watchlist Group Detail) · `POST /api/us/watchlist`

```python
api.us.watchlist.group_detail()
```

**요청**

| 필드 | 한글명 | 필수 | 길이 | 설명 |
|---|---|:---:|---:|---|
| `arn_grp_id` | 그룹SEQ |  | 3 | usa20200 응답 결과의 gcod값을 입력 |

**응답**

| 필드 | 한글명 | 길이 | 설명 |
|---|---|---:|---|
| `rtcd` | 처리 결과 | 1 | S:성공 F:실패 |
| `nofj` (list) | 종목 갯수 |  |   |
| `nofj[].cod2` | 종목코드 | 18 |   |
| `nofj[].bgb` | 북마크 구분 | 1 |   |
| `nofj[].bgb_clr` | 북마크 컬러 | 9 |   |
| `nofj[].stex_tp` | 거래소구분 | 2 | ND:NASDAQ,NY:NYSE,NA:AMEX |
