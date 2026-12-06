# 자동 생성 — 고치지 말 것. scripts/build_stubs.py 가 spec/catalog.json 으로 만든다.
# 런타임은 .py 그대로(**kwargs). 스텁은 요청 필드를 IDE·mypy 에 알려 줄 뿐이다.
from collections.abc import Awaitable
from typing import Any, Generic

from kiwoom_client.base import ClientProtocol, ResponseT
from kiwoom_client.spec.responses import (
    USChangeVsHighLowEtfResponse,
    USChangeVsHighLowResponse,
    USConsecutiveRiseFallEtfResponse,
    USConsecutiveRiseFallResponse,
    USConsecutiveRiseFallWatchlistResponse,
    USKiwoomTopTradedEtfResponse,
    USKiwoomTopTradedResponse,
    USRealtimeLookupRankResponse,
    USRiseFallOnDateEtfResponse,
    USRiseFallOnDateResponse,
    USTopChangeVsOpenEtfResponse,
    USTopChangeVsOpenResponse,
    USTopChangeVsOpenWatchlistResponse,
    USTopChangeVsPrevCloseEtfResponse,
    USTopChangeVsPrevCloseResponse,
    USTopCumulativeChangeEtfResponse,
    USTopCumulativeChangeResponse,
    USTopDaySessionDisparityEtfResponse,
    USTopDaySessionDisparityResponse,
    USTopMarketCapEtfResponse,
    USTopMarketCapResponse,
    USTopOrderBookRemainingEtfResponse,
    USTopOrderBookRemainingResponse,
    USTopPeriodChangeEtfResponse,
    USTopPeriodChangeResponse,
    USTopPeriodChangeWatchlistResponse,
    USTopPrevDayTradingEtfResponse,
    USTopPrevDayTradingResponse,
    USTopTradeValueTodayEtfResponse,
    USTopTradeValueTodayResponse,
    USTopTurnoverEtfResponse,
    USTopTurnoverResponse,
    USTopVolumeTodayEtfResponse,
    USTopVolumeTodayResponse,
    USTopWatchlistRegistrationsResponse,
)

