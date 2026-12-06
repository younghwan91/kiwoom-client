---
seo_title: "Kiwoom REST API field reference — request and response fields by TR"
description: "Request and response fields (ID, English and Korean name, required, length, description) of all 303 Kiwoom REST API TRs, by module, from Kiwoom's official spec."
---

<!-- Generated file — do not edit by hand. `python scripts/gen_docs.py` rebuilds it from the TR catalog (kiwoom_client.spec) and scripts/reference_en/*.json. -->

# Field reference

Request and response fields (field ID, name, required, length, description) for every REST endpoint. Click an api_id in a module table to jump to that TR.

- Data: a TR catalog converted from Kiwoom's official spec [`Kiwoom-Securities/Kiwoom-REST-API`](https://github.com/Kiwoom-Securities/Kiwoom-REST-API) at commit `9234fda` ([source and license](https://github.com/younghwan91/kiwoom-client/blob/main/src/kiwoom_client/spec/SOURCE.md))
- In code: `kiwoom_client.spec.get("ka10001")`, or keyword-argument completion in your IDE
- To check requests before sending: `KiwoomAPI(..., validate_params="warn")`

## Translation

Kiwoom publishes field names and descriptions in Korean only. The English **Name** column and English descriptions are this project's own translation, kept in [`scripts/reference_en/`](https://github.com/younghwan91/kiwoom-client/tree/main/scripts/reference_en): a field-name glossary keyed by field ID and a description table keyed by the Korean source text. The Korean name stays next to the English one, because a field ID can mean slightly different things in different TRs.

- Field names: 1943 of 1943 field IDs
- Descriptions: 510 of 510 distinct descriptions (4364 of 4364 fields)

| Module | Name | TRs |
|---|---|---:|
| [`api.account`](account.md) | Account | 33 |
| [`api.stock_info`](stock_info.md) | Stock Information | 31 |
| [`api.market`](market.md) | Market Condition | 25 |
| [`api.chart`](chart.md) | Chart | 21 |
| [`api.order`](order.md) | Order | 8 |
| [`api.credit_order`](credit_order.md) | Credit Order | 4 |
| [`api.ranking`](ranking.md) | Ranking | 23 |
| [`api.sector`](sector.md) | Sector | 6 |
| [`api.foreign_institution`](foreign_institution.md) | Foreign/Institution | 4 |
| [`api.short_selling`](short_selling.md) | Short Selling | 1 |
| [`api.slb`](slb.md) | Stock Lending & Borrowing | 4 |
| [`api.theme`](theme.md) | Theme | 2 |
| [`api.elw`](elw.md) | ELW | 11 |
| [`api.etf`](etf.md) | ETF | 9 |
| [`api.us.account`](us_account.md) | US Account | 28 |
| [`api.us.stock_info`](us_stock_info.md) | US Stock info | 33 |
| [`api.us.market`](us_market.md) | US Market | 5 |
| [`api.us.chart`](us_chart.md) | US Chart | 7 |
| [`api.us.order`](us_order.md) | US Order | 5 |
| [`api.us.ranking`](us_ranking.md) | US Ranking | 35 |
| [`api.us.sector`](us_sector.md) | US Sector | 2 |
| [`api.us.investment_info`](us_investment_info.md) | US Investment info | 1 |
| [`api.us.watchlist`](us_watchlist.md) | US Watchlist | 2 |
| [`api.us.currency_exchange`](us_currency_exchange.md) | US Currency exchange | 3 |
