---
seo_title: "키움 REST API 편의 기능 — from_env·종목코드 찾기·호가 계산"
description: "kiwoom-client 편의 기능 — 환경변수로 시작하는 from_env(), 종목명↔종목코드, 공식 코드값 상수, 차트→OHLCV DataFrame, 호가 계산, 예외 타입, 조회 전용 CLI."
---

# 편의 기능 — 짧게, 실수 없이

엔드포인트 182개를 그대로 부르는 것 말고, 자주 하는 일을 줄이고 흔한 실수를 막는 도구들입니다.
전부 기존 동작은 그대로 두고 **더한** 것이라, 원래 쓰던 코드는 바꿀 필요가 없습니다.

## 환경변수로 시작하기 — `from_env()`

```python
from kiwoom_client import KiwoomAPI

api = KiwoomAPI.from_env(is_mock=True)   # KIWOOM_APP_KEY / KIWOOM_APP_SECRET
api = KiwoomAPI.from_env(".env", is_mock=True)  # .env 파일도 읽는다 (새 의존성 없음)
```

| 변수 | 뜻 |
|---|---|
| `KIWOOM_APP_KEY` | 앱키 (필수) |
| `KIWOOM_APP_SECRET` | 시크릿키 (필수) |
| `KIWOOM_IS_MOCK` | `true` 모의투자 / `false` 실전투자 |

- 환경변수 이름이 MCP 서버와 같습니다. MCP 서버는 `.env` 파일을 직접 읽지 않으니 클라이언트 설정의 `env` 나 `--profile` 로 넘깁니다.
- 우선순위: `is_mock=` 인자 > 프로세스 환경변수 > `.env` 파일.
- `KIWOOM_IS_MOCK` 은 `true/false`, `1/0`, `yes/no`, `on/off` 만 받습니다. `ture` 같은 오타는 실전투자로 넘어가지 않고 `ValueError` 입니다.
- **어디에도 없으면 실전투자 서버**(`is_mock=False`, 생성자·MCP 서버와 같은 기본값)에 붙고 `kiwoom_client` 로거에 경고를 남깁니다. 처음엔 `is_mock=True` 를 직접 넘기세요.
- 나머지 인자(`rate_limit`, `max_retries`, `timeout` ...)는 그대로 생성자로 넘어갑니다. `AsyncKiwoomAPI.from_env()` 도 같습니다.

## 종목명 ↔ 종목코드 — `find_stock()`

```python
api.find_stock("삼성")        # [{'code': '005930', 'name': '삼성전자', 'marketName': ...}, ...]
api.stock_code("SK하이닉스")   # '000660'
api.stock_list()              # 코스피 + 코스닥 전 종목
```

- 종목정보 리스트(**ka10099**)를 시장마다 전 페이지 한 번 받아 클라이언트에 캐시합니다. `refresh=True` 로 다시 받고, `cache_ttl=초` 로 자동 만료합니다.
- 순서: 정확한 코드 > 정확한 이름 > 이름 앞부분 > 코드 앞부분 > 이름 일부. 대소문자·공백은 무시합니다.
- `stock_code()` 는 이름이 정확히 한 종목과 같을 때만 코드를 주고, 아니면 후보를 담은 `LookupError` 입니다.
- 다른 시장: `markets=[StockListMarket.ETF]` (아래 코드값 참고).

## 코드값 상수 — `kiwoom_client.codes`

키움은 옵션을 짧은 문자열로 받고, 같은 필드 이름이 TR마다 다른 코드를 씁니다. 이름 붙은 상수를 쓰면 오타가 바로 드러납니다.
모두 `str` 이라 그대로 넘기면 원래 코드값이 전송됩니다.

```python
from kiwoom_client import Exchange, OrderType

api.order.buy_order(
    dmst_stex_tp=Exchange.KRX, stk_cd="005930", ord_qty="10",
    ord_uv="70000", trde_tp=OrderType.LIMIT,   # "0" 보통(지정가)
)
```

