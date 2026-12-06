---
seo_title: "키움 REST API 엔드포인트 전체 목록 — 국내 TR 182개·미국주식 121개·조건검색·실시간"
description: "kiwoom-client 가 감싼 키움증권 REST API 국내주식 182개·미국주식 121개(api_id·한글 TR 이름·파이썬 메서드·MCP 도구 이름), 조건검색 4종, 실시간 시세 19종을 코드에서 뽑은 표."
---

# 엔드포인트 전체 목록 (Endpoint reference)

<!-- 자동 생성 파일 — 손으로 고치지 마세요. `python scripts/gen_docs.py` 로 다시 만듭니다. -->

kiwoom-client 가 감싼 키움 REST API 국내주식 **182개**·미국주식 **121개**, 조건검색 **4종**, 실시간 시세 **19종**을 코드에서 그대로 뽑은 표입니다.

- **api_id** 는 키움 공식 가이드의 TR 코드(`ka10001` 등)와 같습니다. 이 페이지에서 `Ctrl+F` 로 api_id·한글 TR 이름·메서드 이름 어느 것으로든 찾을 수 있습니다.
- 모든 REST 메서드는 시그니처가 같습니다: `(cont_yn="N", next_key="", **요청필드)`. 요청 필드는 키워드 인자로 그대로 넘기면 본문(JSON)이 됩니다 — api_id 를 누르면 그 TR 의 요청·응답 필드가 있는 [필드 레퍼런스](reference/index.md)로 갑니다 (원문: [키움 REST API 가이드](https://openapi.kiwoom.com/guide/apiguide)).
- **MCP 도구 이름**은 `<모듈>_<메서드>` 입니다 (예: `stock_info_basic_stock_info`). 미국주식(`api.us.*`)은 MCP 도구가 아닙니다.
- ⚠️ 표시는 **실주문**(미국주식은 환전 신청 포함)입니다. `is_mock=False`(기본값) 로 부르면 실계좌에서 체결됩니다.
- 미국주식(`api.us.*`)은 **실서버 미검증**입니다 — not yet verified against the live server.

```python
from kiwoom_client import KiwoomAPI

api = KiwoomAPI(app_key="...", app_secret="...", is_mock=True)
info = api.stock_info.basic_stock_info(stk_cd="005930")  # ka10001
```

## 모듈 요약

| 모듈 | 이름 | 개수 | URL |
|---|---|---:|---|
| [`api.account`](#account) | 계좌 (Account) | 33 | `/api/dostk/acnt` |
| [`api.stock_info`](#stock_info) | 종목정보 (Stock info) | 31 | `/api/dostk/stkinfo` |
| [`api.market`](#market) | 시세 (Market) | 25 | `/api/dostk/mrkcond` |
| [`api.chart`](#chart) | 차트 (Chart) | 21 | `/api/dostk/chart` |
| [`api.order`](#order) | 주문 (Order) | 8 | `/api/dostk/ordr` |
| [`api.credit_order`](#credit_order) | 신용주문 (Credit order) | 4 | `/api/dostk/crdordr` |
| [`api.ranking`](#ranking) | 순위정보 (Ranking) | 23 | `/api/dostk/rkinfo` |
| [`api.sector`](#sector) | 업종 (Sector) | 6 | `/api/dostk/sect` |
| [`api.foreign_institution`](#foreign_institution) | 기관/외국인 (Foreign / institution) | 4 | `/api/dostk/frgnistt` |
| [`api.short_selling`](#short_selling) | 공매도 (Short selling) | 1 | `/api/dostk/shsa` |
| [`api.slb`](#slb) | 대차거래 (Stock lending & borrowing) | 4 | `/api/dostk/slb` |
| [`api.theme`](#theme) | 테마 (Theme) | 2 | `/api/dostk/thme` |
| [`api.condition_search`](#condition_search) | 조건검색 (Condition search) | 4 | WebSocket (`trnm`) |
| [`api.elw`](#elw) | ELW | 11 | `/api/dostk/elw` |
| [`api.etf`](#etf) | ETF | 9 | `/api/dostk/etf` |
| [`api.us.account`](#us-account) | 미국주식 계좌 (US account) | 28 | `/api/us/acnt` |
| [`api.us.stock_info`](#us-stock_info) | 미국주식 종목정보 (US stock info) | 33 | `/api/us/stkinfo` |
| [`api.us.market`](#us-market) | 미국주식 시세 (US market) | 5 | `/api/us/mrkcond` |
| [`api.us.chart`](#us-chart) | 미국주식 차트 (US chart) | 7 | `/api/us/chart` |
| [`api.us.order`](#us-order) | 미국주식 주문 (US order) | 5 | `/api/us/ordr` |
| [`api.us.ranking`](#us-ranking) | 미국주식 순위정보 (US ranking) | 35 | `/api/us/rkinfo` |
| [`api.us.sector`](#us-sector) | 미국주식 업종 (US sector) | 2 | `/api/us/sect` |
| [`api.us.investment_info`](#us-investment_info) | 미국주식 투자정보 (US investment info) | 1 | `/api/us/invtinfo` |
| [`api.us.watchlist`](#us-watchlist) | 미국주식 관심종목 (US watchlist) | 2 | `/api/us/watchlist` |
| [`api.us.currency_exchange`](#us-currency_exchange) | 미국주식 환전 (US currency exchange) | 3 | `/api/us/exchange` |
| [`api.create_websocket()`](#realtime) | 실시간 시세 (Real-time) | 19 | WebSocket (`REG`) |

<a id="account"></a>

## `api.account` — 계좌 (Account)

URL: `POST /api/dostk/acnt`

| api_id | 메서드 | 이름 | English |
|---|---|---|---|
| [`ka00001`](reference/account.md#ka00001) | `api.account.account_number_inquiry()` | 계좌번호조회 | Account Number Inquiry |
| [`ka01690`](reference/account.md#ka01690) | `api.account.daily_balance_return_rate()` | 일별잔고수익률 | Daily Balance Return Rate |
| [`ka10072`](reference/account.md#ka10072) | `api.account.realized_profit_by_date()` | 일자별종목별실현손익요청_일자 | Realized Profit by Date per Stock |
| [`ka10073`](reference/account.md#ka10073) | `api.account.realized_profit_by_period()` | 일자별종목별실현손익요청_기간 | Realized Profit by Period per Stock |
| [`ka10074`](reference/account.md#ka10074) | `api.account.daily_realized_profit()` | 일별실현손익요청 | Daily Realized Profit |
| [`ka10075`](reference/account.md#ka10075) | `api.account.unfilled_orders()` | 미체결요청 | Unfilled Orders |
| [`ka10076`](reference/account.md#ka10076) | `api.account.filled_orders()` | 체결요청 | Filled Orders History |
| [`ka10077`](reference/account.md#ka10077) | `api.account.today_realized_profit_detail()` | 당일실현손익상세요청 | Today Realized Profit Detail |
| [`ka10085`](reference/account.md#ka10085) | `api.account.account_return_rate()` | 계좌수익률요청 | Account Return Rate |
| [`ka10088`](reference/account.md#ka10088) | `api.account.unfilled_split_order_detail()` | 미체결 분할주문 상세 | Unfilled Split Order Detail |
| [`ka10170`](reference/account.md#ka10170) | `api.account.today_trading_journal()` | 당일매매일지요청 | Today Trading Journal |
| [`kt00001`](reference/account.md#kt00001) | `api.account.deposit_detail()` | 예수금상세현황요청 | Deposit Detail Status |
| [`kt00002`](reference/account.md#kt00002) | `api.account.daily_estimated_deposit()` | 일별추정예탁자산현황요청 | Daily Estimated Deposit Asset Status |
| [`kt00003`](reference/account.md#kt00003) | `api.account.estimated_asset()` | 추정자산조회요청 | Estimated Asset Inquiry |
| [`kt00004`](reference/account.md#kt00004) | `api.account.account_evaluation()` | 계좌평가현황요청 | Account Evaluation Status |
| [`kt00005`](reference/account.md#kt00005) | `api.account.filled_position()` | 체결잔고요청 | Filled Position Balance |
| [`kt00007`](reference/account.md#kt00007) | `api.account.order_execution_detail()` | 계좌별주문체결내역상세요청 | Account Order Execution Detail |
| [`kt00008`](reference/account.md#kt00008) | `api.account.next_day_settlement()` | 계좌별익일결제예정내역요청 | Next Day Settlement Schedule |
| [`kt00009`](reference/account.md#kt00009) | `api.account.order_execution_status()` | 계좌별주문체결현황요청 | Account Order Execution Status |
| [`kt00010`](reference/account.md#kt00010) | `api.account.withdrawable_amount()` | 주문인출가능금액요청 | Withdrawable Order Amount |
| [`kt00011`](reference/account.md#kt00011) | `api.account.orderable_qty_by_margin()` | 증거금율별주문가능수량조회요청 | Orderable Quantity by Margin Rate |
| [`kt00012`](reference/account.md#kt00012) | `api.account.orderable_qty_by_credit()` | 신용보증금율별주문가능수량조회요청 | Orderable Quantity by Credit Margin Rate |
| [`kt00013`](reference/account.md#kt00013) | `api.account.margin_detail()` | 증거금세부내역조회요청 | Margin Detail Inquiry |
| [`kt00015`](reference/account.md#kt00015) | `api.account.comprehensive_transaction_history()` | 위탁종합거래내역요청 | Comprehensive Transaction History |
| [`kt00016`](reference/account.md#kt00016) | `api.account.daily_return_detail()` | 일별계좌수익률상세현황요청 | Daily Account Return Rate Detail |
| [`kt00017`](reference/account.md#kt00017) | `api.account.today_account_status()` | 계좌별당일현황요청 | Today Account Status by Account |
| [`kt00018`](reference/account.md#kt00018) | `api.account.evaluation_balance_detail()` | 계좌평가잔고내역요청 | Account Evaluation Balance Detail |
| [`kt50020`](reference/account.md#kt50020) | `api.account.gold_spot_balance()` | 금현물 잔고확인 | Gold Spot Balance |
| [`kt50021`](reference/account.md#kt50021) | `api.account.gold_spot_deposit()` | 금현물 예수금 | Gold Spot Deposit |
| [`kt50030`](reference/account.md#kt50030) | `api.account.gold_spot_order_execution_all()` | 금현물 주문체결전체조회 | Gold Spot All Order Execution |
| [`kt50031`](reference/account.md#kt50031) | `api.account.gold_spot_order_execution()` | 금현물 주문체결조회 | Gold Spot Order Execution |
| [`kt50032`](reference/account.md#kt50032) | `api.account.gold_spot_transaction_history()` | 금현물 거래내역조회 | Gold Spot Transaction History |
| [`kt50075`](reference/account.md#kt50075) | `api.account.gold_spot_unfilled_orders()` | 금현물 미체결조회 | Gold Spot Unfilled Orders |

<a id="stock_info"></a>

## `api.stock_info` — 종목정보 (Stock info)

URL: `POST /api/dostk/stkinfo`

| api_id | 메서드 | 이름 | English |
|---|---|---|---|
| [`ka00198`](reference/stock_info.md#ka00198) | `api.stock_info.realtime_stock_inquiry_rank()` | 실시간종목조회순위 | Real-time Stock Inquiry Ranking |
| [`ka10001`](reference/stock_info.md#ka10001) | `api.stock_info.basic_stock_info()` | 종목기본정보요청 | Basic Stock Info |
| [`ka10002`](reference/stock_info.md#ka10002) | `api.stock_info.stock_trading_agent()` | 종목거래원요청 | Stock Trading Agent |
| [`ka10003`](reference/stock_info.md#ka10003) | `api.stock_info.execution_info()` | 체결정보요청 | Execution Info |
| [`ka10013`](reference/stock_info.md#ka10013) | `api.stock_info.credit_trading_trend()` | 신용매매동향요청 | Credit Trading Trend |
| [`ka10015`](reference/stock_info.md#ka10015) | `api.stock_info.daily_transaction_detail()` | 일별거래상세요청 | Daily Transaction Detail |
| [`ka10016`](reference/stock_info.md#ka10016) | `api.stock_info.new_high_low()` | 신고저가요청 | New High/Low |
| [`ka10017`](reference/stock_info.md#ka10017) | `api.stock_info.upper_lower_limit()` | 상하한가요청 | Upper/Lower Limit Price |
| [`ka10018`](reference/stock_info.md#ka10018) | `api.stock_info.near_high_low()` | 고저근접요청 | Near High/Low |
| [`ka10019`](reference/stock_info.md#ka10019) | `api.stock_info.rapid_price_change()` | 급등락요청 | Rapid Price Change |
| [`ka10024`](reference/stock_info.md#ka10024) | `api.stock_info.trading_volume_update()` | 거래량갱신요청 | Trading Volume Update |
| [`ka10025`](reference/stock_info.md#ka10025) | `api.stock_info.volume_concentration()` | 매물대집중요청 | Volume Concentration |
| [`ka10026`](reference/stock_info.md#ka10026) | `api.stock_info.high_low_per()` | 고저PER요청 | High/Low PER |
| [`ka10028`](reference/stock_info.md#ka10028) | `api.stock_info.change_rate_vs_opening()` | 시가대비등락률요청 | Change Rate vs Opening Price |
| [`ka10043`](reference/stock_info.md#ka10043) | `api.stock_info.trading_agent_supply_demand()` | 거래원매물대분석요청 | Trading Agent Supply/Demand Trend Analysis |
| [`ka10052`](reference/stock_info.md#ka10052) | `api.stock_info.trading_agent_instant_volume()` | 거래원순간거래량요청 | Trading Agent Instant Volume |
| [`ka10054`](reference/stock_info.md#ka10054) | `api.stock_info.vi_triggered_stocks()` | 변동성완화장치발동종목요청 | VI Triggered Stocks |
| [`ka10055`](reference/stock_info.md#ka10055) | `api.stock_info.today_vs_yesterday_volume()` | 당일전일체결량요청 | Today vs Yesterday Execution Volume |
| [`ka10058`](reference/stock_info.md#ka10058) | `api.stock_info.daily_trading_by_investor()` | 투자자별일별매매종목요청 | Daily Trading by Investor |
| [`ka10059`](reference/stock_info.md#ka10059) | `api.stock_info.investor_institution_by_stock()` | 투자자기관별종목별요청 | Investor/Institution by Stock |
| [`ka10061`](reference/stock_info.md#ka10061) | `api.stock_info.investor_institution_aggregate()` | 종목별투자자기관별합계요청 | Investor/Institution by Stock Aggregate |
| [`ka10084`](reference/stock_info.md#ka10084) | `api.stock_info.today_vs_yesterday_execution()` | 당일전일체결요청 | Today vs Yesterday Execution |
| [`ka10095`](reference/stock_info.md#ka10095) | `api.stock_info.watchlist_stock_info()` | 관심종목정보요청 | Watchlist Stock Info |
| [`ka10099`](reference/stock_info.md#ka10099) | `api.stock_info.stock_info_list()` | 종목정보 리스트 | Stock Info List |
| [`ka10100`](reference/stock_info.md#ka10100) | `api.stock_info.stock_info_inquiry()` | 종목정보 조회 | Stock Info Inquiry |
| [`ka10101`](reference/stock_info.md#ka10101) | `api.stock_info.industry_code_list()` | 업종코드 리스트 | Industry Code List |
| [`ka10102`](reference/stock_info.md#ka10102) | `api.stock_info.member_company_list()` | 회원사 리스트 | Member Company List |
| [`ka90003`](reference/stock_info.md#ka90003) | `api.stock_info.program_buy_top50()` | 프로그램순매수상위50요청 | Program Buy Top 50 |
| [`ka90004`](reference/stock_info.md#ka90004) | `api.stock_info.program_trading_by_stock()` | 종목별프로그램매매현황요청 | Program Trading by Stock |
| [`kt20016`](reference/stock_info.md#kt20016) | `api.stock_info.margin_loan_available_stocks()` | 신용융자 가능종목요청 | Margin Loan Available Stocks |
| [`kt20017`](reference/stock_info.md#kt20017) | `api.stock_info.margin_loan_inquiry()` | 신용융자 가능문의 | Margin Loan Inquiry |

<a id="market"></a>

## `api.market` — 시세 (Market)

URL: `POST /api/dostk/mrkcond`

| api_id | 메서드 | 이름 | English |
|---|---|---|---|
| [`ka10004`](reference/market.md#ka10004) | `api.market.stock_quote()` | 주식호가요청 | Stock Quote |
| [`ka10005`](reference/market.md#ka10005) | `api.market.stock_daily_weekly_monthly()` | 주식일주월시분요청 | Stock Daily/Weekly/Monthly by Time |
| [`ka10006`](reference/market.md#ka10006) | `api.market.stock_minute_price()` | 주식시분요청 | Stock Minute Price |
| [`ka10007`](reference/market.md#ka10007) | `api.market.order_book_info()` | 시세표성정보요청 | Order Book Info |
| [`ka10011`](reference/market.md#ka10011) | `api.market.rights_issue_price()` | 신주인수권전체시세요청 | Rights Issue Price |
| [`ka10044`](reference/market.md#ka10044) | `api.market.daily_institutional_trading()` | 일별기관매매종목요청 | Daily Institutional Trading by Stock |
| [`ka10045`](reference/market.md#ka10045) | `api.market.institutional_trading_trend()` | 종목별기관매매추이요청 | Institutional Trading Trend by Stock |
| [`ka10046`](reference/market.md#ka10046) | `api.market.hourly_execution_strength()` | 체결강도추이시간별요청 | Hourly Execution Strength |
| [`ka10047`](reference/market.md#ka10047) | `api.market.daily_execution_strength()` | 체결강도추이일별요청 | Daily Execution Strength |
| [`ka10063`](reference/market.md#ka10063) | `api.market.intraday_investor_trading()` | 장중투자자별매매요청 | Intraday Investor Trading by Time Slot |
| [`ka10066`](reference/market.md#ka10066) | `api.market.after_hours_investor_trading()` | 장마감후투자자별매매요청 | After-Hours Investor Trading |
| [`ka10078`](reference/market.md#ka10078) | `api.market.broker_stock_trading_trend()` | 증권사별종목매매동향요청 | Broker Stock Trading Trend |
| [`ka10086`](reference/market.md#ka10086) | `api.market.daily_stock_price()` | 일자별주가요청 | Daily Stock Price |
| [`ka10087`](reference/market.md#ka10087) | `api.market.after_hours_single_price()` | 시간외단일가요청 | After-Hours Single Price |
| [`ka50010`](reference/market.md#ka50010) | `api.market.gold_spot_execution_trend()` | 금현물체결추이 | Gold Spot Execution Trend |
| [`ka50012`](reference/market.md#ka50012) | `api.market.gold_spot_daily_trend()` | 금현물일별추이 | Gold Spot Daily Trend |
| [`ka50087`](reference/market.md#ka50087) | `api.market.gold_spot_expected_execution()` | 금현물예상체결 | Gold Spot Expected Execution |
| [`ka50100`](reference/market.md#ka50100) | `api.market.gold_spot_price_info()` | 금현물 시세정보 | Gold Spot Price Info |
| [`ka50101`](reference/market.md#ka50101) | `api.market.gold_spot_order_book()` | 금현물 호가 | Gold Spot Order Book |
| [`ka90005`](reference/market.md#ka90005) | `api.market.program_trading_by_time()` | 프로그램매매추이요청 시간대별 | Program Trading by Time Slot |
| [`ka90006`](reference/market.md#ka90006) | `api.market.program_arbitrage_balance()` | 프로그램매매차익잔고추이요청 | Program Arbitrage Balance Trend |
| [`ka90007`](reference/market.md#ka90007) | `api.market.cumulative_program_trading()` | 프로그램매매누적추이요청 | Cumulative Program Trading Trend |
| [`ka90008`](reference/market.md#ka90008) | `api.market.program_trading_by_stock_time()` | 종목시간별프로그램매매추이요청 | Program Trading by Stock and Time Slot |
| [`ka90010`](reference/market.md#ka90010) | `api.market.program_trading_by_date()` | 프로그램매매추이요청 일자별 | Program Trading by Date |
| [`ka90013`](reference/market.md#ka90013) | `api.market.program_trading_by_stock_day()` | 종목일별프로그램매매추이요청 | Program Trading by Stock and Day |

<a id="chart"></a>

## `api.chart` — 차트 (Chart)

URL: `POST /api/dostk/chart`

| api_id | 메서드 | 이름 | English |
|---|---|---|---|
| [`ka10060`](reference/chart.md#ka10060) | `api.chart.investor_institution_chart()` | 종목별투자자기관별차트요청 | Investor/Institution Chart by Stock |
| [`ka10064`](reference/chart.md#ka10064) | `api.chart.intraday_investor_chart()` | 시간대별투자자매매차트요청 | Intraday Investor Trading Chart by Time Slot |
| [`ka10079`](reference/chart.md#ka10079) | `api.chart.stock_tick_chart()` | 주식틱차트요청 | Stock Tick Chart |
| [`ka10080`](reference/chart.md#ka10080) | `api.chart.stock_minute_chart()` | 주식분봉차트요청 | Stock Minute Chart |
| [`ka10081`](reference/chart.md#ka10081) | `api.chart.stock_daily_chart()` | 주식일봉차트요청 | Stock Daily Chart |
| [`ka10082`](reference/chart.md#ka10082) | `api.chart.stock_weekly_chart()` | 주식주봉차트요청 | Stock Weekly Chart |
| [`ka10083`](reference/chart.md#ka10083) | `api.chart.stock_monthly_chart()` | 주식월봉차트요청 | Stock Monthly Chart |
| [`ka10094`](reference/chart.md#ka10094) | `api.chart.stock_yearly_chart()` | 주식년봉차트요청 | Stock Yearly Chart |
| [`ka20004`](reference/chart.md#ka20004) | `api.chart.industry_tick_chart()` | 업종틱차트요청 | Industry Tick Chart |
| [`ka20005`](reference/chart.md#ka20005) | `api.chart.industry_minute_chart()` | 업종분봉차트요청 | Industry Minute Chart |
| [`ka20006`](reference/chart.md#ka20006) | `api.chart.industry_daily_chart()` | 업종일봉차트요청 | Industry Daily Chart |
| [`ka20007`](reference/chart.md#ka20007) | `api.chart.industry_weekly_chart()` | 업종주봉차트요청 | Industry Weekly Chart |
| [`ka20008`](reference/chart.md#ka20008) | `api.chart.industry_monthly_chart()` | 업종월봉차트요청 | Industry Monthly Chart |
| [`ka20019`](reference/chart.md#ka20019) | `api.chart.industry_yearly_chart()` | 업종년봉차트요청 | Industry Yearly Chart |
| [`ka50079`](reference/chart.md#ka50079) | `api.chart.gold_spot_tick_chart()` | 금현물틱차트조회요청 | Gold Spot Tick Chart |
| [`ka50080`](reference/chart.md#ka50080) | `api.chart.gold_spot_minute_chart()` | 금현물분봉차트조회요청 | Gold Spot Minute Chart |
| [`ka50081`](reference/chart.md#ka50081) | `api.chart.gold_spot_daily_chart()` | 금현물일봉차트조회요청 | Gold Spot Daily Chart |
| [`ka50082`](reference/chart.md#ka50082) | `api.chart.gold_spot_weekly_chart()` | 금현물주봉차트조회요청 | Gold Spot Weekly Chart |
| [`ka50083`](reference/chart.md#ka50083) | `api.chart.gold_spot_monthly_chart()` | 금현물월봉차트조회요청 | Gold Spot Monthly Chart |
| [`ka50091`](reference/chart.md#ka50091) | `api.chart.gold_spot_intraday_tick_chart()` | 금현물당일틱차트조회요청 | Gold Spot Intraday Tick Chart |
| [`ka50092`](reference/chart.md#ka50092) | `api.chart.gold_spot_intraday_minute_chart()` | 금현물당일분봉차트조회요청 | Gold Spot Intraday Minute Chart |

<a id="order"></a>

## `api.order` — 주문 (Order)

URL: `POST /api/dostk/ordr`

> ⚠️ **실주문 모듈입니다.** `is_mock=False`(기본값)면 실계좌에 주문이 나갑니다. MCP 서버는 실전 계좌에서 `KIWOOM_MCP_ALLOW_LIVE_ORDERS=true` 가 아니면 이 도구들을 등록하지 않지만, 파이썬에서 직접 부르는 호출은 막지 않습니다.

| api_id | 메서드 | 이름 | English |
|---|---|---|---|
| [`kt10000`](reference/order.md#kt10000) | ⚠️ `api.order.buy_order()` | 주식매수주문 | Stock Buy Order |
| [`kt10001`](reference/order.md#kt10001) | ⚠️ `api.order.sell_order()` | 주식매도주문 | Stock Sell Order |
| [`kt10002`](reference/order.md#kt10002) | ⚠️ `api.order.modify_order()` | 주식정정주문 | Stock Modify Order |
| [`kt10003`](reference/order.md#kt10003) | ⚠️ `api.order.cancel_order()` | 주식취소주문 | Stock Cancel Order |
| [`kt50000`](reference/order.md#kt50000) | ⚠️ `api.order.gold_spot_buy_order()` | 금현물 매수주문 | Gold Spot Buy Order |
| [`kt50001`](reference/order.md#kt50001) | ⚠️ `api.order.gold_spot_sell_order()` | 금현물 매도주문 | Gold Spot Sell Order |
| [`kt50002`](reference/order.md#kt50002) | ⚠️ `api.order.gold_spot_modify_order()` | 금현물 정정주문 | Gold Spot Modify Order |
| [`kt50003`](reference/order.md#kt50003) | ⚠️ `api.order.gold_spot_cancel_order()` | 금현물 취소주문 | Gold Spot Cancel Order |

<a id="credit_order"></a>

## `api.credit_order` — 신용주문 (Credit order)

URL: `POST /api/dostk/crdordr`

> ⚠️ **실주문 모듈입니다.** `is_mock=False`(기본값)면 실계좌에 주문이 나갑니다. MCP 서버는 실전 계좌에서 `KIWOOM_MCP_ALLOW_LIVE_ORDERS=true` 가 아니면 이 도구들을 등록하지 않지만, 파이썬에서 직접 부르는 호출은 막지 않습니다.

| api_id | 메서드 | 이름 | English |
|---|---|---|---|
| [`kt10006`](reference/credit_order.md#kt10006) | ⚠️ `api.credit_order.margin_buy_order()` | 신용매수주문 | Credit Margin Buy Order |
| [`kt10007`](reference/credit_order.md#kt10007) | ⚠️ `api.credit_order.margin_sell_order()` | 신용매도주문 | Credit Margin Sell Order |
| [`kt10008`](reference/credit_order.md#kt10008) | ⚠️ `api.credit_order.margin_modify_order()` | 신용정정주문 | Credit Margin Modify Order |
| [`kt10009`](reference/credit_order.md#kt10009) | ⚠️ `api.credit_order.margin_cancel_order()` | 신용취소주문 | Credit Margin Cancel Order |

<a id="ranking"></a>

## `api.ranking` — 순위정보 (Ranking)

URL: `POST /api/dostk/rkinfo`

| api_id | 메서드 | 이름 | English |
|---|---|---|---|
| [`ka10020`](reference/ranking.md#ka10020) | `api.ranking.top_order_book_volume()` | 호가잔량상위요청 | Top Order Book Volume |
| [`ka10021`](reference/ranking.md#ka10021) | `api.ranking.sudden_order_book_increase()` | 호가잔량급증요청 | Sudden Order Book Increase |
| [`ka10022`](reference/ranking.md#ka10022) | `api.ranking.sudden_order_ratio_increase()` | 잔량율급증요청 | Sudden Order Ratio Increase |
| [`ka10023`](reference/ranking.md#ka10023) | `api.ranking.sudden_volume_increase()` | 거래량급증요청 | Sudden Volume Increase |
| [`ka10027`](reference/ranking.md#ka10027) | `api.ranking.top_change_rate()` | 전일대비등락률상위요청 | Top Change Rate vs Previous Day |
| [`ka10029`](reference/ranking.md#ka10029) | `api.ranking.top_expected_change_rate()` | 예상체결등락률상위요청 | Top Expected Execution Change Rate |
| [`ka10030`](reference/ranking.md#ka10030) | `api.ranking.top_volume_today()` | 당일거래량상위요청 | Top Volume Today |
| [`ka10031`](reference/ranking.md#ka10031) | `api.ranking.top_volume_yesterday()` | 전일거래량상위요청 | Top Volume Yesterday |
| [`ka10032`](reference/ranking.md#ka10032) | `api.ranking.top_trading_value()` | 거래대금상위요청 | Top Trading Value |
| [`ka10033`](reference/ranking.md#ka10033) | `api.ranking.top_credit_ratio()` | 신용비율상위요청 | Top Credit Ratio |
| [`ka10034`](reference/ranking.md#ka10034) | `api.ranking.top_foreign_trades_by_period()` | 외인기간별매매상위요청 | Top Foreign Trades by Period |
| [`ka10035`](reference/ranking.md#ka10035) | `api.ranking.top_foreign_consecutive_buy()` | 외인연속순매매상위요청 | Top Foreign Consecutive Net Buy |
| [`ka10036`](reference/ranking.md#ka10036) | `api.ranking.top_foreign_limit_increase()` | 외인한도소진율증가상위 | Top Foreign Limit Exhaustion Rate Increase |
| [`ka10037`](reference/ranking.md#ka10037) | `api.ranking.top_foreign_broker_trading()` | 외국계창구매매상위요청 | Top Foreign Holding Broker Trading |
| [`ka10038`](reference/ranking.md#ka10038) | `api.ranking.broker_ranking_by_stock()` | 종목별증권사순위요청 | Broker Ranking by Stock |
| [`ka10039`](reference/ranking.md#ka10039) | `api.ranking.top_broker_by_stock()` | 증권사별매매상위요청 | Top Broker by Stock |
| [`ka10040`](reference/ranking.md#ka10040) | `api.ranking.main_brokers_today()` | 당일주요거래원요청 | Main Brokers Today |
| [`ka10042`](reference/ranking.md#ka10042) | `api.ranking.top_net_buying_brokers()` | 순매수거래원순위요청 | Top Net Buying Brokers |
| [`ka10053`](reference/ranking.md#ka10053) | `api.ranking.departed_brokers_today()` | 당일상위이탈원요청 | Departed Brokers Today |
| [`ka10062`](reference/ranking.md#ka10062) | `api.ranking.same_day_net_buying_rank()` | 동일순매매순위요청 | Same Day Net Buying Rank |
| [`ka10065`](reference/ranking.md#ka10065) | `api.ranking.top_intraday_investor_trading()` | 장중투자자별매매상위요청 | Top Intraday Investor Trading by Time |
| [`ka10098`](reference/ranking.md#ka10098) | `api.ranking.after_hours_change_rate_rank()` | 시간외단일가등락율순위요청 | After Hours Change Rate Rank |
| [`ka90009`](reference/ranking.md#ka90009) | `api.ranking.top_foreign_institution_trades()` | 외국인기관매매상위요청 | Top Foreign Institution Trades |

<a id="sector"></a>

## `api.sector` — 업종 (Sector)

URL: `POST /api/dostk/sect`

| api_id | 메서드 | 이름 | English |
|---|---|---|---|
| [`ka10010`](reference/sector.md#ka10010) | `api.sector.industry_program_trading()` | 업종프로그램매매요청 | Industry Program Trading |
| [`ka10051`](reference/sector.md#ka10051) | `api.sector.industry_investor_net_buy()` | 업종별투자자순매수요청 | Industry Investor Net Buy |
| [`ka20001`](reference/sector.md#ka20001) | `api.sector.industry_current_price()` | 업종현재가요청 | Industry Current Price |
| [`ka20002`](reference/sector.md#ka20002) | `api.sector.industry_stock_price()` | 업종별주가요청 | Industry Stock Price |
| [`ka20003`](reference/sector.md#ka20003) | `api.sector.all_industry_index()` | 전업종지수요청 | All Industry Index |
| [`ka20009`](reference/sector.md#ka20009) | `api.sector.industry_daily_price()` | 업종현재가일별요청 | Industry Daily Price |

<a id="foreign_institution"></a>

## `api.foreign_institution` — 기관/외국인 (Foreign / institution)

URL: `POST /api/dostk/frgnistt`

| api_id | 메서드 | 이름 | English |
|---|---|---|---|
| [`ka10008`](reference/foreign_institution.md#ka10008) | `api.foreign_institution.foreign_trading_trend()` | 주식외국인종목별매매동향 | Foreign Trading Trend by Stock |
| [`ka10009`](reference/foreign_institution.md#ka10009) | `api.foreign_institution.institutional_stock()` | 주식기관요청 | Institutional Stock |
| [`ka10131`](reference/foreign_institution.md#ka10131) | `api.foreign_institution.consecutive_trading_status()` | 기관외국인연속매매현황요청 | Institution and Foreign Consecutive Trading Status |
| [`ka52301`](reference/foreign_institution.md#ka52301) | `api.foreign_institution.gold_spot_investor_status()` | 금현물투자자현황 | Gold Spot Investor Status |

<a id="short_selling"></a>

## `api.short_selling` — 공매도 (Short selling)

URL: `POST /api/dostk/shsa`

| api_id | 메서드 | 이름 | English |
|---|---|---|---|
| [`ka10014`](reference/short_selling.md#ka10014) | `api.short_selling.short_selling_trend()` | 공매도추이요청 | Short Selling Trend |

<a id="slb"></a>

## `api.slb` — 대차거래 (Stock lending & borrowing)

URL: `POST /api/dostk/slb`

| api_id | 메서드 | 이름 | English |
|---|---|---|---|
| [`ka10068`](reference/slb.md#ka10068) | `api.slb.lending_trend()` | 대차거래추이요청 | Lending Trend |
| [`ka10069`](reference/slb.md#ka10069) | `api.slb.top10_lending()` | 대차거래상위10종목요청 | Top 10 Lending Stocks |
| [`ka20068`](reference/slb.md#ka20068) | `api.slb.lending_trend_by_stock()` | 대차거래추이요청종목별 | Lending Trend by Stock |
| [`ka90012`](reference/slb.md#ka90012) | `api.slb.lending_details()` | 대차거래내역요청 | Lending Details |

<a id="theme"></a>

## `api.theme` — 테마 (Theme)

URL: `POST /api/dostk/thme`

| api_id | 메서드 | 이름 | English |
|---|---|---|---|
| [`ka90001`](reference/theme.md#ka90001) | `api.theme.theme_group_list()` | 테마그룹별요청 | Theme Group List |
| [`ka90002`](reference/theme.md#ka90002) | `api.theme.theme_component_stocks()` | 테마구성종목요청 | Theme Component Stocks |

<a id="condition_search"></a>

## `api.condition_search` — 조건검색 (Condition search)

REST 가 아니라 WebSocket 으로 보냅니다. 메서드는 요청 페이로드(dict)만 만들고, `ws.send()` 로 보낸 뒤 `ws.on_trnm()` 으로 응답을 받습니다.

| 메서드 | trnm | 이름 | English |
|---|---|---|---|
| `api.condition_search.condition_list()` | `CNSRLST` | 조건검색 목록조회 | Condition List |
| `api.condition_search.condition_search()` | `CNSRREQ` | 조건검색 요청 일반 | Condition Search |
| `api.condition_search.condition_search_realtime()` | `CNSRREQ` | 조건검색 요청 실시간 | Condition Search + Realtime |
| `api.condition_search.condition_search_cancel()` | `CNSRCLR` | 조건검색 실시간 해제 | Cancel Realtime Condition Search |

<a id="elw"></a>

## `api.elw` — ELW

URL: `POST /api/dostk/elw`

| api_id | 메서드 | 이름 | English |
|---|---|---|---|
| [`ka10048`](reference/elw.md#ka10048) | `api.elw.daily_sensitivity_indicator()` | ELW일별민감도지표요청 | ELW Daily Sensitivity Indicator |
| [`ka10050`](reference/elw.md#ka10050) | `api.elw.sensitivity_indicator()` | ELW민감도지표요청 | ELW Sensitivity Indicator |
| [`ka30001`](reference/elw.md#ka30001) | `api.elw.price_spike()` | ELW급등락요청 | ELW Price Spike |
| [`ka30002`](reference/elw.md#ka30002) | `api.elw.top_net_buying_by_broker()` | ELW회원사별순매수상위요청 | ELW Top Net Buying by Broker |
| [`ka30003`](reference/elw.md#ka30003) | `api.elw.lp_daily_holding_trend()` | ELW LP일별보유추이요청 | ELW LP Daily Holding Trend |
| [`ka30004`](reference/elw.md#ka30004) | `api.elw.premium_rate()` | ELW괴리율요청 | ELW Premium Rate |
| [`ka30005`](reference/elw.md#ka30005) | `api.elw.condition_search()` | ELW조건검색요청 | ELW Condition Search |
| [`ka30009`](reference/elw.md#ka30009) | `api.elw.change_rate_ranking()` | ELW등락율순위요청 | ELW Change Rate Ranking |
| [`ka30010`](reference/elw.md#ka30010) | `api.elw.order_volume_ranking()` | ELW호가잔량순위요청 | ELW Order Volume Ranking |
| [`ka30011`](reference/elw.md#ka30011) | `api.elw.proximity_rate()` | ELW근접율요청 | ELW Proximity Rate |
| [`ka30012`](reference/elw.md#ka30012) | `api.elw.detailed_stock_info()` | ELW종목상세정보요청 | ELW Detailed Stock Info |

<a id="etf"></a>

## `api.etf` — ETF

URL: `POST /api/dostk/etf`

| api_id | 메서드 | 이름 | English |
|---|---|---|---|
| [`ka40001`](reference/etf.md#ka40001) | `api.etf.return_rate()` | ETF수익률요청 | ETF Return Rate |
| [`ka40002`](reference/etf.md#ka40002) | `api.etf.stock_info()` | ETF종목정보요청 | ETF Stock Info |
| [`ka40003`](reference/etf.md#ka40003) | `api.etf.daily_trend()` | ETF일별추이요청 | ETF Daily Trend |
| [`ka40004`](reference/etf.md#ka40004) | `api.etf.overall_market_price()` | ETF전체시세요청 | ETF Overall Market Price |
| [`ka40006`](reference/etf.md#ka40006) | `api.etf.time_segment_trend()` | ETF시간대별추이요청 | ETF Time Segment Trend |
| [`ka40007`](reference/etf.md#ka40007) | `api.etf.time_segment_execution()` | ETF시간대별체결요청 | ETF Time Segment Execution |
| [`ka40008`](reference/etf.md#ka40008) | `api.etf.daily_execution()` | ETF일자별체결요청 | ETF Daily Execution |
| [`ka40009`](reference/etf.md#ka40009) | `api.etf.time_nav()` | ETF시간대별NAV요청 | ETF Time NAV |
| [`ka40010`](reference/etf.md#ka40010) | `api.etf.time_trend()` | ETF시간대별추이요청 | ETF Time Trend |

<a id="us-account"></a>

## `api.us.account` — 미국주식 계좌 (US account)

URL: `POST /api/us/acnt`

> 미국주식(`api.us.*`)은 **실서버 미검증**입니다 — 키움 공식 명세로 만들었고 실제 응답으로 확인하지 않았습니다. MCP 서버는 미국주식 엔드포인트를 도구로 내놓지 않습니다.

| api_id | 메서드 | 이름 | English |
|---|---|---|---|
| [`usa21670`](reference/us_account.md#usa21670) | `api.us.account.daily_account_return()` | 미국주식 일별계좌수익률현황 | US Daily Account Return |
| [`usa21680`](reference/us_account.md#usa21680) | `api.us.account.monthly_account_return()` | 미국주식 월별계좌수익률현황 | US Monthly Account Return |
| [`usa21690`](reference/us_account.md#usa21690) | `api.us.account.yearly_account_return()` | 미국주식 연도별계좌수익률현황 | US Yearly Account Return |
| [`usa21730`](reference/us_account.md#usa21730) | `api.us.account.daily_stock_return()` | 미국주식 일별종목수익률현황 | US Daily Return by Stock |
| [`usa21731`](reference/us_account.md#usa21731) | `api.us.account.monthly_stock_return()` | 미국주식 월별종목수익률현황 | US Monthly Return by Stock |
| [`usa21732`](reference/us_account.md#usa21732) | `api.us.account.yearly_stock_return()` | 미국주식 연도별종목수익률현황 | US Yearly Return by Stock |
| [`ust21050`](reference/us_account.md#ust21050) | `api.us.account.unfilled_orders()` | 미국주식 원장 미체결 | US Ledger Unfilled Orders |
| [`ust21070`](reference/us_account.md#ust21070) | `api.us.account.ledger_balance()` | 미국주식 원장잔고확인 | US Ledger Balance |
| [`ust21100`](reference/us_account.md#ust21100) | `api.us.account.transaction_history()` | 미국주식 거래내역 | US Transaction History |
| [`ust21110`](reference/us_account.md#ust21110) | `api.us.account.overseas_deposit()` | 해외주식 예수금 | Overseas Stock Deposit |
| [`ust21111`](reference/us_account.md#ust21111) | `api.us.account.krw_withdrawable_amount()` | 원화출금가능 금액 조회(원화대용 포함) | KRW Withdrawable Amount (incl. KRW Collateral) |
| [`ust21120`](reference/us_account.md#ust21120) | `api.us.account.deposit_valuation_by_currency()` | 통화별 예수금 및 증권 평가금현황 | Deposit and Securities Valuation by Currency |
| [`ust21121`](reference/us_account.md#ust21121) | `api.us.account.ledger_valuation()` | 해외증권 원장 평가금액현황 | Overseas Securities Ledger Valuation |
| [`ust21131`](reference/us_account.md#ust21131) | `api.us.account.valuation_on_date()` | 해외증권 특정일 평가금액 | Overseas Securities Valuation on a Date |
| [`ust21132`](reference/us_account.md#ust21132) | `api.us.account.deposit_valuation_by_currency_on_date()` | 특정일 통화별 예수금 및 증권 평가금 | Deposit and Valuation by Currency on a Date |
| [`ust21150`](reference/us_account.md#ust21150) | `api.us.account.daily_order_executions()` | 미국주식 일별 주문체결내역 | US Daily Order Executions |
| [`ust21160`](reference/us_account.md#ust21160) | `api.us.account.deposit_detail()` | 미국주식 예수금 상세 | US Deposit Detail |
| [`ust21170`](reference/us_account.md#ust21170) | `api.us.account.today_realized_pnl_by_stock()` | 미국주식 당일 종목별 실현손익 | US Today Realized P&L by Stock |
| [`ust21180`](reference/us_account.md#ust21180) | `api.us.account.orders_by_period()` | 미국주식 기간별 주문내역 | US Orders by Period |
| [`ust21510`](reference/us_account.md#ust21510) | `api.us.account.today_order_executions()` | 미국주식 당일 주문체결 확인 | US Today Order Executions |
| [`ust21530`](reference/us_account.md#ust21530) | `api.us.account.realized_pnl()` | 미국주식 실현손익 | US Realized P&L |
| [`ust21610`](reference/us_account.md#ust21610) | `api.us.account.today_trades()` | 미국주식 당일매매 | US Today Trades |
| [`ust21620`](reference/us_account.md#ust21620) | `api.us.account.today_trades_summary()` | 미국주식 당일매매정리 | US Today Trades Summary |
| [`ust21630`](reference/us_account.md#ust21630) | `api.us.account.today_realized_pnl()` | 미국주식 당일 실현손익 | US Today Realized P&L |
| [`ust21640`](reference/us_account.md#ust21640) | `api.us.account.daily_realized_pnl_by_stock()` | 미국주식 일별 종목별 실현손익 | US Daily Realized P&L by Stock |
| [`ust21650`](reference/us_account.md#ust21650) | `api.us.account.period_return()` | 미국주식 기간별 수익률 현황 | US Return by Period |
| [`ust21660`](reference/us_account.md#ust21660) | `api.us.account.daily_realized_pnl()` | 미국주식 일별 실현손익 | US Daily Realized P&L |
| [`ust21661`](reference/us_account.md#ust21661) | `api.us.account.monthly_realized_pnl()` | 미국주식 월별 실현손익 | US Monthly Realized P&L |

<a id="us-stock_info"></a>

## `api.us.stock_info` — 미국주식 종목정보 (US stock info)

URL: `POST /api/us/stkinfo`

> 미국주식(`api.us.*`)은 **실서버 미검증**입니다 — 키움 공식 명세로 만들었고 실제 응답으로 확인하지 않았습니다. MCP 서버는 미국주식 엔드포인트를 도구로 내놓지 않습니다.

| api_id | 메서드 | 이름 | English |
|---|---|---|---|
| [`usa10098`](reference/us_stock_info.md#usa10098) | `api.us.stock_info.exchange_list()` | 미국주식 거래소구분 조회 | US Exchange Codes |
| [`usa10099`](reference/us_stock_info.md#usa10099) | `api.us.stock_info.stock_list()` | 미국주식 종목리스트 | US Stock List |
| [`usa10100`](reference/us_stock_info.md#usa10100) | `api.us.stock_info.stock_lookup()` | 미국주식 종목 조회 | US Stock Lookup |
| [`usa10101`](reference/us_stock_info.md#usa10101) | `api.us.stock_info.sector_list()` | 미국주식 업종리스트 | US Sector List |
| [`usa10102`](reference/us_stock_info.md#usa10102) | `api.us.stock_info.index_list()` | 미국지수 리스트 | US Index List |
| [`usa10104`](reference/us_stock_info.md#usa10104) | `api.us.stock_info.etf_etn_list()` | 미국 ETF,ETN 리스트 | US ETF/ETN List |
| [`usa10105`](reference/us_stock_info.md#usa10105) | `api.us.stock_info.etf_category_list()` | 미국 ETF 카테고리 리스트 | US ETF Category List |
| [`usa20520`](reference/us_stock_info.md#usa20520) | `api.us.stock_info.volume_surge()` | 미국주식 거래량급등락(주식/업종) | US Volume Surge/Drop (Stock/Sector) |
| [`usa20521`](reference/us_stock_info.md#usa20521) | `api.us.stock_info.volume_surge_etf()` | 미국주식 거래량급등락(ETF) | US Volume Surge/Drop (ETF) |
| [`usa20570`](reference/us_stock_info.md#usa20570) | `api.us.stock_info.price_band_stocks()` | 미국주식 가격대별주가(주식/업종) | US Stocks by Price Band (Stock/Sector) |
| [`usa20571`](reference/us_stock_info.md#usa20571) | `api.us.stock_info.price_band_stocks_etf()` | 미국주식 가격대별주가(ETF) | US Stocks by Price Band (ETF) |
| [`usa20930`](reference/us_stock_info.md#usa20930) | `api.us.stock_info.price_surge()` | 미국주식 가격급등락(주식/업종) | US Price Surge/Plunge (Stock/Sector) |
| [`usa20931`](reference/us_stock_info.md#usa20931) | `api.us.stock_info.price_surge_etf()` | 미국주식 가격급등락(ETF) | US Price Surge/Plunge (ETF) |
| [`usa20932`](reference/us_stock_info.md#usa20932) | `api.us.stock_info.price_surge_watchlist()` | 미국주식 가격급등락(관심종목) | US Price Surge/Plunge (Watchlist) |
| [`usa20970`](reference/us_stock_info.md#usa20970) | `api.us.stock_info.near_high_low()` | 미국주식 고가/저가 접근(주식/업종) | US Near High/Low (Stock/Sector) |
| [`usa20971`](reference/us_stock_info.md#usa20971) | `api.us.stock_info.near_high_low_etf()` | 미국주식 고가/저가 접근(ETF) | US Near High/Low (ETF) |
| [`usa20972`](reference/us_stock_info.md#usa20972) | `api.us.stock_info.near_high_low_watchlist()` | 미국주식 고가/저가 접근(관심종목) | US Near High/Low (Watchlist) |
| [`usa23400`](reference/us_stock_info.md#usa23400) | `api.us.stock_info.volume_renewal()` | 미국주식 거래량갱신(주식/업종) | US Volume Renewal (Stock/Sector) |
| [`usa23401`](reference/us_stock_info.md#usa23401) | `api.us.stock_info.volume_renewal_etf()` | 미국주식 거래량갱신(ETF) | US Volume Renewal (ETF) |
| [`usa23402`](reference/us_stock_info.md#usa23402) | `api.us.stock_info.volume_renewal_watchlist()` | 미국주식 거래량갱신(관심종목) | US Volume Renewal (Watchlist) |
| [`usa24100`](reference/us_stock_info.md#usa24100) | `api.us.stock_info.new_high_low()` | 미국주식 신고가/신저가(주식/업종) | US New High/Low (Stock/Sector) |
| [`usa24101`](reference/us_stock_info.md#usa24101) | `api.us.stock_info.new_high_low_etf()` | 미국주식 신고가/신저가(ETF) | US New High/Low (ETF) |
| [`usa24140`](reference/us_stock_info.md#usa24140) | `api.us.stock_info.gap_up_down()` | 미국주식 갭상승/갭하락(주식/업종) | US Gap Up/Down (Stock/Sector) |
| [`usa24141`](reference/us_stock_info.md#usa24141) | `api.us.stock_info.gap_up_down_etf()` | 미국주식 갭상승/갭하락(ETF) | US Gap Up/Down (ETF) |
| [`usa24210`](reference/us_stock_info.md#usa24210) | `api.us.stock_info.remaining_ratio_surge()` | 미국주식 잔량률급증(주식/업종) | US Order Book Remaining Ratio Surge (Stock/Sector) |
| [`usa24211`](reference/us_stock_info.md#usa24211) | `api.us.stock_info.remaining_ratio_surge_etf()` | 미국주식 잔량률급증(ETF) | US Order Book Remaining Ratio Surge (ETF) |
| [`usa24220`](reference/us_stock_info.md#usa24220) | `api.us.stock_info.volume_profile_concentration()` | 미국주식 매물대집중(주식/업종) | US Volume Profile Concentration (Stock/Sector) |
| [`usa24221`](reference/us_stock_info.md#usa24221) | `api.us.stock_info.volume_profile_concentration_etf()` | 미국주식 매물대집중(ETF) | US Volume Profile Concentration (ETF) |
| [`usa26410`](reference/us_stock_info.md#usa26410) | `api.us.stock_info.yearly_change_by_stock()` | 미국주식 연도별 등락률(종목) | US Yearly Change Rate (Stock) |
| [`usa26411`](reference/us_stock_info.md#usa26411) | `api.us.stock_info.yearly_stock_change_by_sector()` | 미국주식 연도별 업종별 종목등락률 | US Yearly Stock Change by Sector |
| [`usa26412`](reference/us_stock_info.md#usa26412) | `api.us.stock_info.yearly_stock_change_by_etf_category()` | 미국주식 연도별 ETF 카테고리별 종목등락률 | US Yearly Stock Change by ETF Category |
| [`usa26413`](reference/us_stock_info.md#usa26413) | `api.us.stock_info.yearly_change_by_sector()` | 미국주식 연도별 등락률(업종) | US Yearly Change Rate (Sector) |
| [`usa26414`](reference/us_stock_info.md#usa26414) | `api.us.stock_info.yearly_change_by_etf()` | 미국주식 연도별 등락률(ETF) | US Yearly Change Rate (ETF) |

<a id="us-market"></a>

## `api.us.market` — 미국주식 시세 (US market)

URL: `POST /api/us/mrkcond`

> 미국주식(`api.us.*`)은 **실서버 미검증**입니다 — 키움 공식 명세로 만들었고 실제 응답으로 확인하지 않았습니다. MCP 서버는 미국주식 엔드포인트를 도구로 내놓지 않습니다.

| api_id | 메서드 | 이름 | English |
|---|---|---|---|
| [`usa20100`](reference/us_market.md#usa20100) | `api.us.market.current_price()` | 미국주식 현재가 종목정보 | US Current Price and Stock Info |
| [`usa20101`](reference/us_market.md#usa20101) | `api.us.market.order_book()` | 미국주식 현재가 10호가 | US 10-Level Order Book |
| [`usa20150`](reference/us_market.md#usa20150) | `api.us.market.trade_details()` | 미국주식 상세 체결내역 | US Detailed Trades |
| [`usa20151`](reference/us_market.md#usa20151) | `api.us.market.daily_trades()` | 미국주식 일별 체결내역 | US Daily Trades |
| [`usa20590`](reference/us_market.md#usa20590) | `api.us.market.daily_prices()` | 미국주식 일별주가 | US Daily Prices |

<a id="us-chart"></a>

## `api.us.chart` — 미국주식 차트 (US chart)

URL: `POST /api/us/chart`

> 미국주식(`api.us.*`)은 **실서버 미검증**입니다 — 키움 공식 명세로 만들었고 실제 응답으로 확인하지 않았습니다. MCP 서버는 미국주식 엔드포인트를 도구로 내놓지 않습니다.

| api_id | 메서드 | 이름 | English |
|---|---|---|---|
| [`usa06010`](reference/us_chart.md#usa06010) | `api.us.chart.tick_chart()` | 미국주식 틱 차트 | US Tick Chart |
| [`usa06011`](reference/us_chart.md#usa06011) | `api.us.chart.minute_chart()` | 미국주식 분 차트 | US Minute Chart |
| [`usa06012`](reference/us_chart.md#usa06012) | `api.us.chart.daily_chart()` | 미국주식 일 차트 | US Daily Chart |
| [`usa06013`](reference/us_chart.md#usa06013) | `api.us.chart.weekly_chart()` | 미국주식 주 차트 | US Weekly Chart |
| [`usa06014`](reference/us_chart.md#usa06014) | `api.us.chart.monthly_chart()` | 미국주식 월 차트 | US Monthly Chart |
| [`usa06015`](reference/us_chart.md#usa06015) | `api.us.chart.yearly_chart()` | 미국주식 년 차트 | US Yearly Chart |
| [`usa06016`](reference/us_chart.md#usa06016) | `api.us.chart.quarterly_chart()` | 미국주식 분기 차트 | US Quarterly Chart |

<a id="us-order"></a>

## `api.us.order` — 미국주식 주문 (US order)

URL: `POST /api/us/ordr`

> ⚠️ **실주문 모듈입니다.** `is_mock=False`(기본값)면 실계좌에 미국주식 주문이 나갑니다. 파이썬에서 직접 부르는 호출은 막지 않습니다.

> 미국주식(`api.us.*`)은 **실서버 미검증**입니다 — 키움 공식 명세로 만들었고 실제 응답으로 확인하지 않았습니다. MCP 서버는 미국주식 엔드포인트를 도구로 내놓지 않습니다.

| api_id | 메서드 | 이름 | English |
|---|---|---|---|
| [`ust20000`](reference/us_order.md#ust20000) | ⚠️ `api.us.order.buy_order()` | 미국주식 매수 주문 | US Stock Buy Order |
| [`ust20001`](reference/us_order.md#ust20001) | ⚠️ `api.us.order.sell_order()` | 미국주식 매도 주문 | US Stock Sell Order |
| [`ust20002`](reference/us_order.md#ust20002) | ⚠️ `api.us.order.modify_order()` | 미국주식 정정 주문 | US Stock Modify Order |
| [`ust20003`](reference/us_order.md#ust20003) | ⚠️ `api.us.order.cancel_order()` | 미국주식 취소 주문 | US Stock Cancel Order |
| [`ust31490`](reference/us_order.md#ust31490) | `api.us.order.orderable_quantity()` | 미국주식 주문가능수량(종목/증거금률별) | US Orderable Quantity (by Stock/Margin Rate) |

<a id="us-ranking"></a>

## `api.us.ranking` — 미국주식 순위정보 (US ranking)

URL: `POST /api/us/rkinfo`

> 미국주식(`api.us.*`)은 **실서버 미검증**입니다 — 키움 공식 명세로 만들었고 실제 응답으로 확인하지 않았습니다. MCP 서버는 미국주식 엔드포인트를 도구로 내놓지 않습니다.

| api_id | 메서드 | 이름 | English |
|---|---|---|---|
| [`usa01980`](reference/us_ranking.md#usa01980) | `api.us.ranking.realtime_lookup_rank()` | 미국주식 실시간 종목 조회 순위 | US Real-time Most Viewed Stocks |
| [`usa01990`](reference/us_ranking.md#usa01990) | `api.us.ranking.top_watchlist_registrations()` | 미국주식 관심종목 등록 상위 | US Top Watchlist Registrations |
| [`usa20510`](reference/us_ranking.md#usa20510) | `api.us.ranking.top_period_change()` | 미국주식 기간별 등락률상위(주식/업종) | US Top Change Rate by Period (Stock/Sector) |
| [`usa20511`](reference/us_ranking.md#usa20511) | `api.us.ranking.top_period_change_etf()` | 미국주식 기간별 등락률상위(ETF) | US Top Change Rate by Period (ETF) |
| [`usa20512`](reference/us_ranking.md#usa20512) | `api.us.ranking.top_period_change_watchlist()` | 미국주식 기간별 등락률상위(관심종목) | US Top Change Rate by Period (Watchlist) |
| [`usa20530`](reference/us_ranking.md#usa20530) | `api.us.ranking.top_volume_today()` | 미국주식 당일 거래량 상위(주식/업종) | US Top Volume Today (Stock/Sector) |
| [`usa20531`](reference/us_ranking.md#usa20531) | `api.us.ranking.top_volume_today_etf()` | 미국주식 당일 거래량 상위(ETF) | US Top Volume Today (ETF) |
| [`usa20540`](reference/us_ranking.md#usa20540) | `api.us.ranking.top_trade_value_today()` | 미국주식 당일 거래대금 상위(주식/업종) | US Top Trading Value Today (Stock/Sector) |
| [`usa20541`](reference/us_ranking.md#usa20541) | `api.us.ranking.top_trade_value_today_etf()` | 미국주식 당일 거래대금 상위(ETF) | US Top Trading Value Today (ETF) |
| [`usa20550`](reference/us_ranking.md#usa20550) | `api.us.ranking.top_market_cap()` | 미국주식 시가총액상위(주식/업종) | US Top Market Cap (Stock/Sector) |
| [`usa20551`](reference/us_ranking.md#usa20551) | `api.us.ranking.top_market_cap_etf()` | 미국주식 시가총액상위(ETF) | US Top Market Cap (ETF) |
| [`usa20880`](reference/us_ranking.md#usa20880) | `api.us.ranking.kiwoom_top_traded()` | 키움 거래 상위 종목(미국주식) | Kiwoom Top Traded (US Stocks) |
| [`usa20881`](reference/us_ranking.md#usa20881) | `api.us.ranking.kiwoom_top_traded_etf()` | 키움 거래 상위 종목(미국 ETF) | Kiwoom Top Traded (US ETF) |
| [`usa20910`](reference/us_ranking.md#usa20910) | `api.us.ranking.top_change_vs_prev_close()` | 미국주식 전일대비 등락률상위(주식/업종) | US Top Change vs Prev Close (Stock/Sector) |
| [`usa20911`](reference/us_ranking.md#usa20911) | `api.us.ranking.top_change_vs_prev_close_etf()` | 미국주식 전일대비 등락률상위(ETF) | US Top Change vs Prev Close (ETF) |
| [`usa20920`](reference/us_ranking.md#usa20920) | `api.us.ranking.top_change_vs_open()` | 미국주식 시가대비 등락률상위(주식/업종) | US Top Change vs Open (Stock/Sector) |
| [`usa20921`](reference/us_ranking.md#usa20921) | `api.us.ranking.top_change_vs_open_etf()` | 미국주식 시가대비 등락률상위(ETF) | US Top Change vs Open (ETF) |
| [`usa20922`](reference/us_ranking.md#usa20922) | `api.us.ranking.top_change_vs_open_watchlist()` | 미국주식 시가대비 등락률상위(관심종목) | US Top Change vs Open (Watchlist) |
| [`usa20940`](reference/us_ranking.md#usa20940) | `api.us.ranking.top_cumulative_change()` | 미국주식 누적 등락률 상위(주식/업종) | US Top Cumulative Change (Stock/Sector) |
| [`usa20941`](reference/us_ranking.md#usa20941) | `api.us.ranking.top_cumulative_change_etf()` | 미국주식 누적 등락률 상위(ETF) | US Top Cumulative Change (ETF) |
| [`usa20960`](reference/us_ranking.md#usa20960) | `api.us.ranking.top_prev_day_trading()` | 미국주식 전일 거래상위(주식/업종) | US Top Previous-Day Trading (Stock/Sector) |
| [`usa20961`](reference/us_ranking.md#usa20961) | `api.us.ranking.top_prev_day_trading_etf()` | 미국주식 전일 거래상위(ETF) | US Top Previous-Day Trading (ETF) |
| [`usa24110`](reference/us_ranking.md#usa24110) | `api.us.ranking.change_vs_high_low()` | 미국주식 최고최저가대비 상승하락(주식/업종) | US Rise/Fall vs High/Low (Stock/Sector) |
| [`usa24111`](reference/us_ranking.md#usa24111) | `api.us.ranking.change_vs_high_low_etf()` | 미국주식 최고최저가대비 상승하락(ETF) | US Rise/Fall vs High/Low (ETF) |
| [`usa24120`](reference/us_ranking.md#usa24120) | `api.us.ranking.rise_fall_on_date()` | 미국주식 특정일자 상승/하락 (주식/업종) | US Rise/Fall on a Date (Stock/Sector) |
| [`usa24121`](reference/us_ranking.md#usa24121) | `api.us.ranking.rise_fall_on_date_etf()` | 미국주식 특정일자 상승/하락(ETF) | US Rise/Fall on a Date (ETF) |
| [`usa24150`](reference/us_ranking.md#usa24150) | `api.us.ranking.top_turnover()` | 미국주식 회전율 상위(주식/업종) | US Top Turnover (Stock/Sector) |
| [`usa24151`](reference/us_ranking.md#usa24151) | `api.us.ranking.top_turnover_etf()` | 미국주식 회전율 상위(ETF) | US Top Turnover (ETF) |
| [`usa24160`](reference/us_ranking.md#usa24160) | `api.us.ranking.consecutive_rise_fall()` | 미국주식 연속상승/하락 순위(주식/업종) | US Consecutive Rise/Fall (Stock/Sector) |
| [`usa24161`](reference/us_ranking.md#usa24161) | `api.us.ranking.consecutive_rise_fall_etf()` | 미국주식 연속상승/하락 순위(ETF) | US Consecutive Rise/Fall (ETF) |
| [`usa24162`](reference/us_ranking.md#usa24162) | `api.us.ranking.consecutive_rise_fall_watchlist()` | 미국주식 연속상승/하락 순위(관심종목) | US Consecutive Rise/Fall (Watchlist) |
| [`usa24200`](reference/us_ranking.md#usa24200) | `api.us.ranking.top_order_book_remaining()` | 미국주식 호가잔량상위(주식/업종) | US Top Order Book Remaining (Stock/Sector) |
| [`usa24201`](reference/us_ranking.md#usa24201) | `api.us.ranking.top_order_book_remaining_etf()` | 미국주식 호가잔량상위(ETF) | US Top Order Book Remaining (ETF) |
| [`usa24290`](reference/us_ranking.md#usa24290) | `api.us.ranking.top_day_session_disparity()` | 미국주식 주간거래 괴리율 상위(주식/업종) | US Top Day-Session Disparity (Stock/Sector) |
| [`usa24291`](reference/us_ranking.md#usa24291) | `api.us.ranking.top_day_session_disparity_etf()` | 미국주식 주간거래 괴리율 상위(ETF) | US Top Day-Session Disparity (ETF) |

<a id="us-sector"></a>

## `api.us.sector` — 미국주식 업종 (US sector)

URL: `POST /api/us/sect`

> 미국주식(`api.us.*`)은 **실서버 미검증**입니다 — 키움 공식 명세로 만들었고 실제 응답으로 확인하지 않았습니다. MCP 서버는 미국주식 엔드포인트를 도구로 내놓지 않습니다.

| api_id | 메서드 | 이름 | English |
|---|---|---|---|
| [`usa23000`](reference/us_sector.md#usa23000) | `api.us.sector.sector_period_return()` | 미국주식 업종별 기간별 수익률 조회 | US Sector Return by Period |
| [`usa23100`](reference/us_sector.md#usa23100) | `api.us.sector.sector_top_bottom_change()` | 미국주식 업종별 등락률 상위/하위 조회 | US Sector Top/Bottom Change Rate |

<a id="us-investment_info"></a>

## `api.us.investment_info` — 미국주식 투자정보 (US investment info)

URL: `POST /api/us/invtinfo`

> 미국주식(`api.us.*`)은 **실서버 미검증**입니다 — 키움 공식 명세로 만들었고 실제 응답으로 확인하지 않았습니다. MCP 서버는 미국주식 엔드포인트를 도구로 내놓지 않습니다.

| api_id | 메서드 | 이름 | English |
|---|---|---|---|
| [`usa24300`](reference/us_investment_info.md#usa24300) | `api.us.investment_info.research()` | 미국주식 리서치(미국주식/ETF) | US Stock/ETF Research |

<a id="us-watchlist"></a>

## `api.us.watchlist` — 미국주식 관심종목 (US watchlist)

URL: `POST /api/us/watchlist`

> 미국주식(`api.us.*`)은 **실서버 미검증**입니다 — 키움 공식 명세로 만들었고 실제 응답으로 확인하지 않았습니다. MCP 서버는 미국주식 엔드포인트를 도구로 내놓지 않습니다.

| api_id | 메서드 | 이름 | English |
|---|---|---|---|
| [`usa20200`](reference/us_watchlist.md#usa20200) | `api.us.watchlist.group_list()` | 미국주식 관심종목 그룹 리스트 조회 | US Watchlist Group List |
| [`usa20201`](reference/us_watchlist.md#usa20201) | `api.us.watchlist.group_detail()` | 미국주식 관심종목 그룹 상세 조회 | US Watchlist Group Detail |

<a id="us-currency_exchange"></a>

## `api.us.currency_exchange` — 미국주식 환전 (US currency exchange)

URL: `POST /api/us/exchange`

> ⚠️ `ust31302`(환전 신청)는 `is_mock=False`(기본값)면 실계좌에서 실제로 환전합니다.

> 미국주식(`api.us.*`)은 **실서버 미검증**입니다 — 키움 공식 명세로 만들었고 실제 응답으로 확인하지 않았습니다. MCP 서버는 미국주식 엔드포인트를 도구로 내놓지 않습니다.

| api_id | 메서드 | 이름 | English |
|---|---|---|---|
| [`ust31300`](reference/us_currency_exchange.md#ust31300) | `api.us.currency_exchange.estimated_exchange_amount()` | 환전 예상 금액 조회 | Estimated Exchange Amount |
| [`ust31301`](reference/us_currency_exchange.md#ust31301) | `api.us.currency_exchange.exchange_rate()` | 환율 조회 | Exchange Rate |
| [`ust31302`](reference/us_currency_exchange.md#ust31302) | ⚠️ `api.us.currency_exchange.request_exchange()` | 환전 신청 | Currency Exchange Request |

<a id="realtime"></a>

## 실시간 시세 — `api.create_websocket()`

`ws.subscribe(<타입>, <종목코드>)` 로 등록하고 `ws.on(<타입>, 콜백)` 으로 받습니다. 콜백이 받는 `values` 의 키는 키움 FID 번호입니다.

| 타입 | 이름 |
|---|---|
| `00` | 주문체결 |
| `04` | 잔고 |
| `0A` | 주식기세 |
| `0B` | 주식체결 |
| `0C` | 주식우선호가 |
| `0D` | 주식호가잔량 |
| `0E` | 주식시간외호가 |
| `0F` | 주식당일거래원 |
| `0G` | ETF NAV |
| `0H` | 주식예상체결 |
| `0I` | 국제금환산가격 |
| `0J` | 업종지수 |
| `0U` | 업종등락 |
| `0g` | 주식종목정보 |
| `0m` | ELW 이론가 |
| `0s` | 장시작시간 |
| `0u` | ELW 지표 |
| `0w` | 종목프로그램매매 |
| `1h` | VI발동/해제 |

## api_id 색인

api_id 순으로 정렬한 같은 목록입니다.

| api_id | 메서드 | 이름 |
|---|---|---|
| [`ka00001`](reference/account.md#ka00001) | `api.account.account_number_inquiry()` | 계좌번호조회 |
| [`ka00198`](reference/stock_info.md#ka00198) | `api.stock_info.realtime_stock_inquiry_rank()` | 실시간종목조회순위 |
| [`ka01690`](reference/account.md#ka01690) | `api.account.daily_balance_return_rate()` | 일별잔고수익률 |
| [`ka10001`](reference/stock_info.md#ka10001) | `api.stock_info.basic_stock_info()` | 종목기본정보요청 |
| [`ka10002`](reference/stock_info.md#ka10002) | `api.stock_info.stock_trading_agent()` | 종목거래원요청 |
| [`ka10003`](reference/stock_info.md#ka10003) | `api.stock_info.execution_info()` | 체결정보요청 |
| [`ka10004`](reference/market.md#ka10004) | `api.market.stock_quote()` | 주식호가요청 |
| [`ka10005`](reference/market.md#ka10005) | `api.market.stock_daily_weekly_monthly()` | 주식일주월시분요청 |
| [`ka10006`](reference/market.md#ka10006) | `api.market.stock_minute_price()` | 주식시분요청 |
| [`ka10007`](reference/market.md#ka10007) | `api.market.order_book_info()` | 시세표성정보요청 |
| [`ka10008`](reference/foreign_institution.md#ka10008) | `api.foreign_institution.foreign_trading_trend()` | 주식외국인종목별매매동향 |
| [`ka10009`](reference/foreign_institution.md#ka10009) | `api.foreign_institution.institutional_stock()` | 주식기관요청 |
| [`ka10010`](reference/sector.md#ka10010) | `api.sector.industry_program_trading()` | 업종프로그램매매요청 |
| [`ka10011`](reference/market.md#ka10011) | `api.market.rights_issue_price()` | 신주인수권전체시세요청 |
| [`ka10013`](reference/stock_info.md#ka10013) | `api.stock_info.credit_trading_trend()` | 신용매매동향요청 |
| [`ka10014`](reference/short_selling.md#ka10014) | `api.short_selling.short_selling_trend()` | 공매도추이요청 |
| [`ka10015`](reference/stock_info.md#ka10015) | `api.stock_info.daily_transaction_detail()` | 일별거래상세요청 |
| [`ka10016`](reference/stock_info.md#ka10016) | `api.stock_info.new_high_low()` | 신고저가요청 |
| [`ka10017`](reference/stock_info.md#ka10017) | `api.stock_info.upper_lower_limit()` | 상하한가요청 |
| [`ka10018`](reference/stock_info.md#ka10018) | `api.stock_info.near_high_low()` | 고저근접요청 |
| [`ka10019`](reference/stock_info.md#ka10019) | `api.stock_info.rapid_price_change()` | 급등락요청 |
| [`ka10020`](reference/ranking.md#ka10020) | `api.ranking.top_order_book_volume()` | 호가잔량상위요청 |
| [`ka10021`](reference/ranking.md#ka10021) | `api.ranking.sudden_order_book_increase()` | 호가잔량급증요청 |
| [`ka10022`](reference/ranking.md#ka10022) | `api.ranking.sudden_order_ratio_increase()` | 잔량율급증요청 |
| [`ka10023`](reference/ranking.md#ka10023) | `api.ranking.sudden_volume_increase()` | 거래량급증요청 |
| [`ka10024`](reference/stock_info.md#ka10024) | `api.stock_info.trading_volume_update()` | 거래량갱신요청 |
| [`ka10025`](reference/stock_info.md#ka10025) | `api.stock_info.volume_concentration()` | 매물대집중요청 |
| [`ka10026`](reference/stock_info.md#ka10026) | `api.stock_info.high_low_per()` | 고저PER요청 |
| [`ka10027`](reference/ranking.md#ka10027) | `api.ranking.top_change_rate()` | 전일대비등락률상위요청 |
| [`ka10028`](reference/stock_info.md#ka10028) | `api.stock_info.change_rate_vs_opening()` | 시가대비등락률요청 |
| [`ka10029`](reference/ranking.md#ka10029) | `api.ranking.top_expected_change_rate()` | 예상체결등락률상위요청 |
| [`ka10030`](reference/ranking.md#ka10030) | `api.ranking.top_volume_today()` | 당일거래량상위요청 |
| [`ka10031`](reference/ranking.md#ka10031) | `api.ranking.top_volume_yesterday()` | 전일거래량상위요청 |
| [`ka10032`](reference/ranking.md#ka10032) | `api.ranking.top_trading_value()` | 거래대금상위요청 |
| [`ka10033`](reference/ranking.md#ka10033) | `api.ranking.top_credit_ratio()` | 신용비율상위요청 |
| [`ka10034`](reference/ranking.md#ka10034) | `api.ranking.top_foreign_trades_by_period()` | 외인기간별매매상위요청 |
| [`ka10035`](reference/ranking.md#ka10035) | `api.ranking.top_foreign_consecutive_buy()` | 외인연속순매매상위요청 |
| [`ka10036`](reference/ranking.md#ka10036) | `api.ranking.top_foreign_limit_increase()` | 외인한도소진율증가상위 |
| [`ka10037`](reference/ranking.md#ka10037) | `api.ranking.top_foreign_broker_trading()` | 외국계창구매매상위요청 |
| [`ka10038`](reference/ranking.md#ka10038) | `api.ranking.broker_ranking_by_stock()` | 종목별증권사순위요청 |
| [`ka10039`](reference/ranking.md#ka10039) | `api.ranking.top_broker_by_stock()` | 증권사별매매상위요청 |
| [`ka10040`](reference/ranking.md#ka10040) | `api.ranking.main_brokers_today()` | 당일주요거래원요청 |
| [`ka10042`](reference/ranking.md#ka10042) | `api.ranking.top_net_buying_brokers()` | 순매수거래원순위요청 |
| [`ka10043`](reference/stock_info.md#ka10043) | `api.stock_info.trading_agent_supply_demand()` | 거래원매물대분석요청 |
| [`ka10044`](reference/market.md#ka10044) | `api.market.daily_institutional_trading()` | 일별기관매매종목요청 |
| [`ka10045`](reference/market.md#ka10045) | `api.market.institutional_trading_trend()` | 종목별기관매매추이요청 |
| [`ka10046`](reference/market.md#ka10046) | `api.market.hourly_execution_strength()` | 체결강도추이시간별요청 |
| [`ka10047`](reference/market.md#ka10047) | `api.market.daily_execution_strength()` | 체결강도추이일별요청 |
| [`ka10048`](reference/elw.md#ka10048) | `api.elw.daily_sensitivity_indicator()` | ELW일별민감도지표요청 |
| [`ka10050`](reference/elw.md#ka10050) | `api.elw.sensitivity_indicator()` | ELW민감도지표요청 |
| [`ka10051`](reference/sector.md#ka10051) | `api.sector.industry_investor_net_buy()` | 업종별투자자순매수요청 |
| [`ka10052`](reference/stock_info.md#ka10052) | `api.stock_info.trading_agent_instant_volume()` | 거래원순간거래량요청 |
| [`ka10053`](reference/ranking.md#ka10053) | `api.ranking.departed_brokers_today()` | 당일상위이탈원요청 |
| [`ka10054`](reference/stock_info.md#ka10054) | `api.stock_info.vi_triggered_stocks()` | 변동성완화장치발동종목요청 |
| [`ka10055`](reference/stock_info.md#ka10055) | `api.stock_info.today_vs_yesterday_volume()` | 당일전일체결량요청 |
| [`ka10058`](reference/stock_info.md#ka10058) | `api.stock_info.daily_trading_by_investor()` | 투자자별일별매매종목요청 |
| [`ka10059`](reference/stock_info.md#ka10059) | `api.stock_info.investor_institution_by_stock()` | 투자자기관별종목별요청 |
| [`ka10060`](reference/chart.md#ka10060) | `api.chart.investor_institution_chart()` | 종목별투자자기관별차트요청 |
| [`ka10061`](reference/stock_info.md#ka10061) | `api.stock_info.investor_institution_aggregate()` | 종목별투자자기관별합계요청 |
| [`ka10062`](reference/ranking.md#ka10062) | `api.ranking.same_day_net_buying_rank()` | 동일순매매순위요청 |
| [`ka10063`](reference/market.md#ka10063) | `api.market.intraday_investor_trading()` | 장중투자자별매매요청 |
| [`ka10064`](reference/chart.md#ka10064) | `api.chart.intraday_investor_chart()` | 시간대별투자자매매차트요청 |
| [`ka10065`](reference/ranking.md#ka10065) | `api.ranking.top_intraday_investor_trading()` | 장중투자자별매매상위요청 |
| [`ka10066`](reference/market.md#ka10066) | `api.market.after_hours_investor_trading()` | 장마감후투자자별매매요청 |
| [`ka10068`](reference/slb.md#ka10068) | `api.slb.lending_trend()` | 대차거래추이요청 |
| [`ka10069`](reference/slb.md#ka10069) | `api.slb.top10_lending()` | 대차거래상위10종목요청 |
| [`ka10072`](reference/account.md#ka10072) | `api.account.realized_profit_by_date()` | 일자별종목별실현손익요청_일자 |
| [`ka10073`](reference/account.md#ka10073) | `api.account.realized_profit_by_period()` | 일자별종목별실현손익요청_기간 |
| [`ka10074`](reference/account.md#ka10074) | `api.account.daily_realized_profit()` | 일별실현손익요청 |
| [`ka10075`](reference/account.md#ka10075) | `api.account.unfilled_orders()` | 미체결요청 |
| [`ka10076`](reference/account.md#ka10076) | `api.account.filled_orders()` | 체결요청 |
| [`ka10077`](reference/account.md#ka10077) | `api.account.today_realized_profit_detail()` | 당일실현손익상세요청 |
| [`ka10078`](reference/market.md#ka10078) | `api.market.broker_stock_trading_trend()` | 증권사별종목매매동향요청 |
| [`ka10079`](reference/chart.md#ka10079) | `api.chart.stock_tick_chart()` | 주식틱차트요청 |
| [`ka10080`](reference/chart.md#ka10080) | `api.chart.stock_minute_chart()` | 주식분봉차트요청 |
| [`ka10081`](reference/chart.md#ka10081) | `api.chart.stock_daily_chart()` | 주식일봉차트요청 |
| [`ka10082`](reference/chart.md#ka10082) | `api.chart.stock_weekly_chart()` | 주식주봉차트요청 |
| [`ka10083`](reference/chart.md#ka10083) | `api.chart.stock_monthly_chart()` | 주식월봉차트요청 |
| [`ka10084`](reference/stock_info.md#ka10084) | `api.stock_info.today_vs_yesterday_execution()` | 당일전일체결요청 |
| [`ka10085`](reference/account.md#ka10085) | `api.account.account_return_rate()` | 계좌수익률요청 |
| [`ka10086`](reference/market.md#ka10086) | `api.market.daily_stock_price()` | 일자별주가요청 |
| [`ka10087`](reference/market.md#ka10087) | `api.market.after_hours_single_price()` | 시간외단일가요청 |
| [`ka10088`](reference/account.md#ka10088) | `api.account.unfilled_split_order_detail()` | 미체결 분할주문 상세 |
| [`ka10094`](reference/chart.md#ka10094) | `api.chart.stock_yearly_chart()` | 주식년봉차트요청 |
| [`ka10095`](reference/stock_info.md#ka10095) | `api.stock_info.watchlist_stock_info()` | 관심종목정보요청 |
| [`ka10098`](reference/ranking.md#ka10098) | `api.ranking.after_hours_change_rate_rank()` | 시간외단일가등락율순위요청 |
| [`ka10099`](reference/stock_info.md#ka10099) | `api.stock_info.stock_info_list()` | 종목정보 리스트 |
| [`ka10100`](reference/stock_info.md#ka10100) | `api.stock_info.stock_info_inquiry()` | 종목정보 조회 |
| [`ka10101`](reference/stock_info.md#ka10101) | `api.stock_info.industry_code_list()` | 업종코드 리스트 |
| [`ka10102`](reference/stock_info.md#ka10102) | `api.stock_info.member_company_list()` | 회원사 리스트 |
| [`ka10131`](reference/foreign_institution.md#ka10131) | `api.foreign_institution.consecutive_trading_status()` | 기관외국인연속매매현황요청 |
| [`ka10170`](reference/account.md#ka10170) | `api.account.today_trading_journal()` | 당일매매일지요청 |
| [`ka20001`](reference/sector.md#ka20001) | `api.sector.industry_current_price()` | 업종현재가요청 |
| [`ka20002`](reference/sector.md#ka20002) | `api.sector.industry_stock_price()` | 업종별주가요청 |
| [`ka20003`](reference/sector.md#ka20003) | `api.sector.all_industry_index()` | 전업종지수요청 |
| [`ka20004`](reference/chart.md#ka20004) | `api.chart.industry_tick_chart()` | 업종틱차트요청 |
| [`ka20005`](reference/chart.md#ka20005) | `api.chart.industry_minute_chart()` | 업종분봉차트요청 |
| [`ka20006`](reference/chart.md#ka20006) | `api.chart.industry_daily_chart()` | 업종일봉차트요청 |
| [`ka20007`](reference/chart.md#ka20007) | `api.chart.industry_weekly_chart()` | 업종주봉차트요청 |
| [`ka20008`](reference/chart.md#ka20008) | `api.chart.industry_monthly_chart()` | 업종월봉차트요청 |
| [`ka20009`](reference/sector.md#ka20009) | `api.sector.industry_daily_price()` | 업종현재가일별요청 |
| [`ka20019`](reference/chart.md#ka20019) | `api.chart.industry_yearly_chart()` | 업종년봉차트요청 |
| [`ka20068`](reference/slb.md#ka20068) | `api.slb.lending_trend_by_stock()` | 대차거래추이요청종목별 |
| [`ka30001`](reference/elw.md#ka30001) | `api.elw.price_spike()` | ELW급등락요청 |
| [`ka30002`](reference/elw.md#ka30002) | `api.elw.top_net_buying_by_broker()` | ELW회원사별순매수상위요청 |
| [`ka30003`](reference/elw.md#ka30003) | `api.elw.lp_daily_holding_trend()` | ELW LP일별보유추이요청 |
| [`ka30004`](reference/elw.md#ka30004) | `api.elw.premium_rate()` | ELW괴리율요청 |
| [`ka30005`](reference/elw.md#ka30005) | `api.elw.condition_search()` | ELW조건검색요청 |
| [`ka30009`](reference/elw.md#ka30009) | `api.elw.change_rate_ranking()` | ELW등락율순위요청 |
| [`ka30010`](reference/elw.md#ka30010) | `api.elw.order_volume_ranking()` | ELW호가잔량순위요청 |
| [`ka30011`](reference/elw.md#ka30011) | `api.elw.proximity_rate()` | ELW근접율요청 |
| [`ka30012`](reference/elw.md#ka30012) | `api.elw.detailed_stock_info()` | ELW종목상세정보요청 |
| [`ka40001`](reference/etf.md#ka40001) | `api.etf.return_rate()` | ETF수익률요청 |
| [`ka40002`](reference/etf.md#ka40002) | `api.etf.stock_info()` | ETF종목정보요청 |
| [`ka40003`](reference/etf.md#ka40003) | `api.etf.daily_trend()` | ETF일별추이요청 |
| [`ka40004`](reference/etf.md#ka40004) | `api.etf.overall_market_price()` | ETF전체시세요청 |
| [`ka40006`](reference/etf.md#ka40006) | `api.etf.time_segment_trend()` | ETF시간대별추이요청 |
| [`ka40007`](reference/etf.md#ka40007) | `api.etf.time_segment_execution()` | ETF시간대별체결요청 |
| [`ka40008`](reference/etf.md#ka40008) | `api.etf.daily_execution()` | ETF일자별체결요청 |
| [`ka40009`](reference/etf.md#ka40009) | `api.etf.time_nav()` | ETF시간대별NAV요청 |
| [`ka40010`](reference/etf.md#ka40010) | `api.etf.time_trend()` | ETF시간대별추이요청 |
| [`ka50010`](reference/market.md#ka50010) | `api.market.gold_spot_execution_trend()` | 금현물체결추이 |
| [`ka50012`](reference/market.md#ka50012) | `api.market.gold_spot_daily_trend()` | 금현물일별추이 |
| [`ka50079`](reference/chart.md#ka50079) | `api.chart.gold_spot_tick_chart()` | 금현물틱차트조회요청 |
| [`ka50080`](reference/chart.md#ka50080) | `api.chart.gold_spot_minute_chart()` | 금현물분봉차트조회요청 |
| [`ka50081`](reference/chart.md#ka50081) | `api.chart.gold_spot_daily_chart()` | 금현물일봉차트조회요청 |
| [`ka50082`](reference/chart.md#ka50082) | `api.chart.gold_spot_weekly_chart()` | 금현물주봉차트조회요청 |
| [`ka50083`](reference/chart.md#ka50083) | `api.chart.gold_spot_monthly_chart()` | 금현물월봉차트조회요청 |
| [`ka50087`](reference/market.md#ka50087) | `api.market.gold_spot_expected_execution()` | 금현물예상체결 |
| [`ka50091`](reference/chart.md#ka50091) | `api.chart.gold_spot_intraday_tick_chart()` | 금현물당일틱차트조회요청 |
| [`ka50092`](reference/chart.md#ka50092) | `api.chart.gold_spot_intraday_minute_chart()` | 금현물당일분봉차트조회요청 |
| [`ka50100`](reference/market.md#ka50100) | `api.market.gold_spot_price_info()` | 금현물 시세정보 |
| [`ka50101`](reference/market.md#ka50101) | `api.market.gold_spot_order_book()` | 금현물 호가 |
| [`ka52301`](reference/foreign_institution.md#ka52301) | `api.foreign_institution.gold_spot_investor_status()` | 금현물투자자현황 |
| [`ka90001`](reference/theme.md#ka90001) | `api.theme.theme_group_list()` | 테마그룹별요청 |
| [`ka90002`](reference/theme.md#ka90002) | `api.theme.theme_component_stocks()` | 테마구성종목요청 |
| [`ka90003`](reference/stock_info.md#ka90003) | `api.stock_info.program_buy_top50()` | 프로그램순매수상위50요청 |
| [`ka90004`](reference/stock_info.md#ka90004) | `api.stock_info.program_trading_by_stock()` | 종목별프로그램매매현황요청 |
| [`ka90005`](reference/market.md#ka90005) | `api.market.program_trading_by_time()` | 프로그램매매추이요청 시간대별 |
| [`ka90006`](reference/market.md#ka90006) | `api.market.program_arbitrage_balance()` | 프로그램매매차익잔고추이요청 |
| [`ka90007`](reference/market.md#ka90007) | `api.market.cumulative_program_trading()` | 프로그램매매누적추이요청 |
| [`ka90008`](reference/market.md#ka90008) | `api.market.program_trading_by_stock_time()` | 종목시간별프로그램매매추이요청 |
| [`ka90009`](reference/ranking.md#ka90009) | `api.ranking.top_foreign_institution_trades()` | 외국인기관매매상위요청 |
| [`ka90010`](reference/market.md#ka90010) | `api.market.program_trading_by_date()` | 프로그램매매추이요청 일자별 |
| [`ka90012`](reference/slb.md#ka90012) | `api.slb.lending_details()` | 대차거래내역요청 |
| [`ka90013`](reference/market.md#ka90013) | `api.market.program_trading_by_stock_day()` | 종목일별프로그램매매추이요청 |
| [`kt00001`](reference/account.md#kt00001) | `api.account.deposit_detail()` | 예수금상세현황요청 |
| [`kt00002`](reference/account.md#kt00002) | `api.account.daily_estimated_deposit()` | 일별추정예탁자산현황요청 |
| [`kt00003`](reference/account.md#kt00003) | `api.account.estimated_asset()` | 추정자산조회요청 |
| [`kt00004`](reference/account.md#kt00004) | `api.account.account_evaluation()` | 계좌평가현황요청 |
| [`kt00005`](reference/account.md#kt00005) | `api.account.filled_position()` | 체결잔고요청 |
| [`kt00007`](reference/account.md#kt00007) | `api.account.order_execution_detail()` | 계좌별주문체결내역상세요청 |
| [`kt00008`](reference/account.md#kt00008) | `api.account.next_day_settlement()` | 계좌별익일결제예정내역요청 |
| [`kt00009`](reference/account.md#kt00009) | `api.account.order_execution_status()` | 계좌별주문체결현황요청 |
| [`kt00010`](reference/account.md#kt00010) | `api.account.withdrawable_amount()` | 주문인출가능금액요청 |
| [`kt00011`](reference/account.md#kt00011) | `api.account.orderable_qty_by_margin()` | 증거금율별주문가능수량조회요청 |
| [`kt00012`](reference/account.md#kt00012) | `api.account.orderable_qty_by_credit()` | 신용보증금율별주문가능수량조회요청 |
| [`kt00013`](reference/account.md#kt00013) | `api.account.margin_detail()` | 증거금세부내역조회요청 |
| [`kt00015`](reference/account.md#kt00015) | `api.account.comprehensive_transaction_history()` | 위탁종합거래내역요청 |
| [`kt00016`](reference/account.md#kt00016) | `api.account.daily_return_detail()` | 일별계좌수익률상세현황요청 |
| [`kt00017`](reference/account.md#kt00017) | `api.account.today_account_status()` | 계좌별당일현황요청 |
| [`kt00018`](reference/account.md#kt00018) | `api.account.evaluation_balance_detail()` | 계좌평가잔고내역요청 |
| [`kt10000`](reference/order.md#kt10000) | ⚠️ `api.order.buy_order()` | 주식매수주문 |
| [`kt10001`](reference/order.md#kt10001) | ⚠️ `api.order.sell_order()` | 주식매도주문 |
| [`kt10002`](reference/order.md#kt10002) | ⚠️ `api.order.modify_order()` | 주식정정주문 |
| [`kt10003`](reference/order.md#kt10003) | ⚠️ `api.order.cancel_order()` | 주식취소주문 |
| [`kt10006`](reference/credit_order.md#kt10006) | ⚠️ `api.credit_order.margin_buy_order()` | 신용매수주문 |
| [`kt10007`](reference/credit_order.md#kt10007) | ⚠️ `api.credit_order.margin_sell_order()` | 신용매도주문 |
| [`kt10008`](reference/credit_order.md#kt10008) | ⚠️ `api.credit_order.margin_modify_order()` | 신용정정주문 |
| [`kt10009`](reference/credit_order.md#kt10009) | ⚠️ `api.credit_order.margin_cancel_order()` | 신용취소주문 |
| [`kt20016`](reference/stock_info.md#kt20016) | `api.stock_info.margin_loan_available_stocks()` | 신용융자 가능종목요청 |
| [`kt20017`](reference/stock_info.md#kt20017) | `api.stock_info.margin_loan_inquiry()` | 신용융자 가능문의 |
| [`kt50000`](reference/order.md#kt50000) | ⚠️ `api.order.gold_spot_buy_order()` | 금현물 매수주문 |
| [`kt50001`](reference/order.md#kt50001) | ⚠️ `api.order.gold_spot_sell_order()` | 금현물 매도주문 |
| [`kt50002`](reference/order.md#kt50002) | ⚠️ `api.order.gold_spot_modify_order()` | 금현물 정정주문 |
| [`kt50003`](reference/order.md#kt50003) | ⚠️ `api.order.gold_spot_cancel_order()` | 금현물 취소주문 |
| [`kt50020`](reference/account.md#kt50020) | `api.account.gold_spot_balance()` | 금현물 잔고확인 |
| [`kt50021`](reference/account.md#kt50021) | `api.account.gold_spot_deposit()` | 금현물 예수금 |
| [`kt50030`](reference/account.md#kt50030) | `api.account.gold_spot_order_execution_all()` | 금현물 주문체결전체조회 |
| [`kt50031`](reference/account.md#kt50031) | `api.account.gold_spot_order_execution()` | 금현물 주문체결조회 |
| [`kt50032`](reference/account.md#kt50032) | `api.account.gold_spot_transaction_history()` | 금현물 거래내역조회 |
| [`kt50075`](reference/account.md#kt50075) | `api.account.gold_spot_unfilled_orders()` | 금현물 미체결조회 |
| [`usa01980`](reference/us_ranking.md#usa01980) | `api.us.ranking.realtime_lookup_rank()` | 미국주식 실시간 종목 조회 순위 |
| [`usa01990`](reference/us_ranking.md#usa01990) | `api.us.ranking.top_watchlist_registrations()` | 미국주식 관심종목 등록 상위 |
| [`usa06010`](reference/us_chart.md#usa06010) | `api.us.chart.tick_chart()` | 미국주식 틱 차트 |
| [`usa06011`](reference/us_chart.md#usa06011) | `api.us.chart.minute_chart()` | 미국주식 분 차트 |
| [`usa06012`](reference/us_chart.md#usa06012) | `api.us.chart.daily_chart()` | 미국주식 일 차트 |
| [`usa06013`](reference/us_chart.md#usa06013) | `api.us.chart.weekly_chart()` | 미국주식 주 차트 |
| [`usa06014`](reference/us_chart.md#usa06014) | `api.us.chart.monthly_chart()` | 미국주식 월 차트 |
| [`usa06015`](reference/us_chart.md#usa06015) | `api.us.chart.yearly_chart()` | 미국주식 년 차트 |
| [`usa06016`](reference/us_chart.md#usa06016) | `api.us.chart.quarterly_chart()` | 미국주식 분기 차트 |
| [`usa10098`](reference/us_stock_info.md#usa10098) | `api.us.stock_info.exchange_list()` | 미국주식 거래소구분 조회 |
| [`usa10099`](reference/us_stock_info.md#usa10099) | `api.us.stock_info.stock_list()` | 미국주식 종목리스트 |
| [`usa10100`](reference/us_stock_info.md#usa10100) | `api.us.stock_info.stock_lookup()` | 미국주식 종목 조회 |
| [`usa10101`](reference/us_stock_info.md#usa10101) | `api.us.stock_info.sector_list()` | 미국주식 업종리스트 |
| [`usa10102`](reference/us_stock_info.md#usa10102) | `api.us.stock_info.index_list()` | 미국지수 리스트 |
| [`usa10104`](reference/us_stock_info.md#usa10104) | `api.us.stock_info.etf_etn_list()` | 미국 ETF,ETN 리스트 |
| [`usa10105`](reference/us_stock_info.md#usa10105) | `api.us.stock_info.etf_category_list()` | 미국 ETF 카테고리 리스트 |
| [`usa20100`](reference/us_market.md#usa20100) | `api.us.market.current_price()` | 미국주식 현재가 종목정보 |
| [`usa20101`](reference/us_market.md#usa20101) | `api.us.market.order_book()` | 미국주식 현재가 10호가 |
| [`usa20150`](reference/us_market.md#usa20150) | `api.us.market.trade_details()` | 미국주식 상세 체결내역 |
| [`usa20151`](reference/us_market.md#usa20151) | `api.us.market.daily_trades()` | 미국주식 일별 체결내역 |
| [`usa20200`](reference/us_watchlist.md#usa20200) | `api.us.watchlist.group_list()` | 미국주식 관심종목 그룹 리스트 조회 |
| [`usa20201`](reference/us_watchlist.md#usa20201) | `api.us.watchlist.group_detail()` | 미국주식 관심종목 그룹 상세 조회 |
| [`usa20510`](reference/us_ranking.md#usa20510) | `api.us.ranking.top_period_change()` | 미국주식 기간별 등락률상위(주식/업종) |
| [`usa20511`](reference/us_ranking.md#usa20511) | `api.us.ranking.top_period_change_etf()` | 미국주식 기간별 등락률상위(ETF) |
| [`usa20512`](reference/us_ranking.md#usa20512) | `api.us.ranking.top_period_change_watchlist()` | 미국주식 기간별 등락률상위(관심종목) |
| [`usa20520`](reference/us_stock_info.md#usa20520) | `api.us.stock_info.volume_surge()` | 미국주식 거래량급등락(주식/업종) |
| [`usa20521`](reference/us_stock_info.md#usa20521) | `api.us.stock_info.volume_surge_etf()` | 미국주식 거래량급등락(ETF) |
| [`usa20530`](reference/us_ranking.md#usa20530) | `api.us.ranking.top_volume_today()` | 미국주식 당일 거래량 상위(주식/업종) |
| [`usa20531`](reference/us_ranking.md#usa20531) | `api.us.ranking.top_volume_today_etf()` | 미국주식 당일 거래량 상위(ETF) |
| [`usa20540`](reference/us_ranking.md#usa20540) | `api.us.ranking.top_trade_value_today()` | 미국주식 당일 거래대금 상위(주식/업종) |
| [`usa20541`](reference/us_ranking.md#usa20541) | `api.us.ranking.top_trade_value_today_etf()` | 미국주식 당일 거래대금 상위(ETF) |
| [`usa20550`](reference/us_ranking.md#usa20550) | `api.us.ranking.top_market_cap()` | 미국주식 시가총액상위(주식/업종) |
| [`usa20551`](reference/us_ranking.md#usa20551) | `api.us.ranking.top_market_cap_etf()` | 미국주식 시가총액상위(ETF) |
| [`usa20570`](reference/us_stock_info.md#usa20570) | `api.us.stock_info.price_band_stocks()` | 미국주식 가격대별주가(주식/업종) |
| [`usa20571`](reference/us_stock_info.md#usa20571) | `api.us.stock_info.price_band_stocks_etf()` | 미국주식 가격대별주가(ETF) |
| [`usa20590`](reference/us_market.md#usa20590) | `api.us.market.daily_prices()` | 미국주식 일별주가 |
| [`usa20880`](reference/us_ranking.md#usa20880) | `api.us.ranking.kiwoom_top_traded()` | 키움 거래 상위 종목(미국주식) |
| [`usa20881`](reference/us_ranking.md#usa20881) | `api.us.ranking.kiwoom_top_traded_etf()` | 키움 거래 상위 종목(미국 ETF) |
| [`usa20910`](reference/us_ranking.md#usa20910) | `api.us.ranking.top_change_vs_prev_close()` | 미국주식 전일대비 등락률상위(주식/업종) |
| [`usa20911`](reference/us_ranking.md#usa20911) | `api.us.ranking.top_change_vs_prev_close_etf()` | 미국주식 전일대비 등락률상위(ETF) |
| [`usa20920`](reference/us_ranking.md#usa20920) | `api.us.ranking.top_change_vs_open()` | 미국주식 시가대비 등락률상위(주식/업종) |
| [`usa20921`](reference/us_ranking.md#usa20921) | `api.us.ranking.top_change_vs_open_etf()` | 미국주식 시가대비 등락률상위(ETF) |
| [`usa20922`](reference/us_ranking.md#usa20922) | `api.us.ranking.top_change_vs_open_watchlist()` | 미국주식 시가대비 등락률상위(관심종목) |
| [`usa20930`](reference/us_stock_info.md#usa20930) | `api.us.stock_info.price_surge()` | 미국주식 가격급등락(주식/업종) |
| [`usa20931`](reference/us_stock_info.md#usa20931) | `api.us.stock_info.price_surge_etf()` | 미국주식 가격급등락(ETF) |
| [`usa20932`](reference/us_stock_info.md#usa20932) | `api.us.stock_info.price_surge_watchlist()` | 미국주식 가격급등락(관심종목) |
| [`usa20940`](reference/us_ranking.md#usa20940) | `api.us.ranking.top_cumulative_change()` | 미국주식 누적 등락률 상위(주식/업종) |
| [`usa20941`](reference/us_ranking.md#usa20941) | `api.us.ranking.top_cumulative_change_etf()` | 미국주식 누적 등락률 상위(ETF) |
| [`usa20960`](reference/us_ranking.md#usa20960) | `api.us.ranking.top_prev_day_trading()` | 미국주식 전일 거래상위(주식/업종) |
| [`usa20961`](reference/us_ranking.md#usa20961) | `api.us.ranking.top_prev_day_trading_etf()` | 미국주식 전일 거래상위(ETF) |
| [`usa20970`](reference/us_stock_info.md#usa20970) | `api.us.stock_info.near_high_low()` | 미국주식 고가/저가 접근(주식/업종) |
| [`usa20971`](reference/us_stock_info.md#usa20971) | `api.us.stock_info.near_high_low_etf()` | 미국주식 고가/저가 접근(ETF) |
| [`usa20972`](reference/us_stock_info.md#usa20972) | `api.us.stock_info.near_high_low_watchlist()` | 미국주식 고가/저가 접근(관심종목) |
| [`usa21670`](reference/us_account.md#usa21670) | `api.us.account.daily_account_return()` | 미국주식 일별계좌수익률현황 |
| [`usa21680`](reference/us_account.md#usa21680) | `api.us.account.monthly_account_return()` | 미국주식 월별계좌수익률현황 |
| [`usa21690`](reference/us_account.md#usa21690) | `api.us.account.yearly_account_return()` | 미국주식 연도별계좌수익률현황 |
| [`usa21730`](reference/us_account.md#usa21730) | `api.us.account.daily_stock_return()` | 미국주식 일별종목수익률현황 |
| [`usa21731`](reference/us_account.md#usa21731) | `api.us.account.monthly_stock_return()` | 미국주식 월별종목수익률현황 |
| [`usa21732`](reference/us_account.md#usa21732) | `api.us.account.yearly_stock_return()` | 미국주식 연도별종목수익률현황 |
| [`usa23000`](reference/us_sector.md#usa23000) | `api.us.sector.sector_period_return()` | 미국주식 업종별 기간별 수익률 조회 |
| [`usa23100`](reference/us_sector.md#usa23100) | `api.us.sector.sector_top_bottom_change()` | 미국주식 업종별 등락률 상위/하위 조회 |
| [`usa23400`](reference/us_stock_info.md#usa23400) | `api.us.stock_info.volume_renewal()` | 미국주식 거래량갱신(주식/업종) |
| [`usa23401`](reference/us_stock_info.md#usa23401) | `api.us.stock_info.volume_renewal_etf()` | 미국주식 거래량갱신(ETF) |
| [`usa23402`](reference/us_stock_info.md#usa23402) | `api.us.stock_info.volume_renewal_watchlist()` | 미국주식 거래량갱신(관심종목) |
| [`usa24100`](reference/us_stock_info.md#usa24100) | `api.us.stock_info.new_high_low()` | 미국주식 신고가/신저가(주식/업종) |
| [`usa24101`](reference/us_stock_info.md#usa24101) | `api.us.stock_info.new_high_low_etf()` | 미국주식 신고가/신저가(ETF) |
| [`usa24110`](reference/us_ranking.md#usa24110) | `api.us.ranking.change_vs_high_low()` | 미국주식 최고최저가대비 상승하락(주식/업종) |
| [`usa24111`](reference/us_ranking.md#usa24111) | `api.us.ranking.change_vs_high_low_etf()` | 미국주식 최고최저가대비 상승하락(ETF) |
| [`usa24120`](reference/us_ranking.md#usa24120) | `api.us.ranking.rise_fall_on_date()` | 미국주식 특정일자 상승/하락 (주식/업종) |
| [`usa24121`](reference/us_ranking.md#usa24121) | `api.us.ranking.rise_fall_on_date_etf()` | 미국주식 특정일자 상승/하락(ETF) |
| [`usa24140`](reference/us_stock_info.md#usa24140) | `api.us.stock_info.gap_up_down()` | 미국주식 갭상승/갭하락(주식/업종) |
| [`usa24141`](reference/us_stock_info.md#usa24141) | `api.us.stock_info.gap_up_down_etf()` | 미국주식 갭상승/갭하락(ETF) |
| [`usa24150`](reference/us_ranking.md#usa24150) | `api.us.ranking.top_turnover()` | 미국주식 회전율 상위(주식/업종) |
| [`usa24151`](reference/us_ranking.md#usa24151) | `api.us.ranking.top_turnover_etf()` | 미국주식 회전율 상위(ETF) |
| [`usa24160`](reference/us_ranking.md#usa24160) | `api.us.ranking.consecutive_rise_fall()` | 미국주식 연속상승/하락 순위(주식/업종) |
| [`usa24161`](reference/us_ranking.md#usa24161) | `api.us.ranking.consecutive_rise_fall_etf()` | 미국주식 연속상승/하락 순위(ETF) |
| [`usa24162`](reference/us_ranking.md#usa24162) | `api.us.ranking.consecutive_rise_fall_watchlist()` | 미국주식 연속상승/하락 순위(관심종목) |
| [`usa24200`](reference/us_ranking.md#usa24200) | `api.us.ranking.top_order_book_remaining()` | 미국주식 호가잔량상위(주식/업종) |
| [`usa24201`](reference/us_ranking.md#usa24201) | `api.us.ranking.top_order_book_remaining_etf()` | 미국주식 호가잔량상위(ETF) |
| [`usa24210`](reference/us_stock_info.md#usa24210) | `api.us.stock_info.remaining_ratio_surge()` | 미국주식 잔량률급증(주식/업종) |
| [`usa24211`](reference/us_stock_info.md#usa24211) | `api.us.stock_info.remaining_ratio_surge_etf()` | 미국주식 잔량률급증(ETF) |
| [`usa24220`](reference/us_stock_info.md#usa24220) | `api.us.stock_info.volume_profile_concentration()` | 미국주식 매물대집중(주식/업종) |
| [`usa24221`](reference/us_stock_info.md#usa24221) | `api.us.stock_info.volume_profile_concentration_etf()` | 미국주식 매물대집중(ETF) |
| [`usa24290`](reference/us_ranking.md#usa24290) | `api.us.ranking.top_day_session_disparity()` | 미국주식 주간거래 괴리율 상위(주식/업종) |
| [`usa24291`](reference/us_ranking.md#usa24291) | `api.us.ranking.top_day_session_disparity_etf()` | 미국주식 주간거래 괴리율 상위(ETF) |
| [`usa24300`](reference/us_investment_info.md#usa24300) | `api.us.investment_info.research()` | 미국주식 리서치(미국주식/ETF) |
| [`usa26410`](reference/us_stock_info.md#usa26410) | `api.us.stock_info.yearly_change_by_stock()` | 미국주식 연도별 등락률(종목) |
| [`usa26411`](reference/us_stock_info.md#usa26411) | `api.us.stock_info.yearly_stock_change_by_sector()` | 미국주식 연도별 업종별 종목등락률 |
| [`usa26412`](reference/us_stock_info.md#usa26412) | `api.us.stock_info.yearly_stock_change_by_etf_category()` | 미국주식 연도별 ETF 카테고리별 종목등락률 |
| [`usa26413`](reference/us_stock_info.md#usa26413) | `api.us.stock_info.yearly_change_by_sector()` | 미국주식 연도별 등락률(업종) |
| [`usa26414`](reference/us_stock_info.md#usa26414) | `api.us.stock_info.yearly_change_by_etf()` | 미국주식 연도별 등락률(ETF) |
| [`ust20000`](reference/us_order.md#ust20000) | ⚠️ `api.us.order.buy_order()` | 미국주식 매수 주문 |
| [`ust20001`](reference/us_order.md#ust20001) | ⚠️ `api.us.order.sell_order()` | 미국주식 매도 주문 |
| [`ust20002`](reference/us_order.md#ust20002) | ⚠️ `api.us.order.modify_order()` | 미국주식 정정 주문 |
| [`ust20003`](reference/us_order.md#ust20003) | ⚠️ `api.us.order.cancel_order()` | 미국주식 취소 주문 |
| [`ust21050`](reference/us_account.md#ust21050) | `api.us.account.unfilled_orders()` | 미국주식 원장 미체결 |
| [`ust21070`](reference/us_account.md#ust21070) | `api.us.account.ledger_balance()` | 미국주식 원장잔고확인 |
| [`ust21100`](reference/us_account.md#ust21100) | `api.us.account.transaction_history()` | 미국주식 거래내역 |
| [`ust21110`](reference/us_account.md#ust21110) | `api.us.account.overseas_deposit()` | 해외주식 예수금 |
| [`ust21111`](reference/us_account.md#ust21111) | `api.us.account.krw_withdrawable_amount()` | 원화출금가능 금액 조회(원화대용 포함) |
| [`ust21120`](reference/us_account.md#ust21120) | `api.us.account.deposit_valuation_by_currency()` | 통화별 예수금 및 증권 평가금현황 |
| [`ust21121`](reference/us_account.md#ust21121) | `api.us.account.ledger_valuation()` | 해외증권 원장 평가금액현황 |
| [`ust21131`](reference/us_account.md#ust21131) | `api.us.account.valuation_on_date()` | 해외증권 특정일 평가금액 |
| [`ust21132`](reference/us_account.md#ust21132) | `api.us.account.deposit_valuation_by_currency_on_date()` | 특정일 통화별 예수금 및 증권 평가금 |
| [`ust21150`](reference/us_account.md#ust21150) | `api.us.account.daily_order_executions()` | 미국주식 일별 주문체결내역 |
| [`ust21160`](reference/us_account.md#ust21160) | `api.us.account.deposit_detail()` | 미국주식 예수금 상세 |
| [`ust21170`](reference/us_account.md#ust21170) | `api.us.account.today_realized_pnl_by_stock()` | 미국주식 당일 종목별 실현손익 |
| [`ust21180`](reference/us_account.md#ust21180) | `api.us.account.orders_by_period()` | 미국주식 기간별 주문내역 |
| [`ust21510`](reference/us_account.md#ust21510) | `api.us.account.today_order_executions()` | 미국주식 당일 주문체결 확인 |
| [`ust21530`](reference/us_account.md#ust21530) | `api.us.account.realized_pnl()` | 미국주식 실현손익 |
| [`ust21610`](reference/us_account.md#ust21610) | `api.us.account.today_trades()` | 미국주식 당일매매 |
| [`ust21620`](reference/us_account.md#ust21620) | `api.us.account.today_trades_summary()` | 미국주식 당일매매정리 |
| [`ust21630`](reference/us_account.md#ust21630) | `api.us.account.today_realized_pnl()` | 미국주식 당일 실현손익 |
| [`ust21640`](reference/us_account.md#ust21640) | `api.us.account.daily_realized_pnl_by_stock()` | 미국주식 일별 종목별 실현손익 |
| [`ust21650`](reference/us_account.md#ust21650) | `api.us.account.period_return()` | 미국주식 기간별 수익률 현황 |
| [`ust21660`](reference/us_account.md#ust21660) | `api.us.account.daily_realized_pnl()` | 미국주식 일별 실현손익 |
| [`ust21661`](reference/us_account.md#ust21661) | `api.us.account.monthly_realized_pnl()` | 미국주식 월별 실현손익 |
| [`ust31300`](reference/us_currency_exchange.md#ust31300) | `api.us.currency_exchange.estimated_exchange_amount()` | 환전 예상 금액 조회 |
| [`ust31301`](reference/us_currency_exchange.md#ust31301) | `api.us.currency_exchange.exchange_rate()` | 환율 조회 |
| [`ust31302`](reference/us_currency_exchange.md#ust31302) | ⚠️ `api.us.currency_exchange.request_exchange()` | 환전 신청 |
| [`ust31490`](reference/us_order.md#ust31490) | `api.us.order.orderable_quantity()` | 미국주식 주문가능수량(종목/증거금률별) |
