# 자동 생성 — 고치지 말 것. scripts/build_stubs.py 가 spec/catalog.json 으로 만든다.
# 런타임은 .py 그대로(**kwargs). 스텁은 요청 필드를 IDE·mypy 에 알려 줄 뿐이다.
from typing import Any, Generic

from kiwoom_client.base import ClientProtocol, ResponseT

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
            stex_tp: 거래소 구분
            inds_cd: 업종코드
            stk_tp: 종목 구분
            sort_tp: 정렬기준구분
            dt_tp: 기간구분
            stk_cnd: 종목조건
            trde_qty_tp: 거래량조건
            pric_cnd: 가격조건
            trde_prica_cnd: 거래대금조건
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
            stex_tp: 거래소 구분
            etf_cat1: ETF카테고리코드1
            etf_cat2: ETF카테고리코드2
            sort_tp: 정렬기준구분
            dt_tp: 기간구분
            stk_cnd: 종목조건
            trde_qty_tp: 거래량조건
            pric_cnd: 가격조건
            trde_prica_cnd: 거래대금조건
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
            stex_tp: 거래소구분
            inds_cd: 업종코드
            stk_tp: 종목구분
            trde_qty_tp: 거래량조건
            stk_cnd: 종목조건
            pric_cnd: 가격조건
            trde_prica_cnd: 거래대금조건
            sort_tp: 정렬기준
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
            stex_tp: 거래소구분
            etf_cat1: ETF카테고리코드1
            etf_cat2: ETF카테고리코드2
            trde_qty_tp: 거래량조건
            stk_cnd: 종목조건
            pric_cnd: 가격조건
            trde_prica_cnd: 거래대금조건
            sort_tp: 정렬기준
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
            stex_tp: 거래소구분
            stk_cd: 관심종목
            trde_qty_tp: 거래량조건
            stk_cnd: 종목조건
            pric_cnd: 가격조건
            trde_prica_cnd: 거래대금조건
            sort_tp: 정렬기준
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
            qry_tp: 조회구분
            dt_unit_tp: 일,주,월단위구분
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
            qry_tp: 조회구분
            dt_unit_tp: 일,주,월단위구분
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
            svc_type: 서비스 유형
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
            stex_tp: 거래소구분
            inds_cd: 업종코드
            stk_tp: 종목구분
            stk_cnd: 종목조건
            pric_cnd: 가격조건
            trde_qty_tp: 거래량조건
            trde_prica_cnd: 거래대금조건
            base_dt: 기간
            sort_tp: 정렬기준 구분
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
            stex_tp: 거래소구분
            etf_cat1: ETF카테고리코드1
            etf_cat2: ETF카테고리코드2
            stk_cnd: 종목조건
            pric_cnd: 가격조건
            trde_qty_tp: 거래량조건
            trde_prica_cnd: 거래대금조건
            base_dt: 기간
            sort_tp: 정렬기준 구분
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
            stex_tp: 거래소구분
            inds_cd: 업종코드
            trde_qty_tp: 거래량조건
            stk_tp: 종목구분
            stk_cnd: 종목조건
            pric_cnd: 가격조건
            trde_prica_cnd: 거래대금조건
            sort_tp: 정렬기준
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
            stex_tp: 거래소구분
            etf_cat1: ETF카테고리코드1
            etf_cat2: ETF카테고리코드2
            trde_qty_tp: 거래량조건
            stk_cnd: 종목조건
            pric_cnd: 가격조건
            trde_prica_cnd: 거래대금조건
            sort_tp: 정렬기준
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
            stex_tp: 거래소구분
            stk_cd: 관심종목코드
            sort_tp: 정렬기준
            stk_tp: 종목구분
            stk_cnd: 종목조건
            pric_cnd: 가격조건
            trde_prica_cnd: 거래대금조건
            trde_qty_tp: 거래량조건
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
            stex_tp: 거래소구분
            inds_cd: 업종코드
            inds_cls_tp: 미국업종구분
            sort_tp: 정렬기준
            stk_tp: 종목구분
            stk_cnd: 종목조건
            pric_cnd: 가격조건
            trde_prica_cnd: 거래대금조건
            trde_qty_tp: 거래량조건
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
            stex_tp: 거래소구분
            etf_cat1: ETF카테고리코드1
            etf_cat2: ETF카테고리코드2
            sort_tp: 정렬기준
            stk_cnd: 종목조건
            pric_cnd: 가격조건
            trde_prica_cnd: 거래대금조건
            trde_qty_tp: 거래량조건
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
            stex_tp: 거래소 구분
            inds_cd: 업종코드
            stk_tp: 종목구분
            sort_tp: 정렬기준구분
            pric_cnd1: 가격1 구분
            pric_cnd2: 가격2 구분
            base_dt: 기준일자
            stk_cnd: 종목조건
            trde_qty_tp: 거래량조건
            pric_cnd: 검색가격대 구분
            trde_prica_cnd: 거래대금조건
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
            stex_tp: 거래소 구분
            etf_cat1: ETF카테고리코드1
            etf_cat2: ETF카테고리코드2
            sort_tp: 정렬기준구분
            pric_cnd1: 가격1 구분
            pric_cnd2: 가격2 구분
            base_dt: 기준일자
            stk_cnd: 종목조건
            trde_qty_tp: 거래량조건
            pric_cnd: 검색가격대 구분
            trde_prica_cnd: 거래대금조건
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
            stex_tp: 거래소구분
            inds_cd: 업종코드
            inds_cls_tp: 해외주식업종분류구분
            stk_tp: 종목구분
            stk_cnd: 종목조건
            pric_cnd: 가격조건
            trde_qty_tp: 거래량조건
            trde_prica_cnd: 거래대금조건
            sort_tp: 정렬기준 구분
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
            stex_tp: 거래소구분
            etf_cat1: ETF카테고리코드1
            etf_cat2: ETF카테고리코드2
            stk_cnd: 종목조건
            pric_cnd: 가격조건
            trde_qty_tp: 거래량조건
            trde_prica_cnd: 거래대금조건
            sort_tp: 정렬기준 구분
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
            stex_tp: 거래소 구분
            inds_cd: 업종코드
            stk_tp: 종목 구분
            trde_qty_tp: 거래량조건
            stk_cnd: 종목필터 구분
            pric_cnd: 검색가격대 구분
            trde_prica_cnd: 거래대금조건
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
            stex_tp: 거래소 구분
            etf_cat1: ETF카테고리코드1
            etf_cat2: ETF카테고리코드2
            trde_qty_tp: 거래량조건
            stk_cnd: 종목필터 구분
            pric_cnd: 검색가격대 구분
            trde_prica_cnd: 거래대금조건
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
            stex_tp: 거래소구분
            inds_cd: 업종코드
            stk_tp: 종목구분
            sort_tp: 정렬기준
            stk_cnd: 종목조건
            trde_qty_tp: 거래량조건
            pric_cnd: 가격조건
            trde_prica_cnd: 거래대금조건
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
            stex_tp: 거래소구분
            etf_cat1: ETF카테고리코드1
            etf_cat2: ETF카테고리코드2
            sort_tp: 정렬기준
            stk_cnd: 종목조건
            trde_qty_tp: 거래량조건
            pric_cnd: 가격조건
            trde_prica_cnd: 거래대금조건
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
            stex_tp: 거래소구분
            inds_cd: 업종코드
            stk_tp: 종목구분
            stk_cnd: 종목조건
            tm: n일전 구분
            trde_qty_tp: 거래량조건
            pric_cnd: 가격조건
            trde_prica_cnd: 거래대금조건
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
            stex_tp: 거래소구분
            etf_cat1: ETF코드1
            etf_cat2: ETF코드2
            stk_cnd: 종목조건
            tm: n일전 구분
            trde_qty_tp: 거래량조건
            pric_cnd: 가격조건
            trde_prica_cnd: 거래대금조건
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
            stex_tp: 거래소구분
            stk_cd: 종목코드
            tm: n일전 설정
            trde_qty_tp: 거래량조건
            stk_cnd: 종목조건
            pric_cnd: 가격조건
            trde_prica_cnd: 거래대금조건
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
            stex_tp: 거래소 구분
            inds_cd: 업종코드
            stk_tp: 종목 구분
            qry_tp: 정렬기준구분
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
            stex_tp: 거래소 구분
            etf_cat1: ETF카테고리코드1
            etf_cat2: ETF카테고리코드2
            qry_tp: 정렬기준구분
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
            stex_tp: 거래소 구분
            inds_cd: 업종코드
            stk_tp: 종목 구분
            trde_qty_tp: 거래량조건
            stk_cnd: 종목필터 구분
            pric_cnd: 검색가격대 구분
            trde_prica_cnd: 거래대금조건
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
            stex_tp: 거래소 구분
            etf_cat1: ETF카테고리코드1
            etf_cat2: ETF카테고리코드2
            trde_qty_tp: 거래량조건
            stk_cnd: 종목필터 구분
            pric_cnd: 검색가격대 구분
            trde_prica_cnd: 거래대금조건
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
            stex_tp: 거래소구분
            inds_cd: 업종코드
            trde_qty_tp: 거래량조건
            stk_tp: 종목구분
            stk_cnd: 종목조건
            pric_cnd: 가격조건
            trde_prica_cnd: 거래대금조건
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
            stex_tp: 거래소구분
            etf_cat1: ETF카테고리코드1
            etf_cat2: ETF카테고리코드2
            trde_qty_tp: 거래량조건
            stk_cnd: 종목조건
            pric_cnd: 가격조건
            trde_prica_cnd: 거래대금조건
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
            stex_tp: 거래소 구분
            inds_cd: 업종코드
            stk_tp: 종목 구분
            trde_qty_tp: 거래량조건
            qry_tp: 정렬기준 구분
            stk_cnd: 종목필터 구분
            pric_cnd: 검색가격대 구분
            trde_prica_cnd: 거래대금조건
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
            stex_tp: 거래소 구분
            etf_cat1: ETF카테고리코드1
            etf_cat2: ETF카테고리코드2
            trde_qty_tp: 거래량조건
            qry_tp: 정렬기준 구분
            stk_cnd: 종목필터 구분
            pric_cnd: 검색가격대 구분
            trde_prica_cnd: 거래대금조건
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
            dt_unit_tp: 일,주,월단위구분
            stk_tp: 시장구분
        """
        ...