| 상수 | 필드 | 값 |
|---|---|---|
| `Exchange` | 주문 `dmst_stex_tp` | `KRX` · `NXT` · `SOR` |
| `OrderType` | 주문 `trde_tp` | `LIMIT`="0", `MARKET`="3", `STOP_LIMIT`="28" 등 18종 |
| `QueryExchange` | 조회 `stex_tp` | `KRX`="1", `NXT`="2", `ALL`="3"(통합) |
| `Market` | 순위·종목 TR `mrkt_tp` | `ALL`="000", `KOSPI`="001", `KOSDAQ`="101" |
| `StockListMarket` | ka10099 `mrkt_tp` | `KOSPI`="0", `KOSDAQ`="10", `ETF`="8" 등 16종 |
| `AdjustedPrice` | 차트 `upd_stkpc_tp` | `RAW`="0", `ADJUSTED`="1" |
| `PriceChangeSign` | 응답 `pred_pre_sig` | 1 상한가 · 2 상승 · 3 보합 · 4 하한가 · 5 하락 |

`exchange_stock_code("005930", Exchange.NXT)` 는 시세·차트 TR 이 받는 거래소별 코드 `"005930_NX"` 를 만듭니다(SOR 은 `_AL`).
값은 [키움 REST API 가이드](https://openapi.kiwoom.com/guide/apiguide)에서 TR별로 확인한 것만 넣었습니다.

## 차트 → OHLCV DataFrame — `to_ohlcv()`

```python
from kiwoom_client import to_ohlcv

resp = api.chart.stock_daily_chart(stk_cd="005930", base_dt="20260327", upd_stkpc_tp="1")
df = to_ohlcv(resp)   # open/high/low/close/volume, DatetimeIndex, 오래된 순
```

- 주식·업종·금현물의 틱·분·일·주·월·년봉을 모두 받습니다. `request_all()` 의 리스트도 됩니다.
- 분·틱봉 가격 앞의 `+`/`-` 는 등락 방향이지 음수가 아니라서 떼어 냅니다.
- 거래대금처럼 다른 필드도 필요하면 `keep=["trde_prica"]` (단위가 TR마다 다릅니다: 일봉 백만원, 주·월봉 원).
- 업종 지수 값은 키움이 보낸 그대로(소수점 제거된 값)입니다.
- pandas 가 필요합니다: `pip install 'kiwoom-client[pandas]'`. 원 필드 전부가 필요하면 기존 `to_dataframe()`.

## 호가 계산 — `add_ticks()` · `ticks_between()`

```python
from kiwoom_client import add_ticks, is_on_tick, round_up_to_tick, ticks_between

add_ticks(49_950, 2)           # Decimal('50100') — 5만원 경계에서 호가단위가 50 → 100
add_ticks(2_000, -1)           # Decimal('1999')  — 1995 가 아니다
ticks_between(49_900, 50_100)  # 3
round_up_to_tick(70_101)       # Decimal('70200') — round_to_tick() 의 올림판
is_on_tick(70_150)             # False
```

손절·익절가를 "N틱 아래/위" 로 잡을 때 구간 경계에서 틀리지 않게 합니다. 유효 호가가 아닌 값을 넣으면 `ValueError` 입니다.
기존 `tick_size()`·`round_to_tick()`·`ticks_in()` 결과는 바뀌지 않았습니다.

## 예외 — 무엇이 잘못됐는지 타입으로

```python
from kiwoom_client import KiwoomAPIError, KiwoomRateLimitError, KiwoomServerMismatchError

try:
    api.stock_info.basic_stock_info(stk_cd="005930")
except KiwoomServerMismatchError as e:   # 모의/실전 키 불일치 (8030/8031)
    print(e.hint)                        # 지금 연결된 서버와 맞는 is_mock 안내
except KiwoomRateLimitError:             # 한도 초과 — 자동 재시도 뒤에도
    ...
except KiwoomAPIError as e:              # 그 밖의 return_code != 0 (기존과 같다)
    print(e.code, e.error_code, e.message)
```

```
KiwoomError
├── KiwoomAuthError              토큰 발급·폐기 실패
├── KiwoomWebSocketError         WebSocket 로그인·프로토콜 실패
└── KiwoomAPIError               return_code != 0
    ├── KiwoomTokenError         토큰 거부 (return_code 3)
    │   └── KiwoomServerMismatchError  모의/실전 불일치
    ├── KiwoomRateLimitError     호출 한도 초과 (return_code 5)
    ├── KiwoomRequestError       파라미터·헤더 오류
    │   └── KiwoomStockNotFoundError  종목코드 없음
    └── KiwoomUnsupportedError   모의투자·법인 미지원 API
```

- 세분 예외는 모두 `KiwoomAPIError` 라서 기존 `except KiwoomAPIError` 가 그대로 잡습니다. `code`·`message`·`response` 도 그대로입니다.
- `error_code` 는 `return_msg` 안의 4자리 코드(`[8005:...]`)입니다.
- 원인을 아는 오류는 `str(e)` 둘째 줄에 `힌트:` 가 붙습니다(`e.hint`). 토큰 발급 실패(`KiwoomAuthError`)도 같습니다.

## 명령줄 — `kiwoom`

```bash
kiwoom quote 005930 --mock        # 현재가 (종목명도 됩니다: kiwoom quote 삼성전자)
kiwoom chart 005930 --daily -n 10 # --weekly --monthly --yearly --minute --tick
kiwoom balance --mock             # 계좌평가잔고 (kt00018)
kiwoom find 하이닉스 --mock
kiwoom endpoints 체결             # 메서드 ↔ TR 찾기 (키 없이)
kiwoom --json quote 005930        # 원 응답 JSON (= --format json)
kiwoom --demo quote 삼성전자      # 키 없이 가상 데이터로 (연결 없음)
```

키는 `from_env()` 와 같이 환경변수에서 읽고 `--env-file` 로 `.env` 를 지정할 수 있습니다. `--mock`/`--live` 가 `KIWOOM_IS_MOCK` 보다 우선합니다.
`--demo` 는 키 없이 [데모 백엔드](mcp.md#데모-모드-키-없이-체험)를 쓰고, 출력 첫 줄에 `[데모] 가상 데이터` 배너를 찍습니다(`--json` 이면 stderr). 시세는 실제가 아닙니다.
**조회만 합니다** — 주문·토큰 폐기 명령은 일부러 없습니다. `python -m kiwoom_client` 로도 실행됩니다.

### 조회 TR 아무거나 — `kiwoom call`

라이브러리가 감싼 REST 조회 TR(국내·미국주식)을 api_id 나 `모듈.메서드` 로 부릅니다. 필드는 `key=value` 입니다.

```bash
kiwoom call ka10081 stk_cd=005930 base_dt=20260327 upd_stkpc_tp=1     # = chart.stock_daily_chart
kiwoom call us.chart.daily_chart stex_tp=ND stk_cd=AAPL --mock
kiwoom call ka10081 --help                                            # 그 TR 의 필드 도움말 (키 없이)
kiwoom call ka10081 stk_cd=005930 base_dt=20260327 upd_stkpc_tp=1 --all --format csv > daily.csv
kiwoom --demo call kt00018 qry_tp=1 dmst_stex_tp=KRX                  # 키 없이 가상 데이터로
```

- 필드는 보내기 전에 TR 카탈로그로 검사합니다(`validate_params="error"`). 모르는 필드(비슷한 이름 제안)나 빠진 필수 필드가
  있으면 토큰도 받지 않고 끝납니다. 필드 설명은 `kiwoom call <api_id> --help`(= `spec.describe`)로 봅니다. 예약어 필드 `from` 은
  `from=` 과 `from_=` 둘 다 됩니다.
- `--all` 은 연속조회(`cont-yn`/`next-key`)를 끝까지 따라가 레코드를 합칩니다(`api.request_all`). `--max-pages N` 은 페이지 수
  상한이고 주면 `--all` 로 봅니다. 한 번만 부른 응답에 다음 페이지가 있으면 표 출력 아래(stderr)에 알려 줍니다.
- **상태를 바꾸는 TR 은 거부합니다.** 허용 목록 방식입니다 — 모든 메서드가 조회뿐인 모듈(`account`·`chart`·`stock_info`·`market`·
  `ranking`·`sector`·`foreign_institution`·`short_selling`·`slb`·`theme`·`elw`·`etf`, 미국주식 `us.account`·`us.stock_info`·
  `us.market`·`us.chart`·`us.ranking`·`us.sector`·`us.investment_info`·`us.watchlist`)과, 주문 모듈 안의 조회 세 개
  (`us.order.orderable_quantity` ust31490 주문가능수량, `us.currency_exchange.estimated_exchange_amount` ust31300·
  `exchange_rate` ust31301)만 부릅니다. 그 밖은 전부 거부합니다: `order`·`credit_order`(kt10000~kt10009, 금현물 kt50000~kt50003),
  미국주식 주문(ust20000~ust20003), 환전 신청(ust31302), 토큰 발급·폐기(au10001·au10002), WebSocket TR, 감싸지 않은 TR, 앞으로 생길
  모듈. 허용 목록에 있는 모듈이라도 주문 URL(`/ordr`·`/crdordr`)로 가는 TR 은 거부합니다. 거부는 클라이언트·토큰을 만들기 전에
  일어나 `--live` 든 `--demo` 든 아무것도 보내지 않습니다. 새 모듈은 누가 일부러 목록에 넣기 전까지 막혀 있으므로, 금지 목록보다
  안전합니다. 테스트가 카탈로그에서 상태를 바꾸는 TR 을 계산해 전부 거부되는지 확인합니다.
- 자동완성은 허용된 대상만 제안합니다.

### 출력 형식 — `--format`

모든 명령에 `--format table|json|jsonl|csv` 가 있습니다(기본 `table`, `--json` 은 `--format json` 과 같습니다).

| 형식 | 내용 |
|---|---|
| `table` | 사람이 읽는 출력. `call` 은 응답의 단일 값(`field value`)과 레코드 표를 찍고, pandas 가 있으면 `to_dataframe()` 으로 숫자를 바꿔 보여 줍니다(없으면 원 문자열 표) |
| `json` | 응답 그대로 (`--all` 이면 레코드 목록) |
| `jsonl` | 레코드 하나에 한 줄. 레코드 목록이 없는 응답은 단일 값들을 한 줄로 |
| `csv` | 머리줄 + 레코드 하나에 한 줄. 값은 키움 원 문자열 그대로(`"+70000"`) |

`--demo` 배너는 `table` 이면 stdout 첫 줄, 다른 형식이면 stderr 로 나가 출력을 그대로 파싱할 수 있습니다.

### 셸 자동완성

`completion <셸>` 이 자동완성 스크립트를 출력합니다. 키·네트워크·`--demo` 없이 동작하고, 추가 설치가 필요 없습니다.

```bash
eval "$(kiwoom completion bash)"                                  # ~/.bashrc
eval "$(kiwoom completion zsh)"                                   # ~/.zshrc
kiwoom completion fish > ~/.config/fish/completions/kiwoom.fish   # fish
kiwoom completion powershell | Out-String | Invoke-Expression     # PowerShell $PROFILE
```

서브커맨드·옵션·선택지(`--exchange KRX|NXT`)와 `--env-file` 경로를 완성하고, `kiwoom endpoints ` 뒤에서는 api_id(`ka10081`)와
`모듈.메서드`(`chart.stock_daily_chart`)를, `kiwoom call ` 뒤에서는 허용된 조회 대상만 완성합니다. 스크립트는 실행할 때마다 명령 정의에서 다시 만들어지므로 버전을 올린 뒤
다시 출력하면 새 옵션이 따라옵니다. MCP 서버도 같습니다: `kiwoom-client-mcp completion bash`(`config` 클라이언트 이름·`--toolsets` 모듈 이름까지).

## 디버깅 — repr · 로그 · timeout

```python
print(api)
# KiwoomAPI(server='mock', base_url='https://mockapi.kiwoom.com', app_key='****AbCd', token='set')
```

- `print(api)` 로 어느 서버에 붙었는지 바로 봅니다. 시크릿키와 토큰은 일부도 보이지 않습니다.
- 요청 추적: `logging.getLogger("kiwoom_client").setLevel(logging.DEBUG)` — api-id·HTTP 상태·return_code·재시도·토큰 재발급이 남고, 헤더(토큰)와 본문(계좌번호)은 남지 않습니다.
- `KiwoomAPI(..., timeout=10.0)` — HTTP 타임아웃(초 또는 `httpx.Timeout`). 기본 30초.
