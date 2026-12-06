"""US stock Watchlist (미국주식 관심종목) endpoints for the Kiwoom REST API.

실서버 미검증 — not yet verified against the live server.
"""

from __future__ import annotations

from typing import Any, Generic

from kiwoom_client.base import ClientProtocol, ResponseT


class USWatchlist(Generic[ResponseT]):
    """Wraps all US stock Watchlist (미국주식 관심종목) endpoints under /api/us/watchlist.

    Args:
        client: An authenticated BaseClient (sync) or AsyncBaseClient.
    """

    RESOURCE_URL = "/api/us/watchlist"

    def __init__(self, client: ClientProtocol[ResponseT]) -> None:
        self._client = client

    def group_list(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 관심종목 그룹 리스트 조회 (US Watchlist Group List)"""
        return self._client.request(self.RESOURCE_URL, "usa20200", kwargs, cont_yn, next_key)

    def group_detail(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 관심종목 그룹 상세 조회 (US Watchlist Group Detail)"""
        return self._client.request(self.RESOURCE_URL, "usa20201", kwargs, cont_yn, next_key)
