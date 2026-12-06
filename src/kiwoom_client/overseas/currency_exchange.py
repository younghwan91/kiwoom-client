"""US stock Currency exchange (미국주식 환전) endpoints for the Kiwoom REST API.

실서버 미검증 — not yet verified against the live server.
"""

from __future__ import annotations

from typing import Any, Generic

from kiwoom_client.base import ClientProtocol, ResponseT


class USCurrencyExchange(Generic[ResponseT]):
    """Wraps all US stock Currency exchange (미국주식 환전) endpoints under /api/us/exchange.

    .. warning::
        ``request_exchange``(ust31302 환전 신청)는 실계좌에서 실제로 환전합니다.

    Args:
        client: An authenticated BaseClient (sync) or AsyncBaseClient.
    """

    RESOURCE_URL = "/api/us/exchange"

    def __init__(self, client: ClientProtocol[ResponseT]) -> None:
        self._client = client

    def estimated_exchange_amount(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """환전 예상 금액 조회 (Estimated Exchange Amount)"""
        return self._client.request(self.RESOURCE_URL, "ust31300", kwargs, cont_yn, next_key)

    def exchange_rate(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """환율 조회 (Exchange Rate)"""
        return self._client.request(self.RESOURCE_URL, "ust31301", kwargs, cont_yn, next_key)

    def request_exchange(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """환전 신청 (Currency Exchange Request)"""
        return self._client.request(self.RESOURCE_URL, "ust31302", kwargs, cont_yn, next_key)
