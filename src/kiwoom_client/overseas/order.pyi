# 자동 생성 — 고치지 말 것. scripts/build_stubs.py 가 spec/catalog.json 으로 만든다.
# 런타임은 .py 그대로(**kwargs). 스텁은 요청 필드를 IDE·mypy 에 알려 줄 뿐이다.
from typing import Any, Generic

from kiwoom_client.base import ClientProtocol, ResponseT

class USOrder(Generic[ResponseT]):
    """Wraps all US stock Order (미국주식 주문) endpoints under /api/us/ordr.

    .. warning::
        실주문 모듈입니다. ``is_mock=False``(기본값)면 실계좌에 미국주식 주문이 나갑니다.
        MCP 서버는 미국주식 엔드포인트를 도구로 내놓지 않습니다.

    Args:
        client: An authenticated BaseClient (sync) or AsyncBaseClient.
    """

    RESOURCE_URL: str

    def __init__(self, client: ClientProtocol[ResponseT]) -> None: ...

    def buy_order(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_cd: str = ...,
        ord_qty: str = ...,
        ord_uv: str = ...,
        trde_tp: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 매수 주문 (US Stock Buy Order)

        api_id ``ust20000`` · 미국주식 매수 주문 · ``POST /api/us/ordr``

        Args:
            stex_tp: 거래소구분 (필수)
            stk_cd: 종목코드 (필수)
            ord_qty: 주문수량 (필수)
            ord_uv: 주문단가
            trde_tp: 해외매매구분 (필수)
        """
        ...

    def cancel_order(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        orig_ord_no: str = ...,
        stex_tp: str = ...,
        stk_cd: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 취소 주문 (US Stock Cancel Order)

        api_id ``ust20003`` · 미국주식 취소 주문 · ``POST /api/us/ordr``

        Args:
            orig_ord_no: 원주문번호 (필수)
            stex_tp: 거래소구분 (필수)
            stk_cd: 종목코드 (필수)
        """
        ...

    def modify_order(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        orig_ord_no: str = ...,
        stex_tp: str = ...,
        stk_cd: str = ...,
        mdfy_uv: str = ...,
        stop_pric: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 정정 주문 (US Stock Modify Order)

        api_id ``ust20002`` · 미국주식 정정 주문 · ``POST /api/us/ordr``

        Args:
            orig_ord_no: 원주문번호 (필수)
            stex_tp: 거래소구분 (필수)
            stk_cd: 종목코드 (필수)
            mdfy_uv: 정정단가
            stop_pric: STOP가격
        """
        ...

    def orderable_quantity(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stex_tp: str = ...,
        stk_cd: str = ...,
        uv: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 주문가능수량(종목/증거금률별) (US Orderable Quantity (by Stock/Margin Rate))

        api_id ``ust31490`` · 미국주식 주문가능수량(종목/증거금률별) · ``POST /api/us/ordr``

        Args:
            stex_tp: 거래소구분
            stk_cd: 종목코드 (필수)
            uv: 매수가격 (필수)
        """
        ...

    def sell_order(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        stk_cd: str = ...,
        stex_tp: str = ...,
        ord_qty: str = ...,
        ord_uv: str = ...,
        stop_pric: str = ...,
        trde_tp: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """미국주식 매도 주문 (US Stock Sell Order)

        api_id ``ust20001`` · 미국주식 매도 주문 · ``POST /api/us/ordr``

        Args:
            stk_cd: 종목코드 (필수)
            stex_tp: 거래소구분 (필수)
            ord_qty: 주문수량 (필수)
            ord_uv: 주문단가
            stop_pric: STOP가격
            trde_tp: 매매구분 (필수)
        """
        ...
