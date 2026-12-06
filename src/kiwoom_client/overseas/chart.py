"""US stock Chart (미국주식 차트) endpoints for the Kiwoom REST API.

실서버 미검증 — not yet verified against the live server.
"""

from __future__ import annotations

from typing import Any, Generic

from kiwoom_client.base import ClientProtocol, ResponseT


class USChart(Generic[ResponseT]):
    """Wraps all US stock Chart (미국주식 차트) endpoints under /api/us/chart.

    Args:
        client: An authenticated BaseClient (sync) or AsyncBaseClient.
    """

    RESOURCE_URL = "/api/us/chart"

    def __init__(self, client: ClientProtocol[ResponseT]) -> None:
        self._client = client

    def tick_chart(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 틱 차트 (US Tick Chart)"""
        return self._client.request(self.RESOURCE_URL, "usa06010", kwargs, cont_yn, next_key)

    def minute_chart(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 분 차트 (US Minute Chart)"""
        return self._client.request(self.RESOURCE_URL, "usa06011", kwargs, cont_yn, next_key)

    def daily_chart(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 일 차트 (US Daily Chart)"""
        return self._client.request(self.RESOURCE_URL, "usa06012", kwargs, cont_yn, next_key)

    def weekly_chart(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 주 차트 (US Weekly Chart)"""
        return self._client.request(self.RESOURCE_URL, "usa06013", kwargs, cont_yn, next_key)

    def monthly_chart(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 월 차트 (US Monthly Chart)"""
        return self._client.request(self.RESOURCE_URL, "usa06014", kwargs, cont_yn, next_key)

    def yearly_chart(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 년 차트 (US Yearly Chart)"""
        return self._client.request(self.RESOURCE_URL, "usa06015", kwargs, cont_yn, next_key)

    def quarterly_chart(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 분기 차트 (US Quarterly Chart)"""
        return self._client.request(self.RESOURCE_URL, "usa06016", kwargs, cont_yn, next_key)
