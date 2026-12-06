"""요청 바디를 TR 카탈로그와 대조한다 — 모르는 필드, 빠진 필수 필드.

기본은 꺼져 있다. ``KiwoomAPI(..., validate_params="warn")`` 이면 경고만,
``validate_params="error"``(또는 ``True``)면 요청을 보내기 전에 :class:`KiwoomParamError` 를 낸다.
값의 타입·코드값은 보지 않는다 — 카탈로그는 코드값을 싣지 않고, 강제하면 유효한 값을 막을 수 있다.
"""

from __future__ import annotations

import difflib
import warnings
from collections.abc import Mapping
from dataclasses import dataclass
from typing import Any, Generic, Literal

from kiwoom_client._errors import KiwoomError
from kiwoom_client.base import ClientProtocol, ResponseT
from kiwoom_client.config import HTTP

ValidateMode = Literal["warn", "error"]

__all__ = [
    "KiwoomParamError",
    "KiwoomParamWarning",
    "ParamProblem",
    "ValidatingClient",
    "check_params",
    "resolve_mode",
]


class KiwoomParamError(KiwoomError, ValueError):
    """``validate_params="error"`` 에서 요청 바디가 카탈로그와 다를 때. 요청은 나가지 않았다."""

    def __init__(self, api_id: str, problems: list[ParamProblem]) -> None:
        """문제 목록을 담고, 문제마다 한 줄씩 메시지를 만든다.

        Args:
            api_id: 검사한 TR 코드.
            problems: :func:`check_params` 가 찾은 문제 (비어 있지 않음).
        """
        self.api_id = api_id
        self.problems = problems
        lines = "\n".join(f"  - {p}" for p in problems)
        super().__init__(f"{api_id} 요청 필드 문제 {len(problems)}개:\n{lines}")

    def __reduce__(self) -> tuple[Any, ...]:
        """생성자 인자로 되살리는 pickle 지원.

        Returns:
            ``(cls, (api_id, problems), __dict__ 사본)``.
        """
        # 기본 pickle 은 cls(*self.args) 로 되살려 (api_id, problems) 가 빠진다.
        return (type(self), (self.api_id, self.problems), dict(self.__dict__))


class KiwoomParamWarning(UserWarning):
    """``validate_params="warn"`` 에서 요청 바디가 카탈로그와 맞지 않을 때."""


@dataclass(frozen=True)
class ParamProblem:
    """요청 바디 문제 하나.

    Attributes:
        kind: ``"unknown"``(카탈로그에 없는 필드) 또는 ``"missing"``(빠진 필수 필드).
        field: 문제가 된 필드 id.
        hint: ``unknown`` 이면 비슷한 필드 제안, ``missing`` 이면 필드 한글명. 없으면 빈 문자열.
    """

    kind: Literal["unknown", "missing"]
    field: str
    hint: str = ""

    def __str__(self) -> str:
        """사람이 읽을 한 줄 설명 — ``hint`` 가 있으면 괄호로 덧붙인다."""
        if self.kind == "missing":
            text = f"필수 필드 {self.field!r} 가 없다"
        else:
            text = f"카탈로그에 없는 필드 {self.field!r}"
        return f"{text} ({self.hint})" if self.hint else text


def check_params(api_id: str, body: Mapping[str, Any] | None) -> list[ParamProblem]:
    """``body`` 를 ``api_id`` 의 카탈로그 요청 필드와 대조한 문제 목록 (없으면 빈 목록).

    카탈로그에 없는 api_id 는 검사하지 않는다. 출처가 ``repo``(필드 목록이 불완전할 수 있다)인
    TR 은 빠진 필수 필드만 본다.

    Args:
        api_id: TR 코드.
        body: 보낼 요청 바디. ``None`` 은 빈 바디로 본다.

    Returns:
        모르는 필드 문제(바디 순서, 비슷한 이름 제안 포함) 뒤에 빠진 필수 필드 문제.
    """
    from kiwoom_client import spec

    try:
        tr = spec.get(api_id)
    except KeyError:
        return []
    body = body or {}
    known = {f.id: f for f in tr.request_fields}
    problems: list[ParamProblem] = []
    if tr.source == "official":
        for key in body:
            if key in known:
                continue
            close = difflib.get_close_matches(key, list(known), n=1, cutoff=0.6)
            hint = f"혹시 {close[0]!r}?" if close else ""
            problems.append(ParamProblem("unknown", key, hint))
    for field_id in tr.required_fields:
        if field_id not in body:
            problems.append(ParamProblem("missing", field_id, known[field_id].name))
    return problems


