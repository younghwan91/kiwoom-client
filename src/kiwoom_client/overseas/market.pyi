# 자동 생성 — 고치지 말 것. scripts/build_stubs.py 가 spec/catalog.json 으로 만든다.
# 런타임은 .py 그대로(**kwargs). 스텁은 요청 필드를 IDE·mypy 에 알려 줄 뿐이다.
from collections.abc import Awaitable
from typing import Any, Generic

from kiwoom_client.base import ClientProtocol, ResponseT
from kiwoom_client.spec.responses import (
    USCurrentPriceResponse,
    USDailyPricesResponse,
    USDailyTradesResponse,
    USOrderBookResponse,
    USTradeDetailsResponse,
)

class USMarket(Generic[ResponseT]):
    """Wraps all US stock Market (미국주식 시세) endpoints under /api/us/mrkcond.

    Args:
        client: An authenticated BaseClient (sync) or AsyncBaseClient.
    """

    RESOURCE_URL: str

    def __init__(self, client: ClientProtocol[ResponseT]) -> None: ...

    def current_price(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_cd: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 현재가 종목정보 (US Current Price and Stock Info)

        api_id ``usa20100`` · 미국주식 현재가 종목정보 · ``POST /api/us/mrkcond``

        Args:
            stex_tp: 거래소구분 (필수) — NA: AMEX, ND: NASDAQ, NY: NYSE
            stk_cd: 종목코드 (필수)
        """
        ...

    def daily_prices(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_cd: str = ...,
        base_dt: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 일별주가 (US Daily Prices)

        api_id ``usa20590`` · 미국주식 일별주가 · ``POST /api/us/mrkcond``

        Args:
            stex_tp: 거래소구분 — NA:AMEX,ND:NASDAQ,NY:NYSE
            stk_cd: 종목코드
            base_dt: 기준일자 — 기준일자 이전 내역 조회
        """
        ...

    def daily_trades(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_cd: str = ...,
        base_dt: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 일별 체결내역 (US Daily Trades)

        api_id ``usa20151`` · 미국주식 일별 체결내역 · ``POST /api/us/mrkcond``

        Args:
            stex_tp: 거래소구분 (필수) — NA:AMEX,ND:NASDAQ,NY:NYSE
            stk_cd: 종목코드 (필수)
            base_dt: 기준일자 — 기준일자 이전 내역 조회
        """
        ...

    def order_book(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_cd: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 현재가 10호가 (US 10-Level Order Book)

        api_id ``usa20101`` · 미국주식 현재가 10호가 · ``POST /api/us/mrkcond``

        Args:
            stex_tp: 거래소구분 (필수) — NA: AMEX, ND: NASDAQ, NY: NYSE
            stk_cd: 종목코드 (필수)
        """
        ...

    def trade_details(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_cd: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 상세 체결내역 (US Detailed Trades)

        api_id ``usa20150`` · 미국주식 상세 체결내역 · ``POST /api/us/mrkcond``

        Args:
            stex_tp: 거래소구분 (필수) — NA:AMEX,ND:NASDAQ,NY:NYSE
            stk_cd: 종목코드 (필수)
        """
        ...

class _TypedUSMarket(USMarket[dict[str, Any]]):
    """타입 검사 전용 — ``kiwoom_client.typed`` 의 메서드가 응답 TypedDict 를 돌려준다."""

    def current_price(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_cd: str = ...,
        **kwargs: Any,
    ) -> USCurrentPriceResponse: ...

    def daily_prices(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_cd: str = ...,
        base_dt: str = ...,
        **kwargs: Any,
    ) -> USDailyPricesResponse: ...

    def daily_trades(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_cd: str = ...,
        base_dt: str = ...,
        **kwargs: Any,
    ) -> USDailyTradesResponse: ...

    def order_book(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_cd: str = ...,
        **kwargs: Any,
    ) -> USOrderBookResponse: ...

    def trade_details(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_cd: str = ...,
        **kwargs: Any,
    ) -> USTradeDetailsResponse: ...

class _AsyncTypedUSMarket(USMarket[Awaitable[dict[str, Any]]]):
    """타입 검사 전용 — ``kiwoom_client.typed`` 의 메서드가 응답 TypedDict 를 돌려준다."""

    def current_price(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_cd: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USCurrentPriceResponse]: ...

    def daily_prices(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_cd: str = ...,
        base_dt: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USDailyPricesResponse]: ...

    def daily_trades(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_cd: str = ...,
        base_dt: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USDailyTradesResponse]: ...

    def order_book(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_cd: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USOrderBookResponse]: ...

    def trade_details(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_cd: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USTradeDetailsResponse]: ...
