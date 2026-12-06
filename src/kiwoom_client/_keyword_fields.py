"""파이썬 예약어인 요청 필드를 ``이름_`` 키워드 인자로 받는다.

미국주식 계좌 수익률 TR(usa21670 등)의 요청 필드 ``from`` 은 예약어라 ``from="..."`` 로 쓸 수 없다.
메서드는 ``from_="..."`` 를 받아 보내기 전에 ``from`` 으로 바꾼다 — ``**{"from": ...}`` 도
그대로 된다.
PEP 8 의 끝 밑줄 관례이고, 바꾸는 것은 카탈로그에 그 TR 의 요청 필드로 있는 예약어뿐이다.

``BaseClient.request()`` 는 건드리지 않는다 — 소비자가 기대는 동작이라 바꾸지 않고, 이 번역은
엔드포인트 메서드가 바디를 넘기기 직전에만 한다. 그래서 ``validate_params`` 검사는 번역된
바디(``from``)를 본다.
"""

from __future__ import annotations

import keyword
from typing import Any

__all__ = ["arg_name", "request_fields"]


def arg_name(field_id: str) -> str:
    """요청 필드 id → 파이썬 키워드 인자 이름 (``"from"`` → ``"from_"``, 나머지는 그대로)."""
    return f"{field_id}_" if keyword.iskeyword(field_id) else field_id


def request_fields(api_id: str, fields: dict[str, Any]) -> dict[str, Any]:
    """``from_=`` 처럼 끝 밑줄을 붙인 예약어 인자를 카탈로그 필드 이름(``from``)으로 바꾼다.

    바꿀 인자가 없으면 ``fields`` 를 그대로(같은 객체로) 돌려준다. 키 순서는 유지한다.

    Args:
        api_id: TR 코드. 이 TR 의 카탈로그 요청 필드에 있는 예약어만 바꾼다.
        fields: 메서드가 받은 ``**kwargs``.

    Returns:
        요청 바디로 보낼 dict.

    Raises:
        TypeError: 같은 필드를 두 철자(``from`` 과 ``from_``)로 함께 넘겼을 때.
    """
    aliases = [k for k in fields if k.endswith("_") and keyword.iskeyword(k[:-1])]
    if not aliases:
        return fields
    from kiwoom_client import spec

    try:
        known = {f.id for f in spec.get(api_id).request_fields}
    except KeyError:
        return fields
    renames = {alias: alias[:-1] for alias in aliases if alias[:-1] in known}
    for alias, name in renames.items():
        if name in fields:
            raise TypeError(
                f"{api_id}: 요청 필드 {name!r} 를 {alias!r} 와 {name!r} 로 두 번 넘겼다"
                " — 하나만 쓸 것"
            )
    if not renames:
        return fields
    return {renames.get(k, k): v for k, v in fields.items()}
