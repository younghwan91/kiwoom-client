"""US stock Stock info (미국주식 종목정보) endpoints for the Kiwoom REST API.

실서버 미검증 — not yet verified against the live server.
"""

from __future__ import annotations

from typing import Any, Generic

from kiwoom_client.base import ClientProtocol, ResponseT


class USStockInfo(Generic[ResponseT]):
    """Wraps all US stock Stock info (미국주식 종목정보) endpoints under /api/us/stkinfo.

    Args:
        client: An authenticated BaseClient (sync) or AsyncBaseClient.
    """

    RESOURCE_URL = "/api/us/stkinfo"

    def __init__(self, client: ClientProtocol[ResponseT]) -> None:
        self._client = client

    def exchange_list(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 거래소구분 조회 (US Exchange Codes)"""
        return self._client.request(self.RESOURCE_URL, "usa10098", kwargs, cont_yn, next_key)

    def stock_list(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 종목리스트 (US Stock List)"""
        return self._client.request(self.RESOURCE_URL, "usa10099", kwargs, cont_yn, next_key)

    def stock_lookup(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 종목 조회 (US Stock Lookup)"""
        return self._client.request(self.RESOURCE_URL, "usa10100", kwargs, cont_yn, next_key)

    def sector_list(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 업종리스트 (US Sector List)"""
        return self._client.request(self.RESOURCE_URL, "usa10101", kwargs, cont_yn, next_key)

    def index_list(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국지수 리스트 (US Index List)"""
        return self._client.request(self.RESOURCE_URL, "usa10102", kwargs, cont_yn, next_key)

    def etf_etn_list(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국 ETF,ETN 리스트 (US ETF/ETN List)"""
        return self._client.request(self.RESOURCE_URL, "usa10104", kwargs, cont_yn, next_key)

    def etf_category_list(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국 ETF 카테고리 리스트 (US ETF Category List)"""
        return self._client.request(self.RESOURCE_URL, "usa10105", kwargs, cont_yn, next_key)

    def volume_surge(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 거래량급등락(주식/업종) (US Volume Surge/Drop (Stock/Sector))"""
        return self._client.request(self.RESOURCE_URL, "usa20520", kwargs, cont_yn, next_key)

    def volume_surge_etf(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 거래량급등락(ETF) (US Volume Surge/Drop (ETF))"""
        return self._client.request(self.RESOURCE_URL, "usa20521", kwargs, cont_yn, next_key)

    def price_band_stocks(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 가격대별주가(주식/업종) (US Stocks by Price Band (Stock/Sector))"""
        return self._client.request(self.RESOURCE_URL, "usa20570", kwargs, cont_yn, next_key)

    def price_band_stocks_etf(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 가격대별주가(ETF) (US Stocks by Price Band (ETF))"""
        return self._client.request(self.RESOURCE_URL, "usa20571", kwargs, cont_yn, next_key)

    def price_surge(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 가격급등락(주식/업종) (US Price Surge/Plunge (Stock/Sector))"""
        return self._client.request(self.RESOURCE_URL, "usa20930", kwargs, cont_yn, next_key)

    def price_surge_etf(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 가격급등락(ETF) (US Price Surge/Plunge (ETF))"""
        return self._client.request(self.RESOURCE_URL, "usa20931", kwargs, cont_yn, next_key)

    def price_surge_watchlist(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 가격급등락(관심종목) (US Price Surge/Plunge (Watchlist))"""
        return self._client.request(self.RESOURCE_URL, "usa20932", kwargs, cont_yn, next_key)

    def near_high_low(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 고가/저가 접근(주식/업종) (US Near High/Low (Stock/Sector))"""
        return self._client.request(self.RESOURCE_URL, "usa20970", kwargs, cont_yn, next_key)

    def near_high_low_etf(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 고가/저가 접근(ETF) (US Near High/Low (ETF))"""
        return self._client.request(self.RESOURCE_URL, "usa20971", kwargs, cont_yn, next_key)

    def near_high_low_watchlist(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 고가/저가 접근(관심종목) (US Near High/Low (Watchlist))"""
        return self._client.request(self.RESOURCE_URL, "usa20972", kwargs, cont_yn, next_key)

    def volume_renewal(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 거래량갱신(주식/업종) (US Volume Renewal (Stock/Sector))"""
        return self._client.request(self.RESOURCE_URL, "usa23400", kwargs, cont_yn, next_key)

    def volume_renewal_etf(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 거래량갱신(ETF) (US Volume Renewal (ETF))"""
        return self._client.request(self.RESOURCE_URL, "usa23401", kwargs, cont_yn, next_key)

    def volume_renewal_watchlist(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 거래량갱신(관심종목) (US Volume Renewal (Watchlist))"""
        return self._client.request(self.RESOURCE_URL, "usa23402", kwargs, cont_yn, next_key)

    def new_high_low(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 신고가/신저가(주식/업종) (US New High/Low (Stock/Sector))"""
        return self._client.request(self.RESOURCE_URL, "usa24100", kwargs, cont_yn, next_key)

    def new_high_low_etf(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 신고가/신저가(ETF) (US New High/Low (ETF))"""
        return self._client.request(self.RESOURCE_URL, "usa24101", kwargs, cont_yn, next_key)

    def gap_up_down(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 갭상승/갭하락(주식/업종) (US Gap Up/Down (Stock/Sector))"""
        return self._client.request(self.RESOURCE_URL, "usa24140", kwargs, cont_yn, next_key)

    def gap_up_down_etf(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 갭상승/갭하락(ETF) (US Gap Up/Down (ETF))"""
        return self._client.request(self.RESOURCE_URL, "usa24141", kwargs, cont_yn, next_key)

    def remaining_ratio_surge(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 잔량률급증(주식/업종) (US Order Book Remaining Ratio Surge (Stock/Sector))"""
        return self._client.request(self.RESOURCE_URL, "usa24210", kwargs, cont_yn, next_key)

    def remaining_ratio_surge_etf(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 잔량률급증(ETF) (US Order Book Remaining Ratio Surge (ETF))"""
        return self._client.request(self.RESOURCE_URL, "usa24211", kwargs, cont_yn, next_key)

    def volume_profile_concentration(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 매물대집중(주식/업종) (US Volume Profile Concentration (Stock/Sector))"""
        return self._client.request(self.RESOURCE_URL, "usa24220", kwargs, cont_yn, next_key)

    def volume_profile_concentration_etf(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 매물대집중(ETF) (US Volume Profile Concentration (ETF))"""
        return self._client.request(self.RESOURCE_URL, "usa24221", kwargs, cont_yn, next_key)

    def yearly_change_by_stock(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 연도별 등락률(종목) (US Yearly Change Rate (Stock))"""
        return self._client.request(self.RESOURCE_URL, "usa26410", kwargs, cont_yn, next_key)

    def yearly_stock_change_by_sector(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 연도별 업종별 종목등락률 (US Yearly Stock Change by Sector)"""
        return self._client.request(self.RESOURCE_URL, "usa26411", kwargs, cont_yn, next_key)

    def yearly_stock_change_by_etf_category(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 연도별 ETF 카테고리별 종목등락률 (US Yearly Stock Change by ETF Category)"""
        return self._client.request(self.RESOURCE_URL, "usa26412", kwargs, cont_yn, next_key)

    def yearly_change_by_sector(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 연도별 등락률(업종) (US Yearly Change Rate (Sector))"""
        return self._client.request(self.RESOURCE_URL, "usa26413", kwargs, cont_yn, next_key)

    def yearly_change_by_etf(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 연도별 등락률(ETF) (US Yearly Change Rate (ETF))"""
        return self._client.request(self.RESOURCE_URL, "usa26414", kwargs, cont_yn, next_key)
