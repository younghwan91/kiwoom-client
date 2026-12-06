---
seo_title: "키움 REST API 외국인·기관 순매수 일별 조회 (파이썬)"
description: "키움증권 REST API ka10059 로 한 종목의 일자별 외국인·기관·개인 순매수를 pandas DataFrame 으로 만들고, 연속 순매수 일수와 최근 5일 합계를 구하는 파이썬 예제(모의투자)."
---

# 외국인·기관 일자별 순매수

"이 종목을 외국인·기관이 며칠째 사고 있나"를 표로 봅니다. `ka10059` 종목별투자자기관별요청 →
`api.stock_info.investor_institution_by_stock()`. 필드는 [종목정보 레퍼런스](../reference/stock_info.md#ka10059).

```python
from kiwoom_client import KiwoomAPI, to_dataframe

api = KiwoomAPI.from_env(is_mock=True)  # KIWOOM_APP_KEY / KIWOOM_APP_SECRET 환경변수

resp = api.stock_info.investor_institution_by_stock(
    dt="20260326",     # 일자 YYYYMMDD — 이 날부터 과거 방향으로 온다
    stk_cd="005930",   # 종목코드 (삼성전자)
    amt_qty_tp="1",    # 1 금액, 2 수량
    trde_tp="0",       # 0 순매수, 1 매수, 2 매도
    unit_tp="1000",    # 수량일 때 단위: 1000 천주, 1 단주
)

df = to_dataframe(resp)  # 리스트(stk_invsr_orgn)를 찾아 숫자로 바꾼다
df = df.rename(columns={
    "dt": "date", "cur_prc": "close",
    "frgnr_invsr": "foreign", "orgn": "institution", "ind_invsr": "individual",
    "penfnd_etc": "pension",
})
flow = df[["date", "close", "foreign", "institution", "individual", "pension"]]
flow = flow.sort_values("date").set_index("date")
flow["close"] = flow["close"].abs()  # 현재가 앞의 부호는 '전일 대비 방향'이다
print(flow.tail(10))
```

순매수 값의 부호는 그대로 뜻이 있습니다. `+` 는 순매수, `-` 는 순매도입니다.

## 며칠째 사고 있나, 최근 5일 합계

```python
def buying_streak(series):
    """가장 최근 날부터 거꾸로 세어 순매수(> 0)가 이어진 날 수."""
    newest_first = series.iloc[::-1]
    return int((newest_first > 0).cumprod().sum())

print("외국인 연속 순매수:", buying_streak(flow["foreign"]), "일")
print("기관 연속 순매수:", buying_streak(flow["institution"]), "일")
print(flow[["foreign", "institution", "individual"]].tail(5).sum())  # 최근 5일 합계
```

- **단위**: `amt_qty_tp="1"`(금액)이면 투자자별 값은 **백만원**입니다. `amt_qty_tp="2"`(수량)이면 주식 수이고,
  `unit_tp` 로 천주(`"1000"`)·단주(`"1"`)를 고릅니다.
- 기관계(`orgn`)를 나눈 값도 같이 옵니다: 금융투자 `fnnc_invt`, 보험 `insrnc`, 투신 `invtrt`, 은행 `bank`,
  연기금등 `penfnd_etc`, 사모펀드 `samo_fund`, 기타법인 `etc_corp` 등.
- 한 번에 오는 날 수는 키움이 정합니다. 더 과거까지 받으려면 [연속조회](pagination.md).
- `to_dataframe()` 은 pandas 가 필요합니다: `pip install 'kiwoom-client[pandas]'`.
- Claude 같은 AI 에이전트에서는 MCP 도구 `investor_flow` 가 같은 표와 기간 합계를 한 번에 돌려줍니다
  ([MCP 서버](../mcp.md)).

키 없이 먼저 해 보려면 `KiwoomAPI.from_env(is_mock=True)` 대신 `KiwoomAPI.demo()` 를 쓰세요(가상 데이터, 0.6.0부터).
