"""US stock Ranking (미국주식 순위정보) endpoints for the Kiwoom REST API.

실서버 미검증 — not yet verified against the live server.
"""

from __future__ import annotations

from typing import Any, Generic

from kiwoom_client.base import ClientProtocol, ResponseT


class USRanking(Generic[ResponseT]):
    """Wraps all US stock Ranking (미국주식 순위정보) endpoints under /api/us/rkinfo.

    Args:
        client: An authenticated BaseClient (sync) or AsyncBaseClient.
    """

    RESOURCE_URL = "/api/us/rkinfo"

    def __init__(self, client: ClientProtocol[ResponseT]) -> None:
        self._client = client

    def realtime_lookup_rank(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 실시간 종목 조회 순위 (US Real-time Most Viewed Stocks)"""
        return self._client.request(self.RESOURCE_URL, "usa01980", kwargs, cont_yn, next_key)

    def top_watchlist_registrations(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 관심종목 등록 상위 (US Top Watchlist Registrations)"""
        return self._client.request(self.RESOURCE_URL, "usa01990", kwargs, cont_yn, next_key)

    def top_period_change(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 기간별 등락률상위(주식/업종) (US Top Change Rate by Period (Stock/Sector))"""
        return self._client.request(self.RESOURCE_URL, "usa20510", kwargs, cont_yn, next_key)

    def top_period_change_etf(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 기간별 등락률상위(ETF) (US Top Change Rate by Period (ETF))"""
        return self._client.request(self.RESOURCE_URL, "usa20511", kwargs, cont_yn, next_key)

    def top_period_change_watchlist(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 기간별 등락률상위(관심종목) (US Top Change Rate by Period (Watchlist))"""
        return self._client.request(self.RESOURCE_URL, "usa20512", kwargs, cont_yn, next_key)

    def top_volume_today(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 당일 거래량 상위(주식/업종) (US Top Volume Today (Stock/Sector))"""
        return self._client.request(self.RESOURCE_URL, "usa20530", kwargs, cont_yn, next_key)

    def top_volume_today_etf(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 당일 거래량 상위(ETF) (US Top Volume Today (ETF))"""
        return self._client.request(self.RESOURCE_URL, "usa20531", kwargs, cont_yn, next_key)

    def top_trade_value_today(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 당일 거래대금 상위(주식/업종) (US Top Trading Value Today (Stock/Sector))"""
        return self._client.request(self.RESOURCE_URL, "usa20540", kwargs, cont_yn, next_key)

    def top_trade_value_today_etf(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 당일 거래대금 상위(ETF) (US Top Trading Value Today (ETF))"""
        return self._client.request(self.RESOURCE_URL, "usa20541", kwargs, cont_yn, next_key)

    def top_market_cap(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 시가총액상위(주식/업종) (US Top Market Cap (Stock/Sector))"""
        return self._client.request(self.RESOURCE_URL, "usa20550", kwargs, cont_yn, next_key)

    def top_market_cap_etf(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 시가총액상위(ETF) (US Top Market Cap (ETF))"""
        return self._client.request(self.RESOURCE_URL, "usa20551", kwargs, cont_yn, next_key)

    def kiwoom_top_traded(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """키움 거래 상위 종목(미국주식) (Kiwoom Top Traded (US Stocks))"""
        return self._client.request(self.RESOURCE_URL, "usa20880", kwargs, cont_yn, next_key)

    def kiwoom_top_traded_etf(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """키움 거래 상위 종목(미국 ETF) (Kiwoom Top Traded (US ETF))"""
        return self._client.request(self.RESOURCE_URL, "usa20881", kwargs, cont_yn, next_key)

    def top_change_vs_prev_close(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 전일대비 등락률상위(주식/업종) (US Top Change vs Prev Close (Stock/Sector))"""
        return self._client.request(self.RESOURCE_URL, "usa20910", kwargs, cont_yn, next_key)

    def top_change_vs_prev_close_etf(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 전일대비 등락률상위(ETF) (US Top Change vs Prev Close (ETF))"""
        return self._client.request(self.RESOURCE_URL, "usa20911", kwargs, cont_yn, next_key)

    def top_change_vs_open(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 시가대비 등락률상위(주식/업종) (US Top Change vs Open (Stock/Sector))"""
        return self._client.request(self.RESOURCE_URL, "usa20920", kwargs, cont_yn, next_key)

    def top_change_vs_open_etf(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 시가대비 등락률상위(ETF) (US Top Change vs Open (ETF))"""
        return self._client.request(self.RESOURCE_URL, "usa20921", kwargs, cont_yn, next_key)

    def top_change_vs_open_watchlist(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 시가대비 등락률상위(관심종목) (US Top Change vs Open (Watchlist))"""
        return self._client.request(self.RESOURCE_URL, "usa20922", kwargs, cont_yn, next_key)

    def top_cumulative_change(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 누적 등락률 상위(주식/업종) (US Top Cumulative Change (Stock/Sector))"""
        return self._client.request(self.RESOURCE_URL, "usa20940", kwargs, cont_yn, next_key)

    def top_cumulative_change_etf(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 누적 등락률 상위(ETF) (US Top Cumulative Change (ETF))"""
        return self._client.request(self.RESOURCE_URL, "usa20941", kwargs, cont_yn, next_key)

    def top_prev_day_trading(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 전일 거래상위(주식/업종) (US Top Previous-Day Trading (Stock/Sector))"""
        return self._client.request(self.RESOURCE_URL, "usa20960", kwargs, cont_yn, next_key)

    def top_prev_day_trading_etf(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 전일 거래상위(ETF) (US Top Previous-Day Trading (ETF))"""
        return self._client.request(self.RESOURCE_URL, "usa20961", kwargs, cont_yn, next_key)

    def change_vs_high_low(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 최고최저가대비 상승하락(주식/업종) (US Rise/Fall vs High/Low (Stock/Sector))"""
        return self._client.request(self.RESOURCE_URL, "usa24110", kwargs, cont_yn, next_key)

    def change_vs_high_low_etf(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 최고최저가대비 상승하락(ETF) (US Rise/Fall vs High/Low (ETF))"""
        return self._client.request(self.RESOURCE_URL, "usa24111", kwargs, cont_yn, next_key)

    def rise_fall_on_date(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 특정일자 상승/하락 (주식/업종) (US Rise/Fall on a Date (Stock/Sector))"""
        return self._client.request(self.RESOURCE_URL, "usa24120", kwargs, cont_yn, next_key)

    def rise_fall_on_date_etf(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 특정일자 상승/하락(ETF) (US Rise/Fall on a Date (ETF))"""
        return self._client.request(self.RESOURCE_URL, "usa24121", kwargs, cont_yn, next_key)

    def top_turnover(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 회전율 상위(주식/업종) (US Top Turnover (Stock/Sector))"""
        return self._client.request(self.RESOURCE_URL, "usa24150", kwargs, cont_yn, next_key)

    def top_turnover_etf(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 회전율 상위(ETF) (US Top Turnover (ETF))"""
        return self._client.request(self.RESOURCE_URL, "usa24151", kwargs, cont_yn, next_key)

    def consecutive_rise_fall(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 연속상승/하락 순위(주식/업종) (US Consecutive Rise/Fall (Stock/Sector))"""
        return self._client.request(self.RESOURCE_URL, "usa24160", kwargs, cont_yn, next_key)

    def consecutive_rise_fall_etf(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 연속상승/하락 순위(ETF) (US Consecutive Rise/Fall (ETF))"""
        return self._client.request(self.RESOURCE_URL, "usa24161", kwargs, cont_yn, next_key)

    def consecutive_rise_fall_watchlist(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 연속상승/하락 순위(관심종목) (US Consecutive Rise/Fall (Watchlist))"""
        return self._client.request(self.RESOURCE_URL, "usa24162", kwargs, cont_yn, next_key)

    def top_order_book_remaining(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 호가잔량상위(주식/업종) (US Top Order Book Remaining (Stock/Sector))"""
        return self._client.request(self.RESOURCE_URL, "usa24200", kwargs, cont_yn, next_key)

    def top_order_book_remaining_etf(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 호가잔량상위(ETF) (US Top Order Book Remaining (ETF))"""
        return self._client.request(self.RESOURCE_URL, "usa24201", kwargs, cont_yn, next_key)

    def top_day_session_disparity(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 주간거래 괴리율 상위(주식/업종) (US Top Day-Session Disparity (Stock/Sector))"""
        return self._client.request(self.RESOURCE_URL, "usa24290", kwargs, cont_yn, next_key)

    def top_day_session_disparity_etf(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 주간거래 괴리율 상위(ETF) (US Top Day-Session Disparity (ETF))"""
        return self._client.request(self.RESOURCE_URL, "usa24291", kwargs, cont_yn, next_key)
