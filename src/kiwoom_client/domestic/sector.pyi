# 자동 생성 — 고치지 말 것. scripts/build_stubs.py 가 spec/catalog.json 으로 만든다.
# 런타임은 .py 그대로(**kwargs). 스텁은 요청 필드를 IDE·mypy 에 알려 줄 뿐이다.
from collections.abc import Awaitable
from typing import Any, Generic

from kiwoom_client.base import ClientProtocol, ResponseT
from kiwoom_client.spec.responses import (
    AllIndustryIndexResponse,
    IndustryCurrentPriceResponse,
    IndustryDailyPriceResponse,
    IndustryInvestorNetBuyResponse,
    IndustryProgramTradingResponse,
    IndustryStockPriceResponse,
)

class Sector(Generic[ResponseT]):
    """Wraps all Sector (업종) endpoints under /api/dostk/sect.

    Args:
        client: An authenticated BaseClient (sync) or AsyncBaseClient.
    """

    RESOURCE_URL: str

    def __init__(self, client: ClientProtocol[ResponseT]) -> None: ...

    def all_industry_index(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        inds_cd: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """전업종지수요청 (All Industry Index)

        api_id ``ka20003`` · 전업종지수요청 · ``POST /api/dostk/sect``

        Args:
            inds_cd: 업종코드 (필수) — 001:종합(KOSPI), 101:종합(KOSDAQ)
        """
        ...

    def industry_current_price(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        mrkt_tp: str = ...,
        inds_cd: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """업종현재가요청 (Industry Current Price)

        api_id ``ka20001`` · 업종현재가요청 · ``POST /api/dostk/sect``

        Args:
            mrkt_tp: 시장구분 (필수) — 0:코스피, 1:코스닥, 2:코스피200
            inds_cd: 업종코드 (필수) — 001:종합(KOSPI), 002:대형주, 003:중형주, 004:소형주
                101:종합(KOSDAQ), 201:KOSPI200, 302:KOSTAR, 701: KRX100 나머지 ※ 업종코드 참고
        """
        ...

    def industry_daily_price(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        mrkt_tp: str = ...,
        inds_cd: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """업종현재가일별요청 (Industry Daily Price)

        api_id ``ka20009`` · 업종현재가일별요청 · ``POST /api/dostk/sect``

        Args:
            mrkt_tp: 시장구분 (필수) — 0:코스피, 1:코스닥, 2:코스피200
            inds_cd: 업종코드 (필수) — 001:종합(KOSPI), 002:대형주, 003:중형주, 004:소형주
                101:종합(KOSDAQ), 201:KOSPI200, 302:KOSTAR, 701: KRX100 나머지 ※ 업종코드 참고
        """
        ...

    def industry_investor_net_buy(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        mrkt_tp: str = ...,
        amt_qty_tp: str = ...,
        base_dt: str = ...,
        stex_tp: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """업종별투자자순매수요청 (Industry Investor Net Buy)

        api_id ``ka10051`` · 업종별투자자순매수요청 · ``POST /api/dostk/sect``

        Args:
            mrkt_tp: 시장구분 (필수) — 코스피:0, 코스닥:1
            amt_qty_tp: 금액수량구분 (필수) — 금액:0, 수량:1
            base_dt: 기준일자 — YYYYMMDD
            stex_tp: 거래소구분 (필수) — 1:KRX, 2:NXT, 3:통합
        """
        ...

    def industry_program_trading(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stk_cd: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """업종프로그램매매요청 (Industry Program Trading)

        api_id ``ka10010`` · 업종프로그램요청 · ``POST /api/dostk/sect``

        Args:
            stk_cd: 종목코드 (필수) — 거래소별 종목코드 (KRX:039490,NXT:039490_NX,SOR:039490_AL)
        """
        ...

    def industry_stock_price(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        mrkt_tp: str = ...,
        inds_cd: str = ...,
        stex_tp: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """업종별주가요청 (Industry Stock Price)

        api_id ``ka20002`` · 업종별주가요청 · ``POST /api/dostk/sect``

        Args:
            mrkt_tp: 시장구분 (필수) — 0:코스피, 1:코스닥, 2:코스피200
            inds_cd: 업종코드 (필수) — 001:종합(KOSPI), 002:대형주, 003:중형주, 004:소형주
                101:종합(KOSDAQ), 201:KOSPI200, 302:KOSTAR, 701: KRX100 나머지 ※ 업종코드 참고
            stex_tp: 거래소구분 (필수) — 1:KRX, 2:NXT, 3:통합
        """
        ...

class _TypedSector(Sector[dict[str, Any]]):
    """타입 검사 전용 — ``kiwoom_client.typed`` 의 메서드가 응답 TypedDict 를 돌려준다."""

    def all_industry_index(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        inds_cd: str = ...,
        **kwargs: Any,
    ) -> AllIndustryIndexResponse: ...

    def industry_current_price(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        mrkt_tp: str = ...,
        inds_cd: str = ...,
        **kwargs: Any,
    ) -> IndustryCurrentPriceResponse: ...

    def industry_daily_price(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        mrkt_tp: str = ...,
        inds_cd: str = ...,
        **kwargs: Any,
    ) -> IndustryDailyPriceResponse: ...

    def industry_investor_net_buy(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        mrkt_tp: str = ...,
        amt_qty_tp: str = ...,
        base_dt: str = ...,
        stex_tp: str = ...,
        **kwargs: Any,
    ) -> IndustryInvestorNetBuyResponse: ...

    def industry_program_trading(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stk_cd: str = ...,
        **kwargs: Any,
    ) -> IndustryProgramTradingResponse: ...

    def industry_stock_price(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        mrkt_tp: str = ...,
        inds_cd: str = ...,
        stex_tp: str = ...,
        **kwargs: Any,
    ) -> IndustryStockPriceResponse: ...

class _AsyncTypedSector(Sector[Awaitable[dict[str, Any]]]):
    """타입 검사 전용 — ``kiwoom_client.typed`` 의 메서드가 응답 TypedDict 를 돌려준다."""

    def all_industry_index(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        inds_cd: str = ...,
        **kwargs: Any,
    ) -> Awaitable[AllIndustryIndexResponse]: ...

    def industry_current_price(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        mrkt_tp: str = ...,
        inds_cd: str = ...,
        **kwargs: Any,
    ) -> Awaitable[IndustryCurrentPriceResponse]: ...

    def industry_daily_price(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        mrkt_tp: str = ...,
        inds_cd: str = ...,
        **kwargs: Any,
    ) -> Awaitable[IndustryDailyPriceResponse]: ...

    def industry_investor_net_buy(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        mrkt_tp: str = ...,
        amt_qty_tp: str = ...,
        base_dt: str = ...,
        stex_tp: str = ...,
        **kwargs: Any,
    ) -> Awaitable[IndustryInvestorNetBuyResponse]: ...

    def industry_program_trading(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stk_cd: str = ...,
        **kwargs: Any,
    ) -> Awaitable[IndustryProgramTradingResponse]: ...

    def industry_stock_price(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        mrkt_tp: str = ...,
        inds_cd: str = ...,
        stex_tp: str = ...,
        **kwargs: Any,
    ) -> Awaitable[IndustryStockPriceResponse]: ...
