# 자동 생성 — 고치지 말 것. scripts/build_stubs.py 가 spec/catalog.json 으로 만든다.
# 런타임은 .py 그대로(**kwargs). 스텁은 요청 필드를 IDE·mypy 에 알려 줄 뿐이다.
from collections.abc import Awaitable
from typing import Any, Generic

from kiwoom_client.base import ClientProtocol, ResponseT
from kiwoom_client.spec.responses import (
    USEtfCategoryListResponse,
    USEtfEtnListResponse,
    USExchangeListResponse,
    USGapUpDownEtfResponse,
    USGapUpDownResponse,
    USIndexListResponse,
    USNearHighLowEtfResponse,
    USNearHighLowResponse,
    USNearHighLowWatchlistResponse,
    USNewHighLowEtfResponse,
    USNewHighLowResponse,
    USPriceBandStocksEtfResponse,
    USPriceBandStocksResponse,
    USPriceSurgeEtfResponse,
    USPriceSurgeResponse,
    USPriceSurgeWatchlistResponse,
    USRemainingRatioSurgeEtfResponse,
    USRemainingRatioSurgeResponse,
    USSectorListResponse,
    USStockListResponse,
    USStockLookupResponse,
    USVolumeProfileConcentrationEtfResponse,
    USVolumeProfileConcentrationResponse,
    USVolumeRenewalEtfResponse,
    USVolumeRenewalResponse,
    USVolumeRenewalWatchlistResponse,
    USVolumeSurgeEtfResponse,
    USVolumeSurgeResponse,
    USYearlyChangeByEtfResponse,
    USYearlyChangeBySectorResponse,
    USYearlyChangeByStockResponse,
    USYearlyStockChangeByEtfCategoryResponse,
    USYearlyStockChangeBySectorResponse,
)

