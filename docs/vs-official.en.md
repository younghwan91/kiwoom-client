---
seo_title: "Kiwoom's official SDK (kwcli, kiwoomcli) vs kiwoom-client — which to use when"
description: "A factual comparison of Kiwoom Securities' official Kiwoom-REST-API repository (PyPI kwcli, CLI kiwoomcli) and kiwoom-client: install, call style, Python version, async, real-time, key storage and US stocks — plus how to move fetch_page code and kiwoomcli setup keys over."
---

# How it differs from the official SDK

Kiwoom Securities publishes an official Python runtime (`kiwoom`), the CLI `kiwoomcli` (PyPI package `kwcli`), two MCP
servers, the API spec and examples at [Kiwoom-Securities/Kiwoom-REST-API](https://github.com/Kiwoom-Securities/Kiwoom-REST-API).
kiwoom-client is an **unofficial** library around the same Kiwoom REST API. Both talk to the same servers with the same app
key, so pick the one that fits the job — or use both.

The official side of this page was checked against the official repository (`main`) and PyPI `kwcli` 1.0.3 on 2026-12-07.
Things change; check the official repository before you decide.

## At a glance

| | Kiwoom official (`kiwoom` · `kwcli`) | kiwoom-client |
|---|---|---|
| Maintained by | Kiwoom Securities | Independent open source (not affiliated with Kiwoom) |
| Python | 3.13+ | 3.10+ |
| Install | `pip install kwcli` (installs the CLI plus the Python package `kiwoom`; pandas 3+ among required deps). The README points Python users to a repo clone + `uv sync` | `pip install kiwoom-client` (minimal required deps such as httpx; pandas optional) |
| Call style | `get_client().fetch_page(api_id=..., path=..., body=...)` — you pass the api_id and URL | One method per TR (`api.stock_info.basic_stock_info(...)`), `.pyi` stubs autocomplete the fields |
| Sync / async | REST is synchronous (`requests`), WebSocket is asyncio | `KiwoomAPI` and `AsyncKiwoomAPI` have the same methods |
| Request pacing | No client-side limiter; the docs ask you to space calls | Per-TR rate limiter (about 1 req/s, burst 2) and 429 retries built in |
| Real-time | WebSocket client, FID → Korean field-name decoder | `KiwoomWebSocket`, Korean field names with `named=True`, reconnect and re-subscribe |
| Response handling | Examples print a `pandas.DataFrame` | `to_dataframe()`, `to_number()`, `to_ohlcv()` as library functions |
| Key storage | `kiwoomcli setup` stores keys in the OS keychain | Environment / `.env`, and `from_keychain()` reads the official keychain entries |
| Without a key | `kiwoom-spec-mcp`: API spec search and sample code | `KiwoomAPI.demo()`, `kiwoom --demo`, `kiwoom-client-mcp --demo` — synthetic prices and paper trading |
| APIs covered | 337 (206 domestic stocks · 129 US stocks · 2 OAuth) | 182 domestic REST endpoints · 4 condition-search calls · 19 real-time types · 121 US-stock REST endpoints (`api.us.*`, not yet verified against the live server) · 4 US real-time types and 4 US condition-search calls (`create_websocket(market="us")`, not yet verified live) |
| Examples | 362 function-named examples, a Postman collection | [Cookbook](cookbook/index.md), [tutorial](tutorials/condition-alert-bot.md); tests run the docs code |
| License | Apache-2.0 (`LICENSE.md`, `NOTICE`; the "Kiwoom" marks excluded) | MIT |

## When the official SDK is the better pick

- You need **a tool Kiwoom maintains itself**. It is the closest to the canonical API spec.
- You need US stock calls or US real-time data **already verified** against the live server. kiwoom-client wraps the 121 US REST endpoints and US real-time (FE, FT, F4, F5) with condition search, but has not verified them live.
- You want a **CLI that queries and places orders** from the terminal. kiwoom-client's `kiwoom` CLI is read-only.
- **Keeping keys out of files** matters most. The official CLI stores them in the OS keychain from the start. kiwoom-client
  does not store keys; it can only read the ones the official CLI stored (below).

## When kiwoom-client fits

- You are on Python 3.10–3.12, or want a light install without heavy required dependencies such as pandas.
- You want to call TRs by method name with autocomplete instead of remembering api_ids and URLs.
- You call many TRs concurrently with `asyncio.gather` and want the library to keep each TR's rate limit.
- You want to run your code against synthetic prices and paper trades before you have a key.

## Moving official code over

### `fetch_page(...)` → a method call

The official SDK takes the api_id and URL:

<!-- docs-test: skip -->
```python
from kiwoom import get_client

res = get_client().fetch_page(api_id="ka10001", path="/api/dostk/stkinfo", body={"stk_cd": "005930"})
```

In kiwoom-client the same TR is one method. Request field names (`stk_cd`) are Kiwoom's own.

```python
from kiwoom_client import KiwoomAPI

api = KiwoomAPI.from_keychain(is_mock=True)  # the mock-server key saved by kiwoomcli setup
info = api.stock_info.basic_stock_info(stk_cd="005930")  # ka10001
print(info["stk_nm"])
```

Look up the method for an api_id in the [endpoint list](endpoints.md). A TR that is not wrapped yet can go out at the low
level: `api._client.request("/api/dostk/stkinfo", "ka10001", {"stk_cd": "005930"})`. For continuation, pass
`cont_yn="Y", next_key=...` or use `api._client.request_all(...)` instead of `fetch_page` / `iterate_pages`.

### Using keys saved by `kiwoomcli setup`

If you already ran `kiwoomcli setup`, there is no need to copy the keys into a `.env`. With the `keychain` extra,
`from_keychain()` reads the same OS keychain entries (it never writes or deletes them).

```bash
pip install "kiwoom-client[keychain]"   # keyring + platformdirs
```

```python
from kiwoom_client import KiwoomAPI

api = KiwoomAPI.from_keychain(profile="모의계좌", is_mock=True)  # the account alias typed in setup
```

| Call | Entry read |
|---|---|
| `from_keychain(profile="alias")` | That alias's keys. The server (mock/live) comes from the official `settings.json`; passing `is_mock` too checks that it matches |
| `from_keychain(is_mock=True)` | The per-server entry (`kiwoom-demo`), else the current or only alias on that server — a default setup (alias `모의계좌`) is found this way |
| `from_keychain()` | `kiwoomcli`'s current alias (the one `kiwoomcli setup` last selected), only if it is a mock alias; the live server needs `profile=` or `is_mock=False` |

- If it cannot tell which key to use, it raises `KiwoomKeychainError` rather than guessing the live server. Missing
  `keyring`, an unavailable keychain and a missing entry raise the same exception; the message never contains the key or
  the secret.
- The official SDK's `KIWOOM_PROFILE` / `KIWOOM_MODE` environment variables are not read — alias and server are arguments only.
- On servers and containers without a keychain, keep using [`from_env()`](api-key.md).

## Using both

Both call the same Kiwoom REST API, so they can live on one machine: keep keys and terminal queries in `kiwoomcli`, and
write your Python bot with kiwoom-client. Issuing tokens separately with the same app key can invalidate the earlier
token, so when several processes run at once, share the token
([`token_cache`](guide.en.md#sharing-the-token-across-processes)) or stagger their start times.

Comparisons with other Python libraries and MCP servers are in [Why kiwoom-client](why.md).
