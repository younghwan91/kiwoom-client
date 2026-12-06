"""US stock Order (미국주식 주문) endpoints for the Kiwoom REST API.

실서버 미검증 — not yet verified against the live server.
"""

from __future__ import annotations

from typing import Any, Generic

from kiwoom_client.base import ClientProtocol, ResponseT


class USOrder(Generic[ResponseT]):
    """Wraps all US stock Order (미국주식 주문) endpoints under /api/us/ordr.

    .. warning::
        실주문 모듈입니다. ``is_mock=False``(기본값)면 실계좌에 미국주식 주문이 나갑니다.
        MCP 서버는 미국주식 엔드포인트를 도구로 내놓지 않습니다.

    Args:
        client: An authenticated BaseClient (sync) or AsyncBaseClient.
    """

    RESOURCE_URL = "/api/us/ordr"

    def __init__(self, client: ClientProtocol[ResponseT]) -> None:
        self._client = client

    def buy_order(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 매수 주문 (US Stock Buy Order)"""
        return self._client.request(self.RESOURCE_URL, "ust20000", kwargs, cont_yn, next_key)

    def sell_order(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 매도 주문 (US Stock Sell Order)"""
        return self._client.request(self.RESOURCE_URL, "ust20001", kwargs, cont_yn, next_key)

    def modify_order(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 정정 주문 (US Stock Modify Order)"""
        return self._client.request(self.RESOURCE_URL, "ust20002", kwargs, cont_yn, next_key)

    def cancel_order(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 취소 주문 (US Stock Cancel Order)"""
        return self._client.request(self.RESOURCE_URL, "ust20003", kwargs, cont_yn, next_key)

    def orderable_quantity(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 주문가능수량(종목/증거금률별) (US Orderable Quantity (by Stock/Margin Rate))"""
        return self._client.request(self.RESOURCE_URL, "ust31490", kwargs, cont_yn, next_key)
