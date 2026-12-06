# 자동 생성 — 고치지 말 것. scripts/build_stubs.py 가 spec/catalog.json 으로 만든다.
# 런타임은 .py 그대로(**kwargs). 스텁은 요청 필드를 IDE·mypy 에 알려 줄 뿐이다.
from collections.abc import Awaitable
from typing import Any, Generic

from kiwoom_client.base import ClientProtocol, ResponseT
from kiwoom_client.spec.responses import (
    USDailyChartResponse,
    USMinuteChartResponse,
    USMonthlyChartResponse,
    USQuarterlyChartResponse,
    USTickChartResponse,
    USWeeklyChartResponse,
    USYearlyChartResponse,
)

class USChart(Generic[ResponseT]):
    """Wraps all US stock Chart (미국주식 차트) endpoints under /api/us/chart.

    Args:
        client: An authenticated BaseClient (sync) or AsyncBaseClient.
    """

    RESOURCE_URL: str

    def __init__(self, client: ClientProtocol[ResponseT]) -> None: ...

    def daily_chart(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_cd: str = ...,
        strt_dt: str = ...,
        upd_stkpc_tp: str = ...,
        exrt_appl_tp: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 일 차트 (US Daily Chart)

        api_id ``usa06012`` · 미국주식 일 차트 · ``POST /api/us/chart``

        Args:
            stex_tp: 거래소구분 (필수) — NA: AMEX, ND: NASDAQ, NY: NYSE
            stk_cd: 종목코드
            strt_dt: 시작일자 — YYYYMMDD
            upd_stkpc_tp: 수정주가구분 — 0:미적용, 1:적용
            exrt_appl_tp: 환율적용구분 — 0:미적용, 1:적용
        """
        ...

    def minute_chart(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_cd: str = ...,
        strt_dt: str = ...,
        tic_scope: str = ...,
        upd_stkpc_tp: str = ...,
        exrt_appl_tp: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 분 차트 (US Minute Chart)

        api_id ``usa06011`` · 미국주식 분 차트 · ``POST /api/us/chart``

        Args:
            stex_tp: 거래소구분 (필수) — NA: AMEX, ND: NASDAQ, NY: NYSE
            stk_cd: 종목코드
            strt_dt: 시작일자 — YYYYMMDD
            tic_scope: XX분봉
            upd_stkpc_tp: 수정주가구분 — 0:미적용, 1:적용
            exrt_appl_tp: 환율적용구분 — 0:미적용, 1:적용
        """
        ...

    def monthly_chart(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_cd: str = ...,
        strt_dt: str = ...,
        upd_stkpc_tp: str = ...,
        exrt_appl_tp: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 월 차트 (US Monthly Chart)

        api_id ``usa06014`` · 미국주식 월 차트 · ``POST /api/us/chart``

        Args:
            stex_tp: 거래소구분 (필수) — NA: AMEX, ND: NASDAQ, NY: NYSE
            stk_cd: 종목코드
            strt_dt: 시작일자 — YYYYMMDD
            upd_stkpc_tp: 수정주가구분 — 0:미적용, 1:적용
            exrt_appl_tp: 환율적용구분 — 0:미적용, 1:적용
        """
        ...

    def quarterly_chart(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_cd: str = ...,
        strt_dt: str = ...,
        upd_stkpc_tp: str = ...,
        exrt_appl_tp: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 분기 차트 (US Quarterly Chart)

        api_id ``usa06016`` · 미국주식 분기 차트 · ``POST /api/us/chart``

        Args:
            stex_tp: 거래소구분 (필수) — NA: AMEX, ND: NASDAQ, NY: NYSE
            stk_cd: 종목코드
            strt_dt: 시작일자 — YYYYMMDD
            upd_stkpc_tp: 수정주가구분 — 0:미적용, 1:적용
            exrt_appl_tp: 환율적용구분 — 0:미적용, 1:적용
        """
        ...

    def tick_chart(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_cd: str = ...,
        tic_scope: str = ...,
        upd_stkpc_tp: str = ...,
        exrt_appl_tp: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 틱 차트 (US Tick Chart)

        api_id ``usa06010`` · 미국주식 틱 차트 · ``POST /api/us/chart``

        Args:
            stex_tp: 거래소구분 (필수)
            stk_cd: 종목코드 (필수)
            tic_scope: 틱범위
            upd_stkpc_tp: 수정주가구분 — 0:미적용, 1:적용
            exrt_appl_tp: 환율적용구분 — 0:미적용, 1:적용
        """
        ...

    def weekly_chart(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_cd: str = ...,
        strt_dt: str = ...,
        upd_stkpc_tp: str = ...,
        exrt_appl_tp: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 주 차트 (US Weekly Chart)

        api_id ``usa06013`` · 미국주식 주 차트 · ``POST /api/us/chart``

        Args:
            stex_tp: 거래소구분 (필수) — NA: AMEX, ND: NASDAQ, NY: NYSE
            stk_cd: 종목코드
            strt_dt: 시작일자 — YYYYMMDD
            upd_stkpc_tp: 수정주가구분 — 0:미적용, 1:적용
            exrt_appl_tp: 환율적용구분 — 0:미적용, 1:적용
        """
        ...

    def yearly_chart(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_cd: str = ...,
        strt_dt: str = ...,
        upd_stkpc_tp: str = ...,
        exrt_appl_tp: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 년 차트 (US Yearly Chart)

        api_id ``usa06015`` · 미국주식 년 차트 · ``POST /api/us/chart``

        Args:
            stex_tp: 거래소구분 (필수) — NA: AMEX, ND: NASDAQ, NY: NYSE
            stk_cd: 종목코드
            strt_dt: 시작일자 — YYYYMMDD
            upd_stkpc_tp: 수정주가구분 — 0:미적용, 1:적용
            exrt_appl_tp: 환율적용구분 — 0:미적용, 1:적용
        """
        ...

class _TypedUSChart(USChart[dict[str, Any]]):
    """타입 검사 전용 — ``kiwoom_client.typed`` 의 메서드가 응답 TypedDict 를 돌려준다."""

    def daily_chart(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_cd: str = ...,
        strt_dt: str = ...,
        upd_stkpc_tp: str = ...,
        exrt_appl_tp: str = ...,
        **kwargs: Any,
    ) -> USDailyChartResponse: ...

    def minute_chart(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_cd: str = ...,
        strt_dt: str = ...,
        tic_scope: str = ...,
        upd_stkpc_tp: str = ...,
        exrt_appl_tp: str = ...,
        **kwargs: Any,
    ) -> USMinuteChartResponse: ...

    def monthly_chart(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_cd: str = ...,
        strt_dt: str = ...,
        upd_stkpc_tp: str = ...,
        exrt_appl_tp: str = ...,
        **kwargs: Any,
    ) -> USMonthlyChartResponse: ...

    def quarterly_chart(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_cd: str = ...,
        strt_dt: str = ...,
        upd_stkpc_tp: str = ...,
        exrt_appl_tp: str = ...,
        **kwargs: Any,
    ) -> USQuarterlyChartResponse: ...

    def tick_chart(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_cd: str = ...,
        tic_scope: str = ...,
        upd_stkpc_tp: str = ...,
        exrt_appl_tp: str = ...,
        **kwargs: Any,
    ) -> USTickChartResponse: ...

    def weekly_chart(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_cd: str = ...,
        strt_dt: str = ...,
        upd_stkpc_tp: str = ...,
        exrt_appl_tp: str = ...,
        **kwargs: Any,
    ) -> USWeeklyChartResponse: ...

    def yearly_chart(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_cd: str = ...,
        strt_dt: str = ...,
        upd_stkpc_tp: str = ...,
        exrt_appl_tp: str = ...,
        **kwargs: Any,
    ) -> USYearlyChartResponse: ...

class _AsyncTypedUSChart(USChart[Awaitable[dict[str, Any]]]):
    """타입 검사 전용 — ``kiwoom_client.typed`` 의 메서드가 응답 TypedDict 를 돌려준다."""

    def daily_chart(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_cd: str = ...,
        strt_dt: str = ...,
        upd_stkpc_tp: str = ...,
        exrt_appl_tp: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USDailyChartResponse]: ...

    def minute_chart(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_cd: str = ...,
        strt_dt: str = ...,
        tic_scope: str = ...,
        upd_stkpc_tp: str = ...,
        exrt_appl_tp: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USMinuteChartResponse]: ...

    def monthly_chart(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_cd: str = ...,
        strt_dt: str = ...,
        upd_stkpc_tp: str = ...,
        exrt_appl_tp: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USMonthlyChartResponse]: ...

    def quarterly_chart(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_cd: str = ...,
        strt_dt: str = ...,
        upd_stkpc_tp: str = ...,
        exrt_appl_tp: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USQuarterlyChartResponse]: ...

    def tick_chart(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_cd: str = ...,
        tic_scope: str = ...,
        upd_stkpc_tp: str = ...,
        exrt_appl_tp: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USTickChartResponse]: ...

    def weekly_chart(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_cd: str = ...,
        strt_dt: str = ...,
        upd_stkpc_tp: str = ...,
        exrt_appl_tp: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USWeeklyChartResponse]: ...

    def yearly_chart(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_cd: str = ...,
        strt_dt: str = ...,
        upd_stkpc_tp: str = ...,
        exrt_appl_tp: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USYearlyChartResponse]: ...
