---
seo_title: "Kiwoom REST API convenience helpers — from_env, stock codes, ticks"
description: "kiwoom-client helpers: from_env() from environment variables, stock name ↔ code, official code constants, chart → OHLCV DataFrame, tick math, exception types and a read-only CLI."
---

# Convenience helpers — shorter, without mistakes

Beyond calling the 182 endpoints as they are, these are tools that shorten common tasks and prevent common mistakes.
All of them are **additions** that leave existing behavior unchanged, so code you already have does not need to change.

## Starting from environment variables — `from_env()`

```python
from kiwoom_client import KiwoomAPI

api = KiwoomAPI.from_env(is_mock=True)   # KIWOOM_APP_KEY / KIWOOM_APP_SECRET
api = KiwoomAPI.from_env(".env", is_mock=True)  # also reads a .env file (no new dependency)
```

| Variable | Meaning |
|---|---|
| `KIWOOM_APP_KEY` | App key (required) |
| `KIWOOM_APP_SECRET` | Secret key (required) |
| `KIWOOM_IS_MOCK` | `true` mock trading / `false` live trading |

- The variable names are the same as the MCP server's. The server does not read a `.env` file itself: use the client config's `env` block or `--profile`.
- Precedence: the `is_mock=` argument > process environment variables > the `.env` file.
- `KIWOOM_IS_MOCK` accepts only `true/false`, `1/0`, `yes/no`, `on/off`. A typo like `ture` does not fall through to
  live trading; it raises `ValueError`.
- **If it is set nowhere, you connect to the live trading server** (`is_mock=False`, the same default as the constructor
  and the MCP server) and a warning goes to the `kiwoom_client` logger. Pass `is_mock=True` explicitly at first.
- Other arguments (`rate_limit`, `max_retries`, `timeout` ...) are passed through to the constructor.
  `AsyncKiwoomAPI.from_env()` works the same way.

## Stock name ↔ stock code — `find_stock()`

```python
api.find_stock("삼성")        # [{'code': '005930', 'name': '삼성전자', 'marketName': ...}, ...]
api.stock_code("SK하이닉스")   # '000660'
api.stock_list()              # every KOSPI + KOSDAQ stock
```

- It fetches the stock info list (**ka10099**) once per market, all pages, and caches it on the client. `refresh=True`
  fetches again; `cache_ttl=seconds` expires it automatically.
- Order: exact code > exact name > name prefix > code prefix > part of the name. Case and whitespace are ignored.
- `stock_code()` returns a code only when the name matches exactly one stock; otherwise it raises `LookupError` with
  the candidates.
- Other markets: `markets=[StockListMarket.ETF]` (see the code constants below).

## Code constants — `kiwoom_client.codes`

Kiwoom takes options as short strings, and the same field name uses different codes in different TRs. With named
constants, typos show up right away. They are all `str`, so passing one sends the original code value.

```python
from kiwoom_client import Exchange, OrderType

api.order.buy_order(
    dmst_stex_tp=Exchange.KRX, stk_cd="005930", ord_qty="10",
    ord_uv="70000", trde_tp=OrderType.LIMIT,   # "0" normal (limit)
)
```

| Constant | Field | Values |
|---|---|---|
| `Exchange` | order `dmst_stex_tp` | `KRX` · `NXT` · `SOR` |
| `OrderType` | order `trde_tp` | `LIMIT`="0", `MARKET`="3", `STOP_LIMIT`="28" and others, 18 in all |
| `QueryExchange` | query `stex_tp` | `KRX`="1", `NXT`="2", `ALL`="3" (combined) |
| `Market` | ranking and stock TRs `mrkt_tp` | `ALL`="000", `KOSPI`="001", `KOSDAQ`="101" |
| `StockListMarket` | ka10099 `mrkt_tp` | `KOSPI`="0", `KOSDAQ`="10", `ETF`="8" and others, 16 in all |
| `AdjustedPrice` | chart `upd_stkpc_tp` | `RAW`="0", `ADJUSTED`="1" |
| `PriceChangeSign` | response `pred_pre_sig` | 1 upper limit · 2 up · 3 unchanged · 4 lower limit · 5 down |

