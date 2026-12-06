"""US stock Account (미국주식 계좌) endpoints for the Kiwoom REST API.

실서버 미검증 — not yet verified against the live server.
"""

from __future__ import annotations

from typing import Any, Generic

from kiwoom_client._keyword_fields import request_fields
from kiwoom_client.base import ClientProtocol, ResponseT


class USAccount(Generic[ResponseT]):
    """Wraps all US stock Account (미국주식 계좌) endpoints under /api/us/acnt.

    Args:
        client: An authenticated BaseClient (sync) or AsyncBaseClient.
    """

    RESOURCE_URL = "/api/us/acnt"

    def __init__(self, client: ClientProtocol[ResponseT]) -> None:
        self._client = client

    def daily_account_return(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 일별계좌수익률현황 (US Daily Account Return)"""
        return self._client.request(
            self.RESOURCE_URL, "usa21670", request_fields("usa21670", kwargs), cont_yn, next_key
        )

    def monthly_account_return(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 월별계좌수익률현황 (US Monthly Account Return)"""
        return self._client.request(
            self.RESOURCE_URL, "usa21680", request_fields("usa21680", kwargs), cont_yn, next_key
        )

    def yearly_account_return(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 연도별계좌수익률현황 (US Yearly Account Return)"""
        return self._client.request(
            self.RESOURCE_URL, "usa21690", request_fields("usa21690", kwargs), cont_yn, next_key
        )

    def daily_stock_return(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 일별종목수익률현황 (US Daily Return by Stock)"""
        return self._client.request(
            self.RESOURCE_URL, "usa21730", request_fields("usa21730", kwargs), cont_yn, next_key
        )

    def monthly_stock_return(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 월별종목수익률현황 (US Monthly Return by Stock)"""
        return self._client.request(
            self.RESOURCE_URL, "usa21731", request_fields("usa21731", kwargs), cont_yn, next_key
        )

    def yearly_stock_return(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 연도별종목수익률현황 (US Yearly Return by Stock)"""
        return self._client.request(
            self.RESOURCE_URL, "usa21732", request_fields("usa21732", kwargs), cont_yn, next_key
        )

    def unfilled_orders(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 원장 미체결 (US Ledger Unfilled Orders)"""
        return self._client.request(self.RESOURCE_URL, "ust21050", kwargs, cont_yn, next_key)

    def ledger_balance(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 원장잔고확인 (US Ledger Balance)"""
        return self._client.request(self.RESOURCE_URL, "ust21070", kwargs, cont_yn, next_key)

    def transaction_history(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 거래내역 (US Transaction History)"""
        return self._client.request(self.RESOURCE_URL, "ust21100", kwargs, cont_yn, next_key)

    def overseas_deposit(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """해외주식 예수금 (Overseas Stock Deposit)"""
        return self._client.request(self.RESOURCE_URL, "ust21110", kwargs, cont_yn, next_key)

    def krw_withdrawable_amount(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """원화출금가능 금액 조회(원화대용 포함) (KRW Withdrawable Amount (incl. KRW Collateral))"""
        return self._client.request(self.RESOURCE_URL, "ust21111", kwargs, cont_yn, next_key)

    def deposit_valuation_by_currency(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """통화별 예수금 및 증권 평가금현황 (Deposit and Securities Valuation by Currency)"""
        return self._client.request(self.RESOURCE_URL, "ust21120", kwargs, cont_yn, next_key)

    def ledger_valuation(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """해외증권 원장 평가금액현황 (Overseas Securities Ledger Valuation)"""
        return self._client.request(self.RESOURCE_URL, "ust21121", kwargs, cont_yn, next_key)

    def valuation_on_date(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """해외증권 특정일 평가금액 (Overseas Securities Valuation on a Date)"""
        return self._client.request(self.RESOURCE_URL, "ust21131", kwargs, cont_yn, next_key)

    def deposit_valuation_by_currency_on_date(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """특정일 통화별 예수금 및 증권 평가금 (Deposit and Valuation by Currency on a Date)"""
        return self._client.request(self.RESOURCE_URL, "ust21132", kwargs, cont_yn, next_key)

    def daily_order_executions(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 일별 주문체결내역 (US Daily Order Executions)"""
        return self._client.request(self.RESOURCE_URL, "ust21150", kwargs, cont_yn, next_key)

    def deposit_detail(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 예수금 상세 (US Deposit Detail)"""
        return self._client.request(self.RESOURCE_URL, "ust21160", kwargs, cont_yn, next_key)

    def today_realized_pnl_by_stock(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 당일 종목별 실현손익 (US Today Realized P&L by Stock)"""
        return self._client.request(self.RESOURCE_URL, "ust21170", kwargs, cont_yn, next_key)

    def orders_by_period(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 기간별 주문내역 (US Orders by Period)"""
        return self._client.request(self.RESOURCE_URL, "ust21180", kwargs, cont_yn, next_key)

    def today_order_executions(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 당일 주문체결 확인 (US Today Order Executions)"""
        return self._client.request(self.RESOURCE_URL, "ust21510", kwargs, cont_yn, next_key)

    def realized_pnl(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 실현손익 (US Realized P&L)"""
        return self._client.request(self.RESOURCE_URL, "ust21530", kwargs, cont_yn, next_key)

    def today_trades(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 당일매매 (US Today Trades)"""
        return self._client.request(self.RESOURCE_URL, "ust21610", kwargs, cont_yn, next_key)

    def today_trades_summary(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 당일매매정리 (US Today Trades Summary)"""
        return self._client.request(self.RESOURCE_URL, "ust21620", kwargs, cont_yn, next_key)

    def today_realized_pnl(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 당일 실현손익 (US Today Realized P&L)"""
        return self._client.request(self.RESOURCE_URL, "ust21630", kwargs, cont_yn, next_key)

    def daily_realized_pnl_by_stock(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 일별 종목별 실현손익 (US Daily Realized P&L by Stock)"""
        return self._client.request(self.RESOURCE_URL, "ust21640", kwargs, cont_yn, next_key)

    def period_return(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 기간별 수익률 현황 (US Return by Period)"""
        return self._client.request(self.RESOURCE_URL, "ust21650", kwargs, cont_yn, next_key)

    def daily_realized_pnl(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 일별 실현손익 (US Daily Realized P&L)"""
        return self._client.request(self.RESOURCE_URL, "ust21660", kwargs, cont_yn, next_key)

    def monthly_realized_pnl(
        self, cont_yn: str = "N", next_key: str = "", **kwargs: Any
    ) -> ResponseT:
        """미국주식 월별 실현손익 (US Monthly Realized P&L)"""
        return self._client.request(self.RESOURCE_URL, "ust21661", kwargs, cont_yn, next_key)
