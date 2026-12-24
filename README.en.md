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

<p align="center"><sub>182 domestic REST endpoints, 4 condition-search calls, and 19 real-time types across 15 modules. One tile, one endpoint.</sub></p>

<p align="center">
  <img alt="Demo mode: an agent summarizes the portfolio with get_portfolio, works out rebalance quantities with rebalance_plan, then previews an order with order_preview (synthetic data, nothing sent)" src="https://raw.githubusercontent.com/younghwan91/kiwoom-client/main/docs/images/demo-mock.gif" width="100%">
</p>

<p align="center"><sub><b>Demo mode</b> — the real MCP server started with <code>--demo</code> (synthetic data, no key), replaying tool calls from a script. No order is sent.</sub></p>

## Quick start

```bash
pip install kiwoom-client
kiwoom --demo quote 삼성전자                              # synthetic quote, no key
uvx --from 'kiwoom-client[mcp]' kiwoom-client-mcp --demo  # MCP server on synthetic data, no key
```

```python
from kiwoom_client import KiwoomAPI

api = KiwoomAPI.from_env(is_mock=True)  # use KiwoomAPI.demo() without a key
info = api.stock_info.basic_stock_info(stk_cd=api.stock_code("삼성전자"))
print(info["stk_nm"])
```

The access token is issued on the first call and refreshed before it expires. Get an app key and secret at the [Kiwoom REST API portal](https://openapi.kiwoom.com) and start on the mock server (`is_mock=True`) ([getting an API key](https://younghwan91.github.io/kiwoom-client/en/api-key/)). See [MCP server](https://younghwan91.github.io/kiwoom-client/en/mcp/) and [prompt library](https://younghwan91.github.io/kiwoom-client/en/prompts/) for Claude Code, Claude Desktop, Cursor, Codex, VS Code, Gemini CLI, and `--spec-only` mode.

## What it does

- **Cross-platform · sync/async**: REST-based so it runs on Windows, macOS, and Linux without COM/OCX, with `KiwoomAPI` and `AsyncKiwoomAPI` sharing the same endpoints.
- **Auto token and rate control**: Proactive token refresh, 401 reissue, and a per-TR rate limiter (1 req/s, burst 2) built in.
- **Pagination, parsing, and types**: `paginate_rows()` and `request_all()` follow `cont-yn`/`next-key` to the end, alongside `to_dataframe()`, `to_ohlcv()`, and `TypedKiwoomAPI` (303 REST response types).
- **Real-time WebSocket**: 19 domestic types (PING, reconnect, re-subscribe) and condition search, plus US real-time (FE, FT, F4, F5) and US condition search via `create_websocket(market="us")` (not yet verified live).
- **121 US-stock REST endpoints**: 10 modules as `api.us.<module>` (not yet verified live, not exposed as MCP tools). `api.us.order` and `ust31302` (currency exchange) execute live on a real account.
- **MCP server · OpenAPI 3.1**: 15 domestic modules, condition search, intent tools, `--demo` / `--spec-only`, and a live-order opt-in guard, plus an [OpenAPI 3.1 reference](https://younghwan91.github.io/kiwoom-client/en/openapi/) for 307 REST TRs.

Financial statements are handled by [fin-checkup](https://github.com/younghwan91/fin-checkup) — an MCP server that reads 17 financial ratios with their formulas, no DART API key needed.

## How it differs from the official SDK

Kiwoom publishes the official repository [Kiwoom-REST-API](https://github.com/Kiwoom-Securities/Kiwoom-REST-API) and the CLI `kiwoomcli` (PyPI `kwcli`). Both call the same REST API, so you can use them side by side.

| | Kiwoom official | kiwoom-client |
|---|---|---|
| Install · Python | `pip install kwcli` (CLI + `kiwoom` package, pandas required) · 3.13+ | `pip install kiwoom-client` (pandas optional) · 3.10+ |
| Calls | `get_client().fetch_page(api_id=..., path=..., body=...)` | One method per TR with `.pyi` autocomplete, sync · async |
| Without a key | API spec search MCP | Demo with synthetic prices and paper trades, `--spec-only` MCP |
| Coverage | 337 APIs (incl. 129 US stocks) | 182 domestic + 121 US REST (unverified live) + real-time · condition search + US real-time (4 types) and condition search (unverified live) |

Keys saved to the keychain by `kiwoomcli setup` work as-is after `pip install "kiwoom-client[keychain]"`: `KiwoomAPI.from_keychain(is_mock=True)`. Full comparison and porting `fetch_page` code are in [Compared with the official SDK](https://younghwan91.github.io/kiwoom-client/en/vs-official/).

## Installation and prerequisites

Requires Python **3.10+**. Install optional extras as needed:

```bash
pip install 'kiwoom-client[pandas]'    # adds to_dataframe()
pip install 'kiwoom-client[mcp]'       # adds the MCP server
pip install 'kiwoom-client[keychain]'  # read keys saved by kiwoomcli setup
```

- **`.env` and environment variables**: Put `KIWOOM_APP_KEY`, `KIWOOM_APP_SECRET`, and `KIWOOM_IS_MOCK=true` in `.env` (see [`.env.example`](https://github.com/younghwan91/kiwoom-client/blob/main/.env.example)) and read it with `KiwoomAPI.from_env(".env", is_mock=True)` or `kiwoom --env-file .env`. The file is never picked up on its own; give the MCP server its keys through the client config's `env` block or a profile (below).
- **Named account profiles**: Register accounts with `kiwoom profiles add paper --env-file ... --mock` and select them via `KiwoomAPI.from_profile("paper", is_mock=True)`, `kiwoom --profile paper`, or `kiwoom-client-mcp --profile paper` ([profiles guide](https://younghwan91.github.io/kiwoom-client/en/api-key/#several-accounts-profiles)).
- **Read-only CLI and diagnostics**: Query quotes with `kiwoom --env-file .env --mock quote 삼성전자` and check MCP setup with `uvx --from 'kiwoom-client[mcp]' kiwoom-client-mcp doctor`.

Live/mock URLs, constructor arguments (`rate_limit`, `token_cache`, `validate_params`), and the full environment variable table are in [Usage Guide — Key settings](https://younghwan91.github.io/kiwoom-client/en/guide/#key-settings) and [ARCHITECTURE.md](https://github.com/younghwan91/kiwoom-client/blob/main/ARCHITECTURE.md) (Korean).

## Caveats

- **Defaults to the live server**: `KiwoomAPI(...)` defaults to `is_mock=False`. Direct Python calls have no order guard, so pass `is_mock=True` while testing.
- **Mock trading supports KRX only**: Live and mock app keys are separate pairs; match `is_mock` to your key.
- **US stocks (`api.us.*`) are not yet verified against the live server**: Both the 121 REST methods and US real-time (`/api/us/websocket`, `create_websocket(market="us")` — FE, FT, F4, F5, condition search) come from Kiwoom's official spec and have not been checked against live responses. The MCP server does not expose US stocks.
- **WebSocket REAL item fields are unconfirmed**: LOGIN, PING, and REG are confirmed against the live server, while `item`/`values` field names need market-hours verification.
- **MCP live-order guard**: On a live server, order tools are not registered until `KIWOOM_MCP_ALLOW_LIVE_ORDERS=true`, and even then `order_preview` confirm tokens, limits, an allow-list, and de-duplication are enforced ([live-order guard](https://younghwan91.github.io/kiwoom-client/en/mcp/#live-order-guard)). To guard orders sent via Kiwoom's official MCP or plugin too, use [kiwoom-order-guard](https://github.com/younghwan91/kiwoom-order-guard) (Korean).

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
| [Usage Guide](https://younghwan91.github.io/kiwoom-client/en/guide/) | Accounts & orders, tick size, asyncio, DataFrame, WebSocket, pagination, rate limits, key settings, architecture, FAQ |
| [Getting an API key](https://younghwan91.github.io/kiwoom-client/en/api-key/) | API application, IP registration, mock keys, account profiles, common errors |
| [Endpoint reference](https://younghwan91.github.io/kiwoom-client/en/endpoints/) | All 182 domestic and 121 US-stock REST methods with api_id, URL, and Korean TR name |
| [OpenAPI 3.1 reference](https://younghwan91.github.io/kiwoom-client/en/openapi/) | OpenAPI 3.1 spec (`openapi.json`) for 307 REST TRs and interactive Redoc reference |
| [MCP server](https://younghwan91.github.io/kiwoom-client/en/mcp/) | Claude Code, Desktop, Cursor, Codex, VS Code, Gemini CLI setup, tool list, live-order guard |
| [Conveniences](https://younghwan91.github.io/kiwoom-client/en/convenience/) | Stock search, named codes, read-only CLI (`kiwoom call`), logging & timeouts |
| [Cookbook](https://younghwan91.github.io/kiwoom-client/en/cookbook/) | 10 runnable paper-trading recipes |
| [Why kiwoom-client](https://younghwan91.github.io/kiwoom-client/en/why/) · [Compared with the official SDK](https://younghwan91.github.io/kiwoom-client/en/vs-official/) · [Migrating from OpenAPI+](https://younghwan91.github.io/kiwoom-client/en/migration-from-openapi-plus/) | Comparisons and migration guides |
| [Troubleshooting](https://younghwan91.github.io/kiwoom-client/en/troubleshooting/) · [FAQ](https://younghwan91.github.io/kiwoom-client/en/faq/) | Fixes by error code and frequently asked questions |

## Contributing & support

- **Bugs & feature requests**: Open an issue in [GitHub Issues](https://github.com/younghwan91/kiwoom-client/issues).
- **Pull requests**: See [CONTRIBUTING.md](https://github.com/younghwan91/kiwoom-client/blob/main/CONTRIBUTING.md) for dev setup and rules.
- **Security**: Report live-order guard bypasses or key leaks privately via [SECURITY.md](https://github.com/younghwan91/kiwoom-client/blob/main/SECURITY.md).

## License

[MIT](https://github.com/younghwan91/kiwoom-client/blob/main/LICENSE) — an unofficial open-source project, not affiliated with or endorsed by Kiwoom Securities. "Kiwoom" is a trademark of Kiwoom Securities Co., Ltd.; this project is only a client for its public REST API.

The bundled TR catalog (`kiwoom_client/spec/catalog.json`) is converted from Kiwoom's official spec (Apache License 2.0), so the original [`LICENSE`](https://github.com/younghwan91/kiwoom-client/blob/main/src/kiwoom_client/spec/LICENSE) and [`NOTICE`](https://github.com/younghwan91/kiwoom-client/blob/main/src/kiwoom_client/spec/NOTICE) ship with it ([source](https://github.com/younghwan91/kiwoom-client/blob/main/src/kiwoom_client/spec/SOURCE.md)).

<sub>Built by [Younghwan Chae (@younghwan91)](https://github.com/younghwan91) · Running daily in [quant-airflow](https://github.com/younghwan91/quant-airflow)</sub>