`exchange_stock_code("005930", Exchange.NXT)` builds the per-exchange code `"005930_NX"` that quote and chart TRs take
(`_AL` for SOR). Only values confirmed per TR in the
[Kiwoom REST API guide](https://openapi.kiwoom.com/guide/apiguide) are included.

## Chart → OHLCV DataFrame — `to_ohlcv()`

```python
from kiwoom_client import to_ohlcv

resp = api.chart.stock_daily_chart(stk_cd="005930", base_dt="20260327", upd_stkpc_tp="1")
df = to_ohlcv(resp)   # open/high/low/close/volume, DatetimeIndex, oldest first
```

- It takes tick, minute, daily, weekly, monthly and yearly bars for stocks, sectors and gold spot. A list from
  `request_all()` works too.
- The `+`/`-` in front of minute and tick bar prices is the change direction, not a negative number, so it is removed.
- If you also need other fields, such as trading value, use `keep=["trde_prica"]` (the unit differs by TR: millions of
  won for daily bars, won for weekly and monthly bars).
- Sector index values are exactly as Kiwoom sends them (with the decimal point removed).
- Needs pandas: `pip install 'kiwoom-client[pandas]'`. If you need every original field, use the existing
  `to_dataframe()`.

## Tick math — `add_ticks()` · `ticks_between()`

```python
from kiwoom_client import add_ticks, is_on_tick, round_up_to_tick, ticks_between

add_ticks(49_950, 2)           # Decimal('50100') — at the 50,000 won boundary the tick goes from 50 to 100
add_ticks(2_000, -1)           # Decimal('1999')  — not 1995
ticks_between(49_900, 50_100)  # 3
round_up_to_tick(70_101)       # Decimal('70200') — the round-up version of round_to_tick()
is_on_tick(70_150)             # False
```

When you set a stop-loss or take-profit "N ticks below/above", this keeps you from going wrong at band boundaries. A
value that is not a valid quote price raises `ValueError`. The results of the existing `tick_size()` ·
`round_to_tick()` · `ticks_in()` have not changed.

## Exceptions — what went wrong, by type

```python
from kiwoom_client import KiwoomAPIError, KiwoomRateLimitError, KiwoomServerMismatchError

try:
    api.stock_info.basic_stock_info(stk_cd="005930")
except KiwoomServerMismatchError as e:   # mock/live key mismatch (8030/8031)
    print(e.hint)                        # which is_mock matches the server you are connected to
except KiwoomRateLimitError:             # limit exceeded — even after automatic retries
    ...
except KiwoomAPIError as e:              # any other return_code != 0 (same as before)
    print(e.code, e.error_code, e.message)
```

```
KiwoomError
├── KiwoomAuthError              token issue / revoke failed
├── KiwoomWebSocketError         WebSocket login / protocol failure
└── KiwoomAPIError               return_code != 0
    ├── KiwoomTokenError         token rejected (return_code 3)
    │   └── KiwoomServerMismatchError  mock/live mismatch
    ├── KiwoomRateLimitError     rate limit exceeded (return_code 5)
    ├── KiwoomRequestError       parameter / header error
    │   └── KiwoomStockNotFoundError  no such stock code
    └── KiwoomUnsupportedError   API not supported for mock trading / corporate accounts
```

- The finer-grained exceptions are all `KiwoomAPIError`, so an existing `except KiwoomAPIError` still catches them.
  `code` · `message` · `response` are unchanged too.
- `error_code` is the 4-digit code inside `return_msg` (`[8005:...]`).
- For errors with a known cause, the second line of `str(e)` carries a `힌트:` (hint) line (`e.hint`). Token issue
  failures (`KiwoomAuthError`) do the same.

## Command line — `kiwoom`

```bash
kiwoom quote 005930 --mock        # current price (a stock name works too: kiwoom quote 삼성전자)
kiwoom chart 005930 --daily -n 10 # --weekly --monthly --yearly --minute --tick
kiwoom balance --mock             # account evaluation balance (kt00018)
kiwoom find 하이닉스 --mock
kiwoom endpoints 체결             # find method ↔ TR (no keys needed)
kiwoom --json quote 005930        # the raw response JSON (= --format json)
kiwoom --demo quote 005930        # synthetic data with no key (connects nowhere)
```

Keys are read from environment variables, like `from_env()`, and `--env-file` points to a `.env`. `--mock`/`--live`
take precedence over `KIWOOM_IS_MOCK`.
`--demo` needs no key: it uses the demo backend ("Demo mode" in the [MCP server docs](mcp.md)) and prints a `[데모] 가상 데이터`
("demo, synthetic data") banner as the first line (on stderr with `--json`). The prices are not real.
**It only queries** — there are deliberately no commands for orders or token revocation. `python -m kiwoom_client`
runs it too.

### Any read-only TR — `kiwoom call`

Calls any REST query TR the library wraps (domestic and US) by api_id or `module.method`. Fields are `key=value`.

```bash
kiwoom call ka10081 stk_cd=005930 base_dt=20260327 upd_stkpc_tp=1     # = chart.stock_daily_chart
kiwoom call us.chart.daily_chart stex_tp=ND stk_cd=AAPL --mock
kiwoom call ka10081 --help                                            # that TR's fields (no key needed)
kiwoom call ka10081 stk_cd=005930 base_dt=20260327 upd_stkpc_tp=1 --all --format csv > daily.csv
kiwoom --demo call kt00018 qry_tp=1 dmst_stex_tp=KRX                  # synthetic data, no key
```

- Fields are checked against the TR catalog before sending (`validate_params="error"`). An unknown field (with a
  suggested name) or a missing required field stops the command before a token is even requested. See a TR's fields
  with `kiwoom call <api_id> --help` (= `spec.describe`). The reserved-word field `from` works as `from=` or `from_=`.
- `--all` follows continuation (`cont-yn`/`next-key`) to the end and joins the records (`api.request_all`).
  `--max-pages N` caps the pages and implies `--all`. When a single call has more pages, the table output says so on
  stderr.
- **TRs that change state are refused.** It is an allowlist: only modules whose every method is a query (`account`,
  `chart`, `stock_info`, `market`, `ranking`, `sector`, `foreign_institution`, `short_selling`, `slb`, `theme`, `elw`,
  `etf`, and US `us.account`, `us.stock_info`, `us.market`, `us.chart`, `us.ranking`, `us.sector`, `us.investment_info`,
  `us.watchlist`), plus three queries inside order modules (`us.order.orderable_quantity` ust31490 orderable quantity,
  `us.currency_exchange.estimated_exchange_amount` ust31300 and `exchange_rate` ust31301). Everything else is refused:
  `order` and `credit_order` (kt10000–kt10009, gold spot kt50000–kt50003), US orders (ust20000–ust20003), the currency
  exchange request (ust31302), token issue and revocation (au10001, au10002), WebSocket TRs, unwrapped TRs and any
  module added later. Even inside an allowlisted module, a TR sent to an order URL (`/ordr`, `/crdordr`) is refused.
  Refusal happens before a client or token exists, so nothing is sent with `--live` or `--demo`. A new module stays
  blocked until someone adds it on purpose, which is why an allowlist is safer than a denylist. A test computes the
  state-changing TRs from the catalog and checks every one is refused.
- Completion offers allowed targets only.

### Output formats — `--format`

Every command takes `--format table|json|jsonl|csv` (default `table`; `--json` is `--format json`).

| Format | Output |
|---|---|
| `table` | Human-readable. `call` prints the response's single values (`field value`) and a record table, with numbers converted by `to_dataframe()` when pandas is installed (raw strings otherwise) |
| `json` | The response unchanged (the record list with `--all`) |
| `jsonl` | One line per record; a response without a record list is one line of its single values |
| `csv` | A header and one line per record, values as Kiwoom's raw strings (`"+70000"`) |

The `--demo` banner goes to the first line of stdout for `table` and to stderr otherwise, so the output stays parseable.

### Shell completion

`completion <shell>` prints a completion script. It needs no key, no network and no `--demo`, and nothing extra to install.

```bash
eval "$(kiwoom completion bash)"                                  # ~/.bashrc
eval "$(kiwoom completion zsh)"                                   # ~/.zshrc
kiwoom completion fish > ~/.config/fish/completions/kiwoom.fish   # fish
kiwoom completion powershell | Out-String | Invoke-Expression     # PowerShell $PROFILE
```

It completes subcommands, options, choices (`--exchange KRX|NXT`) and the `--env-file` path, and after
`kiwoom endpoints ` it completes api_ids (`ka10081`) and `module.method` names (`chart.stock_daily_chart`); after
`kiwoom call ` it completes allowed query targets only. The script is
built from the command definitions each time it is printed, so print it again after an upgrade to pick up new options.
The MCP server has the same command: `kiwoom-client-mcp completion bash` (including `config` client names and `--toolsets`
module names).

## Debugging — repr · logs · timeout

```python
print(api)
# KiwoomAPI(server='mock', base_url='https://mockapi.kiwoom.com', app_key='****AbCd', token='set')
```

- `print(api)` shows right away which server you are connected to. Not even part of the secret key or token is shown.
- Request tracing: `logging.getLogger("kiwoom_client").setLevel(logging.DEBUG)` — logs the api-id, HTTP status,
  return_code, retries and token reissues, but not headers (the token) or bodies (account numbers).
- `KiwoomAPI(..., timeout=10.0)` — the HTTP timeout (seconds or an `httpx.Timeout`). The default is 30 seconds.
