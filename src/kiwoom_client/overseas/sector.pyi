# 자동 생성 — 고치지 말 것. scripts/build_stubs.py 가 spec/catalog.json 으로 만든다.
# 런타임은 .py 그대로(**kwargs). 스텁은 요청 필드를 IDE·mypy 에 알려 줄 뿐이다.
from collections.abc import Awaitable
from typing import Any, Generic

from kiwoom_client.base import ClientProtocol, ResponseT
from kiwoom_client.spec.responses import (
    USSectorPeriodReturnResponse,
    USSectorTopBottomChangeResponse,
)

class USSector(Generic[ResponseT]):
    """Wraps all US stock Sector (미국주식 업종) endpoints under /api/us/sect.

    Args:
        client: An authenticated BaseClient (sync) or AsyncBaseClient.
    """

    RESOURCE_URL: str

    def __init__(self, client: ClientProtocol[ResponseT]) -> None: ...

    def sector_period_return(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        inds_cd: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 업종별 기간별 수익률 조회 (US Sector Return by Period)

        api_id ``usa23000`` · 미국주식 업종별 기간별 수익률 조회 · ``POST /api/us/sect``

        Args:
            stex_tp: 거래소 구분 — 0:전체,1:NYSE,2:AMEX,3:NASDAQ
            inds_cd: 업종 코드 — 0:전체, usa10101 참고
        """
        ...

    def sector_top_bottom_change(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        sort_tp: str = ...,
        inds_cd: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 업종별 등락률 상위/하위 조회 (US Sector Top/Bottom Change Rate)

        api_id ``usa23100`` · 미국주식 업종별 등락률 상위/하위 조회 · ``POST /api/us/sect``

        Args:
            stex_tp: 거래소 구분 — 0:전체,1:NY(NYSE),2:NA(AMEX),3:ND(NASDAQ)
            sort_tp: 정렬기준구분 — 1:등락율상위,2:등락율하위
            inds_cd: 업종코드 — 000:전체(기본값), usa10101 참고
        """
        ...

class _TypedUSSector(USSector[dict[str, Any]]):
    """타입 검사 전용 — ``kiwoom_client.typed`` 의 메서드가 응답 TypedDict 를 돌려준다."""

    def sector_period_return(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        inds_cd: str = ...,
        **kwargs: Any,
    ) -> USSectorPeriodReturnResponse: ...

    def sector_top_bottom_change(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        sort_tp: str = ...,
        inds_cd: str = ...,
        **kwargs: Any,
    ) -> USSectorTopBottomChangeResponse: ...

class _AsyncTypedUSSector(USSector[Awaitable[dict[str, Any]]]):
    """타입 검사 전용 — ``kiwoom_client.typed`` 의 메서드가 응답 TypedDict 를 돌려준다."""

    def sector_period_return(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        inds_cd: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USSectorPeriodReturnResponse]: ...

    def sector_top_bottom_change(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        sort_tp: str = ...,
        inds_cd: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USSectorTopBottomChangeResponse]: ...
