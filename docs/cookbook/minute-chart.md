---
seo_title: "키움 REST API 분봉 받기 · 5분봉으로 묶기 (파이썬)"
description: "키움증권 REST API ka10080 으로 1분봉을 받아 pandas DataFrame 으로 만들고, resample 로 5분봉·15분봉을 만드는 파이썬 예제(모의투자)."
---

# 분봉을 받아 5분봉으로 묶기

`ka10080` 주식분봉차트조회요청 → `api.chart.stock_minute_chart()`. 필드는 [차트 레퍼런스](../reference/chart.md#ka10080).

```python
from kiwoom_client import KiwoomAPI, to_ohlcv

api = KiwoomAPI.from_env(is_mock=True)  # KIWOOM_APP_KEY / KIWOOM_APP_SECRET 환경변수

resp = api.chart.stock_minute_chart(
    stk_cd="005930",   # 종목코드 (삼성전자)
    tic_scope="1",     # 몇 분봉인지: 1, 3, 5, 10, 15, 30, 45, 60
    upd_stkpc_tp="1",  # 수정주가 적용 (0 또는 1)
)

bars = to_ohlcv(resp)  # open·high·low·close·volume, 시각(datetime) 인덱스, 오래된 순
print(bars.tail())
```

`to_ohlcv()` 는 체결시간(`cntr_tm`)을 `DatetimeIndex` 로 바꾸고, 가격 앞의 부호(전일 대비 방향)를 떼어 숫자로 만듭니다.
키움은 최근 것부터 보내지만 결과는 오래된 순으로 정렬됩니다.

## 1분봉을 5분봉으로

```python
five = bars.resample("5min").agg({
    "open": "first",   # 구간의 첫 시가
    "high": "max",
    "low": "min",
    "close": "last",   # 구간의 마지막 종가
    "volume": "sum",
}).dropna(subset=["open"])  # 거래가 없던 구간(장 마감 뒤·밤사이)은 버린다
print(five.tail())
```

- 5분봉 하나만 필요하면 묶지 말고 `tic_scope="5"` 로 바로 받으세요. `resample` 은 키움에 없는 간격(2분·20분 등)이
  필요하거나, 1분봉 한 번으로 여러 간격을 만들 때 씁니다.
- `resample("5min")` 은 구간을 **시작 시각**으로 이름 붙입니다(09:00 행 = 09:00~09:04). 키움이 주는 5분봉과 시각을
  맞춰야 하면 `tic_scope="5"` 결과와 비교해 보고 `label=`·`closed=` 를 정하세요.
- 15분봉은 `"15min"`, 1시간봉은 `"60min"` 입니다.
- `to_ohlcv()` 는 pandas 가 필요합니다: `pip install 'kiwoom-client[pandas]'`.
- 한 번에 오는 개수는 키움이 정합니다. 더 과거 분봉까지 받으려면 [연속조회](pagination.md)로 이어 받은 목록을
  그대로 `to_ohlcv()` 에 넘기면 됩니다. 특정 날짜부터 받으려면 `base_dt="YYYYMMDD"` 를 더합니다.

키 없이 먼저 해 보려면 `KiwoomAPI.from_env(is_mock=True)` 대신 `KiwoomAPI.demo()` 를 쓰세요(가상 시세, 0.6.0부터).