class USRanking(Generic[ResponseT]):
    """Wraps all US stock Ranking (미국주식 순위정보) endpoints under /api/us/rkinfo.

    Args:
        client: An authenticated BaseClient (sync) or AsyncBaseClient.
    """

    RESOURCE_URL: str

    def __init__(self, client: ClientProtocol[ResponseT]) -> None: ...

    def change_vs_high_low(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        inds_cd: str = ...,
        stk_tp: str = ...,
        sort_tp: str = ...,
        dt_tp: str = ...,
        stk_cnd: str = ...,
        trde_qty_tp: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 최고최저가대비 상승하락(주식/업종) (US Rise/Fall vs High/Low (Stock/Sector))

        api_id ``usa24110`` · 미국주식 최고최저가대비 상승하락(주식/업종) · ``POST /api/us/rkinfo``

        Args:
            stex_tp: 거래소 구분 — 0:전체,1:NYSE,2:AMEX,3:NASDAQ
            inds_cd: 업종코드 — 000:전체, usa10101 API 참고, stk_tp(종목구분) 1일 경우
            stk_tp: 종목 구분 — 0:전체,1:주식
            sort_tp: 정렬기준구분 — 0:저가대비상승,1:고가대비하락
            dt_tp: 기간구분 — 0:연중,1:52주
            stk_cnd: 종목조건 — 0:전체,1:증100%,2:증50%
            trde_qty_tp: 거래량조건 — 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만
                이상)
            pric_cnd: 가격조건 — 0:전체 1:5미만,2:10미만,3:10이상,4:10~20,5:
                20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상
            trde_prica_cnd: 거래대금조건 — 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD,
                1만단위) 이상 (ex. 50: USD 50만 이상)
        """
        ...

    def change_vs_high_low_etf(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        etf_cat1: str = ...,
        etf_cat2: str = ...,
        sort_tp: str = ...,
        dt_tp: str = ...,
        stk_cnd: str = ...,
        trde_qty_tp: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 최고최저가대비 상승하락(ETF) (US Rise/Fall vs High/Low (ETF))

        api_id ``usa24111`` · 미국주식 최고최저가대비 상승하락(ETF) · ``POST /api/us/rkinfo``

        Args:
            stex_tp: 거래소 구분 — 0:전체,1:NYSE,2:AMEX,3:NASDAQ
            etf_cat1: ETF카테고리코드1 — ETF 대카테고리코드 (ETF이고 대분류일 경우 사용), usa10105
                cate1 속성 참고
            etf_cat2: ETF카테고리코드2 — ETF 중카테고리코드 (ETF이고 중분류일 경우 사용), usa10105
                cate2 속성 참고
            sort_tp: 정렬기준구분 — 0:저가대비상승,1:고가대비하락
            dt_tp: 기간구분 — 0:연중,1:52주
            stk_cnd: 종목조건 — 0:전체,1:증100%,2:증50%
            trde_qty_tp: 거래량조건 — 0:전체 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만
                이상)
            pric_cnd: 가격조건 — 0:전체 1:5미만,2:10미만,3:10이상,4:10~20,5:
                20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상
            trde_prica_cnd: 거래대금조건 — 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD,
                1만단위) 이상 (ex. 50: USD 50만 이상)
        """
        ...

    def consecutive_rise_fall(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        inds_cd: str = ...,
        stk_tp: str = ...,
        trde_qty_tp: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        sort_tp: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 연속상승/하락 순위(주식/업종) (US Consecutive Rise/Fall (Stock/Sector))

        api_id ``usa24160`` · 미국주식 연속상승/하락 순위(주식/업종) · ``POST /api/us/rkinfo``

        Args:
            stex_tp: 거래소구분 — 0:전체,1:NYSE,2:AMEX,3:NASDAQ
            inds_cd: 업종코드 — 000:전체, usa10101 API 참고, stk_tp(종목구분) 1일 경우
            stk_tp: 종목구분 — 0:전체,1:주식
            trde_qty_tp: 거래량조건 — 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만
                이상)
            stk_cnd: 종목조건 — 0:전체,1:증100%,2:증50%
            pric_cnd: 가격조건 —
                0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5:20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상
            trde_prica_cnd: 거래대금조건 — 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD,
                1만단위) 이상 (ex. 50: USD 50만 이상)
            sort_tp: 정렬기준 —
                0:연속일수상승,1:연속일수보합,2:연속일수하락,3:기준일대비상승,4:기준일대비보합,5:기준일대비
                하락
        """
        ...

    def consecutive_rise_fall_etf(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        etf_cat1: str = ...,
        etf_cat2: str = ...,
        trde_qty_tp: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        sort_tp: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 연속상승/하락 순위(ETF) (US Consecutive Rise/Fall (ETF))

        api_id ``usa24161`` · 미국주식 연속상승/하락 순위(ETF) · ``POST /api/us/rkinfo``

        Args:
            stex_tp: 거래소구분 — 0:전체,1:NYSE,2:AMEX,3:NASDAQ
            etf_cat1: ETF카테고리코드1 — ETF 대카테고리코드 (ETF이고 대분류일 경우 사용), usa10105
                cate1 속성 참고
            etf_cat2: ETF카테고리코드2 — ETF 중카테고리코드 (ETF이고 중분류일 경우 사용), usa10105
                cate2 속성 참고
            trde_qty_tp: 거래량조건 — 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만
                이상)
            stk_cnd: 종목조건 — 0:전체,1:증100%,2:증50%
            pric_cnd: 가격조건 —
                0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5:20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상
            trde_prica_cnd: 거래대금조건 — 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD,
                1만단위) 이상 (ex. 50: USD 50만 이상)
            sort_tp: 정렬기준 —
                0:연속일수상승,1:연속일수보합,2:연속일수하락,3:기준일대비상승,4:기준일대비보합,5:기준일대비
                하락
        """
        ...

    def consecutive_rise_fall_watchlist(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_cd: str = ...,
        trde_qty_tp: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        sort_tp: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 연속상승/하락 순위(관심종목) (US Consecutive Rise/Fall (Watchlist))

        api_id ``usa24162`` · 미국주식 연속상승/하락 순위(관심종목) · ``POST /api/us/rkinfo``

        Args:
            stex_tp: 거래소구분 — 0:전체,1:NYSE,2:AMEX,3:NASDAQ
            stk_cd: 관심종목 — [{'stex_tp':'거래소구분','stk_cd':'종목코드'},...]
            trde_qty_tp: 거래량조건 — 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만
                이상)
            stk_cnd: 종목조건 — 0:전체,1:증100%,2:증50%
            pric_cnd: 가격조건 —
                0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5:20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상
            trde_prica_cnd: 거래대금조건 — 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD,
                1만단위) 이상 (ex. 50: USD 50만 이상)
            sort_tp: 정렬기준 —
                0:연속일수상승,1:연속일수보합,2:연속일수하락,3:기준일대비상승,4:기준일대비보합,5:기준일대비
                하락
        """
        ...

    def kiwoom_top_traded(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        qry_tp: str = ...,
        dt_unit_tp: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """키움 거래 상위 종목(미국주식) (Kiwoom Top Traded (US Stocks))

        api_id ``usa20880`` · 키움 거래 상위 종목(미국주식) · ``POST /api/us/rkinfo``

        Args:
            qry_tp: 조회구분 —
                1:매수상위,2:매도상위,3:순매수상위,4:보유잔고상위,5:보유고객상위,6:거래비중상위(미국,미국
                ETF 분단위만 존재),7:거래대금상위(미국,미국 ETF 분단위만 존재)
            dt_unit_tp: 일,주,월단위구분 —
                1:일,2:주,3:월,4:년,분단위(5:10분,6:30분,7:60분,8:5분)-미국/미국ETF 만 존재
        """
        ...

    def kiwoom_top_traded_etf(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        qry_tp: str = ...,
        dt_unit_tp: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """키움 거래 상위 종목(미국 ETF) (Kiwoom Top Traded (US ETF))

        api_id ``usa20881`` · 키움 거래 상위 종목(미국 ETF) · ``POST /api/us/rkinfo``

        Args:
            qry_tp: 조회구분 —
                1:매수상위,2:매도상위,3:순매수상위,4:보유잔고상위,5:보유고객상위,6:거래비중상위(미국,미국
                ETF 분단위만 존재),7:거래대금상위(미국,미국 ETF 분단위만 존재)
            dt_unit_tp: 일,주,월단위구분 —
                1:일,2:주,3:월,4:년,분단위(5:10분,6:30분,7:60분,8:5분)-미국/미국ETF 만 존재
        """
        ...

    def realtime_lookup_rank(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        svc_type: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 실시간 종목 조회 순위 (US Real-time Most Viewed Stocks)

        api_id ``usa01980`` · 미국주식 실시간 종목 조회 순위 · ``POST /api/us/rkinfo``

        Args:
            svc_type: 서비스 유형 — B286:30초,B281:1분,B282:10분,B283:1시간,B284:당일
        """
        ...

    def rise_fall_on_date(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        inds_cd: str = ...,
        stk_tp: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_qty_tp: str = ...,
        trde_prica_cnd: str = ...,
        base_dt: str = ...,
        sort_tp: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 특정일자 상승/하락 (주식/업종) (US Rise/Fall on a Date (Stock/Sector))

        api_id ``usa24120`` · 미국주식 특정일자 상승/하락 (주식/업종) · ``POST /api/us/rkinfo``

        Args:
            stex_tp: 거래소구분 — 0:전체,1:NYSE,2:AMEX,3:NASDAQ
            inds_cd: 업종코드 — 000:전체, usa10101 API 참고, stk_tp(종목구분) 1일 경우
            stk_tp: 종목구분 — 0:전체,1:주식
            stk_cnd: 종목조건 — 0:전체,1:증100%,2:증50%
            pric_cnd: 가격조건 —
                0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5:20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상
            trde_qty_tp: 거래량조건 — 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만
                이상)
            trde_prica_cnd: 거래대금조건 — 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD,
                1만단위) 이상 (ex. 50: USD 50만 이상)
            base_dt: 기간 — YYYYMMDD
            sort_tp: 정렬기준 구분 — 0:상승,2:하락
        """
        ...

    def rise_fall_on_date_etf(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        etf_cat1: str = ...,
        etf_cat2: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_qty_tp: str = ...,
        trde_prica_cnd: str = ...,
        base_dt: str = ...,
        sort_tp: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 특정일자 상승/하락(ETF) (US Rise/Fall on a Date (ETF))

        api_id ``usa24121`` · 미국주식 특정일자 상승/하락(ETF) · ``POST /api/us/rkinfo``

        Args:
            stex_tp: 거래소구분 — 0:전체,1:NYSE,2:AMEX,3:NASDAQ
            etf_cat1: ETF카테고리코드1 — ETF 대카테고리코드 (ETF이고 대분류일 경우 사용), usa10105
                cate1 속성 참고
            etf_cat2: ETF카테고리코드2 — ETF 중카테고리코드 (ETF이고 중분류일 경우 사용), usa10105
                cate2 속성 참고
            stk_cnd: 종목조건 — 0:전체,1:증100%,2:증50%
            pric_cnd: 가격조건 —
                0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5:20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상
            trde_qty_tp: 거래량조건 — 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만
                이상)
            trde_prica_cnd: 거래대금조건 — 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD,
                1만단위) 이상 (ex. 50: USD 50만 이상)
            base_dt: 기간 — YYYYMMDD
            sort_tp: 정렬기준 구분 — 0:상승,2:하락
        """
        ...

    def top_change_vs_open(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        inds_cd: str = ...,
        trde_qty_tp: str = ...,
        stk_tp: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        sort_tp: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 시가대비 등락률상위(주식/업종) (US Top Change vs Open (Stock/Sector))

        api_id ``usa20920`` · 미국주식 시가대비 등락률상위(주식/업종) · ``POST /api/us/rkinfo``

        Args:
            stex_tp: 거래소구분 — 0:전체,1:NYSE,2:NASDAQ,3:AMEX
            inds_cd: 업종코드 — 000:전체, usa10101 API 참고, stk_tp(종목구분) 1일 경우
            trde_qty_tp: 거래량조건 — 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만
                이상)
            stk_tp: 종목구분 — 0:전체,1:주식
            stk_cnd: 종목조건 — 0:전체,1:증100%,2:증50%
            pric_cnd: 가격조건 —
                0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5:20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상
            trde_prica_cnd: 거래대금조건 — 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD,
                1만단위) 이상 (ex. 50: USD 50만 이상)
            sort_tp: 정렬기준 — 1:상승률,2:하락률
        """
        ...

    def top_change_vs_open_etf(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        etf_cat1: str = ...,
        etf_cat2: str = ...,
        trde_qty_tp: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        sort_tp: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 시가대비 등락률상위(ETF) (US Top Change vs Open (ETF))

        api_id ``usa20921`` · 미국주식 시가대비 등락률상위(ETF) · ``POST /api/us/rkinfo``

        Args:
            stex_tp: 거래소구분 — 0:전체,1:NYSE,2:NASDAQ,3:AMEX
            etf_cat1: ETF카테고리코드1 — ETF 대카테고리코드 (ETF이고 대분류일 경우 사용), usa10105
                cate1 속성 참고
            etf_cat2: ETF카테고리코드2 — ETF 중카테고리코드 (ETF이고 중분류일 경우 사용), usa10105
                cate2 속성 참고
            trde_qty_tp: 거래량조건 — 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만
                이상)
            stk_cnd: 종목조건 — 0:전체,1:증100%,2:증50%
            pric_cnd: 가격조건 —
                0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5:20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상
            trde_prica_cnd: 거래대금조건 — 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD,
                1만단위) 이상 (ex. 50: USD 50만 이상)
            sort_tp: 정렬기준 — 1:상승률,2:하락률
        """
        ...

    def top_change_vs_open_watchlist(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_cd: str = ...,
        sort_tp: str = ...,
        stk_tp: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        trde_qty_tp: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 시가대비 등락률상위(관심종목) (US Top Change vs Open (Watchlist))

        api_id ``usa20922`` · 미국주식 시가대비 등락률상위(관심종목) · ``POST /api/us/rkinfo``

        Args:
            stex_tp: 거래소구분 — 0:전체,1:NYSE,2:NASDAQ,3:AMEX
            stk_cd: 관심종목코드 — [{'stex_tp':'거래소구분','stk_cd':'종목코드'},...]
            sort_tp: 정렬기준 — 1:상승률, 2:하락률
            stk_tp: 종목구분 — 0:전체,1:주식,2:ETF
            stk_cnd: 종목조건 — 0:전체,1:증100%,2:증50%
            pric_cnd: 가격조건 —
                0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5:20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상
            trde_prica_cnd: 거래대금조건 — 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD,
                1만단위) 이상 (ex. 50: USD 50만 이상)
            trde_qty_tp: 거래량조건 — 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만
                이상)
        """
        ...

    def top_change_vs_prev_close(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        inds_cd: str = ...,
        inds_cls_tp: str = ...,
        sort_tp: str = ...,
        stk_tp: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        trde_qty_tp: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 전일대비 등락률상위(주식/업종) (US Top Change vs Prev Close (Stock/Sector))

        api_id ``usa20910`` · 미국주식 전일대비 등락률상위(주식/업종) · ``POST /api/us/rkinfo``

        Args:
            stex_tp: 거래소구분 — 0:전체,1:NYSE,2:NASDAQ,3:AMEX
            inds_cd: 업종코드 — 000:전체, usa10101 API 참고, stk_tp(종목구분) 1일 경우
            inds_cls_tp: 미국업종구분 — stk_tp(종목구분): 0일경우,
                0:전체,1:다우30,2:나스닥100,3:S&P500
            sort_tp: 정렬기준 — 1:전일대비 상승률, 2:전일대비 상승폭 3: 보합 4:전일대비 하락률
                5:전일대비 하락폭
            stk_tp: 종목구분 — 0:전체,1:주식
            stk_cnd: 종목조건 — 0:전체,1:증100%,2:증50%
            pric_cnd: 가격조건 —
                0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5:20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상
            trde_prica_cnd: 거래대금조건 — 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD,
                1만단위) 이상 (ex. 50: USD 50만 이상)
            trde_qty_tp: 거래량조건 — 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만
                이상)
        """
        ...

    def top_change_vs_prev_close_etf(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        etf_cat1: str = ...,
        etf_cat2: str = ...,
        sort_tp: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        trde_qty_tp: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 전일대비 등락률상위(ETF) (US Top Change vs Prev Close (ETF))

        api_id ``usa20911`` · 미국주식 전일대비 등락률상위(ETF) · ``POST /api/us/rkinfo``

        Args:
            stex_tp: 거래소구분 — 0:전체,1:NYSE,2:NASDAQ,3:AMEX
            etf_cat1: ETF카테고리코드1 — ETF 대카테고리코드 (ETF이고 대분류일 경우 사용), usa10105
                cate1 속성 참고
            etf_cat2: ETF카테고리코드2 — ETF 중카테고리코드 (ETF이고 중분류일 경우 사용), usa10105
                cate2 속성 참고
            sort_tp: 정렬기준 — 1:전일대비 상승률, 2:전일대비 상승폭 3: 보합 4:전일대비 하락률
                5:전일대비 하락폭
            stk_cnd: 종목조건 — 0:전체,1:증100%,2:증50%
            pric_cnd: 가격조건 —
                0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5:20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상
            trde_prica_cnd: 거래대금조건 — 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD,
                1만단위) 이상 (ex. 50: USD 50만 이상)
            trde_qty_tp: 거래량조건 — 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만
                이상)
        """
        ...

    def top_cumulative_change(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        inds_cd: str = ...,
        stk_tp: str = ...,
        sort_tp: str = ...,
        pric_cnd1: str = ...,
        pric_cnd2: str = ...,
        base_dt: str = ...,
        stk_cnd: str = ...,
        trde_qty_tp: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 누적 등락률 상위(주식/업종) (US Top Cumulative Change (Stock/Sector))

        api_id ``usa20940`` · 미국주식 누적 등락률 상위(주식/업종) · ``POST /api/us/rkinfo``

        Args:
            stex_tp: 거래소 구분 — 0:전체,1:NYSE,2:AMEX,3:NASDAQ
            inds_cd: 업종코드 — 000:전체, usa10101 API 참고, stk_tp(종목구분) 1일 경우
            stk_tp: 종목구분 — 0:전체,1:주식
            sort_tp: 정렬기준구분 — 0:상승률,1:상승폭,3:하락률,4:하락폭
            pric_cnd1: 가격1 구분
            pric_cnd2: 가격2 구분
            base_dt: 기준일자 — YYYYMMDD
            stk_cnd: 종목조건 — 0:전체
            trde_qty_tp: 거래량조건 — 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만
                이상)
            pric_cnd: 검색가격대 구분 — 0:전체 1:5미만,2:10미만,3:10이상,4:10~20,5:
                20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상
            trde_prica_cnd: 거래대금조건 — 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD,
                1만단위) 이상 (ex. 50: USD 50만 이상)
        """
        ...

    def top_cumulative_change_etf(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        etf_cat1: str = ...,
        etf_cat2: str = ...,
        sort_tp: str = ...,
        pric_cnd1: str = ...,
        pric_cnd2: str = ...,
        base_dt: str = ...,
        stk_cnd: str = ...,
        trde_qty_tp: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 누적 등락률 상위(ETF) (US Top Cumulative Change (ETF))

        api_id ``usa20941`` · 미국주식 누적 등락률 상위(ETF) · ``POST /api/us/rkinfo``

        Args:
            stex_tp: 거래소 구분 — 0:전체,1:NYSE,2:AMEX,3:NASDAQ
            etf_cat1: ETF카테고리코드1 — ETF 대카테고리코드 (ETF이고 대분류일 경우 사용), usa10105
                cate1 속성 참고
            etf_cat2: ETF카테고리코드2 — ETF 중카테고리코드 (ETF이고 중분류일 경우 사용), usa10105
                cate2 속성 참고
            sort_tp: 정렬기준구분 — 0:상승률,1:상승폭,3:하락률,4:하락폭
            pric_cnd1: 가격1 구분
            pric_cnd2: 가격2 구분
            base_dt: 기준일자 — YYYYMMDD
            stk_cnd: 종목조건 — 0:전체
            trde_qty_tp: 거래량조건 — 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만
                이상)
            pric_cnd: 검색가격대 구분 — 0:전체 1:5미만,2:10미만,3:10이상,4:10~20,5:
                20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상
            trde_prica_cnd: 거래대금조건 — 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD,
                1만단위) 이상 (ex. 50: USD 50만 이상)
        """
        ...

    def top_day_session_disparity(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        inds_cd: str = ...,
        inds_cls_tp: str = ...,
        stk_tp: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_qty_tp: str = ...,
        trde_prica_cnd: str = ...,
        sort_tp: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 주간거래 괴리율 상위(주식/업종) (US Top Day-Session Disparity (Stock/Sector))

        api_id ``usa24290`` · 미국주식 주간거래 괴리율 상위(주식/업종) · ``POST /api/us/rkinfo``

        Args:
            stex_tp: 거래소구분 — 0:전체,1:NYSE,2:AMEX,3:NASDAQ
            inds_cd: 업종코드 — 000:전체, usa10101 API 참고, stk_tp(종목구분) 1일 경우
            inds_cls_tp: 해외주식업종분류구분 — stk_tp(종목구분):0일 경우,
                0:전체,1:다우30,2:나스닥100,3:S&P500
            stk_tp: 종목구분 — 0:전체,1:주식
            stk_cnd: 종목조건 — 0:전체,1:증100%,2:증50%
            pric_cnd: 가격조건 —
                0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5:20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상
            trde_qty_tp: 거래량조건 — 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만
                이상)
            trde_prica_cnd: 거래대금조건 — 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD,
                1만단위) 이상 (ex. 50: USD 50만 이상)
            sort_tp: 정렬기준 구분 — 0:상승률,1:상승폭,2:보합,3:하락율,4:하락폭
        """
        ...

    def top_day_session_disparity_etf(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        etf_cat1: str = ...,
        etf_cat2: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_qty_tp: str = ...,
        trde_prica_cnd: str = ...,
        sort_tp: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 주간거래 괴리율 상위(ETF) (US Top Day-Session Disparity (ETF))

        api_id ``usa24291`` · 미국주식 주간거래 괴리율 상위(ETF) · ``POST /api/us/rkinfo``

        Args:
            stex_tp: 거래소구분 — 0:전체,1:NYSE,2:AMEX,3:NASDAQ
            etf_cat1: ETF카테고리코드1 — ETF 대카테고리코드 (ETF이고 대분류일 경우 사용), usa10105
                cate1 속성 참고
            etf_cat2: ETF카테고리코드2 — ETF 중카테고리코드 (ETF이고 중분류일 경우 사용), usa10105
                cate2 속성 참고
            stk_cnd: 종목조건 — 0:전체,1:증100%,2:증50%
            pric_cnd: 가격조건 —
                0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5:20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상
            trde_qty_tp: 거래량조건 — 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만
                이상)
            trde_prica_cnd: 거래대금조건 — 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD,
                1만단위) 이상 (ex. 50: USD 50만 이상)
            sort_tp: 정렬기준 구분 — 0:상승률,1:상승폭,2:보합,3:하락율,4:하락폭
        """
        ...

    def top_market_cap(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        inds_cd: str = ...,
        stk_tp: str = ...,
        trde_qty_tp: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 시가총액상위(주식/업종) (US Top Market Cap (Stock/Sector))

        api_id ``usa20550`` · 미국주식 시가총액상위(주식/업종) · ``POST /api/us/rkinfo``

        Args:
            stex_tp: 거래소 구분 — 0:전체,1:NYSE,2:NASDAQ,3:AMEX
            inds_cd: 업종코드 — 000:전체, usa10101 API 참고, stk_tp(종목구분) 1일 경우
            stk_tp: 종목 구분 — 0:전체,1:주식
            trde_qty_tp: 거래량조건 — 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만
                이상)
            stk_cnd: 종목필터 구분 — 0:전체,1:증100%만보기,2:증50%만보기
            pric_cnd: 검색가격대 구분 — 0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5:
                20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상
            trde_prica_cnd: 거래대금조건 — 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD,
                1만단위) 이상 (ex. 50: USD 50만 이상)
        """
        ...

    def top_market_cap_etf(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        etf_cat1: str = ...,
        etf_cat2: str = ...,
        trde_qty_tp: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 시가총액상위(ETF) (US Top Market Cap (ETF))

        api_id ``usa20551`` · 미국주식 시가총액상위(ETF) · ``POST /api/us/rkinfo``

        Args:
            stex_tp: 거래소 구분 — 0:전체,1:NYSE,2:NASDAQ,3:AMEX
            etf_cat1: ETF카테고리코드1 — ETF 대카테고리코드 (ETF이고 대분류일 경우 사용), usa10105
                cate1 속성 참고
            etf_cat2: ETF카테고리코드2 — ETF 중카테고리코드 (ETF이고 중분류일 경우 사용), usa10105
                cate2 속성 참고
            trde_qty_tp: 거래량조건 — 0:전체 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만
                이상)
            stk_cnd: 종목필터 구분 — 0:전체,1:증100%만보기,2:증50%만보기
            pric_cnd: 검색가격대 구분 — 0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5:
                20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상
            trde_prica_cnd: 거래대금조건 — 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD,
                1만단위) 이상 (ex. 50: USD 50만 이상)
        """
        ...

    def top_order_book_remaining(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        inds_cd: str = ...,
        stk_tp: str = ...,
        sort_tp: str = ...,
        stk_cnd: str = ...,
        trde_qty_tp: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 호가잔량상위(주식/업종) (US Top Order Book Remaining (Stock/Sector))

        api_id ``usa24200`` · 미국주식 호가잔량상위(주식/업종) · ``POST /api/us/rkinfo``

        Args:
            stex_tp: 거래소구분 — 0:전체,1:NYSE,2:NASDAQ,3:AMEX
            inds_cd: 업종코드 — 000:전체, usa10101 API 참고, stk_tp(종목구분) 1일 경우
            stk_tp: 종목구분 — 0:전체,1:주식
            sort_tp: 정렬기준 — 1:순매수잔량순,2:순매도잔량순,3:순매수비율순,4: 순매도비율순
            stk_cnd: 종목조건 — 0:전체,1:증100%,2:증50%
            trde_qty_tp: 거래량조건 — 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만
                이상)
            pric_cnd: 가격조건 —
                0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5:20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상
            trde_prica_cnd: 거래대금조건 — 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD,
                1만단위) 이상 (ex. 50: USD 50만 이상)
        """
        ...

    def top_order_book_remaining_etf(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        etf_cat1: str = ...,
        etf_cat2: str = ...,
        sort_tp: str = ...,
        stk_cnd: str = ...,
        trde_qty_tp: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 호가잔량상위(ETF) (US Top Order Book Remaining (ETF))

        api_id ``usa24201`` · 미국주식 호가잔량상위(ETF) · ``POST /api/us/rkinfo``

        Args:
            stex_tp: 거래소구분 — 0:전체,1:NYSE,2:NASDAQ,3:AMEX
            etf_cat1: ETF카테고리코드1 — ETF 대카테고리코드 (ETF이고 대분류일 경우 사용), usa10105
                cate1 속성 참고
            etf_cat2: ETF카테고리코드2 — ETF 중카테고리코드 (ETF이고 중분류일 경우 사용), usa10105
                cate2 속성 참고
            sort_tp: 정렬기준 — 1:순매수잔량순,2:순매도잔량순,3:순매수비율순,4: 순매도비율순
            stk_cnd: 종목조건 — 0:전체,1:증100%,2:증50%
            trde_qty_tp: 거래량조건 — 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만
                이상)
            pric_cnd: 가격조건 —
                0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5:20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상
            trde_prica_cnd: 거래대금조건 — 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD,
                1만단위) 이상 (ex. 50: USD 50만 이상)
        """
        ...

    def top_period_change(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        inds_cd: str = ...,
        stk_tp: str = ...,
        stk_cnd: str = ...,
        tm: str = ...,
        trde_qty_tp: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 기간별 등락률상위(주식/업종) (US Top Change Rate by Period (Stock/Sector))

        api_id ``usa20510`` · 미국주식 기간별 등락률상위(주식/업종) · ``POST /api/us/rkinfo``

        Args:
            stex_tp: 거래소구분 — 0:전체,1:NYSE,2:NASDAQ,3:AMEX
            inds_cd: 업종코드 — 000:전체, usa10101 API 참고, stk_tp(종목구분) 1일 경우
            stk_tp: 종목구분 — 0:전체,1:주식
            stk_cnd: 종목조건 — 0:전체,1:증100%,2:증50%
            tm: n일전 구분 — 1:전일 5:5일 10:10일 30:30일,기본값:1
            trde_qty_tp: 거래량조건 — 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만
                이상)
            pric_cnd: 가격조건 —
                0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5:20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상
            trde_prica_cnd: 거래대금조건 — 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD,
                1만단위) 이상 (ex. 50: USD 50만 이상)
        """
        ...

    def top_period_change_etf(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        etf_cat1: str = ...,
        etf_cat2: str = ...,
        stk_cnd: str = ...,
        tm: str = ...,
        trde_qty_tp: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 기간별 등락률상위(ETF) (US Top Change Rate by Period (ETF))

        api_id ``usa20511`` · 미국주식 기간별 등락률상위(ETF) · ``POST /api/us/rkinfo``

        Args:
            stex_tp: 거래소구분 — 0:전체,1:NYSE,2:NASDAQ,3:AMEX
            etf_cat1: ETF코드1 — ETF 대카테고리코드 (ETF이고 대분류일 경우 사용), usa10105 cate1
                속성 참고
            etf_cat2: ETF코드2 — ETF 중카테고리코드 (ETF이고 중분류일 경우 사용), usa10105 cate2
                속성 참고
            stk_cnd: 종목조건 — 0:전체,1:증100%,2:증50%
            tm: n일전 구분 — 1:전일 5:5일 10:10일 30:30일,기본값:1
            trde_qty_tp: 거래량조건 — 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만
                이상)
            pric_cnd: 가격조건 —
                0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5:20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상
            trde_prica_cnd: 거래대금조건 — 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD,
                1만단위) 이상 (ex. 50: USD 50만 이상)
        """
        ...

    def top_period_change_watchlist(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_cd: str = ...,
        tm: str = ...,
        trde_qty_tp: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 기간별 등락률상위(관심종목) (US Top Change Rate by Period (Watchlist))

        api_id ``usa20512`` · 미국주식 기간별 등락률상위(관심종목) · ``POST /api/us/rkinfo``

        Args:
            stex_tp: 거래소구분 — 0:전체,1:NYSE,2:NASDAQ,3:AMEX
            stk_cd: 종목코드 — [{'stex_tp':'거래소구분','stk_cd':'종목코드'},...]
            tm: n일전 설정 — 1:전일 5:5일 10:10일 30:30일,기본값:1
            trde_qty_tp: 거래량조건 — 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만
                이상)
            stk_cnd: 종목조건 — 0:전체,1:증100%,2:증50%
            pric_cnd: 가격조건 —
                0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5:20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상
            trde_prica_cnd: 거래대금조건 — 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD,
                1만단위) 이상 (ex. 50: USD 50만 이상)
        """
        ...

    def top_prev_day_trading(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        inds_cd: str = ...,
        stk_tp: str = ...,
        qry_tp: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 전일 거래상위(주식/업종) (US Top Previous-Day Trading (Stock/Sector))

        api_id ``usa20960`` · 미국주식 전일 거래상위(주식/업종) · ``POST /api/us/rkinfo``

        Args:
            stex_tp: 거래소 구분 — 0:전체,1:NYSE,2:AMEX,3:NASDAQ
            inds_cd: 업종코드 — 000:전체, usa10101 API 참고, stk_tp(종목구분) 1일 경우
            stk_tp: 종목 구분 — 0:전체,1:주식
            qry_tp: 정렬기준구분 — 0:전일거래량상위,1:전일거래대금상위
        """
        ...

    def top_prev_day_trading_etf(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        etf_cat1: str = ...,
        etf_cat2: str = ...,
        qry_tp: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 전일 거래상위(ETF) (US Top Previous-Day Trading (ETF))

        api_id ``usa20961`` · 미국주식 전일 거래상위(ETF) · ``POST /api/us/rkinfo``

        Args:
            stex_tp: 거래소 구분 — 0:전체,1:NYSE,2:AMEX,3:NASDAQ
            etf_cat1: ETF카테고리코드1 — ETF 대카테고리코드 (ETF이고 대분류일 경우 사용), usa10105
                cate1 속성 참고
            etf_cat2: ETF카테고리코드2 — ETF 중카테고리코드 (ETF이고 중분류일 경우 사용), usa10105
                cate2 속성 참고
            qry_tp: 정렬기준구분 — 0:전일거래량상위,1:전일거래대금상위
        """
        ...

    def top_trade_value_today(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        inds_cd: str = ...,
        stk_tp: str = ...,
        trde_qty_tp: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 당일 거래대금 상위(주식/업종) (US Top Trading Value Today (Stock/Sector))

        api_id ``usa20540`` · 미국주식 당일 거래대금 상위(주식/업종) · ``POST /api/us/rkinfo``

        Args:
            stex_tp: 거래소 구분 — 0:전체,1:NYSE,2:NASDAQ,3:AMEX
            inds_cd: 업종코드 — 000:전체, usa10101 API 참고, stk_tp(종목구분) 1일 경우
            stk_tp: 종목 구분 — 0:전체,1:주식
            trde_qty_tp: 거래량조건 — 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만
                이상)
            stk_cnd: 종목필터 구분 — 0:전체,1:증100%만보기,2:증50%만보기
            pric_cnd: 검색가격대 구분 — 0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5:
                20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상
            trde_prica_cnd: 거래대금조건 — 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD,
                1만단위) 이상 (ex. 50: USD 50만 이상)
        """
        ...

    def top_trade_value_today_etf(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        etf_cat1: str = ...,
        etf_cat2: str = ...,
        trde_qty_tp: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 당일 거래대금 상위(ETF) (US Top Trading Value Today (ETF))

        api_id ``usa20541`` · 미국주식 당일 거래대금 상위(ETF) · ``POST /api/us/rkinfo``

        Args:
            stex_tp: 거래소 구분 — 0:전체,1:NYSE,2:NASDAQ,3:AMEX
            etf_cat1: ETF카테고리코드1 — ETF 대카테고리코드 (ETF이고 대분류일 경우 사용), usa10105
                cate1 속성 참고
            etf_cat2: ETF카테고리코드2 — ETF 중카테고리코드 (ETF이고 중분류일 경우 사용), usa10105
                cate2 속성 참고
            trde_qty_tp: 거래량조건 — 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만
                이상)
            stk_cnd: 종목필터 구분 — 0:전체,1:증100%만보기,2:증50%만보기
            pric_cnd: 검색가격대 구분 — 0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5:
                20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상
            trde_prica_cnd: 거래대금조건 — 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD,
                1만단위) 이상 (ex. 50: USD 50만 이상)
        """
        ...

    def top_turnover(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        inds_cd: str = ...,
        trde_qty_tp: str = ...,
        stk_tp: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 회전율 상위(주식/업종) (US Top Turnover (Stock/Sector))

        api_id ``usa24150`` · 미국주식 회전율 상위(주식/업종) · ``POST /api/us/rkinfo``

        Args:
            stex_tp: 거래소구분 — 0:전체,1:NYSE,2:NASDAQ,3:AMEX
            inds_cd: 업종코드 — 000:전체, usa10101 API 참고, stk_tp(종목구분) 1일 경우
            trde_qty_tp: 거래량조건 — 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만
                이상)
            stk_tp: 종목구분 — 0:전체,1:주식
            stk_cnd: 종목조건 — 0:전체,1:증100%,2:증50%
            pric_cnd: 가격조건 —
                0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5:20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상
            trde_prica_cnd: 거래대금조건 — 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD,
                1만단위) 이상 (ex. 50: USD 50만 이상)
        """
        ...

    def top_turnover_etf(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        etf_cat1: str = ...,
        etf_cat2: str = ...,
        trde_qty_tp: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 회전율 상위(ETF) (US Top Turnover (ETF))

        api_id ``usa24151`` · 미국주식 회전율 상위(ETF) · ``POST /api/us/rkinfo``

        Args:
            stex_tp: 거래소구분 — 0:전체,1:NYSE,2:NASDAQ,3:AMEX
            etf_cat1: ETF카테고리코드1 — ETF 대카테고리코드 (ETF이고 대분류일 경우 사용), usa10105
                cate1 속성 참고
            etf_cat2: ETF카테고리코드2 — ETF 중카테고리코드 (ETF이고 중분류일 경우 사용), usa10105
                cate2 속성 참고
            trde_qty_tp: 거래량조건 — 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만
                이상)
            stk_cnd: 종목조건 — 0:전체,1:증100%,2:증50%
            pric_cnd: 가격조건 —
                0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5:20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상
            trde_prica_cnd: 거래대금조건 — 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD,
                1만단위) 이상 (ex. 50: USD 50만 이상)
        """
        ...

    def top_volume_today(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        inds_cd: str = ...,
        stk_tp: str = ...,
        trde_qty_tp: str = ...,
        qry_tp: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 당일 거래량 상위(주식/업종) (US Top Volume Today (Stock/Sector))

        api_id ``usa20530`` · 미국주식 당일 거래량 상위(주식/업종) · ``POST /api/us/rkinfo``

        Args:
            stex_tp: 거래소 구분 — 0:전체,1:NYSE,2:NASDAQ,3:AMEX
            inds_cd: 업종코드 — 000:전체, usa10101 API 참고, stk_tp(종목구분) 1일 경우
            stk_tp: 종목 구분 — 0:전체,1:주식
            trde_qty_tp: 거래량조건 — 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만
                이상)
            qry_tp: 정렬기준 구분 — 0:거래량상위,1:거래대금상위,2:거래회전율상위
            stk_cnd: 종목필터 구분 — 0:전체,1:증100%만보기,2:증50%만보기
            pric_cnd: 검색가격대 구분 — 0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5:
                20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상
            trde_prica_cnd: 거래대금조건 — 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD,
                1만단위) 이상 (ex. 50: USD 50만 이상)
        """
        ...

    def top_volume_today_etf(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        etf_cat1: str = ...,
        etf_cat2: str = ...,
        trde_qty_tp: str = ...,
        qry_tp: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 당일 거래량 상위(ETF) (US Top Volume Today (ETF))

        api_id ``usa20531`` · 미국주식 당일 거래량 상위(ETF) · ``POST /api/us/rkinfo``

        Args:
            stex_tp: 거래소 구분 — 0:전체,1:NYSE,2:NASDAQ,3:AMEX
            etf_cat1: ETF카테고리코드1 — ETF 대카테고리코드 (ETF이고 대분류일 경우 사용), usa10105
                cate1 속성 참고
            etf_cat2: ETF카테고리코드2 — ETF 중카테고리코드 (ETF이고 중분류일 경우 사용), usa10105
                cate2 속성 참고
            trde_qty_tp: 거래량조건 — 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만
                이상)
            qry_tp: 정렬기준 구분 — 0:거래량상위,1:거래대금상위,2:거래회전율상위
            stk_cnd: 종목필터 구분 — 0:전체,1:증100%만보기,2:증50%만보기
            pric_cnd: 검색가격대 구분 — 0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5:
                20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상
            trde_prica_cnd: 거래대금조건 — 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD,
                1만단위) 이상 (ex. 50: USD 50만 이상)
        """
        ...

    def top_watchlist_registrations(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        dt_unit_tp: str = ...,
        stk_tp: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 관심종목 등록 상위 (US Top Watchlist Registrations)

        api_id ``usa01990`` · 미국주식 관심종목 등록 상위 · ``POST /api/us/rkinfo``

        Args:
            dt_unit_tp: 일,주,월단위구분 — D:일,W:주,M:월
            stk_tp: 시장구분 — A:전체,S:주식,E:ETF
        """
        ...

class _TypedUSRanking(USRanking[dict[str, Any]]):
    """타입 검사 전용 — ``kiwoom_client.typed`` 의 메서드가 응답 TypedDict 를 돌려준다."""

    def change_vs_high_low(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        inds_cd: str = ...,
        stk_tp: str = ...,
        sort_tp: str = ...,
        dt_tp: str = ...,
        stk_cnd: str = ...,
        trde_qty_tp: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> USChangeVsHighLowResponse: ...

    def change_vs_high_low_etf(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        etf_cat1: str = ...,
        etf_cat2: str = ...,
        sort_tp: str = ...,
        dt_tp: str = ...,
        stk_cnd: str = ...,
        trde_qty_tp: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> USChangeVsHighLowEtfResponse: ...

    def consecutive_rise_fall(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        inds_cd: str = ...,
        stk_tp: str = ...,
        trde_qty_tp: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        sort_tp: str = ...,
        **kwargs: Any,
    ) -> USConsecutiveRiseFallResponse: ...

    def consecutive_rise_fall_etf(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        etf_cat1: str = ...,
        etf_cat2: str = ...,
        trde_qty_tp: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        sort_tp: str = ...,
        **kwargs: Any,
    ) -> USConsecutiveRiseFallEtfResponse: ...

    def consecutive_rise_fall_watchlist(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_cd: str = ...,
        trde_qty_tp: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        sort_tp: str = ...,
        **kwargs: Any,
    ) -> USConsecutiveRiseFallWatchlistResponse: ...

    def kiwoom_top_traded(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        qry_tp: str = ...,
        dt_unit_tp: str = ...,
        **kwargs: Any,
    ) -> USKiwoomTopTradedResponse: ...

    def kiwoom_top_traded_etf(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        qry_tp: str = ...,
        dt_unit_tp: str = ...,
        **kwargs: Any,
    ) -> USKiwoomTopTradedEtfResponse: ...

    def realtime_lookup_rank(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        svc_type: str = ...,
        **kwargs: Any,
    ) -> USRealtimeLookupRankResponse: ...

    def rise_fall_on_date(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        inds_cd: str = ...,
        stk_tp: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_qty_tp: str = ...,
        trde_prica_cnd: str = ...,
        base_dt: str = ...,
        sort_tp: str = ...,
        **kwargs: Any,
    ) -> USRiseFallOnDateResponse: ...

    def rise_fall_on_date_etf(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        etf_cat1: str = ...,
        etf_cat2: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_qty_tp: str = ...,
        trde_prica_cnd: str = ...,
        base_dt: str = ...,
        sort_tp: str = ...,
        **kwargs: Any,
    ) -> USRiseFallOnDateEtfResponse: ...

    def top_change_vs_open(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        inds_cd: str = ...,
        trde_qty_tp: str = ...,
        stk_tp: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        sort_tp: str = ...,
        **kwargs: Any,
    ) -> USTopChangeVsOpenResponse: ...

    def top_change_vs_open_etf(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        etf_cat1: str = ...,
        etf_cat2: str = ...,
        trde_qty_tp: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        sort_tp: str = ...,
        **kwargs: Any,
    ) -> USTopChangeVsOpenEtfResponse: ...

    def top_change_vs_open_watchlist(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_cd: str = ...,
        sort_tp: str = ...,
        stk_tp: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        trde_qty_tp: str = ...,
        **kwargs: Any,
    ) -> USTopChangeVsOpenWatchlistResponse: ...

    def top_change_vs_prev_close(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        inds_cd: str = ...,
        inds_cls_tp: str = ...,
        sort_tp: str = ...,
        stk_tp: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        trde_qty_tp: str = ...,
        **kwargs: Any,
    ) -> USTopChangeVsPrevCloseResponse: ...

    def top_change_vs_prev_close_etf(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        etf_cat1: str = ...,
        etf_cat2: str = ...,
        sort_tp: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        trde_qty_tp: str = ...,
        **kwargs: Any,
    ) -> USTopChangeVsPrevCloseEtfResponse: ...

    def top_cumulative_change(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        inds_cd: str = ...,
        stk_tp: str = ...,
        sort_tp: str = ...,
        pric_cnd1: str = ...,
        pric_cnd2: str = ...,
        base_dt: str = ...,
        stk_cnd: str = ...,
        trde_qty_tp: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> USTopCumulativeChangeResponse: ...

    def top_cumulative_change_etf(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        etf_cat1: str = ...,
        etf_cat2: str = ...,
        sort_tp: str = ...,
        pric_cnd1: str = ...,
        pric_cnd2: str = ...,
        base_dt: str = ...,
        stk_cnd: str = ...,
        trde_qty_tp: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> USTopCumulativeChangeEtfResponse: ...

    def top_day_session_disparity(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        inds_cd: str = ...,
        inds_cls_tp: str = ...,
        stk_tp: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_qty_tp: str = ...,
        trde_prica_cnd: str = ...,
        sort_tp: str = ...,
        **kwargs: Any,
    ) -> USTopDaySessionDisparityResponse: ...

    def top_day_session_disparity_etf(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        etf_cat1: str = ...,
        etf_cat2: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_qty_tp: str = ...,
        trde_prica_cnd: str = ...,
        sort_tp: str = ...,
        **kwargs: Any,
    ) -> USTopDaySessionDisparityEtfResponse: ...

    def top_market_cap(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        inds_cd: str = ...,
        stk_tp: str = ...,
        trde_qty_tp: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> USTopMarketCapResponse: ...

    def top_market_cap_etf(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        etf_cat1: str = ...,
        etf_cat2: str = ...,
        trde_qty_tp: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> USTopMarketCapEtfResponse: ...

    def top_order_book_remaining(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        inds_cd: str = ...,
        stk_tp: str = ...,
        sort_tp: str = ...,
        stk_cnd: str = ...,
        trde_qty_tp: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> USTopOrderBookRemainingResponse: ...

    def top_order_book_remaining_etf(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        etf_cat1: str = ...,
        etf_cat2: str = ...,
        sort_tp: str = ...,
        stk_cnd: str = ...,
        trde_qty_tp: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> USTopOrderBookRemainingEtfResponse: ...

    def top_period_change(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        inds_cd: str = ...,
        stk_tp: str = ...,
        stk_cnd: str = ...,
        tm: str = ...,
        trde_qty_tp: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> USTopPeriodChangeResponse: ...

    def top_period_change_etf(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        etf_cat1: str = ...,
        etf_cat2: str = ...,
        stk_cnd: str = ...,
        tm: str = ...,
        trde_qty_tp: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> USTopPeriodChangeEtfResponse: ...

    def top_period_change_watchlist(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_cd: str = ...,
        tm: str = ...,
        trde_qty_tp: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> USTopPeriodChangeWatchlistResponse: ...

    def top_prev_day_trading(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        inds_cd: str = ...,
        stk_tp: str = ...,
        qry_tp: str = ...,
        **kwargs: Any,
    ) -> USTopPrevDayTradingResponse: ...

    def top_prev_day_trading_etf(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        etf_cat1: str = ...,
        etf_cat2: str = ...,
        qry_tp: str = ...,
        **kwargs: Any,
    ) -> USTopPrevDayTradingEtfResponse: ...

    def top_trade_value_today(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        inds_cd: str = ...,
        stk_tp: str = ...,
        trde_qty_tp: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> USTopTradeValueTodayResponse: ...

    def top_trade_value_today_etf(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        etf_cat1: str = ...,
        etf_cat2: str = ...,
        trde_qty_tp: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> USTopTradeValueTodayEtfResponse: ...

    def top_turnover(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        inds_cd: str = ...,
        trde_qty_tp: str = ...,
        stk_tp: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> USTopTurnoverResponse: ...

    def top_turnover_etf(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        etf_cat1: str = ...,
        etf_cat2: str = ...,
        trde_qty_tp: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> USTopTurnoverEtfResponse: ...

    def top_volume_today(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        inds_cd: str = ...,
        stk_tp: str = ...,
        trde_qty_tp: str = ...,
        qry_tp: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> USTopVolumeTodayResponse: ...

    def top_volume_today_etf(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        etf_cat1: str = ...,
        etf_cat2: str = ...,
        trde_qty_tp: str = ...,
        qry_tp: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> USTopVolumeTodayEtfResponse: ...

    def top_watchlist_registrations(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        dt_unit_tp: str = ...,
        stk_tp: str = ...,
        **kwargs: Any,
    ) -> USTopWatchlistRegistrationsResponse: ...

class _AsyncTypedUSRanking(USRanking[Awaitable[dict[str, Any]]]):
    """타입 검사 전용 — ``kiwoom_client.typed`` 의 메서드가 응답 TypedDict 를 돌려준다."""

    def change_vs_high_low(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        inds_cd: str = ...,
        stk_tp: str = ...,
        sort_tp: str = ...,
        dt_tp: str = ...,
        stk_cnd: str = ...,
        trde_qty_tp: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USChangeVsHighLowResponse]: ...

    def change_vs_high_low_etf(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        etf_cat1: str = ...,
        etf_cat2: str = ...,
        sort_tp: str = ...,
        dt_tp: str = ...,
        stk_cnd: str = ...,
        trde_qty_tp: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USChangeVsHighLowEtfResponse]: ...

    def consecutive_rise_fall(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        inds_cd: str = ...,
        stk_tp: str = ...,
        trde_qty_tp: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        sort_tp: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USConsecutiveRiseFallResponse]: ...

    def consecutive_rise_fall_etf(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        etf_cat1: str = ...,
        etf_cat2: str = ...,
        trde_qty_tp: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        sort_tp: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USConsecutiveRiseFallEtfResponse]: ...

    def consecutive_rise_fall_watchlist(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_cd: str = ...,
        trde_qty_tp: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        sort_tp: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USConsecutiveRiseFallWatchlistResponse]: ...

    def kiwoom_top_traded(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        qry_tp: str = ...,
        dt_unit_tp: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USKiwoomTopTradedResponse]: ...

    def kiwoom_top_traded_etf(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        qry_tp: str = ...,
        dt_unit_tp: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USKiwoomTopTradedEtfResponse]: ...

    def realtime_lookup_rank(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        svc_type: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USRealtimeLookupRankResponse]: ...

    def rise_fall_on_date(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        inds_cd: str = ...,
        stk_tp: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_qty_tp: str = ...,
        trde_prica_cnd: str = ...,
        base_dt: str = ...,
        sort_tp: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USRiseFallOnDateResponse]: ...

    def rise_fall_on_date_etf(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        etf_cat1: str = ...,
        etf_cat2: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_qty_tp: str = ...,
        trde_prica_cnd: str = ...,
        base_dt: str = ...,
        sort_tp: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USRiseFallOnDateEtfResponse]: ...

    def top_change_vs_open(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        inds_cd: str = ...,
        trde_qty_tp: str = ...,
        stk_tp: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        sort_tp: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USTopChangeVsOpenResponse]: ...

    def top_change_vs_open_etf(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        etf_cat1: str = ...,
        etf_cat2: str = ...,
        trde_qty_tp: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        sort_tp: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USTopChangeVsOpenEtfResponse]: ...

    def top_change_vs_open_watchlist(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_cd: str = ...,
        sort_tp: str = ...,
        stk_tp: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        trde_qty_tp: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USTopChangeVsOpenWatchlistResponse]: ...

    def top_change_vs_prev_close(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        inds_cd: str = ...,
        inds_cls_tp: str = ...,
        sort_tp: str = ...,
        stk_tp: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        trde_qty_tp: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USTopChangeVsPrevCloseResponse]: ...

    def top_change_vs_prev_close_etf(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        etf_cat1: str = ...,
        etf_cat2: str = ...,
        sort_tp: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        trde_qty_tp: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USTopChangeVsPrevCloseEtfResponse]: ...

    def top_cumulative_change(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        inds_cd: str = ...,
        stk_tp: str = ...,
        sort_tp: str = ...,
        pric_cnd1: str = ...,
        pric_cnd2: str = ...,
        base_dt: str = ...,
        stk_cnd: str = ...,
        trde_qty_tp: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USTopCumulativeChangeResponse]: ...

    def top_cumulative_change_etf(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        etf_cat1: str = ...,
        etf_cat2: str = ...,
        sort_tp: str = ...,
        pric_cnd1: str = ...,
        pric_cnd2: str = ...,
        base_dt: str = ...,
        stk_cnd: str = ...,
        trde_qty_tp: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USTopCumulativeChangeEtfResponse]: ...

    def top_day_session_disparity(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        inds_cd: str = ...,
        inds_cls_tp: str = ...,
        stk_tp: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_qty_tp: str = ...,
        trde_prica_cnd: str = ...,
        sort_tp: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USTopDaySessionDisparityResponse]: ...

    def top_day_session_disparity_etf(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        etf_cat1: str = ...,
        etf_cat2: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_qty_tp: str = ...,
        trde_prica_cnd: str = ...,
        sort_tp: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USTopDaySessionDisparityEtfResponse]: ...

    def top_market_cap(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        inds_cd: str = ...,
        stk_tp: str = ...,
        trde_qty_tp: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USTopMarketCapResponse]: ...

    def top_market_cap_etf(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        etf_cat1: str = ...,
        etf_cat2: str = ...,
        trde_qty_tp: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USTopMarketCapEtfResponse]: ...

    def top_order_book_remaining(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        inds_cd: str = ...,
        stk_tp: str = ...,
        sort_tp: str = ...,
        stk_cnd: str = ...,
        trde_qty_tp: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USTopOrderBookRemainingResponse]: ...

    def top_order_book_remaining_etf(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        etf_cat1: str = ...,
        etf_cat2: str = ...,
        sort_tp: str = ...,
        stk_cnd: str = ...,
        trde_qty_tp: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USTopOrderBookRemainingEtfResponse]: ...

    def top_period_change(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        inds_cd: str = ...,
        stk_tp: str = ...,
        stk_cnd: str = ...,
        tm: str = ...,
        trde_qty_tp: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USTopPeriodChangeResponse]: ...

    def top_period_change_etf(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        etf_cat1: str = ...,
        etf_cat2: str = ...,
        stk_cnd: str = ...,
        tm: str = ...,
        trde_qty_tp: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USTopPeriodChangeEtfResponse]: ...

    def top_period_change_watchlist(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_cd: str = ...,
        tm: str = ...,
        trde_qty_tp: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USTopPeriodChangeWatchlistResponse]: ...

    def top_prev_day_trading(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        inds_cd: str = ...,
        stk_tp: str = ...,
        qry_tp: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USTopPrevDayTradingResponse]: ...

    def top_prev_day_trading_etf(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        etf_cat1: str = ...,
        etf_cat2: str = ...,
        qry_tp: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USTopPrevDayTradingEtfResponse]: ...

    def top_trade_value_today(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        inds_cd: str = ...,
        stk_tp: str = ...,
        trde_qty_tp: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USTopTradeValueTodayResponse]: ...

    def top_trade_value_today_etf(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        etf_cat1: str = ...,
        etf_cat2: str = ...,
        trde_qty_tp: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USTopTradeValueTodayEtfResponse]: ...

    def top_turnover(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        inds_cd: str = ...,
        trde_qty_tp: str = ...,
        stk_tp: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USTopTurnoverResponse]: ...

    def top_turnover_etf(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        etf_cat1: str = ...,
        etf_cat2: str = ...,
        trde_qty_tp: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USTopTurnoverEtfResponse]: ...

    def top_volume_today(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        inds_cd: str = ...,
        stk_tp: str = ...,
        trde_qty_tp: str = ...,
        qry_tp: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USTopVolumeTodayResponse]: ...

    def top_volume_today_etf(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        etf_cat1: str = ...,
        etf_cat2: str = ...,
        trde_qty_tp: str = ...,
        qry_tp: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USTopVolumeTodayEtfResponse]: ...

    def top_watchlist_registrations(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        dt_unit_tp: str = ...,
        stk_tp: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USTopWatchlistRegistrationsResponse]: ...
