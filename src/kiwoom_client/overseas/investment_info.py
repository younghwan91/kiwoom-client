"""US stock Investment info (미국주식 투자정보) endpoints for the Kiwoom REST API.

실서버 미검증 — not yet verified against the live server.
"""

from __future__ import annotations

from typing import Any, Generic

from kiwoom_client.base import ClientProtocol, ResponseT


class USInvestmentInfo(Generic[ResponseT]):
    """Wraps all US stock Investment info (미국주식 투자정보) endpoints under /api/us/invtinfo.

    Args:
        client: An authenticated BaseClient (sync) or AsyncBaseClient.
    """

    RESOURCE_URL = "/api/us/invtinfo"

    def __init__(self, client: ClientProtocol[ResponseT]) -> None:
        self._client = client

    def research(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 리서치(미국주식/ETF) (US Stock/ETF Research)"""
        return self._client.request(self.RESOURCE_URL, "usa24300", kwargs, cont_yn, next_key)
