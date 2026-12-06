"""응답 키까지 타입이 붙는 클라이언트 — :class:`TypedKiwoomAPI` · :class:`AsyncTypedKiwoomAPI`.

런타임 동작은 :class:`~kiwoom_client.KiwoomAPI` · :class:`~kiwoom_client.AsyncKiwoomAPI` 와 똑같다
(빈 하위 클래스, 응답은 평범한 dict). 다른 것은 타입 검사기가 보는 것뿐이다: 스텁(``typed.pyi``)이
엔드포인트 메서드의 반환 타입을 :mod:`kiwoom_client.spec.responses` 의 TypedDict 로 좁혀서, IDE 가
응답 키를 자동완성하고 mypy 가 오타 키를 잡는다.

``KiwoomAPI`` 의 반환 타입은 그대로 ``dict[str, Any]`` 다. TypedDict 는 ``dict[str, Any]`` 를 받는
함수에 넘길 수 없고 카탈로그에 없는 키를 읽으면 mypy 오류라서, 기존 코드가 깨지지 않게 따로 고른다.
"""

from __future__ import annotations

from kiwoom_client import AsyncKiwoomAPI, KiwoomAPI

__all__ = ["AsyncTypedKiwoomAPI", "TypedKiwoomAPI"]


class TypedKiwoomAPI(KiwoomAPI):
    """``KiwoomAPI`` 와 같다 — 엔드포인트 메서드가 응답 TypedDict 를 돌려준다고 알린다(타입만).

    ``api = TypedKiwoomAPI.from_env(is_mock=True)`` 처럼 ``KiwoomAPI`` 와 똑같이 만든다.
    ``api.chart.stock_daily_chart(...)`` 는 ``StockDailyChartResponse`` 이고, 키는 모두 선택이다
    (키움이 빼기도 한다) — ``resp.get("stk_dt_pole_chart_qry", [])`` 로 읽거나 ``in`` 으로 확인한다.
    """


class AsyncTypedKiwoomAPI(AsyncKiwoomAPI):
    """``AsyncKiwoomAPI`` 와 같다 — ``await`` 한 응답이 TypedDict 라고 타입 검사기에 알린다."""
