# 자동 생성 — 고치지 말 것. scripts/build_stubs.py 가 spec/catalog.json 으로 만든다.
# 런타임은 .py 그대로(**kwargs). 스텁은 요청 필드를 IDE·mypy 에 알려 줄 뿐이다.
from collections.abc import Awaitable
from typing import Any, Generic

from kiwoom_client.base import ClientProtocol, ResponseT
from kiwoom_client.spec.responses import (
    USEstimatedExchangeAmountResponse,
    USExchangeRateResponse,
    USRequestExchangeResponse,
)

class USCurrencyExchange(Generic[ResponseT]):
    """Wraps all US stock Currency exchange (미국주식 환전) endpoints under /api/us/exchange.

    .. warning::
        ``request_exchange``(ust31302 환전 신청)는 실계좌에서 실제로 환전합니다.

    Args:
        client: An authenticated BaseClient (sync) or AsyncBaseClient.
    """

    RESOURCE_URL: str

    def __init__(self, client: ClientProtocol[ResponseT]) -> None: ...

    def estimated_exchange_amount(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        exch_tp: str = ...,
        fc_exmn_amt: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """환전 예상 금액 조회 (Estimated Exchange Amount)

        api_id ``ust31300`` · 환전 예상 금액 조회 · ``POST /api/us/exchange``

        Args:
            exch_tp: 환전구분 (필수) — 1:원화(KRW)->달러(USD), 2:달러(USD)->원화(KRW)
            fc_exmn_amt: 매도통화기준 환전금액 — (EXCH_TP = 1 인 경우, 매도통화는 KRW 이며, 입력한
                금액의 원화를 달러로 환전합니다) (EXCH_TP = 2 인 경우, 매도통화: USD이며, 입력한
                금액의 달러를 원화로 환전합니다.)
        """
        ...

    def exchange_rate(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        exch_tp: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """환율 조회 (Exchange Rate)

        api_id ``ust31301`` · 환율 조회 · ``POST /api/us/exchange``

        Args:
            exch_tp: 환전구분 (필수) — 1:원화(KRW)->달러(USD), 2:달러(USD)->원화(KRW)
        """
        ...

    def request_exchange(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        exch_tp: str = ...,
        fc_exmn_amt: str = ...,
        **kwargs: Any,
    ) -> ResponseT:
        """환전 신청 (Currency Exchange Request)

        api_id ``ust31302`` · 환전 신청 · ``POST /api/us/exchange``

        Args:
            exch_tp: 환전구분 (필수) — 1:원화(KRW)->달러(USD), 2:달러(USD)->원화(KRW)
            fc_exmn_amt: 매도통화기준 환전금액 (필수) — 매도통화기준 환전금액 (EXCH_TP = 1 인 경우,
                매도통화는 KRW 이며, 입력한 금액의 원화를 달러로 환전합니다) (EXCH_TP = 2 인 경우,
                매도통화: USD이며, 입력한 금액의 달러를 원화로 환전합니다.)
        """
        ...

class _TypedUSCurrencyExchange(USCurrencyExchange[dict[str, Any]]):
    """타입 검사 전용 — ``kiwoom_client.typed`` 의 메서드가 응답 TypedDict 를 돌려준다."""

    def estimated_exchange_amount(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        exch_tp: str = ...,
        fc_exmn_amt: str = ...,
        **kwargs: Any,
    ) -> USEstimatedExchangeAmountResponse: ...

    def exchange_rate(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        exch_tp: str = ...,
        **kwargs: Any,
    ) -> USExchangeRateResponse: ...

    def request_exchange(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        exch_tp: str = ...,
        fc_exmn_amt: str = ...,
        **kwargs: Any,
    ) -> USRequestExchangeResponse: ...

class _AsyncTypedUSCurrencyExchange(USCurrencyExchange[Awaitable[dict[str, Any]]]):
    """타입 검사 전용 — ``kiwoom_client.typed`` 의 메서드가 응답 TypedDict 를 돌려준다."""

    def estimated_exchange_amount(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        exch_tp: str = ...,
        fc_exmn_amt: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USEstimatedExchangeAmountResponse]: ...

    def exchange_rate(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        exch_tp: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USExchangeRateResponse]: ...

    def request_exchange(
        self,
        cont_yn: str = "N",
        next_key: str = "",
        *,
        exch_tp: str = ...,
        fc_exmn_amt: str = ...,
        **kwargs: Any,
    ) -> Awaitable[USRequestExchangeResponse]: ...
