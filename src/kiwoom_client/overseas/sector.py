"""US stock Sector (미국주식 업종) endpoints for the Kiwoom REST API.

실서버 미검증 — not yet verified against the live server.
"""

from __future__ import annotations

from typing import Any, Generic

from kiwoom_client.base import ClientProtocol, ResponseT


class USSector(Generic[ResponseT]):
    """Wraps all US stock Sector (미국주식 업종) endpoints under /api/us/sect.

    Args:
        client: An authenticated BaseClient (sync) or AsyncBaseClient.
    """

    RESOURCE_URL = "/api/us/sect"

    def __init__(self, client: ClientProtocol[ResponseT]) -> None:
        self._client = client

    def sector_period_return(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 업종별 기간별 수익률 조회 (US Sector Return by Period)"""
        return self._client.request(self.RESOURCE_URL, "usa23000", kwargs, cont_yn, next_key)

    def sector_top_bottom_change(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 업종별 등락률 상위/하위 조회 (US Sector Top/Bottom Change Rate)"""
        return self._client.request(self.RESOURCE_URL, "usa23100", kwargs, cont_yn, next_key)
