"""US stock (미국주식) API modules — ``api.us.<module>``.

키움 REST API 의 미국주식 TR(``usa*``·``ust*``, URL ``/api/us/...``)을 국내 모듈
(:mod:`kiwoom_client.domestic`)과 같은 모양으로 감싼다: URL 하나 = 클래스 하나, TR 하나 = 메서드
하나, 시그니처는 ``(cont_yn="N", next_key="", **요청필드)``. 전송·인증·연속조회·호출 제한은 국내와
같은 클라이언트를 쓴다.

실서버 미검증 — not yet verified against the live server. 메서드와 필드는 키움 공식 명세에서 왔고,
실제 응답으로 확인한 적은 없다.

실시간(``/api/us/websocket``)은 ``api.create_websocket(market="us")`` 로 연다. 조건검색 페이로드는
``api.us.condition_search`` (WebSocket 이라 :data:`US_MODULE_NAMES` 에는 없다).

``api.us.order`` (ust20000~ust20003) 와 ``api.us.currency_exchange.request_exchange`` (ust31302) 는
실계좌에서 실제로 주문·환전한다. MCP 서버는 미국주식 엔드포인트를 도구로 내놓지 않는다.
"""

from __future__ import annotations

from typing import Generic

from kiwoom_client.base import ClientProtocol, ResponseT
from kiwoom_client.overseas.account import USAccount
from kiwoom_client.overseas.chart import USChart
from kiwoom_client.overseas.condition_search import USConditionSearch
from kiwoom_client.overseas.currency_exchange import USCurrencyExchange
from kiwoom_client.overseas.investment_info import USInvestmentInfo
from kiwoom_client.overseas.market import USMarket
from kiwoom_client.overseas.order import USOrder
from kiwoom_client.overseas.ranking import USRanking
from kiwoom_client.overseas.sector import USSector
from kiwoom_client.overseas.stock_info import USStockInfo
from kiwoom_client.overseas.watchlist import USWatchlist

#: ``api.us`` 아래 모듈 이름 — 문서·스텁·카탈로그 검사가 이 순서를 따른다.
US_MODULE_NAMES = (
    "account",
    "stock_info",
    "market",
    "chart",
    "order",
    "ranking",
    "sector",
    "investment_info",
    "watchlist",
    "currency_exchange",
)


class USStock(Generic[ResponseT]):
    """미국주식 (US stock) endpoint modules, created lazily — ``api.us.chart.daily_chart(...)``.

    Args:
        client: An authenticated BaseClient (sync) or AsyncBaseClient.
    """

    def __init__(self, client: ClientProtocol[ResponseT]) -> None:
        self._client = client
        self._account: USAccount[ResponseT] | None = None
        self._stock_info: USStockInfo[ResponseT] | None = None
        self._market: USMarket[ResponseT] | None = None
        self._chart: USChart[ResponseT] | None = None
        self._order: USOrder[ResponseT] | None = None
        self._ranking: USRanking[ResponseT] | None = None
        self._sector: USSector[ResponseT] | None = None
        self._investment_info: USInvestmentInfo[ResponseT] | None = None
        self._watchlist: USWatchlist[ResponseT] | None = None
        self._currency_exchange: USCurrencyExchange[ResponseT] | None = None
        self._condition_search: USConditionSearch | None = None

    @property
    def account(self) -> USAccount[ResponseT]:
        """미국주식 계좌 (US Account) endpoints — ``/api/us/acnt``."""
        if self._account is None:
            self._account = USAccount(self._client)
        return self._account

    @property
    def stock_info(self) -> USStockInfo[ResponseT]:
        """미국주식 종목정보 (US Stock info) endpoints — ``/api/us/stkinfo``."""
        if self._stock_info is None:
            self._stock_info = USStockInfo(self._client)
        return self._stock_info

    @property
    def market(self) -> USMarket[ResponseT]:
        """미국주식 시세 (US Market) endpoints — ``/api/us/mrkcond``."""
        if self._market is None:
            self._market = USMarket(self._client)
        return self._market

    @property
    def chart(self) -> USChart[ResponseT]:
        """미국주식 차트 (US Chart) endpoints — ``/api/us/chart``."""
        if self._chart is None:
            self._chart = USChart(self._client)
        return self._chart

    @property
    def order(self) -> USOrder[ResponseT]:
        """미국주식 주문 (US Order) endpoints — ``/api/us/ordr``."""
        if self._order is None:
            self._order = USOrder(self._client)
        return self._order

    @property
    def ranking(self) -> USRanking[ResponseT]:
        """미국주식 순위정보 (US Ranking) endpoints — ``/api/us/rkinfo``."""
        if self._ranking is None:
            self._ranking = USRanking(self._client)
        return self._ranking

    @property
    def sector(self) -> USSector[ResponseT]:
        """미국주식 업종 (US Sector) endpoints — ``/api/us/sect``."""
        if self._sector is None:
            self._sector = USSector(self._client)
        return self._sector

    @property
    def investment_info(self) -> USInvestmentInfo[ResponseT]:
        """미국주식 투자정보 (US Investment info) endpoints — ``/api/us/invtinfo``."""
        if self._investment_info is None:
            self._investment_info = USInvestmentInfo(self._client)
        return self._investment_info

    @property
    def watchlist(self) -> USWatchlist[ResponseT]:
        """미국주식 관심종목 (US Watchlist) endpoints — ``/api/us/watchlist``."""
        if self._watchlist is None:
            self._watchlist = USWatchlist(self._client)
        return self._watchlist

    @property
    def currency_exchange(self) -> USCurrencyExchange[ResponseT]:
        """미국주식 환전 (US Currency exchange) endpoints — ``/api/us/exchange``."""
        if self._currency_exchange is None:
            self._currency_exchange = USCurrencyExchange(self._client)
        return self._currency_exchange

    @property
    def condition_search(self) -> USConditionSearch:
        """미국주식 조건검색 (US Condition Search) payloads (WebSocket, ``/api/us/websocket``).

        Builds request payloads only — send them on
        ``api.create_websocket(market="us")``. Not one of :data:`US_MODULE_NAMES`
        (those are the REST modules). 실서버 미검증.
        """
        if self._condition_search is None:
            self._condition_search = USConditionSearch(self._client)
        return self._condition_search


__all__ = [
    "US_MODULE_NAMES",
    "USAccount",
    "USChart",
    "USConditionSearch",
    "USCurrencyExchange",
    "USInvestmentInfo",
    "USMarket",
    "USOrder",
    "USRanking",
    "USSector",
    "USStock",
    "USStockInfo",
    "USWatchlist",
]
