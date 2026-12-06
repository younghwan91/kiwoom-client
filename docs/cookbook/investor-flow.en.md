---
seo_title: "Kiwoom REST API daily foreign and institutional net buying (Python)"
description: "Get one stock's daily net buying by foreigners, institutions and individuals with the Kiwoom Securities REST API (ka10059) as a pandas DataFrame, then count buying streaks and five-day totals. Mock trading."
---

# Daily foreign and institutional net buying

"How many days in a row have foreigners been buying this stock?" as a table. `ka10059` investor/institution by stock
(종목별투자자기관별요청) → `api.stock_info.investor_institution_by_stock()`. Fields are in the
[stock info reference](../reference/stock_info.md#ka10059).

```python
from kiwoom_client import KiwoomAPI, to_dataframe

api = KiwoomAPI.from_env(is_mock=True)  # KIWOOM_APP_KEY / KIWOOM_APP_SECRET environment variables

resp = api.stock_info.investor_institution_by_stock(
    dt="20260326",     # date YYYYMMDD — rows go back in time from this day
    stk_cd="005930",   # stock code (Samsung Electronics)
    amt_qty_tp="1",    # 1 amount, 2 quantity
    trde_tp="0",       # 0 net buying, 1 buying, 2 selling
    unit_tp="1000",    # quantity unit: 1000 thousands of shares, 1 single shares
)

df = to_dataframe(resp)  # finds the list (stk_invsr_orgn) and turns strings into numbers
df = df.rename(columns={
    "dt": "date", "cur_prc": "close",
    "frgnr_invsr": "foreign", "orgn": "institution", "ind_invsr": "individual",
    "penfnd_etc": "pension",
})
flow = df[["date", "close", "foreign", "institution", "individual", "pension"]]
flow = flow.sort_values("date").set_index("date")
flow["close"] = flow["close"].abs()  # the sign on the price is the direction versus the previous close
print(flow.tail(10))
```

The sign on the net figures means what it says: `+` is net buying, `-` is net selling.

## Buying streaks and five-day totals

```python
def buying_streak(series):
    """Days of net buying (> 0) in a row, counted back from the latest day."""
    newest_first = series.iloc[::-1]
    return int((newest_first > 0).cumprod().sum())

print("Foreign buying streak:", buying_streak(flow["foreign"]), "days")
print("Institutional buying streak:", buying_streak(flow["institution"]), "days")
print(flow[["foreign", "institution", "individual"]].tail(5).sum())  # last five days
```

- **Units**: with `amt_qty_tp="1"` (amount) the investor figures are in **millions of won**. With `amt_qty_tp="2"`
  (quantity) they are share counts, and `unit_tp` picks thousands (`"1000"`) or single shares (`"1"`).
- The breakdown of institutions (`orgn`) comes too: financial investment `fnnc_invt`, insurance `insrnc`, investment
  trusts `invtrt`, banks `bank`, pension funds `penfnd_etc`, private funds `samo_fund`, other corporations `etc_corp`
  and more.
- Kiwoom decides how many days come back per call. To go further back, use [pagination](pagination.md).
- `to_dataframe()` needs pandas: `pip install 'kiwoom-client[pandas]'`.
- In an AI agent such as Claude, the MCP tool `investor_flow` returns the same table with period totals in one call
  ([MCP server](../mcp.md)).

To try it before you have a key, use `KiwoomAPI.demo()` instead of `KiwoomAPI.from_env(is_mock=True)` (synthetic data,
from 0.6.0).
