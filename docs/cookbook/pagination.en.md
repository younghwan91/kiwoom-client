# Paging through a continuation query

A TR whose results do not fit in one response marks that there is a next page — a continuation query (연속조회).
Kiwoom sends the marker in the **response headers** (`cont-yn`, `next-key`), and kiwoom-client copies those values into
the response dict under the keys `"cont-yn"` · `"next-key"`.

- If `resp["cont-yn"] == "Y"`, there is another page.
- Send the next request with the same fields plus `cont_yn="Y", next_key=resp["next-key"]`.
- Since you call the same TR back to back, the default rate limiter (1 request per second per TR, burst 2) paces the
  calls.

## Looping yourself — stop at the date you want

This example fetches daily bars back to `2020-01-01`.

```python
from kiwoom_client import KiwoomAPI, extract_records

api = KiwoomAPI.from_env(is_mock=True)

fields = {"stk_cd": "005930", "base_dt": "20260326", "upd_stkpc_tp": "1"}
rows: list[dict] = []
cont_yn, next_key = "N", ""
while True:
    resp = api.chart.stock_daily_chart(cont_yn=cont_yn, next_key=next_key, **fields)
    _, page = extract_records(resp)  # (list key, records)
    rows += page
    if not page or min(r["dt"] for r in page) <= "20200101":
        break  # reached the date we wanted
    if resp.get("cont-yn") != "Y" or not resp.get("next-key"):
        break  # nothing more
    cont_yn, next_key = "Y", resp["next-key"]

rows = [r for r in rows if r["dt"] >= "20200101"]
print(len(rows), "days")
```

## `api.paginate_rows()` — by method, one row at a time

No URL, api_id or list key needed. Pass the endpoint method **without calling it**, and it follows the continuation page
by page and hands the rows over one at a time. The list key (`stk_dt_pole_chart_qry` for `ka10081`) comes from the TR
catalog. Take only what you need and `break`: the next page is never requested. The "stop at the date you want" loop
above shrinks to this:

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
        break  # reached the date we wanted; the next page is not fetched
    rows.append(row)

df = to_ohlcv(rows)  # to_dataframe(rows) works the same
```

- Pass the request fields as keywords, as you would to the method. The iterator sets `cont_yn` and `next_key` for every
  page itself; passing them is a `TypeError`.
- Each page calls the method as is, so the rate limiter, retries, token refresh and `validate_params` behave exactly as
  in a direct call.
- If pages are left at `max_pages` (default 100), it logs a warning on the `kiwoom_client` logger like `request_all()`;
  with `strict=True` it raises `KiwoomError`.
- US-stock methods (`api.us.chart.daily_chart` → `result_list`) and `TypedKiwoomAPI` work the same way.
- For a TR with no list field, or several, the call raises `ValueError` right away (naming the fields when there are
  several); pick one with `data_key="..."`. `data_key=` also overrides the catalog when you want another key.
- `to_ohlcv()` and `to_dataframe()` take the iterator as is — `to_ohlcv(api.paginate_rows(...))`.

For whole pages (response dicts) use `api.paginate()`. Each page is the response as returned, with `"cont-yn"` and
`"next-key"` in it.

```python
from kiwoom_client import KiwoomAPI, to_dataframe

api = KiwoomAPI.from_env(is_mock=True)

pages = []
for page in api.paginate(api.chart.stock_daily_chart, stk_cd="005930", base_dt="20260326",
                         upd_stkpc_tp="1", max_pages=10):
    pages.append(page)
    print(len(page.get("stk_dt_pole_chart_qry", [])), page["cont-yn"])

df = to_dataframe(pages)  # joins the pages' lists into one table
```

## `request_all()` — all pages in one call

If the stopping condition is "until the end", `api.request_all()` does the same job. Give it the list key (`data_key`)
and it returns a single list, the lists from every page joined together. A page without the list key (an empty last
page, say) adds nothing. As a safeguard it stops at `max_pages` (default 100); if pages were left, it logs a warning on
the `kiwoom_client` logger, and with `strict=True` it raises `KiwoomError` instead. Like the endpoint methods, it goes
through the `validate_params` check.

```python
from kiwoom_client import KiwoomAPI, to_dataframe

api = KiwoomAPI.from_env(is_mock=True)

rows = api.request_all(
    "/api/dostk/chart",           # URL — the module URL in the endpoint reference
    "ka10081",                    # api_id
    {"stk_cd": "005930", "base_dt": "20260326", "upd_stkpc_tp": "1"},
    data_key="stk_dt_pole_chart_qry",  # the list key in the response (official spec)
    max_pages=20,
)
df = to_dataframe(rows)
```

Without `data_key` you get a list of the per-page response dicts. If you do not know the list key, look for the field
with `type == "list"` in `kiwoom_client.spec.get("ka10081").response`, or fetch once and check
`extract_records(resp)[0]`.

## asyncio

The same works with `AsyncKiwoomAPI` — put `await` in front of `request_all()`, and iterate `paginate()` /
`paginate_rows()` with `async for` (they are not awaited themselves).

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
