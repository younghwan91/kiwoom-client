# 자동 생성 — 고치지 말 것. scripts/build_stubs.py 가 spec/catalog.json 으로 만든다.
# 런타임은 .py 그대로(**kwargs). 스텁은 요청 필드를 IDE·mypy 에 알려 줄 뿐이다.
from typing import Any, Generic

from kiwoom_client.base import ClientProtocol, ResponseT

class USAccount(Generic[ResponseT]):
    """Wraps all US stock Account (미국주식 계좌) endpoints under /api/us/acnt.

    Args:
        client: An authenticated BaseClient (sync) or AsyncBaseClient.
    """

    RESOURCE_URL: str

    def __init__(self, client: ClientProtocol[ResponseT]) -> None: ...

    def daily_account_return(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        to: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 일별계좌수익률현황 (US Daily Account Return)

        api_id ``usa21670`` · 미국주식 일별계좌수익률현황 · ``POST /api/us/acnt``

        Args:
            from: from 일자 (필수) — 예약어라 **{"from": ...} 로 넘긴다
            to: to 일자 (필수)
        """
        ...

    def daily_order_executions(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        ord_dt: str = ...,
        query_tp: str = ...,
        slby_tp: str = ...,
        stex_tp: str = ...,
        stk_cd: str = ...,
        oppo_trde_tp: str = ...,
        fr_ord_no: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 일별 주문체결내역 (US Daily Order Executions)

        api_id ``ust21150`` · 미국주식 일별 주문체결내역 · ``POST /api/us/acnt``

        Args:
            ord_dt: 주문일자
            query_tp: 조회구분 (필수)
            slby_tp: 매도수구분 (필수)
            stex_tp: 거래소구분
            stk_cd: 종목코드
            oppo_trde_tp: 반대매매구분
            fr_ord_no: 시작주문번호
        """
        ...

    def daily_realized_pnl(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        strt_dt: str = ...,
        end_dt: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 일별 실현손익 (US Daily Realized P&L)

        api_id ``ust21660`` · 미국주식 일별 실현손익 · ``POST /api/us/acnt``

        Args:
            strt_dt: 시작일자
            end_dt: 종료일자
        """
        ...

    def daily_realized_pnl_by_stock(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_cd: str = ...,
        cntr_dt: str = ...,
        fc_krw_tp: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 일별 종목별 실현손익 (US Daily Realized P&L by Stock)

        api_id ``ust21640`` · 미국주식 일별 종목별 실현손익 · ``POST /api/us/acnt``

        Args:
            stex_tp: 거래소구분
            stk_cd: 종목코드
            cntr_dt: 체결일자 (필수)
            fc_krw_tp: 외화원화구분 (필수)
        """
        ...

    def daily_stock_return(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        to: str = ...,
        stex_tp: str = ...,
        stk_cd: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 일별종목수익률현황 (US Daily Return by Stock)

        api_id ``usa21730`` · 미국주식 일별종목수익률현황 · ``POST /api/us/acnt``

        Args:
            from: from 일자 (필수) — 예약어라 **{"from": ...} 로 넘긴다
            to: to 일자 (필수)
            stex_tp: 거래소구분
            stk_cd: 종목코드 (필수)
        """
        ...

    def deposit_detail(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 예수금 상세 (US Deposit Detail)

        api_id ``ust21160`` · 미국주식 예수금 상세 · ``POST /api/us/acnt``
        """
        ...

    def deposit_valuation_by_currency(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        cmsn_incl_tp: str = ...,
        exrt_tp: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """통화별 예수금 및 증권 평가금현황 (Deposit and Securities Valuation by Currency)

        api_id ``ust21120`` · 통화별 예수금 및 증권 평가금현황 · ``POST /api/us/acnt``

        Args:
            cmsn_incl_tp: 수수료포함구분
            exrt_tp: 환율구분
        """
        ...

    def deposit_valuation_by_currency_on_date(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        base_dt: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """특정일 통화별 예수금 및 증권 평가금 (Deposit and Valuation by Currency on a Date)

        api_id ``ust21132`` · 특정일 통화별 예수금 및 증권 평가금 · ``POST /api/us/acnt``

        Args:
            base_dt: 기준일자 (필수)
        """
        ...

    def krw_withdrawable_amount(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        **kwargs: Any,
    ) -> ResponseT:
        """원화출금가능 금액 조회(원화대용 포함) (KRW Withdrawable Amount (incl. KRW Collateral))

        api_id ``ust21111`` · 원화출금가능 금액 조회(원화대용 포함) · ``POST /api/us/acnt``
        """
        ...

    def ledger_balance(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_cd: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 원장잔고확인 (US Ledger Balance)

        api_id ``ust21070`` · 미국주식 원장잔고확인 · ``POST /api/us/acnt``

        Args:
            stex_tp: 거래소구분
            stk_cd: 종목코드
        """
        ...

    def ledger_valuation(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        cmsn_incl_tp: str = ...,
        exrt_tp: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """해외증권 원장 평가금액현황 (Overseas Securities Ledger Valuation)

        api_id ``ust21121`` · 해외증권 원장 평가금액현황 · ``POST /api/us/acnt``

        Args:
            cmsn_incl_tp: 수수료포함구분
            exrt_tp: 환율구분
        """
        ...

    def monthly_account_return(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        to: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 월별계좌수익률현황 (US Monthly Account Return)

        api_id ``usa21680`` · 미국주식 월별계좌수익률현황 · ``POST /api/us/acnt``

        Args:
            from: from 년월 (필수) — 예약어라 **{"from": ...} 로 넘긴다
            to: to 년월 (필수)
        """
        ...

    def monthly_realized_pnl(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        strt_dt: str = ...,
        end_dt: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 월별 실현손익 (US Monthly Realized P&L)

        api_id ``ust21661`` · 미국주식 월별 실현손익 · ``POST /api/us/acnt``

        Args:
            strt_dt: 시작일자
            end_dt: 종료일자
        """
        ...

    def monthly_stock_return(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        to: str = ...,
        stex_tp: str = ...,
        stk_cd: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 월별종목수익률현황 (US Monthly Return by Stock)

        api_id ``usa21731`` · 미국주식 월별종목수익률현황 · ``POST /api/us/acnt``

        Args:
            from: from 년월 (필수) — 예약어라 **{"from": ...} 로 넘긴다
            to: to 년월 (필수)
            stex_tp: 거래소구분
            stk_cd: 종목코드 (필수)
        """
        ...

    def orders_by_period(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        strt_dt: str = ...,
        end_dt: str = ...,
        slby_tp: str = ...,
        stex_tp: str = ...,
        stk_cd: str = ...,
        oppo_trde_tp: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 기간별 주문내역 (US Orders by Period)

        api_id ``ust21180`` · 미국주식 기간별 주문내역 · ``POST /api/us/acnt``

        Args:
            strt_dt: 시작주문일자 (필수)
            end_dt: 종료주문일자 (필수)
            slby_tp: 매도수구분
            stex_tp: 거래소구분
            stk_cd: 종목코드
            oppo_trde_tp: 반대매매구분
        """
        ...

    def overseas_deposit(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        **kwargs: Any,
    ) -> ResponseT:
        """해외주식 예수금 (Overseas Stock Deposit)

        api_id ``ust21110`` · 해외주식 예수금 · ``POST /api/us/acnt``
        """
        ...

    def period_return(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        fr_dt: str = ...,
        to_dt: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 기간별 수익률 현황 (US Return by Period)

        api_id ``ust21650`` · 미국주식 기간별 수익률 현황 · ``POST /api/us/acnt``

        Args:
            fr_dt: 조회시작일자
            to_dt: 조회종료일자
        """
        ...

    def realized_pnl(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        strt_dt: str = ...,
        end_dt: str = ...,
        fc_krw_tp: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 실현손익 (US Realized P&L)

        api_id ``ust21530`` · 미국주식 실현손익 · ``POST /api/us/acnt``

        Args:
            strt_dt: 시작일자
            end_dt: 종료일자
            fc_krw_tp: 외화원화구분
        """
        ...

    def today_order_executions(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        slby_tp: str = ...,
        stex_tp: str = ...,
        stk_cd: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 당일 주문체결 확인 (US Today Order Executions)

        api_id ``ust21510`` · 미국주식 당일 주문체결 확인 · ``POST /api/us/acnt``

        Args:
            slby_tp: 매도매수구분
            stex_tp: 거래소구분
            stk_cd: 종목코드
        """
        ...

    def today_realized_pnl(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_cd: str = ...,
        fc_krw_tp: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 당일 실현손익 (US Today Realized P&L)

        api_id ``ust21630`` · 미국주식 당일 실현손익 · ``POST /api/us/acnt``

        Args:
            stex_tp: 거래소구분
            stk_cd: 종목코드
            fc_krw_tp: 외화원화구분 (필수)
        """
        ...

    def today_realized_pnl_by_stock(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        fc_krw_tp: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 당일 종목별 실현손익 (US Today Realized P&L by Stock)

        api_id ``ust21170`` · 미국주식 당일 종목별 실현손익 · ``POST /api/us/acnt``

        Args:
            fc_krw_tp: 외화원화구분 (필수)
        """
        ...

    def today_trades(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        base_dt: str = ...,
        qry_tp: str = ...,
        fc_krw_tp: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 당일매매 (US Today Trades)

        api_id ``ust21610`` · 미국주식 당일매매 · ``POST /api/us/acnt``

        Args:
            base_dt: 기준일자
            qry_tp: 조회구분 (필수)
            fc_krw_tp: 외화원화구분 (필수)
        """
        ...

    def today_trades_summary(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_cd: str = ...,
        fc_krw_tp: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 당일매매정리 (US Today Trades Summary)

        api_id ``ust21620`` · 미국주식 당일매매정리 · ``POST /api/us/acnt``

        Args:
            stex_tp: 거래소구분
            stk_cd: 종목코드
            fc_krw_tp: 외화원화구분 (필수)
        """
        ...

    def transaction_history(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        strt_dt: str = ...,
        end_dt: str = ...,
        tp: str = ...,
        stex_tp: str = ...,
        stk_cd: str = ...,
        krw_repl_skip_yn: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 거래내역 (US Transaction History)

        api_id ``ust21100`` · 미국주식 거래내역 · ``POST /api/us/acnt``

        Args:
            strt_dt: 시작일자
            end_dt: 종료일자
            tp: 구분
            stex_tp: 거래소구분
            stk_cd: 종목코드
            krw_repl_skip_yn: 원화대용입출금제외여부
        """
        ...

    def unfilled_orders(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        ord_dt: str = ...,
        slby_tp: str = ...,
        stex_tp: str = ...,
        stk_cd: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 원장 미체결 (US Ledger Unfilled Orders)

        api_id ``ust21050`` · 미국주식 원장 미체결 · ``POST /api/us/acnt``

        Args:
            ord_dt: 주문일자
            slby_tp: 매도매수구분
            stex_tp: 거래소구분
            stk_cd: 종목코드
        """
        ...

    def valuation_on_date(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        base_dt: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """해외증권 특정일 평가금액 (Overseas Securities Valuation on a Date)

        api_id ``ust21131`` · 해외증권 특정일 평가금액 · ``POST /api/us/acnt``

        Args:
            base_dt: 기준일자 (필수)
        """
        ...

    def yearly_account_return(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        to: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 연도별계좌수익률현황 (US Yearly Account Return)

        api_id ``usa21690`` · 미국주식 연도별계좌수익률현황 · ``POST /api/us/acnt``

        Args:
            from: from 년도 (필수) — 예약어라 **{"from": ...} 로 넘긴다
            to: to 년도 (필수)
        """
        ...

    def yearly_stock_return(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        to: str = ...,
        stex_tp: str = ...,
        stk_cd: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 연도별종목수익률현황 (US Yearly Return by Stock)

        api_id ``usa21732`` · 미국주식 연도별종목수익률현황 · ``POST /api/us/acnt``

        Args:
            from: from 년도 (필수) — 예약어라 **{"from": ...} 로 넘긴다
            to: to 년도 (필수)
            stex_tp: 거래소구분
            stk_cd: 종목코드 (필수)
        """
        ...
