---
seo_title: "Kiwoom REST API minute bars, resampled to 5-minute bars (Python)"
description: "Fetch 1-minute bars with the Kiwoom Securities REST API (ka10080), turn them into a pandas DataFrame and resample them into 5- or 15-minute bars. Mock trading."
---

# Minute bars, resampled to 5-minute bars

`ka10080` stock minute chart (주식분봉차트조회요청) → `api.chart.stock_minute_chart()`. Fields are in the
[chart reference](../reference/chart.md#ka10080).

```python
from kiwoom_client import KiwoomAPI, to_ohlcv

api = KiwoomAPI.from_env(is_mock=True)  # KIWOOM_APP_KEY / KIWOOM_APP_SECRET environment variables

resp = api.chart.stock_minute_chart(
    stk_cd="005930",   # stock code (Samsung Electronics)
    tic_scope="1",     # bar length in minutes: 1, 3, 5, 10, 15, 30, 45, 60
    upd_stkpc_tp="1",  # adjusted prices (0 or 1)
)

bars = to_ohlcv(resp)  # open·high·low·close·volume, datetime index, oldest first
print(bars.tail())
```

`to_ohlcv()` turns the trade time (`cntr_tm`) into a `DatetimeIndex` and drops the sign in front of prices (it marks the
direction versus the previous close). Kiwoom sends the newest bar first; the result is sorted oldest first.

## 1-minute bars into 5-minute bars

```python
five = bars.resample("5min").agg({
    "open": "first",   # first open in the window
    "high": "max",
    "low": "min",
    "close": "last",   # last close in the window
    "volume": "sum",
}).dropna(subset=["open"])  # drop windows with no trades (after the close, overnight)
print(five.tail())
```

- If 5-minute bars are all you need, ask for them directly with `tic_scope="5"` instead. `resample` is for lengths Kiwoom
  does not offer (2 or 20 minutes) or for building several lengths from one 1-minute download.
- `resample("5min")` labels each window by its **start** (the 09:00 row covers 09:00–09:04). To line up with Kiwoom's own
  5-minute bars, compare with a `tic_scope="5"` response and set `label=` and `closed=` to match.
- 15-minute bars are `"15min"`, hourly bars `"60min"`.
- `to_ohlcv()` needs pandas: `pip install 'kiwoom-client[pandas]'`.
- Kiwoom decides how many bars come back per call. For older bars, page through with [pagination](pagination.md) and pass
  the combined list straight to `to_ohlcv()`. To start from a given day, add `base_dt="YYYYMMDD"`.

To try it before you have a key, use `KiwoomAPI.demo()` instead of `KiwoomAPI.from_env(is_mock=True)` (synthetic prices,
from 0.6.0).
