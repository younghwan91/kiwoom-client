<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/younghwan91/kiwoom-client/main/docs/images/brand/wordmark-dark.svg">
  <img alt="kiwoom-client" src="https://raw.githubusercontent.com/younghwan91/kiwoom-client/main/docs/images/brand/wordmark-light.svg" height="56">
</picture>

# kiwoom-client

**The Kiwoom REST API, from Python and AI agents.**

An unofficial open-source client that runs on Windows, macOS, and Linux without OpenAPI+ COM/OCX.

[![PyPI version](https://img.shields.io/pypi/v/kiwoom-client)](https://pypi.org/project/kiwoom-client/)
[![Python](https://img.shields.io/pypi/pyversions/kiwoom-client)](https://pypi.org/project/kiwoom-client/)
[![CI](https://github.com/younghwan91/kiwoom-client/actions/workflows/ci.yml/badge.svg)](https://github.com/younghwan91/kiwoom-client/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/github/license/younghwan91/kiwoom-client)](https://github.com/younghwan91/kiwoom-client/blob/main/LICENSE)

[Docs](https://younghwan91.github.io/kiwoom-client/en/) · [Guide](https://younghwan91.github.io/kiwoom-client/en/guide/) · [Endpoints](https://younghwan91.github.io/kiwoom-client/en/endpoints/) · [한국어](https://github.com/younghwan91/kiwoom-client/blob/main/README.md)

</div>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/younghwan91/kiwoom-client/main/docs/images/hero-dark.png">
  <img alt="Mosaic of the 182 Kiwoom REST endpoints and 23 WebSocket calls wrapped by kiwoom-client, grouped by domain" src="https://raw.githubusercontent.com/younghwan91/kiwoom-client/main/docs/images/hero-light.png" width="100%">
</picture>

<p align="center"><sub>182 REST endpoints, 4 condition-search calls, and 19 real-time types across 15 modules. One tile, one endpoint.</sub></p>

<p align="center">
  <img alt="Demo mode: an agent summarizes the portfolio with get_portfolio, works out rebalance quantities with rebalance_plan, then previews an order with order_preview (synthetic data, nothing sent)" src="https://raw.githubusercontent.com/younghwan91/kiwoom-client/main/docs/images/demo-mock.gif" width="100%">
</p>

<p align="center"><sub><b>Demo mode</b> — the real MCP server started with `--demo` (synthetic data, no key), with the tool calls replayed from a script. No order is sent.</sub></p>

```bash
uvx --from 'kiwoom-client[mcp]' kiwoom-client-mcp            # start the MCP server (needs KIWOOM_APP_KEY / KIWOOM_APP_SECRET)
uv run --extra mcp python scripts/demo_mock_session.py      # replay the demo above, no keys (repo root)
```

## Quick start

```bash
pip install kiwoom-client
```

```python
from kiwoom_client import KiwoomAPI

api = KiwoomAPI.from_env(is_mock=True)  # KIWOOM_APP_KEY / KIWOOM_APP_SECRET env vars (or from_env(".env"))

info = api.stock_info.basic_stock_info(stk_cd=api.stock_code("삼성전자"))  # name -> 005930
chart = api.chart.stock_daily_chart(stk_cd="005930", base_dt="20260326", upd_stkpc_tp="1")  # daily chart
print(info["stk_nm"])
```

The access token is issued on the first call and refreshed before it expires. Get an app key and secret at the [Kiwoom REST API portal](https://openapi.kiwoom.com) and start on the mock server (`is_mock=True`). No key yet? `KiwoomAPI.demo()` lets you try it first ([demo mode](https://younghwan91.github.io/kiwoom-client/en/mcp/#demo-mode-try-it-without-a-key) — synthetic data, connects nowhere).

### From an AI agent (MCP)

With [uv](https://docs.astral.sh/uv/) it starts in one line, no install:

```bash
uvx --from 'kiwoom-client[mcp]' kiwoom-client-mcp
```

Add it to Claude Code (paper-trading keys, `KIWOOM_IS_MOCK=true`):

```bash
claude mcp add kiwoom -e KIWOOM_APP_KEY=YOUR_APP_KEY -e KIWOOM_APP_SECRET=YOUR_APP_SECRET \
  -e KIWOOM_IS_MOCK=true -- uvx --from 'kiwoom-client[mcp]' kiwoom-client-mcp
```

**Try it without a key** (0.6.0 and later): add `--demo` and it runs with no account or app key, on synthetic quotes and a made-up account. It connects to nothing, orders are paper trades in memory, and every response is marked as synthetic (these are not real quotes).

```bash
uvx --from 'kiwoom-client[mcp]' kiwoom-client-mcp --demo                         # just start the server
claude mcp add kiwoom -- uvx --from 'kiwoom-client[mcp]' kiwoom-client-mcp --demo   # register the demo in Claude Code
```

<details>
<summary>Claude Desktop · Cursor · Codex config</summary>

**Claude Desktop** — merge into `mcpServers` in `claude_desktop_config.json`.

```json
{
  "mcpServers": {
    "kiwoom": {
      "command": "uvx",
      "args": ["--from", "kiwoom-client[mcp]", "kiwoom-client-mcp"],
      "env": { "KIWOOM_APP_KEY": "YOUR_APP_KEY", "KIWOOM_APP_SECRET": "YOUR_APP_SECRET", "KIWOOM_IS_MOCK": "true" }
    }
  }
}
```

**Cursor** — the same JSON in `~/.cursor/mcp.json` or `<project>/.cursor/mcp.json`.

**Codex** — add to `~/.codex/config.toml`.

```toml
[mcp_servers.kiwoom]
command = "uvx"
args = ["--from", "kiwoom-client[mcp]", "kiwoom-client-mcp"]
env = { KIWOOM_APP_KEY = "YOUR_APP_KEY", KIWOOM_APP_SECRET = "YOUR_APP_SECRET", KIWOOM_IS_MOCK = "true" }
```

`kiwoom-client-mcp config <claude-code|claude-desktop|cursor|codex|vscode|gemini-cli>` prints the same config.

</details>

Ask Claude Code "What's Samsung Electronics trading at?" to query live quotes. Environment variables and the tool list are in the [MCP server docs](https://younghwan91.github.io/kiwoom-client/en/mcp/). Questions to paste as-is are in the [prompt library](https://younghwan91.github.io/kiwoom-client/en/prompts/).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/younghwan91/kiwoom-client/main/docs/images/demo-mcp-en-dark.png">
  <img alt="Example: an MCP client quotes Samsung Electronics with the stock_info_basic_stock_info tool, then declines a buy on the live server because no order tools are registered" src="https://raw.githubusercontent.com/younghwan91/kiwoom-client/main/docs/images/demo-mcp-en-light.png" width="100%">
</picture>

<p align="center"><sub>Illustration made without calling the live server (prices are made up). On a live account, order tools are not registered until `KIWOOM_MCP_ALLOW_LIVE_ORDERS=true`.</sub></p>

## What it does

- **Cross-platform**: REST-based, so it runs on Windows, macOS, Linux, and headless servers.
- **Sync and async**: `KiwoomAPI` and `AsyncKiwoomAPI` expose the same endpoints.
- **Auto token and rate control**: Proactive token refresh, 401 reissue, and a per-TR rate limiter (1 req/s, burst 2) built in.
- **Auto pagination and parsing**: `request_all()` follows `cont-yn`/`next-key` to the end, and `to_dataframe()` turns string responses into numbers.
- **Real-time WebSocket**: 19 subscription types and condition search, with PING handling, reconnect, and re-subscribe. US real-time (FE, FT, F4, F5) and US condition search via `create_websocket(market="us")` (not yet verified live).
- **MCP server built in**: All 15 REST modules and 4 condition-search calls exposed as tools, with an opt-in live-order guard.
- **121 US-stock REST endpoints**: Kiwoom's US-stock TRs (`usa*`, `ust*`) as `api.us.<module>` (account, stock info, market, chart, order, ranking, sector, investment info, watchlist, currency exchange). **Not yet verified against the live server**, and not exposed as MCP tools. `api.us.order` and the exchange request (`ust31302`) really place orders and exchange currency on a live account.

## How it differs from the official SDK

Kiwoom publishes the official repository [Kiwoom-REST-API](https://github.com/Kiwoom-Securities/Kiwoom-REST-API) and the CLI `kiwoomcli` (PyPI `kwcli`). Both call the same REST API, so you can use them side by side.

| | Kiwoom official | kiwoom-client |
|---|---|---|
| Install · Python | `pip install kwcli` (CLI + `kiwoom` package, pandas required) · 3.13+ | `pip install kiwoom-client` (pandas optional) · 3.10+ |
| Calls | `get_client().fetch_page(api_id=..., path=..., body=...)` | One method per TR with `.pyi` autocomplete, sync · async |
| Without a key | API spec search MCP | Demo with synthetic prices and paper trading |
| Coverage | 337 APIs (incl. 129 US stocks) | 182 domestic + 121 US REST (US not yet verified live) + real-time · condition search + US real-time (4 types) and condition search (not yet verified live) |

Pick the official SDK if you need a tool Kiwoom maintains, US stocks today, or a CLI that places orders. Keys saved to the keychain by `kiwoomcli setup` work as-is after `pip install "kiwoom-client[keychain]"`: `KiwoomAPI.from_keychain(is_mock=True)`. The full comparison and moving `fetch_page` code are in [Compared with the official SDK](https://younghwan91.github.io/kiwoom-client/en/vs-official/).

## Installation and prerequisites

Requires Python **3.10+**.

**1. Install**

```bash
pip install kiwoom-client            # base
pip install 'kiwoom-client[pandas]'  # adds to_dataframe()
pip install 'kiwoom-client[mcp]'     # adds the MCP server
pip install 'kiwoom-client[keychain]' # read keys saved by kiwoomcli setup
uv add kiwoom-client                 # if you use uv
```

**2. Keys** — create a `.env` in your working folder (see [`.env.example`](https://github.com/younghwan91/kiwoom-client/blob/main/.env.example)). No key yet? Skip this step and run the demo.

```bash
KIWOOM_APP_KEY=your_app_key
KIWOOM_APP_SECRET=your_app_secret
KIWOOM_IS_MOCK=true
```

**3. Run**

```bash
kiwoom --demo quote 삼성전자                     # a quote on synthetic data, no key
kiwoom --env-file .env --mock quote 삼성전자     # a quote with a mock-trading key (read-only CLI)
python my_script.py                              # a script that calls KiwoomAPI.from_env(".env", is_mock=True)
uvx --from 'kiwoom-client[mcp]' kiwoom-client-mcp doctor   # check the MCP server config (does not start it)
```

| | Live | Mock |
|---|---|---|
| `is_mock` | `False` (default) | `True` |
| REST URL | `https://api.kiwoom.com` | `https://mockapi.kiwoom.com` |
| WebSocket URL | `wss://api.kiwoom.com:10000` | `wss://mockapi.kiwoom.com:10000` |

### Key settings

Arguments of `KiwoomAPI(...)`, `AsyncKiwoomAPI(...)` and `from_env(...)`. The defaults work as they are.

| Argument | Default | Meaning |
|---|---|---|
| `is_mock` | `False` | `True` for the mock-trading server. **The default is the live server** |
| `rate_limit` · `rate_burst` | `1.0` · `2` | Requests per second and burst, per TR. `rate_limit=None` turns it off |
| `max_retries` · `retry_backoff` | `3` · `1.1` | Retries on HTTP 429 / `return_code 5`, and the base wait in seconds (grows per attempt) |
| `timeout` | `30` | HTTP timeout in seconds for API and token requests |
| `expiry_margin` | `60` | Reissue the token this many seconds before it expires |
| `token_cache` | none | JSON file (0600) to keep the token in, so the next run reuses it |
| `validate_params` | `False` | `"warn"` or `"error"` checks request fields against the official spec before sending |

| Environment variable | Meaning |
|---|---|
| `KIWOOM_APP_KEY` · `KIWOOM_APP_SECRET` | App key and secret (read by `from_env` and the MCP server) |
| `KIWOOM_IS_MOCK` | `true` for mock trading. Left empty: the live server, with a warning |
| `KIWOOM_TOKEN_CACHE` | `token_cache` for `from_env` |
| `KIWOOM_MCP_*` | MCP server mode, toolsets, order limits, audit log — see the [MCP server docs](https://younghwan91.github.io/kiwoom-client/en/mcp/) |

The full list, and where each value is read, is in [ARCHITECTURE.md](https://github.com/younghwan91/kiwoom-client/blob/main/ARCHITECTURE.md) (Korean).

## Project layout

```text
src/kiwoom_client/
├── __init__.py      KiwoomAPI · AsyncKiwoomAPI
├── base.py          requests, retries, rate limiting, error mapping
├── auth.py          token issue, refresh, cache
├── websocket.py     real-time WebSocket
├── parsing.py       to_dataframe · to_ohlcv
├── domestic/        15 REST modules (one method per TR)
├── overseas/        10 US-stock REST modules — api.us.<module>
├── spec/            TR request/response field catalog and validation
├── demo/            keyless synthetic server (demo mode)
└── mcp/             MCP server, intent tools, order safety
tests/  examples/  docs/  scripts/  mcpb/
```

The request path, module dependencies and external interfaces are in [ARCHITECTURE.md](https://github.com/younghwan91/kiwoom-client/blob/main/ARCHITECTURE.md). The dev setup and test commands are in [CONTRIBUTING.md](https://github.com/younghwan91/kiwoom-client/blob/main/CONTRIBUTING.md).

## Caveats

- **Defaults to the live server**: `KiwoomAPI(...)` defaults to `is_mock=False`. Direct Python calls have no order guard, so pass `is_mock=True` while testing.
- **Mock trading supports KRX only**: Live and mock app keys are separate pairs; match `is_mock` to your key.
- **US stocks (`api.us.*`) are not yet verified against the live server**: methods and fields come from Kiwoom's official spec and have not been checked against real responses. US real-time (`/api/us/websocket`, `create_websocket(market="us")` — FE, FT, F4, F5, condition search via `api.us.condition_search`) is not yet verified live either. The MCP server does not expose US real-time.
- **WebSocket REAL item fields are unconfirmed**: LOGIN, PING, and REG are confirmed against the live server, while `item`/`values` field names need market-hours verification.

## Order safety

- **MCP server**: on the live server, order tools are not registered until `KIWOOM_MCP_ALLOW_LIVE_ORDERS=true`. Once on, the server still enforces checks such as `order_preview` confirm tokens, limits, an allow-list and de-duplication ([live-order guard](https://younghwan91.github.io/kiwoom-client/en/mcp/#live-order-guard)).
- **[kiwoom-order-guard](https://github.com/younghwan91/kiwoom-order-guard)** (Korean): a Claude Code hook that checks the amount, stock and count of orders sent through Kiwoom's official MCP or plugin before they go out. It works for agents that don't use kiwoom-client too.

## Works well with

| Repo | In one line |
|---|---|
| [krx-news-client](https://github.com/younghwan91/krx-news-client) | DART filings and Toss Securities news in one schema (Python) |
| [krx-fundamentals-client](https://github.com/younghwan91/krx-fundamentals-client) | Korean company fundamentals from DART, KRX and Naver as Pydantic models |
| [fin-checkup](https://github.com/younghwan91/fin-checkup) | MCP server that reads 17 financial-statement ratios as traffic lights, with formula and thresholds |
| [sector-flow](https://github.com/younghwan91/sector-flow) | Which sectors each investor group bought and sold today, on one map |

## Docs

| Doc | What's inside |
|---|---|
| [Usage Guide](https://younghwan91.github.io/kiwoom-client/en/guide/) | Accounts & orders, tick size, asyncio, DataFrame, WebSocket, pagination, rate limits, architecture, FAQ |
| [Endpoint reference](https://younghwan91.github.io/kiwoom-client/en/endpoints/) | All 182 domestic and 121 US-stock REST methods with api_id, URL, and Korean TR name |
| [MCP server](https://younghwan91.github.io/kiwoom-client/en/mcp/) | Claude Code, Cursor, and Codex setup, tool list, live-order guard |
| [Conveniences](https://younghwan91.github.io/kiwoom-client/en/convenience/) | Stock search, named codes, read-only CLI, logging & timeouts |
| [Why kiwoom-client](https://younghwan91.github.io/kiwoom-client/en/why/) | Comparison with OpenAPI+, pykiwoom, and other REST wrappers |
| [Compared with the official SDK](https://younghwan91.github.io/kiwoom-client/en/vs-official/) | Differences from Kiwoom's `kwcli` / `kiwoomcli`, moving code and keys over |
| [Migrating from OpenAPI+](https://younghwan91.github.io/kiwoom-client/en/migration-from-openapi-plus/) | Mapping OCX functions and TR codes to REST |
| [Cookbook](https://younghwan91.github.io/kiwoom-client/en/cookbook/) | Runnable paper-trading recipes |
| [Troubleshooting](https://younghwan91.github.io/kiwoom-client/en/troubleshooting/) · [FAQ](https://younghwan91.github.io/kiwoom-client/en/faq/) | Fixes by error code and frequently asked questions |

## Contributing & support

- **Bugs & feature requests**: Open an issue in [GitHub Issues](https://github.com/younghwan91/kiwoom-client/issues).
- **Pull requests**: See [CONTRIBUTING.md](https://github.com/younghwan91/kiwoom-client/blob/main/CONTRIBUTING.md) for dev setup and rules.
- **Security**: Report live-order guard bypasses or key leaks privately via [SECURITY.md](https://github.com/younghwan91/kiwoom-client/blob/main/SECURITY.md).

## License

[MIT](https://github.com/younghwan91/kiwoom-client/blob/main/LICENSE) — an unofficial open-source project, not affiliated with or endorsed by Kiwoom Securities. "Kiwoom" is a trademark of Kiwoom Securities Co., Ltd.; this project is only a client for its public REST API.

The bundled TR catalog (`kiwoom_client/spec/catalog.json`) is converted from Kiwoom's official spec (Apache License 2.0), so the original [`LICENSE`](https://github.com/younghwan91/kiwoom-client/blob/main/src/kiwoom_client/spec/LICENSE) and [`NOTICE`](https://github.com/younghwan91/kiwoom-client/blob/main/src/kiwoom_client/spec/NOTICE) ship with it ([source](https://github.com/younghwan91/kiwoom-client/blob/main/src/kiwoom_client/spec/SOURCE.md)).

<sub>Built by [Younghwan Chae (@younghwan91)](https://github.com/younghwan91) · Running daily in [quant-airflow](https://github.com/younghwan91/quant-airflow)</sub>