class USStockInfo(Generic[ResponseT]):
    """Wraps all US stock Stock info (미국주식 종목정보) endpoints under /api/us/stkinfo.

    Args:
        client: An authenticated BaseClient (sync) or AsyncBaseClient.
    """

    RESOURCE_URL: str

    def __init__(self, client: ClientProtocol[ResponseT]) -> None: ...

    def etf_category_list(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        gubun: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국 ETF 카테고리 리스트 (US ETF Category List)

        api_id ``usa10105`` · 미국 ETF 카테고리 리스트 · ``POST /api/us/stkinfo``

        Args:
            gubun: 구분 — %:전체,1:카테고리1차,2:카테고리2차
        """
        ...

    def etf_etn_list(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국 ETF,ETN 리스트 (US ETF/ETN List)

        api_id ``usa10104`` · 미국 ETF,ETN 리스트 · ``POST /api/us/stkinfo``

        Args:
            stex_tp: 거래소구분 — %:전체,NA:AMEX,ND:NASDAQ,NY:NYSE
        """
        ...

    def exchange_list(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stk_cd: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 거래소구분 조회 (US Exchange Codes)

        api_id ``usa10098`` · 미국주식 거래소구분 조회 · ``POST /api/us/stkinfo``

        Args:
            stk_cd: 종목코드 (필수)
        """
        ...

    def gap_up_down(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        inds_cd: str = ...,
        stk_tp: str = ...,
        sort_tp: str = ...,
        updown_tp: str = ...,
        alacc_rt: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        trde_qty_tp: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 갭상승/갭하락(주식/업종) (US Gap Up/Down (Stock/Sector))

        api_id ``usa24140`` · 미국주식 갭상승/갭하락(주식/업종) · ``POST /api/us/stkinfo``

        Args:
            stex_tp: 거래소구분 — 0:전체,1:NYSE,2:NASDAQ,3:AMEX
            inds_cd: 업종코드 — 000:전체, usa10101 API 참고, stk_tp(종목구분) 1일 경우
            stk_tp: 종목구분 — 0:전체,1:주식
            sort_tp: 정렬기준 — 1:갭비율, 2:전일대비
            updown_tp: 등락구분 — 1:갭상승, 2:갭하락
            alacc_rt: 비율1(근접율) — 갭비율
                값(3:3%이상,5:5%이상,10:10%이상,10:10%이상,50:50%이상,100:100%이상,150:150%이상,200:200%이상)
            stk_cnd: 종목조건 — 0:전체,1:증거금100%,2:증거금50%
            pric_cnd: 가격조건 — USD
                0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5:20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상
            trde_prica_cnd: 거래대금조건 — 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD,
                1만단위) 이상 (ex. 50: USD 50만 이상)
            trde_qty_tp: 거래량조건 — 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만
                이상)
        """
        ...

    def gap_up_down_etf(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        etf_cat1: str = ...,
        etf_cat2: str = ...,
        sort_tp: str = ...,
        updown_tp: str = ...,
        alacc_rt: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        trde_qty_tp: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 갭상승/갭하락(ETF) (US Gap Up/Down (ETF))

        api_id ``usa24141`` · 미국주식 갭상승/갭하락(ETF) · ``POST /api/us/stkinfo``

        Args:
            stex_tp: 거래소구분 — 0:전체,1:NYSE,2:NASDAQ,3:AMEX
            etf_cat1: ETF카테고리코드1 — ETF 대카테고리코드 (ETF이고 대분류일 경우 사용), usa10105
                cate1 속성 참고
            etf_cat2: ETF카테고리코드2 — ETF 중카테고리코드 (ETF이고 중분류일 경우 사용), usa10105
                cate2 속성 참고
            sort_tp: 정렬기준 — 1:갭비율, 2:전일대비
            updown_tp: 등락구분 — 1:갭상승, 2:갭하락
            alacc_rt: 비율1(근접율) — 갭비율
                값(3:3%이상,5:5%이상,10:10%이상,10:10%이상,50:50%이상,100:100%이상,150:150%이상,200:200%이상)
            stk_cnd: 종목조건 — 0:전체,1:증거금100%,2:증거금50%
            pric_cnd: 가격조건 — USD
                0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5:20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상
            trde_prica_cnd: 거래대금조건 — 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD,
                1만단위) 이상 (ex. 50: USD 50만 이상)
            trde_qty_tp: 거래량조건 — 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만
                이상)
        """
        ...

    def index_list(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        index_qry_tp: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국지수 리스트 (US Index List)

        api_id ``usa10102`` · 미국지수 리스트 · ``POST /api/us/stkinfo``

        Args:
            index_qry_tp: 업종지수구분 — %:전체,NQ:나스닥,NS:S&P500,NW:다우
        """
        ...

    def near_high_low(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        inds_cd: str = ...,
        stk_tp: str = ...,
        high_low_tp: str = ...,
        alacc_rt: str = ...,
        stk_cnd: str = ...,
        pric_cnd_st: str = ...,
        pric_cnd_ed: str = ...,
        trde_pric_cnd_st: str = ...,
        trde_qty_cnd_fr: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 고가/저가 접근(주식/업종) (US Near High/Low (Stock/Sector))

        api_id ``usa20970`` · 미국주식 고가/저가 접근(주식/업종) · ``POST /api/us/stkinfo``

        Args:
            stex_tp: 거래소구분 — 0:전체,1:NYSE,2:AMEX,3:NASDAQ
            inds_cd: 업종코드 — 000:전체, usa10101 API 참고, stk_tp(종목구분) 1일 경우
            stk_tp: 종목구분 — 0:전체,1:주식
            high_low_tp: 고가,저가구분 — 1:고가,2:저가
            alacc_rt: 근접률 — 0.5:0.5%, 1.0:1.0%, 1.5:1.5%, 2.0:2.0%, 2.5:2.5%, 3.5:3.5%
            stk_cnd: 종목조건 — 0:전체,1:증100%,2:증50%
            pric_cnd_st: 가격조건 시작 — USD, 가격조건 끝으로만 조회할 경우 0
            pric_cnd_ed: 가격조건 끝 — USD, 가격조건 시작으로만 조회할 경우 0
            trde_pric_cnd_st: 거래대금조건 — 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD,
                1만단위) 이상 (ex. 50: USD 50만 이상)
            trde_qty_cnd_fr: 거래량조건 — 0:전체 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50:
                50만 이상)
        """
        ...

    def near_high_low_etf(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        etf_cat1: str = ...,
        etf_cat2: str = ...,
        high_low_tp: str = ...,
        alacc_rt: str = ...,
        stk_cnd: str = ...,
        pric_cnd_st: str = ...,
        pric_cnd_ed: str = ...,
        trde_pric_cnd_st: str = ...,
        trde_qty_cnd_fr: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 고가/저가 접근(ETF) (US Near High/Low (ETF))

        api_id ``usa20971`` · 미국주식 고가/저가 접근(ETF) · ``POST /api/us/stkinfo``

        Args:
            stex_tp: 거래소구분 — 0:전체,1:NYSE,2:AMEX,3:NASDAQ
            etf_cat1: ETF카테고리코드1 — ETF 대카테고리코드 (ETF이고 대분류일 경우 사용), usa10105
                cate1 속성 참고
            etf_cat2: ETF카테고리코드2 — ETF 중카테고리코드 (ETF이고 중분류일 경우 사용), usa10105
                cate2 속성 참고
            high_low_tp: 고가,저가구분 — 1:고가,2:저가
            alacc_rt: 근접률 — 0.5:0.5%, 1.0:1.0%, 1.5:1.5%, 2.0:2.0%, 2.5:2.5%, 3.5:3.5%
            stk_cnd: 종목조건 — 0:전체,1:증100%,2:증50%
            pric_cnd_st: 가격조건 시작 — USD, 가격조건 끝으로만 조회할 경우 0
            pric_cnd_ed: 가격조건 끝 — USD, 가격조건 시작으로만 조회할 경우 0
            trde_pric_cnd_st: 거래대금조건 — 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD,
                1만단위) 이상 (ex. 50: USD 50만 이상)
            trde_qty_cnd_fr: 거래량조건 — 0:전체 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50:
                50만 이상)
        """
        ...

    def near_high_low_watchlist(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_cd: str = ...,
        high_low_tp: str = ...,
        alacc_rt: str = ...,
        stk_cnd: str = ...,
        pric_cnd_st: str = ...,
        pric_cnd_ed: str = ...,
        trde_pric_cnd_st: str = ...,
        trde_qty_cnd_fr: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 고가/저가 접근(관심종목) (US Near High/Low (Watchlist))

        api_id ``usa20972`` · 미국주식 고가/저가 접근(관심종목) · ``POST /api/us/stkinfo``

        Args:
            stex_tp: 거래소구분 — 0:전체,1:NYSE,2:AMEX,3:NASDAQ
            stk_cd: 관심종목코드 — [{'stex_tp':'거래소구분','stk_cd':'종목코드'},...]
            high_low_tp: 고가,저가구분 — 1:고가,2:저가
            alacc_rt: 근접률 — 0.5:0.5%, 1.0:1.0%, 1.5:1.5%, 2.0:2.0%, 2.5:2.5%, 3.5:3.5%
            stk_cnd: 종목조건 — 0:전체,1:증100%,2:증50%
            pric_cnd_st: 가격조건 시작 — USD, 가격조건 끝으로만 조회할 경우 0
            pric_cnd_ed: 가격조건 끝 — USD, 가격조건 시작으로만 조회할 경우 0
            trde_pric_cnd_st: 거래대금조건 — 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD,
                1만단위) 이상 (ex. 50: USD 50만 이상)
            trde_qty_cnd_fr: 거래량조건 — 0:전체 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50:
                50만 이상)
        """
        ...

    def new_high_low(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_tp: str = ...,
        inds_cd: str = ...,
        stk_cnd: str = ...,
        ntl_tp: str = ...,
        high_low_tp: str = ...,
        dt: str = ...,
        pric_cnd: str = ...,
        trde_qty_tp: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 신고가/신저가(주식/업종) (US New High/Low (Stock/Sector))

        api_id ``usa24100`` · 미국주식 신고가/신저가(주식/업종) · ``POST /api/us/stkinfo``

        Args:
            stex_tp: 거래소구분 — 0:전체,1:NYSE,2:NASDAQ,3:AMEX
            stk_tp: 종목구분 — 0:전체, 1:주식
            inds_cd: 업종코드 — 000:전체, usa10101 API 참고, stk_tp(종목구분) 1일 경우
            stk_cnd: 종목조건 — 0:전체,1:증100%,2:증50%
            ntl_tp: 신고가신저가구분 — 1:신고가, 2:신저가
            high_low_tp: 고저기준 — 1:고가저가기준,2:종가기준
            dt: 기간입력 — n일 기간(최대250), 일자구분과 동시사용 안됨
            pric_cnd: 가격조건 —
                0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5:20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상
            trde_qty_tp: 거래량조건 — 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만
                이상)
            trde_prica_cnd: 거래대금조건 — 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD,
                1만단위) 이상 (ex. 50: USD 50만 이상)
        """
        ...

    def new_high_low_etf(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        etf_cat1: str = ...,
        etf_cat2: str = ...,
        stk_cnd: str = ...,
        ntl_tp: str = ...,
        high_low_tp: str = ...,
        dt: str = ...,
        pric_cnd: str = ...,
        trde_qty_tp: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 신고가/신저가(ETF) (US New High/Low (ETF))

        api_id ``usa24101`` · 미국주식 신고가/신저가(ETF) · ``POST /api/us/stkinfo``

        Args:
            stex_tp: 거래소구분 — 0:전체,1:NYSE,2:NASDAQ,3:AMEX
            etf_cat1: ETF카테고리코드1 — ETF 대카테고리코드 (ETF이고 대분류일 경우 사용), usa10105
                cate1 속성 참고
            etf_cat2: ETF카테고리코드2 — ETF 중카테고리코드 (ETF이고 중분류일 경우 사용), usa10105
                cate2 속성 참고
            stk_cnd: 종목조건 — 0:전체,1:증100%,2:증50%
            ntl_tp: 신고가신저가구분 — 1:신고가, 2:신저가
            high_low_tp: 고저기준 — 1:고가저가기준,2:종가기준
            dt: 기간입력 — n일 기간(최대250), 일자구분과 동시사용 안됨
            pric_cnd: 가격조건 —
                0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5:20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상
            trde_qty_tp: 거래량조건 — 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만
                이상)
            trde_prica_cnd: 거래대금조건 — 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD,
                1만단위) 이상 (ex. 50: USD 50만 이상)
        """
        ...

    def price_band_stocks(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_tp: str = ...,
        stk_cnd: str = ...,
        inds_cd: str = ...,
        trde_qty_tp: str = ...,
        pric_cnd1: str = ...,
        pric_cnd2: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 가격대별주가(주식/업종) (US Stocks by Price Band (Stock/Sector))

        api_id ``usa20570`` · 미국주식 가격대별주가(주식/업종) · ``POST /api/us/stkinfo``

        Args:
            stex_tp: 거래소구분 — 0:전체,1:NYSE,2:NASDAQ,3:AMEX
            stk_tp: 종목구분 — 0:전체, 1:주식
            stk_cnd: 종목조건 — 0:전체,1:증100%,2:증50%
            inds_cd: 업종코드 — 000:전체, usa10101 API 참고, stk_tp(종목구분) 1일 경우
            trde_qty_tp: 거래량조건 — 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만
                이상)
            pric_cnd1: 가격조건1 — 최대 999999.99
            pric_cnd2: 가격조건2 — 최대 999999.99
            trde_prica_cnd: 거래대금조건 — 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD,
                1만단위) 이상 (ex. 50: USD 50만 이상)
        """
        ...

    def price_band_stocks_etf(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_cnd: str = ...,
        etf_cat1: str = ...,
        etf_cat2: str = ...,
        trde_qty_tp: str = ...,
        pric_cnd1: str = ...,
        pric_cnd2: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 가격대별주가(ETF) (US Stocks by Price Band (ETF))

        api_id ``usa20571`` · 미국주식 가격대별주가(ETF) · ``POST /api/us/stkinfo``

        Args:
            stex_tp: 거래소구분 — 0:전체,1:NYSE,2:NASDAQ,3:AMEX
            stk_cnd: 종목조건 — 0:전체,1:증100%,2:증50%
            etf_cat1: ETF카테고리코드1 — ETF 대카테고리코드 (ETF이고 대분류일 경우 사용), usa10105
                cate1 속성 참고
            etf_cat2: ETF카테고리코드2 — ETF 중카테고리코드 (ETF이고 중분류일 경우 사용), usa10105
                cate2 속성 참고
            trde_qty_tp: 거래량조건 — 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만
                이상)
            pric_cnd1: 가격조건1 — 최대 999999.99
            pric_cnd2: 가격조건2 — 최대 999999.99
            trde_prica_cnd: 거래대금조건 — 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD,
                1만단위) 이상 (ex. 50: USD 50만 이상)
        """
        ...

    def price_surge(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_tp: str = ...,
        inds_cd: str = ...,
        stk_cnd: str = ...,
        flu_tp: str = ...,
        tm_tp: str = ...,
        tm: str = ...,
        pric_cnd: str = ...,
        trde_qty_tp: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 가격급등락(주식/업종) (US Price Surge/Plunge (Stock/Sector))

        api_id ``usa20930`` · 미국주식 가격급등락(주식/업종) · ``POST /api/us/stkinfo``

        Args:
            stex_tp: 거래소구분 — 0:전체,1:NYSE,2:NASDAQ,3:AMEX
            stk_tp: 종목구분 — 0:전체,1:주식
            inds_cd: 업종코드 — 000:전체, usa10101 API 참고, stk_tp(종목구분) 1일 경우
            stk_cnd: 종목조건 — 0:전체,1:증100%,2:증50%
            flu_tp: 급등.급락 구분 — 1:급등,2:급락
            tm_tp: 분전, 전일 구분 — 1:분전,2:일전,3:지정일
            tm: 분,일자 설정 — XX분전(최대30) or XX일전(최대30) or tm_tp :3 입력 시,
                기간(1:1일전,2:5일전,3:1개월전,4:3개월전,5:6개월전,6:연중,7:1년전,8:3년전,9:5년전)
            pric_cnd: 가격조건 —
                0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5:20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상
            trde_qty_tp: 거래량조건 — 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만
                이상)
            trde_prica_cnd: 거래대금조건 — 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD,
                1만단위) 이상 (ex. 50: USD 50만 이상)
        """
        ...

    def price_surge_etf(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        etf_cat1: str = ...,
        etf_cat2: str = ...,
        stk_cnd: str = ...,
        flu_tp: str = ...,
        tm_tp: str = ...,
        tm: str = ...,
        pric_cnd: str = ...,
        trde_qty_tp: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 가격급등락(ETF) (US Price Surge/Plunge (ETF))

        api_id ``usa20931`` · 미국주식 가격급등락(ETF) · ``POST /api/us/stkinfo``

        Args:
            stex_tp: 거래소구분 — 0:전체,1:NYSE,2:NASDAQ,3:AMEX
            etf_cat1: ETF카테고리코드1 — ETF 대카테고리코드 (ETF이고 대분류일 경우 사용), usa10105
                cate1 속성 참고
            etf_cat2: ETF카테고리코드2 — ETF 중카테고리코드 (ETF이고 중분류일 경우 사용), usa10105
                cate2 속성 참고
            stk_cnd: 종목조건 — 0:전체,1:증100%,2:증50%
            flu_tp: 급등.급락 구분 — 1:급등,2:급락
            tm_tp: 분전, 전일 구분 — 1:분전,2:일전,3:지정일
            tm: 분,일자 설정 — XX분전(최대30) or XX일전(최대30) or tm_tp :3 입력 시,
                기간(1:1일전,2:5일전,3:1개월전,4:3개월전,5:6개월전,6:연중,7:1년전,8:3년전,9:5년전)
            pric_cnd: 가격조건 —
                0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5:20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상
            trde_qty_tp: 거래량조건 — 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만
                이상)
            trde_prica_cnd: 거래대금조건 — 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD,
                1만단위) 이상 (ex. 50: USD 50만 이상)
        """
        ...

    def price_surge_watchlist(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_cd: str = ...,
        flu_tp: str = ...,
        tm_tp: str = ...,
        tm: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_qty_tp: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 가격급등락(관심종목) (US Price Surge/Plunge (Watchlist))

        api_id ``usa20932`` · 미국주식 가격급등락(관심종목) · ``POST /api/us/stkinfo``

        Args:
            stex_tp: 거래소 구분 — 0:전체,1:NYSE,2:AMEX,3:NASDAQ
            stk_cd: 관심종목 — [{'stex_tp':'거래소구분','stk_cd':'종목코드'},...]
            flu_tp: 정렬 구분 — 1:급등(기본값),2:급락
            tm_tp: 기준 구분 — 1:분전(기본값),2:일전,3:지정일
            tm: 분전 값 — XX분전(최대30) or XX일전(최대30) or tm_tp :3 입력 시,
                기간(1:1일전,2:5일전,3:1개월전,4:3개월전,5:6개월전,6:연중,7:1년전,8:3년전,9:5년전)
            stk_cnd: 종목조건 — 0:전체,1:증100%,2:증50%
            pric_cnd: 가격조건 —
                0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5:20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상
            trde_qty_tp: 거래량조건 — 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만
                이상)
            trde_prica_cnd: 거래대금조건 — 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD,
                1만단위) 이상 (ex. 50: USD 50만 이상)
        """
        ...

    def remaining_ratio_surge(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        inds_cd: str = ...,
        rt_tp: str = ...,
        stk_tp: str = ...,
        tm: str = ...,
        stk_cnd: str = ...,
        trde_qty_tp: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 잔량률급증(주식/업종) (US Order Book Remaining Ratio Surge (Stock/Sector))

        api_id ``usa24210`` · 미국주식 잔량률급증(주식/업종) · ``POST /api/us/stkinfo``

        Args:
            stex_tp: 거래소 구분 — 0:전체,1:NYSE,2:AMEX,3:NASDAQ
            inds_cd: 업종코드 — 000:전체, usa10101 API 참고, stk_tp(종목구분) 1일 경우
            rt_tp: 비율 구분 — 0:매수/매도 1:매도/매수
            stk_tp: 종목 구분 — 0:전체,1:주식
            tm: xxx분전 설정 — 0-30분전 설정, 최대 30분
            stk_cnd: 종목조건 — 0:전체,1:증100%만보기,2:증50%만보기
            trde_qty_tp: 거래량조건 — 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만
                이상)
            pric_cnd: 가격조건 — USD
                0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5:20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상
            trde_prica_cnd: 거래대금조건 — 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD,
                1만단위) 이상 (ex. 50: USD 50만 이상)
        """
        ...

    def remaining_ratio_surge_etf(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        rt_tp: str = ...,
        etf_cat1: str = ...,
        etf_cat2: str = ...,
        tm: str = ...,
        stk_cnd: str = ...,
        trde_qty_tp: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 잔량률급증(ETF) (US Order Book Remaining Ratio Surge (ETF))

        api_id ``usa24211`` · 미국주식 잔량률급증(ETF) · ``POST /api/us/stkinfo``

        Args:
            stex_tp: 거래소 구분 — 0:전체,1:NYSE,2:AMEX,3:NASDAQ
            rt_tp: 비율 구분 — 0:매수/매도 1:매도/매수
            etf_cat1: ETF카테고리코드1 — ETF 대카테고리코드 (ETF이고 대분류일 경우 사용), usa10105
                cate1 속성 참고
            etf_cat2: ETF카테고리코드2 — ETF 중카테고리코드 (ETF이고 중분류일 경우 사용), usa10105
                cate2 속성 참고
            tm: xxx분전 설정 — 0-30분전 설정, 최대 30분
            stk_cnd: 종목조건 — 0:전체,1:증100%만보기,2:증50%만보기
            trde_qty_tp: 거래량조건 — 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만
                이상)
            pric_cnd: 가격조건 — USD
                0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5:20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상
            trde_prica_cnd: 거래대금조건 — 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD,
                1만단위) 이상 (ex. 50: USD 50만 이상)
        """
        ...

    def sector_list(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        gubun: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 업종리스트 (US Sector List)

        api_id ``usa10101`` · 미국주식 업종리스트 · ``POST /api/us/stkinfo``

        Args:
            gubun: 구분 — %:전체, 1:미국
        """
        ...

    def stock_list(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 종목리스트 (US Stock List)

        api_id ``usa10099`` · 미국주식 종목리스트 · ``POST /api/us/stkinfo``

        Args:
            stex_tp: 거래소구분 (필수) — %:전체,NA:AMEX,ND:NASDAQ,NY:NYSE
        """
        ...

    def stock_lookup(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_cd: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 종목 조회 (US Stock Lookup)

        api_id ``usa10100`` · 미국주식 종목 조회 · ``POST /api/us/stkinfo``

        Args:
            stex_tp: 거래소구분
            stk_cd: 종목코드 (필수)
        """
        ...

    def volume_profile_concentration(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        inds_cd: str = ...,
        stk_tp: str = ...,
        dt: str = ...,
        prps_cnctr_rt: str = ...,
        cond: str = ...,
        prpscnt: str = ...,
        trde_qty_tp: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 매물대집중(주식/업종) (US Volume Profile Concentration (Stock/Sector))

        api_id ``usa24220`` · 미국주식 매물대집중(주식/업종) · ``POST /api/us/stkinfo``

        Args:
            stex_tp: 거래소구분 — 0:전체,1:NYSE,2:NASDAQ,3:AMEX
            inds_cd: 업종코드 — 000:전체, usa10101 API 참고, stk_tp(종목구분) 1일 경우
            stk_tp: 종목구분 — 0:전체,1:주식
            dt: 기간 — n일, 최대 300일
            prps_cnctr_rt: 매물대 집중비율 — n%, 최대 100%
            cond: 조건 — 0:전체,1:현재가 매물대 진입,2:현재가 매물대 위,3:현재가 매물대 아래
            prpscnt: 매물대수 — n 매물대수, 최대 99
            trde_qty_tp: 거래량조건 — 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만
                이상)
            pric_cnd: 가격조건 —
                0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5:20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상
            trde_prica_cnd: 거래대금조건 — 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD,
                1만단위) 이상 (ex. 50: USD 50만 이상)
        """
        ...

    def volume_profile_concentration_etf(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        etf_cat1: str = ...,
        etf_cat2: str = ...,
        dt: str = ...,
        prps_cnctr_rt: str = ...,
        cond: str = ...,
        prpscnt: str = ...,
        trde_qty_tp: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 매물대집중(ETF) (US Volume Profile Concentration (ETF))

        api_id ``usa24221`` · 미국주식 매물대집중(ETF) · ``POST /api/us/stkinfo``

        Args:
            stex_tp: 거래소구분 — 0:전체,1:NYSE,2:NASDAQ,3:AMEX
            etf_cat1: ETF카테고리코드1 — ETF 대카테고리코드 (ETF이고 대분류일 경우 사용), usa10105
                cate1 속성 참고
            etf_cat2: ETF카테고리코드2 — ETF 중카테고리코드 (ETF이고 중분류일 경우 사용), usa10105
                cate2 속성 참고
            dt: 기간 — n일, 최대 300일
            prps_cnctr_rt: 매물대 집중비율 — n%, 최대 100%
            cond: 조건 — 0:전체,1:현재가 매물대 진입,2:현재가 매물대 위,3:현재가 매물대 아래
            prpscnt: 매물대수 — n 매물대수, 최대 99
            trde_qty_tp: 거래량조건 — 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만
                이상)
            pric_cnd: 가격조건 —
                0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5:20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상
            trde_prica_cnd: 거래대금조건 — 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD,
                1만단위) 이상 (ex. 50: USD 50만 이상)
        """
        ...

    def volume_renewal(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_cd: str = ...,
        trde_qty_tp: str = ...,
        stk_tp: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        dt_tp: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 거래량갱신(주식/업종) (US Volume Renewal (Stock/Sector))

        api_id ``usa23400`` · 미국주식 거래량갱신(주식/업종) · ``POST /api/us/stkinfo``

        Args:
            stex_tp: 거래소구분 — 0:전체,1:NYSE,2:AMEX,3:NASDAQ
            stk_cd: 업종검색 — 000:전체, usa10101 API 참고, stk_tp(종목구분) 1일 경우
            trde_qty_tp: 거래량조건 — 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만
                이상)
            stk_tp: 종목구분 — 0:전체,1:주식
            stk_cnd: 종목조건 — 0:전체,1:증100%,2:증50%
            pric_cnd: 가격조건 —
                0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5:20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상
            trde_prica_cnd: 거래대금조건 — 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD,
                1만단위) 이상 (ex. 50: USD 50만 이상)
            dt_tp: 일자구분 — 5:5일,10:10일,20:20일,60:60일,250:250일
        """
        ...

    def volume_renewal_etf(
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
        dt_tp: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 거래량갱신(ETF) (US Volume Renewal (ETF))

        api_id ``usa23401`` · 미국주식 거래량갱신(ETF) · ``POST /api/us/stkinfo``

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
            dt_tp: 일자구분 — 5:5일,10:10일,20:20일,60:60일,250:250일
        """
        ...

    def volume_renewal_watchlist(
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
        dt_tp: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 거래량갱신(관심종목) (US Volume Renewal (Watchlist))

        api_id ``usa23402`` · 미국주식 거래량갱신(관심종목) · ``POST /api/us/stkinfo``

        Args:
            stex_tp: 거래소구분 — 0:전체,1:NYSE,2:NASDAQ,3:AMEX
            stk_cd: 관심종목 — [{'stex_tp':'거래소구분','stk_cd':'종목코드'},...]
            trde_qty_tp: 거래량조건 — 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만
                이상)
            stk_cnd: 종목조건 — 0:전체,1:증100%,2:증50%
            pric_cnd: 가격조건 —
                0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5:20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상
            trde_prica_cnd: 거래대금조건 — 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD,
                1만단위) 이상 (ex. 50: USD 50만 이상)
            dt_tp: 일자구분 — 5:5일,10:10일,20:20일,60:60일,250:250일
        """
        ...

    def volume_surge(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        inds_cd: str = ...,
        tm: str = ...,
        stk_tp: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        trde_qty_tp: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 거래량급등락(주식/업종) (US Volume Surge/Drop (Stock/Sector))

        api_id ``usa20520`` · 미국주식 거래량급등락(주식/업종) · ``POST /api/us/stkinfo``

        Args:
            stex_tp: 거래소구분 — 0:전체,1:NYSE,2:NASDAQ,3:AMEX
            inds_cd: 업종코드 — usa10101 API 참고, stk_tp(종목구분) 1일 경우
            tm: x일평균대비 — 5일, 10일, 20일, 30일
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

    def volume_surge_etf(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        tm: str = ...,
        etf_cat1: str = ...,
        etf_cat2: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        trde_qty_tp: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 거래량급등락(ETF) (US Volume Surge/Drop (ETF))

        api_id ``usa20521`` · 미국주식 거래량급등락(ETF) · ``POST /api/us/stkinfo``

        Args:
            stex_tp: 거래소구분 — 0:전체,1:NYSE,2:NASDAQ,3:AMEX
            tm: x일평균대비 — 5일, 10일, 20일, 30일
            etf_cat1: ETF카테고리코드1 — ETF 대카테고리코드 (ETF이고 대분류일 경우 사용), usa10105
                cate1 속성 참고
            etf_cat2: ETF카테고리코드2 — ETF 중카테고리코드 (ETF이고 중분류일 경우 사용), usa10105
                cate2 속성 참고
            stk_cnd: 종목조건 — 0:전체,1:증100%,2:증50%
            pric_cnd: 가격조건 —
                0:전체,1:5미만,2:10미만,3:10이상,4:10~20,5:20~50,6:50이상,7:50~100,8:100미만,9:100이상,10:500이상
            trde_prica_cnd: 거래대금조건 — 0:전체 1,3,5,10,30,50,100,300,500,1000,3000,5000(USD,
                1만단위) 이상 (ex. 50: USD 50만 이상)
            trde_qty_tp: 거래량조건 — 0:전체, 10,15,20,30,50,100,300,500(1만단위) 이상 (ex. 50: 50만
                이상)
        """
        ...

    def yearly_change_by_etf(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        etf_cat1: str = ...,
        etf_cat2: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 연도별 등락률(ETF) (US Yearly Change Rate (ETF))

        api_id ``usa26414`` · 미국주식 연도별 등락률(ETF) · ``POST /api/us/stkinfo``

        Args:
            etf_cat1: ETF카테고리코드1 — ETF 대카테고리코드 (ETF이고 대분류일 경우 사용), usa10105
                cate1 속성 참고
            etf_cat2: ETF카테고리코드2 — ETF 중카테고리코드 (ETF이고 중분류일 경우 사용), usa10105
                cate2 속성 참고
        """
        ...

    def yearly_change_by_sector(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        inds_cd: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 연도별 등락률(업종) (US Yearly Change Rate (Sector))

        api_id ``usa26413`` · 미국주식 연도별 등락률(업종) · ``POST /api/us/stkinfo``

        Args:
            inds_cd: 업종코드 — 000:전체, usa10101 참고
        """
        ...

    def yearly_change_by_stock(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_cd: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 연도별 등락률(종목) (US Yearly Change Rate (Stock))

        api_id ``usa26410`` · 미국주식 연도별 등락률(종목) · ``POST /api/us/stkinfo``

        Args:
            stex_tp: 거래소구분 (필수)
            stk_cd: 종목코드 (필수)
        """
        ...

    def yearly_stock_change_by_etf_category(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        etf_cat1: str = ...,
        etf_cat2: str = ...,
        srch_yr: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 연도별 ETF 카테고리별 종목등락률 (US Yearly Stock Change by ETF Category)

        api_id ``usa26412`` · 미국주식 연도별 ETF 카테고리별 종목등락률 · ``POST /api/us/stkinfo``

        Args:
            etf_cat1: ETF카테고리코드1 — stk_tp(종목구분) 2일 경우 ETF 대카테고리코드 (ETF이고
                대분류일 경우 사용), usa10105 cate1 속성 참고
            etf_cat2: ETF카테고리코드2 — stk_tp(종목구분) 2일 경우 ETF 중카테고리코드 (ETF이고
                중분류일 경우 사용), usa10105 cate2 속성 참고
            srch_yr: 조회연도 — YYYY
        """
        ...

    def yearly_stock_change_by_sector(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        inds_cd: str = ...,
        srch_yr: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 연도별 업종별 종목등락률 (US Yearly Stock Change by Sector)

        api_id ``usa26411`` · 미국주식 연도별 업종별 종목등락률 · ``POST /api/us/stkinfo``

        Args:
            inds_cd: 업종코드 — 000:전체, usa10101 참고
            srch_yr: 조회연도 — YYYY
        """
        ...

class _TypedUSStockInfo(USStockInfo[dict[str, Any]]):
    """타입 검사 전용 — ``kiwoom_client.typed`` 의 메서드가 응답 TypedDict 를 돌려준다."""

    def etf_category_list(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        gubun: str = ...,
        **kwargs: Any,
    ) -> USEtfCategoryListResponse: ...

    def etf_etn_list(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        **kwargs: Any,
    ) -> USEtfEtnListResponse: ...

    def exchange_list(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stk_cd: str = ...,
        **kwargs: Any,
    ) -> USExchangeListResponse: ...

    def gap_up_down(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        inds_cd: str = ...,
        stk_tp: str = ...,
        sort_tp: str = ...,
        updown_tp: str = ...,
        alacc_rt: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        trde_qty_tp: str = ...,
        **kwargs: Any,
    ) -> USGapUpDownResponse: ...

    def gap_up_down_etf(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        etf_cat1: str = ...,
        etf_cat2: str = ...,
        sort_tp: str = ...,
        updown_tp: str = ...,
        alacc_rt: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        trde_qty_tp: str = ...,
        **kwargs: Any,
    ) -> USGapUpDownEtfResponse: ...

    def index_list(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        index_qry_tp: str = ...,
        **kwargs: Any,
    ) -> USIndexListResponse: ...

    def near_high_low(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        inds_cd: str = ...,
        stk_tp: str = ...,
        high_low_tp: str = ...,
        alacc_rt: str = ...,
        stk_cnd: str = ...,
        pric_cnd_st: str = ...,
        pric_cnd_ed: str = ...,
        trde_pric_cnd_st: str = ...,
        trde_qty_cnd_fr: str = ...,
        **kwargs: Any,
    ) -> USNearHighLowResponse: ...

    def near_high_low_etf(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        etf_cat1: str = ...,
        etf_cat2: str = ...,
        high_low_tp: str = ...,
        alacc_rt: str = ...,
        stk_cnd: str = ...,
        pric_cnd_st: str = ...,
        pric_cnd_ed: str = ...,
        trde_pric_cnd_st: str = ...,
        trde_qty_cnd_fr: str = ...,
        **kwargs: Any,
    ) -> USNearHighLowEtfResponse: ...

    def near_high_low_watchlist(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_cd: str = ...,
        high_low_tp: str = ...,
        alacc_rt: str = ...,
        stk_cnd: str = ...,
        pric_cnd_st: str = ...,
        pric_cnd_ed: str = ...,
        trde_pric_cnd_st: str = ...,
        trde_qty_cnd_fr: str = ...,
        **kwargs: Any,
    ) -> USNearHighLowWatchlistResponse: ...

    def new_high_low(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_tp: str = ...,
        inds_cd: str = ...,
        stk_cnd: str = ...,
        ntl_tp: str = ...,
        high_low_tp: str = ...,
        dt: str = ...,
        pric_cnd: str = ...,
        trde_qty_tp: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> USNewHighLowResponse: ...

    def new_high_low_etf(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        etf_cat1: str = ...,
        etf_cat2: str = ...,
        stk_cnd: str = ...,
        ntl_tp: str = ...,
        high_low_tp: str = ...,
        dt: str = ...,
        pric_cnd: str = ...,
        trde_qty_tp: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> USNewHighLowEtfResponse: ...

    def price_band_stocks(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_tp: str = ...,
        stk_cnd: str = ...,
        inds_cd: str = ...,
        trde_qty_tp: str = ...,
        pric_cnd1: str = ...,
        pric_cnd2: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> USPriceBandStocksResponse: ...

    def price_band_stocks_etf(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_cnd: str = ...,
        etf_cat1: str = ...,
        etf_cat2: str = ...,
        trde_qty_tp: str = ...,
        pric_cnd1: str = ...,
        pric_cnd2: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> USPriceBandStocksEtfResponse: ...

    def price_surge(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_tp: str = ...,
        inds_cd: str = ...,
        stk_cnd: str = ...,
        flu_tp: str = ...,
        tm_tp: str = ...,
        tm: str = ...,
        pric_cnd: str = ...,
        trde_qty_tp: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> USPriceSurgeResponse: ...

    def price_surge_etf(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        etf_cat1: str = ...,
        etf_cat2: str = ...,
        stk_cnd: str = ...,
        flu_tp: str = ...,
        tm_tp: str = ...,
        tm: str = ...,
        pric_cnd: str = ...,
        trde_qty_tp: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> USPriceSurgeEtfResponse: ...

    def price_surge_watchlist(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_cd: str = ...,
        flu_tp: str = ...,
        tm_tp: str = ...,
        tm: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_qty_tp: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> USPriceSurgeWatchlistResponse: ...

    def remaining_ratio_surge(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        inds_cd: str = ...,
        rt_tp: str = ...,
        stk_tp: str = ...,
        tm: str = ...,
        stk_cnd: str = ...,
        trde_qty_tp: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> USRemainingRatioSurgeResponse: ...

    def remaining_ratio_surge_etf(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        rt_tp: str = ...,
        etf_cat1: str = ...,
        etf_cat2: str = ...,
        tm: str = ...,
        stk_cnd: str = ...,
        trde_qty_tp: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> USRemainingRatioSurgeEtfResponse: ...

    def sector_list(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        gubun: str = ...,
        **kwargs: Any,
    ) -> USSectorListResponse: ...

    def stock_list(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        **kwargs: Any,
    ) -> USStockListResponse: ...

    def stock_lookup(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_cd: str = ...,
        **kwargs: Any,
    ) -> USStockLookupResponse: ...

    def volume_profile_concentration(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        inds_cd: str = ...,
        stk_tp: str = ...,
        dt: str = ...,
        prps_cnctr_rt: str = ...,
        cond: str = ...,
        prpscnt: str = ...,
        trde_qty_tp: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> USVolumeProfileConcentrationResponse: ...

    def volume_profile_concentration_etf(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        etf_cat1: str = ...,
        etf_cat2: str = ...,
        dt: str = ...,
        prps_cnctr_rt: str = ...,
        cond: str = ...,
        prpscnt: str = ...,
        trde_qty_tp: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> USVolumeProfileConcentrationEtfResponse: ...

    def volume_renewal(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_cd: str = ...,
        trde_qty_tp: str = ...,
        stk_tp: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        dt_tp: str = ...,
        **kwargs: Any,
    ) -> USVolumeRenewalResponse: ...

    def volume_renewal_etf(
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
        dt_tp: str = ...,
        **kwargs: Any,
    ) -> USVolumeRenewalEtfResponse: ...

    def volume_renewal_watchlist(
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
        dt_tp: str = ...,
        **kwargs: Any,
    ) -> USVolumeRenewalWatchlistResponse: ...

    def volume_surge(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        inds_cd: str = ...,
        tm: str = ...,
        stk_tp: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        trde_qty_tp: str = ...,
        **kwargs: Any,
    ) -> USVolumeSurgeResponse: ...

    def volume_surge_etf(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        tm: str = ...,
        etf_cat1: str = ...,
        etf_cat2: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        trde_qty_tp: str = ...,
        **kwargs: Any,
    ) -> USVolumeSurgeEtfResponse: ...

    def yearly_change_by_etf(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        etf_cat1: str = ...,
        etf_cat2: str = ...,
        **kwargs: Any,
    ) -> USYearlyChangeByEtfResponse: ...

    def yearly_change_by_sector(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        inds_cd: str = ...,
        **kwargs: Any,
    ) -> USYearlyChangeBySectorResponse: ...

    def yearly_change_by_stock(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_cd: str = ...,
        **kwargs: Any,
    ) -> USYearlyChangeByStockResponse: ...

    def yearly_stock_change_by_etf_category(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        etf_cat1: str = ...,
        etf_cat2: str = ...,
        srch_yr: str = ...,
        **kwargs: Any,
    ) -> USYearlyStockChangeByEtfCategoryResponse: ...

    def yearly_stock_change_by_sector(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        inds_cd: str = ...,
        srch_yr: str = ...,
        **kwargs: Any,
    ) -> USYearlyStockChangeBySectorResponse: ...

class _AsyncTypedUSStockInfo(USStockInfo[Awaitable[dict[str, Any]]]):
    """타입 검사 전용 — ``kiwoom_client.typed`` 의 메서드가 응답 TypedDict 를 돌려준다."""

    def etf_category_list(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        gubun: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USEtfCategoryListResponse]: ...

    def etf_etn_list(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USEtfEtnListResponse]: ...

    def exchange_list(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stk_cd: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USExchangeListResponse]: ...

    def gap_up_down(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        inds_cd: str = ...,
        stk_tp: str = ...,
        sort_tp: str = ...,
        updown_tp: str = ...,
        alacc_rt: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        trde_qty_tp: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USGapUpDownResponse]: ...

    def gap_up_down_etf(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        etf_cat1: str = ...,
        etf_cat2: str = ...,
        sort_tp: str = ...,
        updown_tp: str = ...,
        alacc_rt: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        trde_qty_tp: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USGapUpDownEtfResponse]: ...

    def index_list(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        index_qry_tp: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USIndexListResponse]: ...

    def near_high_low(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        inds_cd: str = ...,
        stk_tp: str = ...,
        high_low_tp: str = ...,
        alacc_rt: str = ...,
        stk_cnd: str = ...,
        pric_cnd_st: str = ...,
        pric_cnd_ed: str = ...,
        trde_pric_cnd_st: str = ...,
        trde_qty_cnd_fr: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USNearHighLowResponse]: ...

    def near_high_low_etf(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        etf_cat1: str = ...,
        etf_cat2: str = ...,
        high_low_tp: str = ...,
        alacc_rt: str = ...,
        stk_cnd: str = ...,
        pric_cnd_st: str = ...,
        pric_cnd_ed: str = ...,
        trde_pric_cnd_st: str = ...,
        trde_qty_cnd_fr: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USNearHighLowEtfResponse]: ...

    def near_high_low_watchlist(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_cd: str = ...,
        high_low_tp: str = ...,
        alacc_rt: str = ...,
        stk_cnd: str = ...,
        pric_cnd_st: str = ...,
        pric_cnd_ed: str = ...,
        trde_pric_cnd_st: str = ...,
        trde_qty_cnd_fr: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USNearHighLowWatchlistResponse]: ...

    def new_high_low(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_tp: str = ...,
        inds_cd: str = ...,
        stk_cnd: str = ...,
        ntl_tp: str = ...,
        high_low_tp: str = ...,
        dt: str = ...,
        pric_cnd: str = ...,
        trde_qty_tp: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USNewHighLowResponse]: ...

    def new_high_low_etf(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        etf_cat1: str = ...,
        etf_cat2: str = ...,
        stk_cnd: str = ...,
        ntl_tp: str = ...,
        high_low_tp: str = ...,
        dt: str = ...,
        pric_cnd: str = ...,
        trde_qty_tp: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USNewHighLowEtfResponse]: ...

    def price_band_stocks(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_tp: str = ...,
        stk_cnd: str = ...,
        inds_cd: str = ...,
        trde_qty_tp: str = ...,
        pric_cnd1: str = ...,
        pric_cnd2: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USPriceBandStocksResponse]: ...

    def price_band_stocks_etf(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_cnd: str = ...,
        etf_cat1: str = ...,
        etf_cat2: str = ...,
        trde_qty_tp: str = ...,
        pric_cnd1: str = ...,
        pric_cnd2: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USPriceBandStocksEtfResponse]: ...

    def price_surge(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_tp: str = ...,
        inds_cd: str = ...,
        stk_cnd: str = ...,
        flu_tp: str = ...,
        tm_tp: str = ...,
        tm: str = ...,
        pric_cnd: str = ...,
        trde_qty_tp: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USPriceSurgeResponse]: ...

    def price_surge_etf(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        etf_cat1: str = ...,
        etf_cat2: str = ...,
        stk_cnd: str = ...,
        flu_tp: str = ...,
        tm_tp: str = ...,
        tm: str = ...,
        pric_cnd: str = ...,
        trde_qty_tp: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USPriceSurgeEtfResponse]: ...

    def price_surge_watchlist(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_cd: str = ...,
        flu_tp: str = ...,
        tm_tp: str = ...,
        tm: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_qty_tp: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USPriceSurgeWatchlistResponse]: ...

    def remaining_ratio_surge(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        inds_cd: str = ...,
        rt_tp: str = ...,
        stk_tp: str = ...,
        tm: str = ...,
        stk_cnd: str = ...,
        trde_qty_tp: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USRemainingRatioSurgeResponse]: ...

    def remaining_ratio_surge_etf(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        rt_tp: str = ...,
        etf_cat1: str = ...,
        etf_cat2: str = ...,
        tm: str = ...,
        stk_cnd: str = ...,
        trde_qty_tp: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USRemainingRatioSurgeEtfResponse]: ...

    def sector_list(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        gubun: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USSectorListResponse]: ...

    def stock_list(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USStockListResponse]: ...

    def stock_lookup(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_cd: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USStockLookupResponse]: ...

    def volume_profile_concentration(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        inds_cd: str = ...,
        stk_tp: str = ...,
        dt: str = ...,
        prps_cnctr_rt: str = ...,
        cond: str = ...,
        prpscnt: str = ...,
        trde_qty_tp: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USVolumeProfileConcentrationResponse]: ...

    def volume_profile_concentration_etf(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        etf_cat1: str = ...,
        etf_cat2: str = ...,
        dt: str = ...,
        prps_cnctr_rt: str = ...,
        cond: str = ...,
        prpscnt: str = ...,
        trde_qty_tp: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USVolumeProfileConcentrationEtfResponse]: ...

    def volume_renewal(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_cd: str = ...,
        trde_qty_tp: str = ...,
        stk_tp: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        dt_tp: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USVolumeRenewalResponse]: ...

    def volume_renewal_etf(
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
        dt_tp: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USVolumeRenewalEtfResponse]: ...

    def volume_renewal_watchlist(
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
        dt_tp: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USVolumeRenewalWatchlistResponse]: ...

    def volume_surge(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        inds_cd: str = ...,
        tm: str = ...,
        stk_tp: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        trde_qty_tp: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USVolumeSurgeResponse]: ...

    def volume_surge_etf(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        tm: str = ...,
        etf_cat1: str = ...,
        etf_cat2: str = ...,
        stk_cnd: str = ...,
        pric_cnd: str = ...,
        trde_prica_cnd: str = ...,
        trde_qty_tp: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USVolumeSurgeEtfResponse]: ...

    def yearly_change_by_etf(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        etf_cat1: str = ...,
        etf_cat2: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USYearlyChangeByEtfResponse]: ...

    def yearly_change_by_sector(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        inds_cd: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USYearlyChangeBySectorResponse]: ...

    def yearly_change_by_stock(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_cd: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USYearlyChangeByStockResponse]: ...

    def yearly_stock_change_by_etf_category(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        etf_cat1: str = ...,
        etf_cat2: str = ...,
        srch_yr: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USYearlyStockChangeByEtfCategoryResponse]: ...

    def yearly_stock_change_by_sector(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        inds_cd: str = ...,
        srch_yr: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USYearlyStockChangeBySectorResponse]: ...
