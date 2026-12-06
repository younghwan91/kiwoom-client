"""Root of the library's exception hierarchy (no imports beyond the stdlib-only
:mod:`kiwoom_client.config`, so anyone can use it).

The public view of the whole hierarchy is :mod:`kiwoom_client.errors`.
"""

from __future__ import annotations

import re

from kiwoom_client.config import SERVERS

__all__ = ["KiwoomError", "describe_server", "error_hint", "parse_error_code"]


class KiwoomError(Exception):
    """Base class of every error kiwoom-client raises on purpose.

    ``except KiwoomError`` catches API errors, token errors and WebSocket
    errors alike. Subclassing it changes nothing for code that already
    catches ``KiwoomAPIError``, ``KiwoomAuthError`` or ``Exception``.
    """


# Kiwoom puts its 4-digit error code inside return_msg, e.g.
#   "인증에 실패했습니다[8005:Token이 유효하지 않습니다]"
_ERROR_CODE = re.compile(r"\[\s*(\d{4})\s*:")


def parse_error_code(message: object) -> int | None:
    """Pull Kiwoom's 4-digit error code (``[8005:...]``) out of a message."""
    if not isinstance(message, str):
        return None
    match = _ERROR_CODE.search(message)
    return int(match.group(1)) if match else None


_PROD_HOST = SERVERS.prod_host
_MOCK_HOST = SERVERS.mock_host


def describe_server(base_url: str | None) -> str | None:
    """Human description of the server a client talks to, or None if unknown.

    Args:
        base_url: The client's REST base URL, or None.

    Returns:
        A Korean label for the mock or production server, the URL itself for
        any other host, or None when ``base_url`` is empty or None.
    """
    if not base_url:
        return None
    if _MOCK_HOST in base_url:
        return f"모의투자 서버({_MOCK_HOST}, is_mock=True)"
    if _PROD_HOST in base_url:
        return f"실전투자 서버({_PROD_HOST}, is_mock=False)"
    return base_url


def _mismatch_hint(base_url: str | None) -> str:
    """Advice for a mock/production key mismatch (8030/8031).

    Args:
        base_url: The client's REST base URL, or None if unknown.

    Returns:
        A Korean hint naming the server in use and the ``is_mock`` value that
        would match the other kind of key.
    """
    server = describe_server(base_url)
    if server is None:
        return "모의투자 키와 실전투자 키는 서로 다릅니다 — is_mock 을 키 종류에 맞추세요."
    if _MOCK_HOST in server:
        other = "실전투자 키라면 is_mock=False"
    elif _PROD_HOST in server:
        other = "모의투자 키라면 is_mock=True"
    else:
        other = "키 종류에 맞는 서버를 쓰세요"
    return f"지금 {server}에 연결돼 있습니다. {other} (KIWOOM_IS_MOCK) 로 바꾸세요."


def error_hint(
    error_code: int | None,
    return_code: object = None,
    base_url: str | None = None,
) -> str | None:
    """A one-line next step for a Kiwoom error, or None when there is nothing to add.

    Hints only add advice — they never change which exception is raised.

    Args:
        error_code: The 4-digit code from ``return_msg``, or None.
        return_code: The response's ``return_code`` (``3`` = token rejected,
            ``5`` = rate limit), used when no 4-digit code matches.
        base_url: The client's REST base URL, used to name the server.

    Returns:
        A Korean hint, or None when the code has no known advice.
    """
    if error_code in (8030, 8031):
        return _mismatch_hint(base_url)
    if error_code in (8001, 8002):
        server = describe_server(base_url)
        where = f" 지금 {server}에 연결돼 있습니다." if server else ""
        return (
            "앱키·시크릿키가 맞는지, 키 종류(모의/실전)와 is_mock 이 짝인지 확인하세요." + where
        )
    if error_code == 8010:
        return (
            "토큰을 발급받은 IP 와 요청한 IP 가 다릅니다 — "
            "프록시·NAT·여러 서버 공유 여부를 확인하세요."
        )
    if error_code in (8040, 8050):
        return (
            "단말기 인증에 실패했습니다 — 키움 REST API 포털에 등록한 IP 에서 호출하는지, "
            "집 인터넷 IP 가 바뀌지 않았는지 확인하세요."
        )
    if error_code == 8104:
        return (
            "모의투자 서버에서 지원하지 않는 API 입니다 — "
            "실전투자 서버에서만 호출할 수 있습니다."
        )
    if error_code in (1700, 1701, 1702) or return_code == 5:
        return (
            "호출 한도를 넘었습니다 — rate_limit 을 낮추거나, 같은 앱키로 여러 프로세스가 "
            "같은 TR 을 동시에 부르지 않는지 확인하세요."
        )
    if error_code in (1901, 1902, 1903):
        return (
            "종목코드를 확인하세요. NXT/SOR 은 005930_NX / 005930_AL 형식입니다 "
            "(kiwoom_client.codes.exchange_stock_code)."
        )
    if error_code in (8005, 8003, 8103) or return_code == 3:
        return (
            "토큰이 거부됐습니다(자동 재발급 후에도 실패). is_mock 과 키 종류가 짝인지, "
            "다른 곳에서 토큰을 폐기하지 않았는지 확인하세요."
        )
    return _CODE_HINTS.get(error_code) if error_code is not None else None


