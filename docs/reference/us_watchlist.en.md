---
seo_title: "Kiwoom REST API US Watchlist TR fields — api.us.watchlist"
description: "Fields of 2 Kiwoom REST API US Watchlist TRs (usa20200, usa20201): field ID, English/Korean name, required, length, description and a Python call."
---

<!-- Generated file — do not edit by hand. `python scripts/gen_docs.py` rebuilds it from the TR catalog (kiwoom_client.spec) and scripts/reference_en/*.json. -->

# `api.us.watchlist` — US Watchlist

Request and response fields come from the TR catalog built from Kiwoom's official REST API spec ([source and license](https://github.com/younghwan91/kiwoom-client/blob/main/src/kiwoom_client/spec/SOURCE.md), Apache-2.0): field ID, Korean name, required, length and description. The **Name** column and the English descriptions are this project's own translation; a description still shown in Korean has no translation yet. When a meaning is unclear, the [Kiwoom REST API portal](https://openapi.kiwoom.com) is the reference (common coded values: `kiwoom_client.codes`). Pass every value as a string.

The common headers (`api-id`, `cont-yn`, `next-key`, `authorization`) are filled in by the library — for continuation use the method's `cont_yn` / `next_key` arguments or `request_all()`.

> US stocks (`api.us.*`) are **not yet verified against the live server**. The MCP server does not expose US-stock endpoints as tools.

| api_id | Method | Name | Korean name |
|---|---|---|---|
| [`usa20200`](#usa20200) | `group_list()` | US Watchlist Group List | 미국주식 관심종목 그룹 리스트 조회 |
| [`usa20201`](#usa20201) | `group_detail()` | US Watchlist Group Detail | 미국주식 관심종목 그룹 상세 조회 |

<a id="usa20200"></a>

## `usa20200` · `group_list()` — US Watchlist Group List

미국주식 관심종목 그룹 리스트 조회 · `POST /api/us/watchlist`

```python
api.us.watchlist.group_list()
```

**Request**

No request fields.

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `rtcd` | Processing result | 처리결과 | 1 | S: success F: failure |
| `nofi` (list) | Group count | 그룹갯수 |  |   |
| `nofi[].gcod` | Group code | 그룹코드 | 3 |   |
| `nofi[].name` | Name | 그룹명 | 20 |   |

<a id="usa20201"></a>

## `usa20201` · `group_detail()` — US Watchlist Group Detail

미국주식 관심종목 그룹 상세 조회 · `POST /api/us/watchlist`

```python
api.us.watchlist.group_detail()
```

**Request**

| Field | Name | Korean name | Required | Length | Description |
|---|---|---|:---:|---:|---|
| `arn_grp_id` | Group SEQ | 그룹SEQ |  | 3 | Enter the gcod value from the usa20200 response |

**Response**

| Field | Name | Korean name | Length | Description |
|---|---|---|---:|---|
| `rtcd` | Processing result | 처리 결과 | 1 | S: success F: failure |
| `nofj` (list) | Stock count | 종목 갯수 |  |   |
| `nofj[].cod2` | Stock code | 종목코드 | 18 |   |
| `nofj[].bgb` | Bookmark type | 북마크 구분 | 1 |   |
| `nofj[].bgb_clr` | Bookmark color | 북마크 컬러 | 9 |   |
| `nofj[].stex_tp` | Exchange type | 거래소구분 | 2 | ND:NASDAQ,NY:NYSE,NA:AMEX |
