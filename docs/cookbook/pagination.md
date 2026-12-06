# 연속조회를 끝까지

한 번에 다 안 오는 TR 은 응답에 다음 페이지 표시가 붙습니다. 키움은 이것을 **응답 헤더**(`cont-yn`, `next-key`)로
주고, kiwoom-client 는 그 값을 응답 dict 에 `"cont-yn"`·`"next-key"` 키로 옮겨 넣습니다.

- `resp["cont-yn"] == "Y"` 이면 다음 페이지가 있습니다.
- 다음 요청은 같은 필드에 `cont_yn="Y", next_key=resp["next-key"]` 를 더해 보냅니다.
- 같은 TR 을 연달아 부르므로 기본 Rate Limiter(TR당 초당 1건, 버스트 2)에 맞춰 천천히 갑니다.

## 직접 돌기 — 원하는 날짜에서 멈추기

일봉을 `2020-01-01` 까지 거슬러 받는 예입니다.

```python
from kiwoom_client import KiwoomAPI, extract_records

api = KiwoomAPI.from_env(is_mock=True)

fields = {"stk_cd": "005930", "base_dt": "20260326", "upd_stkpc_tp": "1"}
rows: list[dict] = []
cont_yn, next_key = "N", ""
while True:
    resp = api.chart.stock_daily_chart(cont_yn=cont_yn, next_key=next_key, **fields)
    _, page = extract_records(resp)  # (리스트 키, 레코드 목록)
    rows += page
    if not page or min(r["dt"] for r in page) <= "20200101":
        break  # 원하는 날짜까지 왔다
    if resp.get("cont-yn") != "Y" or not resp.get("next-key"):
        break  # 더 없다
    cont_yn, next_key = "Y", resp["next-key"]

rows = [r for r in rows if r["dt"] >= "20200101"]
print(len(rows), "일")
```

## `api.paginate_rows()` — 메서드로, 한 줄씩

URL·api_id·리스트 키를 몰라도 됩니다. 엔드포인트 메서드를 **부르지 않고** 넘기면, 연속조회를 한 쪽씩 따라가며
행을 하나씩 내줍니다. 리스트 키(`ka10081` 이면 `stk_dt_pole_chart_qry`)는 TR 카탈로그에서 찾습니다.
필요한 만큼만 받고 `break` 하면 다음 쪽은 요청하지 않습니다. 위의 "원하는 날짜에서 멈추기" 가 이렇게 줄어듭니다.

```python
from kiwoom_client import KiwoomAPI, to_ohlcv

api = KiwoomAPI.from_env(is_mock=True)

rows = []
for row in api.paginate_rows(
    api.chart.stock_daily_chart,
    stk_cd="005930", base_dt="20260326", upd_stkpc_tp="1",
    max_pages=50,
):
    if row["dt"] < "20200101":
        break  # 원하는 날짜까지 왔다 — 다음 쪽은 받지 않는다
    rows.append(row)

df = to_ohlcv(rows)  # to_dataframe(rows) 도 같다
```

- 요청 필드는 메서드에 넘기듯 키워드로 줍니다. `cont_yn`·`next_key` 는 이터레이터가 쪽마다 넣으므로 넘기면 `TypeError` 입니다.
- 쪽마다 메서드를 그대로 부르므로 Rate Limiter·재시도·토큰 갱신·`validate_params` 가 직접 부를 때와 같습니다.
- `max_pages`(기본 100)에서 남은 쪽이 있으면 `request_all()` 처럼 `kiwoom_client` 로거에 경고를 남기고, `strict=True` 면 `KiwoomError` 를 냅니다.
- 미국주식 메서드(`api.us.chart.daily_chart` → `result_list`)와 `TypedKiwoomAPI` 에서도 같습니다.
- 리스트 필드가 없거나 여러 개인 TR 은 부르는 순간 `ValueError` 가 납니다(여러 개면 이름을 알려 줍니다). 그때는
  `data_key="..."` 로 직접 고릅니다. 카탈로그와 다른 키를 쓰고 싶을 때도 `data_key=` 가 이깁니다.
- `to_ohlcv()`·`to_dataframe()` 은 이터레이터를 그대로 받아도 됩니다 — `to_ohlcv(api.paginate_rows(...))`.

쪽 단위(응답 dict)가 필요하면 `api.paginate()` 를 씁니다. 각 쪽은 `"cont-yn"`·`"next-key"` 가 들어 있는 응답 그대로입니다.

```python
from kiwoom_client import KiwoomAPI, to_dataframe

api = KiwoomAPI.from_env(is_mock=True)

pages = []
for page in api.paginate(api.chart.stock_daily_chart, stk_cd="005930", base_dt="20260326",
                         upd_stkpc_tp="1", max_pages=10):
    pages.append(page)
    print(len(page.get("stk_dt_pole_chart_qry", [])), page["cont-yn"])

df = to_dataframe(pages)  # 쪽들의 리스트를 이어 붙여 표 하나로
```

## `request_all()` — 끝까지 한 번에

멈출 조건이 "끝까지" 면 `api.request_all()` 이 같은 일을 합니다. 리스트 키(`data_key`)를 주면
페이지마다 그 리스트를 이어 붙인 하나의 리스트를 돌려줍니다. 리스트 키가 없는 쪽(빈 마지막 쪽 등)은 아무것도 더하지 않습니다.
안전장치로 `max_pages`(기본 100)에서 멈추는데, 그때 남은 쪽이 있으면 `kiwoom_client` 로거에 경고를 남깁니다.
`strict=True` 를 주면 경고 대신 `KiwoomError` 를 냅니다. 모듈 메서드처럼 `validate_params` 검사도 거칩니다.

```python
from kiwoom_client import KiwoomAPI, to_dataframe

api = KiwoomAPI.from_env(is_mock=True)

rows = api.request_all(
    "/api/dostk/chart",           # URL — 엔드포인트 표의 모듈 URL
    "ka10081",                    # api_id
    {"stk_cd": "005930", "base_dt": "20260326", "upd_stkpc_tp": "1"},
    data_key="stk_dt_pole_chart_qry",  # 응답의 리스트 키 (공식 스펙)
    max_pages=20,
)
df = to_dataframe(rows)
```

`data_key` 를 빼면 페이지 응답 dict 들의 리스트가 옵니다. 리스트 키를 모를 때는
`kiwoom_client.spec.get("ka10081").response` 에서 `type == "list"` 인 필드를 찾거나, 한 번 받아 보고
`extract_records(resp)[0]` 으로 확인하세요.

## asyncio

`AsyncKiwoomAPI` 에서도 같습니다 — `request_all()` 은 앞에 `await` 를 붙이고, `paginate()`·`paginate_rows()` 는
`async for` 로 돕니다(그 자체는 `await` 하지 않습니다).

```python
import asyncio

from kiwoom_client import AsyncKiwoomAPI


async def main():
    async with AsyncKiwoomAPI.from_env(is_mock=True) as api:
        rows = await api.request_all(
            "/api/dostk/chart", "ka10081",
            {"stk_cd": "005930", "base_dt": "20260326", "upd_stkpc_tp": "1"},
            data_key="stk_dt_pole_chart_qry",
        )
        print(len(rows))

        async for row in api.paginate_rows(
            api.chart.stock_daily_chart,
            stk_cd="005930", base_dt="20260326", upd_stkpc_tp="1", max_pages=5,
        ):
            print(row["dt"], row["cur_prc"])


asyncio.run(main())
```