#: Fixed hints for codes that need no server name. Every code in Kiwoom's
#: official table (``kiwoom_client.spec.error_codes()``) has a hint here, in
#: ``error_hint`` above, or a dedicated exception class — a test checks it.
_CODE_HINTS: dict[int, str] = {
    **dict.fromkeys(
        (1501, 1504, 1505),
        "api-id 헤더가 비었거나 URL 과 짝이 맞지 않습니다 — 엔드포인트 메서드 대신 request() 를 "
        "직접 부른다면 kiwoom_client.spec.get(api_id).url 로 짝을 확인하세요.",
    ),
    **dict.fromkeys(
        (1511, 1517),
        "필수 필드가 비었거나 값 형식이 틀렸습니다 — kiwoom_client.spec.describe(api_id) 로 "
        "필드를 보거나 validate_params=\"error\" 로 보내기 전에 검사하세요.",
    ),
    **dict.fromkeys(
        (1512, 1513, 1514, 1515, 1516),
        "authorization 헤더가 없거나 형식이 틀렸습니다 — 직접 만든 토큰 제공자라면 "
        "get_valid_token() 이 'Bearer ' 를 뺀 빈칸 없는 토큰 문자열을 돌려주는지 확인하세요.",
    ),
    1687: (
        "재귀 호출로 판단돼 막혔습니다 — 같은 TR 을 콜백이나 연속조회 루프 안에서 "
        "곧바로 다시 부르지 않는지 확인하세요."
    ),
    1999: (
        "키움 서버 쪽 예기치 못한 오류입니다 — 잠시 뒤 다시 시도하고, 계속되면 "
        "return_msg 의 실패사유를 붙여 키움 고객센터에 문의하세요."
    ),
    **dict.fromkeys(
        (8006, 8009),
        "토큰 발급에 실패했습니다 — 앱키·시크릿키와 키 종류(모의/실전)·is_mock 짝, "
        "포털의 키 사용 기간을 확인하세요.",
    ),
    **dict.fromkeys(
        (8011, 8012),
        "토큰 요청의 grant_type 이 없거나 틀렸습니다 — 라이브러리는 client_credentials 를 "
        "채웁니다. /oauth2/token 을 직접 부른다면 grant_type=client_credentials 를 넣으세요.",
    ),
    8015: (
        "토큰 폐기에 실패했습니다 — 이미 만료·폐기된 토큰일 수 있습니다. "
        "같은 앱키를 쓰는 다른 프로세스가 있다면 폐기하지 마세요."
    ),
    8016: (
        "폐기 요청에 토큰이 비어 있습니다 — 아직 토큰을 받기 전에 logout() 을 불렀거나, "
        "/oauth2/revoke 를 직접 부르면서 token 을 넣지 않았는지 확인하세요."
    ),
    8020: (
        "앱키나 시크릿키가 비어 있습니다 — KIWOOM_APP_KEY·KIWOOM_APP_SECRET 이 "
        "설정됐는지(빈 문자열·따옴표 포함 여부) 확인하세요."
    ),
    8200: "법인 계좌에는 제공되지 않는 API 입니다 — 개인 계좌 키로만 부를 수 있습니다.",
}
