"""US-stock Condition Search (미국주식 조건검색) WebSocket payloads — ``api.us.condition_search``.

Like the domestic :class:`kiwoom_client.domestic.condition_search.ConditionSearch`,
these calls ride a WebSocket keyed by ``trnm`` — here the US socket
``/api/us/websocket`` (``api.create_websocket(market="us")``). The ``trnm``
names carry a ``G`` prefix: ``GCNSRLST`` (usa20280), ``GCNSRREQ`` (usa20281
with ``search_type="0"``, usa20290 with ``"1"``) and ``GCNSRCLR`` (usa20291),
as in Kiwoom's official examples (``examples/미국주식/조건검색/``).

실서버 미검증 — not yet verified against the live server. Conditions are made
in 영웅문Global; the list call must come before a real-time search.
"""

from __future__ import annotations

from typing import Any


class USConditionSearch:
    """Builds the US-stock Condition Search (미국주식 조건검색) WebSocket payloads.

    Usage:
        ws = api.create_websocket(market="us")
        await ws.connect()
        ws.on_trnm("GCNSRLST", print)
        await ws.send(api.us.condition_search.condition_list())

    Args:
        client: Unused — kept so the module lines up with the REST modules.
    """

    def __init__(self, client: Any = None) -> None:
        self._client = client

    def condition_list(self) -> dict[str, Any]:
        """미국주식 조건검색 목록조회 (US Condition List, usa20280).

        Must be called before any search: the ``seq`` values it returns are
        what the other calls take.
        """
        return {"trnm": "GCNSRLST"}

    def condition_search(
        self,
        seq: str,
        search_type: str = "0",
        cont_yn: str = "N",
        next_key: str = "",
    ) -> dict[str, Any]:
        """미국주식 조건검색 요청 일반 (US Condition Search, usa20281).

        Unlike the domestic call there is no ``stex_tp`` in the request; each
        result row carries its own ``stex_tp`` (거래소구분).

        Args:
            seq: 조건검색식 일련번호, from ``condition_list()``.
            search_type: "0" 조건검색, "1" 조건검색 + 실시간 (usa20290).
            cont_yn: 연속조회 여부.
            next_key: 연속조회 키.
        """
        return {
            "trnm": "GCNSRREQ",
            "seq": seq,
            "search_type": search_type,
            "cont_yn": cont_yn,
            "next_key": next_key,
        }

    def condition_search_realtime(self, seq: str) -> dict[str, Any]:
        """미국주식 조건검색 요청 실시간 (US Condition Search + Realtime, usa20290).

        ``GCNSRREQ`` with ``search_type="1"``; Kiwoom's spec for usa20290 has
        no continuation fields, so none are sent.

        Args:
            seq: 조건검색식 일련번호.
        """
        return {"trnm": "GCNSRREQ", "seq": seq, "search_type": "1"}

    def condition_search_cancel(self, seq: str) -> dict[str, Any]:
        """미국주식 조건검색 실시간 해제 (Cancel US Realtime Condition Search, usa20291).

        Args:
            seq: 조건검색식 일련번호.
        """
        return {"trnm": "GCNSRCLR", "seq": seq}
