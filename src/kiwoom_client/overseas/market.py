"""US stock Market (미국주식 시세) endpoints for the Kiwoom REST API.

실서버 미검증 — not yet verified against the live server.
"""

from __future__ import annotations

from typing import Any, Generic

from kiwoom_client.base import ClientProtocol, ResponseT


class USMarket(Generic[ResponseT]):
    """Wraps all US stock Market (미국주식 시세) endpoints under /api/us/mrkcond.

    Args:
        client: An authenticated BaseClient (sync) or AsyncBaseClient.
    """

    RESOURCE_URL = "/api/us/mrkcond"

    def __init__(self, client: ClientProtocol[ResponseT]) -> None:
        self._client = client

    def current_price(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 현재가 종목정보 (US Current Price and Stock Info)"""
        return self._client.request(self.RESOURCE_URL, "usa20100", kwargs, cont_yn, next_key)

    def order_book(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 현재가 10호가 (US 10-Level Order Book)"""
        return self._client.request(self.RESOURCE_URL, "usa20101", kwargs, cont_yn, next_key)

    def trade_details(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 상세 체결내역 (US Detailed Trades)"""
        return self._client.request(self.RESOURCE_URL, "usa20150", kwargs, cont_yn, next_key)

    def daily_trades(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 일별 체결내역 (US Daily Trades)"""
        return self._client.request(self.RESOURCE_URL, "usa20151", kwargs, cont_yn, next_key)

    def daily_prices(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 일별주가 (US Daily Prices)"""
        return self._client.request(self.RESOURCE_URL, "usa20590", kwargs, cont_yn, next_key)