def resolve_mode(validate_params: bool | str) -> ValidateMode | None:
    """생성자 인자 → 검증 모드. ``False`` 면 ``None`` (검증 안 함).

    Args:
        validate_params: ``False``·``None``·``True``·``"warn"``·``"error"``.

    Returns:
        ``True``·``"error"`` 는 ``"error"``, ``"warn"`` 은 ``"warn"``, ``False``·``None`` 은
        ``None``.

    Raises:
        ValueError: 그 밖의 값일 때.
    """
    if validate_params is False or validate_params is None:
        return None
    if validate_params is True or validate_params == "error":
        return "error"
    if validate_params == "warn":
        return "warn"
    raise ValueError(f"validate_params 는 False·True·'warn'·'error' 중 하나: {validate_params!r}")


class ValidatingClient(Generic[ResponseT]):
    """엔드포인트 모듈과 실제 클라이언트 사이에서 ``request()``·``request_all()`` 바디만 검사하고 그대로 넘긴다.

    응답·재시도·토큰 처리는 감싼 클라이언트가 전부 한다. 검사를 통과하거나 경고만 낸 요청은
    검증이 없을 때와 똑같이 나간다.
    """

    def __init__(self, inner: ClientProtocol[ResponseT], mode: ValidateMode) -> None:
        """감쌀 클라이언트와 모드를 받는다.

        Args:
            inner: 실제로 요청을 보내는 클라이언트.
            mode: ``"warn"`` 이면 경고만, ``"error"`` 면 예외를 내고 보내지 않는다.
        """
        self._inner = inner
        self._mode = mode

    def request(
        self,
        resource_url: str,
        api_id: str,
        body: dict[str, Any] | None = None,
        cont_yn: str = "N",
        next_key: str = "",
        extra_headers: dict[str, str] | None = None,
    ) -> ResponseT:
        """바디를 :func:`check_params` 로 검사한 뒤 감싼 클라이언트로 그대로 보낸다.

        Args:
            resource_url: 엔드포인트 경로.
            api_id: TR 코드.
            body: 요청 바디.
            cont_yn: 연속조회 여부 (``"N"``/``"Y"``).
            next_key: 연속조회 키.
            extra_headers: 덧붙일 헤더.

        Returns:
            감싼 클라이언트의 ``request()`` 결과 그대로.

        Raises:
            KiwoomParamError: ``"error"`` 모드에서 문제가 있을 때 (요청은 나가지 않는다).

        Warns:
            KiwoomParamWarning: ``"warn"`` 모드에서 문제가 있을 때.
        """
        self._check(api_id, body)
        return self._inner.request(resource_url, api_id, body, cont_yn, next_key, extra_headers)

    def request_all(
        self,
        resource_url: str,
        api_id: str,
        body: dict[str, Any] | None = None,
        data_key: str | None = None,
        max_pages: int = HTTP.max_pages,
        *,
        strict: bool = False,
    ) -> Any:
        """바디를 검사한 뒤 감싼 클라이언트의 ``request_all()`` 로 그대로 넘긴다.

        ``request_all`` 은 모든 쪽에 같은 바디를 보내므로 한 번 검사하면 모든 쪽에 걸린다.
        (예전엔 ``__getattr__`` 이 감싼 클라이언트의 ``request_all`` 을 바로 내줘 검사를 건너뛰었다.)

        Args:
            resource_url: 엔드포인트 경로.
            api_id: TR 코드.
            body: 요청 바디.
            data_key: 쪽마다 이어 붙일 응답 리스트 키.
            max_pages: 가져올 쪽 수 상한.
            strict: ``max_pages`` 에서 잘리면 경고 대신 예외를 낸다.

        Returns:
            감싼 클라이언트의 ``request_all()`` 결과 그대로 (비동기 클라이언트면 awaitable).

        Raises:
            KiwoomParamError: ``"error"`` 모드에서 문제가 있을 때 (요청은 하나도 나가지 않는다).

        Warns:
            KiwoomParamWarning: ``"warn"`` 모드에서 문제가 있을 때.
        """
        self._check(api_id, body)
        inner: Any = self._inner  # ClientProtocol 은 request() 만 약속한다.
        return inner.request_all(resource_url, api_id, body, data_key, max_pages, strict=strict)

    def _check(self, api_id: str, body: dict[str, Any] | None) -> None:
        """:func:`check_params` 결과대로 예외를 내거나 경고한다.

        Args:
            api_id: TR 코드.
            body: 요청 바디.

        Raises:
            KiwoomParamError: ``"error"`` 모드에서 문제가 있을 때.
        """
        problems = check_params(api_id, body)
        if problems:
            if self._mode == "error":
                raise KiwoomParamError(api_id, problems)
            joined = "; ".join(str(p) for p in problems)
            # _check → request/request_all → 모듈 메서드/퍼사드 → 사용자 코드.
            warnings.warn(f"{api_id}: {joined}", KiwoomParamWarning, stacklevel=4)

    def __getattr__(self, name: str) -> Any:
        """``request``·``request_all`` 밖의 속성은 감싼 클라이언트의 것을 그대로 돌려준다.

        Args:
            name: 속성 이름.

        Returns:
            ``getattr(inner, name)``.

        Raises:
            AttributeError: 감싼 클라이언트에도 없을 때.
        """
        return getattr(self._inner, name)
