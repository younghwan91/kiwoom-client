# 소스 파일별 코드 리뷰

`src/kiwoom_client/` 의 소스 파일마다 1:1 로 대응하는 심층 리뷰·데이터 흐름 명세다. 경로는 원본 경로를 그대로 따른다
(`src/kiwoom_client/auth.py` → `src/kiwoom_client/auth.py.md`). 2026-12-07 `main` f76a171 기준이며, 코드를 바꾸면
줄 번호가 어긋날 수 있다. 사이트에는 싣지 않는 작업 기록이다(`mkdocs.yml` 의 `exclude_docs`).

각 문서의 절: 역할 · 공개 인터페이스 · 데이터 흐름 · 의존 관계 · 함수·클래스별 상세 · 동시성·오류 처리 · 리뷰 소견 · 관련 테스트.
전체 구조는 레포 루트의 `ARCHITECTURE.md`, 우선순위를 매긴 소견은 `AUDIT_MASTER.md`·`ROADMAP.md` 에 있다.

## 목록

- `src/kiwoom_client/auth.py.md`
- `src/kiwoom_client/base.py.md`
- `src/kiwoom_client/cli.py.md`
- `src/kiwoom_client/codes.py.md`
- `src/kiwoom_client/_console.py.md`
- `src/kiwoom_client/demo/backend.py.md`
- `src/kiwoom_client/demo/__init__.py.md`
- `src/kiwoom_client/demo/market.py.md`
- `src/kiwoom_client/demo/paper.py.md`
- `src/kiwoom_client/demo/websocket.py.md`
- `src/kiwoom_client/domestic/account.py.md`
- `src/kiwoom_client/domestic/chart.py.md`
- `src/kiwoom_client/domestic/condition_search.py.md`
- `src/kiwoom_client/domestic/credit_order.py.md`
- `src/kiwoom_client/domestic/elw.py.md`
- `src/kiwoom_client/domestic/etf.py.md`
- `src/kiwoom_client/domestic/foreign_institution.py.md`
- `src/kiwoom_client/domestic/__init__.py.md`
- `src/kiwoom_client/domestic/market.py.md`
- `src/kiwoom_client/domestic/order.py.md`
- `src/kiwoom_client/domestic/ranking.py.md`
- `src/kiwoom_client/domestic/sector.py.md`
- `src/kiwoom_client/domestic/short_selling.py.md`
- `src/kiwoom_client/domestic/slb.py.md`
- `src/kiwoom_client/domestic/stock_info.py.md`
- `src/kiwoom_client/domestic/theme.py.md`
- `src/kiwoom_client/_env.py.md`
- `src/kiwoom_client/_errors.py.md`
- `src/kiwoom_client/errors.py.md`
- `src/kiwoom_client/__init__.py.md`
- `src/kiwoom_client/__main__.py.md`
- `src/kiwoom_client/mcp/annotations.py.md`
- `src/kiwoom_client/mcp/client_config.py.md`
- `src/kiwoom_client/mcp/cli.py.md`
- `src/kiwoom_client/mcp/codes.py.md`
- `src/kiwoom_client/mcp/condition_search_session.py.md`
- `src/kiwoom_client/mcp/demo.py.md`
- `src/kiwoom_client/mcp/discovery.py.md`
- `src/kiwoom_client/mcp/doctor.py.md`
- `src/kiwoom_client/mcp/guard.py.md`
- `src/kiwoom_client/mcp/helpers.py.md`
- `src/kiwoom_client/mcp/__init__.py.md`
- `src/kiwoom_client/mcp/intents/chart.py.md`
- `src/kiwoom_client/mcp/intents/common.py.md`
- `src/kiwoom_client/mcp/intents/conditions.py.md`
- `src/kiwoom_client/mcp/intents/flow.py.md`
- `src/kiwoom_client/mcp/intents/__init__.py.md`
- `src/kiwoom_client/mcp/intents/limits.py.md`
- `src/kiwoom_client/mcp/intents/lookup.py.md`
- `src/kiwoom_client/mcp/intents/movers.py.md`
- `src/kiwoom_client/mcp/intents/normalize.py.md`
- `src/kiwoom_client/mcp/intents/orders.py.md`
- `src/kiwoom_client/mcp/intents/portfolio.py.md`
- `src/kiwoom_client/mcp/intents/quotes.py.md`
- `src/kiwoom_client/mcp/intents/rebalance.py.md`
- `src/kiwoom_client/mcp/intents/registry.py.md`
- `src/kiwoom_client/mcp/intents/resolve.py.md`
- `src/kiwoom_client/mcp/intents/watch.py.md`
- `src/kiwoom_client/mcp/local_tools.py.md`
- `src/kiwoom_client/mcp/__main__.py.md`
- `src/kiwoom_client/mcp/masking.py.md`
- `src/kiwoom_client/mcp/modes.py.md`
- `src/kiwoom_client/mcp/order_preview.py.md`
- `src/kiwoom_client/mcp/orders/audit.py.md`
- `src/kiwoom_client/mcp/orders/checks.py.md`
- `src/kiwoom_client/mcp/orders/confirm.py.md`
- `src/kiwoom_client/mcp/orders/fields.py.md`
- `src/kiwoom_client/mcp/orders/gate.py.md`
- `src/kiwoom_client/mcp/orders/__init__.py.md`
- `src/kiwoom_client/mcp/orders/policy.py.md`
- `src/kiwoom_client/mcp/orders/tools.py.md`
- `src/kiwoom_client/mcp/resources.py.md`
- `src/kiwoom_client/mcp/response_size.py.md`
- `src/kiwoom_client/mcp/schema.py.md`
- `src/kiwoom_client/mcp/server.py.md`
- `src/kiwoom_client/mcp/toolsets.py.md`
- `src/kiwoom_client/mcp/tools.py.md`
- `src/kiwoom_client/parsing.py.md`
- `src/kiwoom_client/rate_limiter.py.md`
- `src/kiwoom_client/_redact.py.md`
- `src/kiwoom_client/_registry.py.md`
- `src/kiwoom_client/spec/__init__.py.md`
- `src/kiwoom_client/spec/responses.py.md`
- `src/kiwoom_client/spec/validation.py.md`
- `src/kiwoom_client/stocks.py.md`
- `src/kiwoom_client/tick_size.py.md`
- `src/kiwoom_client/_token_file.py.md`
- `src/kiwoom_client/websocket.py.md`
