# 자동 생성 — 고치지 말 것. scripts/build_stubs.py 가 spec/catalog.json 으로 만든다.
# 런타임은 .py 그대로(**kwargs). 스텁은 요청 필드를 IDE·mypy 에 알려 줄 뿐이다.
from collections.abc import Awaitable
from typing import Any, Generic

from kiwoom_client.base import ClientProtocol, ResponseT
from kiwoom_client.spec.responses import USGroupDetailResponse, USGroupListResponse

class USWatchlist(Generic[ResponseT]):
    """Wraps all US stock Watchlist (미국주식 관심종목) endpoints under /api/us/watchlist.

    Args:
        client: An authenticated BaseClient (sync) or AsyncBaseClient.
    """

    RESOURCE_URL: str

    def __init__(self, client: ClientProtocol[ResponseT]) -> None: ...

    def group_detail(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        arn_grp_id: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 관심종목 그룹 상세 조회 (US Watchlist Group Detail)

        api_id ``usa20201`` · 미국주식 관심종목 그룹 상세 조회 · ``POST /api/us/watchlist``

        Args:
            arn_grp_id: 그룹SEQ — usa20200 응답 결과의 gcod값을 입력
        """
        ...

    def group_list(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 관심종목 그룹 리스트 조회 (US Watchlist Group List)

        api_id ``usa20200`` · 미국주식 관심종목 그룹 리스트 조회 · ``POST /api/us/watchlist``
        """
        ...

class _TypedUSWatchlist(USWatchlist[dict[str, Any]]):
    """타입 검사 전용 — ``kiwoom_client.typed`` 의 메서드가 응답 TypedDict 를 돌려준다."""

    def group_detail(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        arn_grp_id: str = ...,
        **kwargs: Any,
    ) -> USGroupDetailResponse: ...

    def group_list(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        **kwargs: Any,
    ) -> USGroupListResponse: ...

class _AsyncTypedUSWatchlist(USWatchlist[Awaitable[dict[str, Any]]]):
    """타입 검사 전용 — ``kiwoom_client.typed`` 의 메서드가 응답 TypedDict 를 돌려준다."""

    def group_detail(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        arn_grp_id: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USGroupDetailResponse]: ...

    def group_list(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        **kwargs: Any,
    ) -> Awaitable[USGroupListResponse]: ...
