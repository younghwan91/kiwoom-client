# 자동 생성 — 고치지 말 것. scripts/build_stubs.py 가 spec/catalog.json 으로 만든다.
# 런타임은 .py 그대로(**kwargs). 스텁은 요청 필드를 IDE·mypy 에 알려 줄 뿐이다.
from collections.abc import Awaitable
from typing import Any, Generic

from kiwoom_client.base import ClientProtocol, ResponseT
from kiwoom_client.spec.responses import USResearchResponse

class USInvestmentInfo(Generic[ResponseT]):
    """Wraps all US stock Investment info (미국주식 투자정보) endpoints under /api/us/invtinfo.

    Args:
        client: An authenticated BaseClient (sync) or AsyncBaseClient.
    """

    RESOURCE_URL: str

    def __init__(self, client: ClientProtocol[ResponseT]) -> None: ...

    def research(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        qry_tp: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 리서치(미국주식/ETF) (US Stock/ETF Research)

        api_id ``usa24300`` · 미국주식 리서치(미국주식/ETF) · ``POST /api/us/invtinfo``

        Args:
            qry_tp: 주식/ETF 구분 — 0:미국주식 1:글로벌ETF
        """
        ...

class _TypedUSInvestmentInfo(USInvestmentInfo[dict[str, Any]]):
    """타입 검사 전용 — ``kiwoom_client.typed`` 의 메서드가 응답 TypedDict 를 돌려준다."""

    def research(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        qry_tp: str = ...,
        **kwargs: Any,
    ) -> USResearchResponse: ...

class _AsyncTypedUSInvestmentInfo(USInvestmentInfo[Awaitable[dict[str, Any]]]):
    """타입 검사 전용 — ``kiwoom_client.typed`` 의 메서드가 응답 TypedDict 를 돌려준다."""

    def research(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        qry_tp: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USResearchResponse]: ...
