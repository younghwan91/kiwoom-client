"""TR(api_id)별 요청·응답 필드 카탈로그 — 키움 공식 명세에서 만든 사실 정보.

어떤 메서드에 어떤 필드를 넣어야 하는지를 코드에서 바로 찾는다::

    from kiwoom_client import spec

    tr = spec.get("ka10001")
    tr.name                       # '주식기본정보요청'
    tr.required_fields            # ('stk_cd',)
    [f.id for f in tr.request]    # ['stk_cd']
    spec.for_method("order", "buy_order").api_id   # 'kt10000'
    spec.error_code(8005).message  # 'Token이 유효하지 않습니다' (키움 공식 오류코드 표)

데이터 출처·라이선스·다시 만드는 법은 패키지 안 ``SOURCE.md`` 에 있다. 카탈로그는 공식 문서를
대신하지 않는다 — 필드 뜻이 애매하면 https://openapi.kiwoom.com 이 기준이다.
"""

from __future__ import annotations

import json
from collections.abc import Mapping
from dataclasses import dataclass, field
from functools import cache, lru_cache
from importlib import resources
from types import MappingProxyType
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from kiwoom_client.base import KiwoomAPIError

__all__ = [
    "ErrorCode",
    "Field",
    "TRSpec",
    "api_ids",
    "catalog_source",
    "describe",
    "endpoint_index",
    "error_code",
    "error_codes",
    "field_names",
    "for_method",
    "get",
    "label",
    "method_for",
    "resolve",
    "search",
]


@dataclass(frozen=True)
class Field:
    """요청 또는 응답 필드 하나."""

    id: str
    name: str
    type: str
    """``"string"``·``"list"``·``"object"`` 중 하나."""
    required: bool
    length: int | None = None
    desc: str = ""
    """키움 공식 명세의 필드 설명 (Apache-2.0, ``SOURCE.md``). 없으면 빈 문자열."""
    codes: Mapping[str, str] = field(default_factory=lambda: MappingProxyType({}))
    """``desc`` 에서 휴리스틱으로 뽑은 ``코드 → 뜻``. 비어 있으면 코드값이 없거나 못 뽑은 것.
    틀릴 수 있어 검증은 강제하지 않는다 — 원문은 ``desc``."""
    parent: str | None = None
    """``list`` 필드의 자식이면 그 list 필드의 id."""


@dataclass(frozen=True)
class TRSpec:
    """TR(api_id) 하나의 명세."""

    api_id: str
    name: str
    menu: tuple[str, ...]
    method: str
    url: str
    transport: str
    """``"rest"`` 또는 ``"websocket"``."""
    source: str
    """``"official"``(공식 명세 변환) 또는 ``"repo"``(레포에서 확인한 필드만)."""
    request: tuple[Field, ...]
    response: tuple[Field, ...]
    note: str = ""

    @property
    def request_fields(self) -> tuple[Field, ...]:
        """요청 바디 최상위 필드 (list 자식 제외) — 메서드 키워드 인자가 되는 것."""
        return tuple(f for f in self.request if f.parent is None)

    @property
    def required_fields(self) -> tuple[str, ...]:
        """필수(``required``) 최상위 요청 필드 id."""
        return tuple(f.id for f in self.request_fields if f.required)

    def request_field(self, field_id: str) -> Field | None:
        """최상위 요청 필드 하나를 id 로 찾는다.

        Args:
            field_id: 찾을 필드 id (예: ``"stk_cd"``).

        Returns:
            :attr:`request_fields` 중 id 가 같은 첫 필드. list 자식이거나 없으면 ``None``.
        """
        return next((f for f in self.request_fields if f.id == field_id), None)


@dataclass(frozen=True)
class ErrorCode:
    """키움 공식 오류코드 하나 (``return_msg`` 안의 ``[8005:...]``).

    ``code``·``message`` 는 공식 명세의 오류코드 표 그대로다 (Apache-2.0, ``SOURCE.md``).
    ``message`` 의 ``{?}`` 는 키움이 실제 응답에서 채우는 자리다.
    """

    code: int
    message: str

    @property
    def exception(self) -> type[KiwoomAPIError]:
        """이 코드로 ``request()`` 가 내는 예외 클래스 (하위 클래스가 없으면 ``KiwoomAPIError``).

        ``return_code`` 와 무관하게 코드만으로 정해지는 경우다
        (:func:`kiwoom_client.errors.api_error_class`).
        """
        from kiwoom_client.base import api_error_class

        return api_error_class(None, f"[{self.code}:{self.message}]")

    @property
    def hint(self) -> str | None:
        """라이브러리가 예외에 붙이는 다음 할 일 한 줄 (``KiwoomAPIError.hint``), 없으면 ``None``.

        서버를 모를 때의 문구다 — 실제 예외의 힌트는 연결한 서버 이름을 넣기도 한다.
        """
        from kiwoom_client._errors import error_hint

        return error_hint(self.code)


def _field(raw: Mapping[str, Any]) -> Field:
    """카탈로그 JSON 의 필드 항목 하나를 :class:`Field` 로 만든다.

    Args:
        raw: ``id`` 는 필수, 나머지 키는 없으면 기본값 (``type`` 은 ``"string"``).

    Returns:
        만든 필드. ``codes`` 는 읽기 전용 매핑으로 감싼다.

    Raises:
        KeyError: ``id`` 가 없을 때.
    """
    return Field(
        id=raw["id"],
        name=raw.get("name", ""),
        type=raw.get("type", "string"),
        required=bool(raw.get("required", False)),
        length=raw.get("length"),
        desc=raw.get("desc", ""),
        codes=MappingProxyType(dict(raw.get("codes", {}))),
        parent=raw.get("parent"),
    )


def _tr(raw: Mapping[str, Any]) -> TRSpec:
    """카탈로그 JSON 의 TR 항목 하나를 :class:`TRSpec` 으로 만든다.

    Args:
        raw: ``api_id`` 는 필수, 나머지 키는 없으면 기본값 (``method`` 는 ``"POST"``,
            ``transport`` 는 ``"rest"``, ``source`` 는 ``"official"``).

    Returns:
        요청·응답 필드까지 :func:`_field` 로 바꾼 명세.

    Raises:
        KeyError: ``api_id`` 나 필드의 ``id`` 가 없을 때.
    """
    return TRSpec(
        api_id=raw["api_id"],
        name=raw.get("name", ""),
        menu=tuple(raw.get("menu", ())),
        method=raw.get("method", "POST"),
        url=raw.get("url", ""),
        transport=raw.get("transport", "rest"),
        source=raw.get("source", "official"),
        request=tuple(_field(f) for f in raw.get("request", ())),
        response=tuple(_field(f) for f in raw.get("response", ())),
        note=raw.get("note", ""),
    )


@lru_cache(maxsize=1)
def _raw_catalog() -> dict[str, Any]:
    """패키지에 든 ``catalog.json`` 을 읽는다 (한 번만 읽고 캐시).

    Returns:
        ``"trs"``·``"source"`` 키를 가진 JSON 객체 그대로.
    """
    text = resources.files(__name__).joinpath("catalog.json").read_text(encoding="utf-8")
    data: dict[str, Any] = json.loads(text)
    return data


@lru_cache(maxsize=1)
def _specs() -> Mapping[str, TRSpec]:
    """api_id → :class:`TRSpec` 읽기 전용 매핑 (한 번만 만들고 캐시).

    Returns:
        카탈로그 ``"trs"`` 의 모든 TR.
    """
    return MappingProxyType({k: _tr(v) for k, v in _raw_catalog()["trs"].items()})


def get(api_id: str) -> TRSpec:
    """api_id 로 TR 명세를 얻는다. 없으면 ``KeyError``."""
    try:
        return _specs()[api_id]
    except KeyError:
        raise KeyError(f"카탈로그에 없는 api_id: {api_id!r}") from None


def api_ids() -> list[str]:
    """카탈로그의 모든 api_id (정렬)."""
    return sorted(_specs())


def search(query: str) -> list[TRSpec]:
    """api_id·TR 이름·메뉴에 ``query`` 가 들어간 TR (대소문자 무시)."""
    q = query.strip().lower()
    return [
        tr
        for tr in _specs().values()
        if q in tr.api_id.lower() or q in tr.name.lower() or any(q in m.lower() for m in tr.menu)
    ]


@lru_cache(maxsize=1)
def _error_codes() -> Mapping[int, ErrorCode]:
    """패키지에 든 ``error_codes.json`` → 코드 → :class:`ErrorCode` (한 번만 읽고 캐시).

    카탈로그(1 MB 넘음)와 따로 둬서 예외를 만들 때 작은 파일만 읽는다.
    """
    text = resources.files(__name__).joinpath("error_codes.json").read_text(encoding="utf-8")
    rows = json.loads(text)["error_codes"]
    return MappingProxyType({int(r["code"]): ErrorCode(int(r["code"]), r["message"]) for r in rows})


def error_code(code: int | str) -> ErrorCode:
    """키움 오류코드(``8005`` 또는 ``"8005"``)의 공식 메시지. 표에 없으면 ``KeyError``.

    ::

        spec.error_code(8030).message    # '투자구분(실전/모의)이 달라서 Appkey를 ...'
        spec.error_code(8030).exception  # KiwoomServerMismatchError
        spec.error_code(8030).hint       # 'is_mock 을 키 종류에 맞추세요' 류의 한 줄

    예외에서는 ``exc.error_code`` 로 코드를, ``exc.official_message`` 로 이 메시지를 바로 얻는다.
    """
    try:
        return _error_codes()[int(code)]
    except (KeyError, ValueError):
        raise KeyError(f"키움 공식 오류코드 표에 없는 코드: {code!r}") from None


def error_codes() -> list[ErrorCode]:
    """키움 공식 오류코드 표 전체 (코드 순)."""
    return list(_error_codes().values())


def _official_message(code: int | None) -> str | None:
    """:func:`error_code` 의 메시지, 코드가 ``None`` 이거나 표에 없으면 ``None`` (예외 생성용)."""
    if code is None:
        return None
    found = _error_codes().get(code)
    return found.message if found else None


def catalog_source() -> dict[str, Any]:
    """카탈로그를 만든 원천 (저장소·경로·고정 커밋)."""
    return dict(_raw_catalog()["source"])


class _Recorder:
    """메서드를 불러 보고 어떤 (url, api_id) 로 나가는지만 적는 가짜 클라이언트."""

    def __init__(self) -> None:
        """빈 기록으로 시작한다. ``calls`` 에 ``(url, api_id)`` 가 순서대로 쌓인다."""
        self.calls: list[tuple[str, str]] = []

    def request(self, resource_url: str, api_id: str, *args: Any, **kwargs: Any) -> None:
        """요청을 보내지 않고 ``(resource_url, api_id)`` 만 ``calls`` 에 더한다.

        Args:
            resource_url: 엔드포인트 경로.
            api_id: TR 코드.
            *args: 무시한다.
            **kwargs: 무시한다 (바디·연속조회 키 등).
        """
        self.calls.append((resource_url, api_id))


@lru_cache(maxsize=1)
def endpoint_index() -> Mapping[tuple[str, str], str]:
    """``(모듈 경로, 메서드 이름) → api_id`` — REST 모듈 메서드 전부.

    모듈 경로는 국내면 ``"chart"``, 미국주식이면 ``"us.chart"`` (``api.us.chart``) 다.
    소스를 파싱하지 않고 각 메서드를 기록용 가짜 클라이언트로 한 번씩 불러 얻는다
    (네트워크 없음). 조건검색(WebSocket)은 api_id 가 아니라 trnm 이라 뺀다.
    """
    import inspect

    from kiwoom_client._registry import REST_MODULE_PATHS, ModuleRegistry, module_at

    recorder = _Recorder()
    registry: ModuleRegistry[Any] = ModuleRegistry()
    registry._client = recorder
    registry._init_modules()

    index: dict[tuple[str, str], str] = {}
    for module_name in REST_MODULE_PATHS:
        module_obj = module_at(registry, module_name)
        for method_name, method in inspect.getmembers(module_obj, inspect.ismethod):
            if method_name.startswith("_"):
                continue
            recorder.calls.clear()
            method()
            if len(recorder.calls) == 1:
                index[(module_name, method_name)] = recorder.calls[0][1]
    return MappingProxyType(index)


@lru_cache(maxsize=1)
def _module_classes() -> Mapping[type, str]:
    """엔드포인트 모듈 클래스 → 모듈 경로 (``Account`` → ``"account"``,
    ``USAccount`` → ``"us.account"``).

    :class:`_Recorder` 를 끼운 레지스트리로 모듈을 한 번씩 만들어 얻는다 (한 번만, 캐시).

    Returns:
        ``REST_MODULE_PATHS`` 의 모든 모듈 (조건검색·미국주식 포함) 에 대한 읽기 전용 매핑.
    """
    from kiwoom_client._registry import REST_MODULE_PATHS, ModuleRegistry, module_at

    registry: ModuleRegistry[Any] = ModuleRegistry()
    registry._client = _Recorder()
    registry._init_modules()
    return MappingProxyType({type(module_at(registry, m)): m for m in REST_MODULE_PATHS})


def for_method(module_name: str, method_name: str) -> TRSpec:
    """``api.<module_name>.<method_name>`` 이 부르는 TR 의 명세 (미국주식은 ``"us.chart"`` 처럼)."""
    try:
        api_id = endpoint_index()[(module_name, method_name)]
    except KeyError:
        raise KeyError(f"REST 엔드포인트 메서드가 아니다: {module_name}.{method_name}") from None
    return get(api_id)


def method_for(api_id: str) -> tuple[str, str] | None:
    """api_id 를 부르는 ``(모듈 이름, 메서드 이름)`` — 감싼 메서드가 없으면 ``None``."""
    for key, value in endpoint_index().items():
        if value == api_id:
            return key
    return None


def resolve(target: Any) -> TRSpec:
    """api_id(``"ka10001"``), ``"stock_info.basic_stock_info"``(미국주식은
    ``"us.chart.daily_chart"``), 또는 바운드 메서드 (``api.stock_info.basic_stock_info``)
    → TR 명세."""
    if isinstance(target, str):
        if "." in target:
            module, _, method = target.removeprefix("api.").rpartition(".")
            return for_method(module, method.removesuffix("()"))
        return get(target)
    name = getattr(target, "__name__", None)
    owner = getattr(target, "__self__", None)
    owner_module = _module_classes().get(type(owner)) if owner is not None else None
    if name and owner_module:
        return for_method(owner_module, name)
    raise KeyError(f"api_id·'모듈.메서드'·엔드포인트 메서드 중 하나여야 한다: {target!r}")


def _call_args(field_ids: Any, placeholder: str) -> str:
    """호출 예의 인자 문자열 — ``stk_cd="..."``. 파이썬 예약어 필드(미국주식 계좌 수익률 TR 의
    ``from``)는 끝에 밑줄을 붙인 ``from_="..."`` 로 쓴다 — 메서드가 ``from`` 으로 바꿔 보낸다."""
    from kiwoom_client._keyword_fields import arg_name

    return ", ".join(f"{arg_name(fid)}={placeholder}" for fid in field_ids)


def describe(target: Any) -> str:
    """TR 하나의 사람이 읽을 도움말 — 호출 예, 요청 필드(필수·코드값), 응답 필드.

    ``target`` 은 :func:`resolve` 가 받는 것 무엇이든. ``print(spec.describe("ka10001"))``.
    """
    tr = resolve(target)
    where = method_for(tr.api_id)
    lines = [f"{tr.api_id} {tr.name} — {tr.method} {tr.url}"]
    if where is not None:
        args = _call_args(tr.required_fields, '"..."')
        lines.append(f"  api.{where[0]}.{where[1]}({args})")
    if tr.source != "official":
        lines.append(f"  (출처 {tr.source}: {tr.note})")
    lines += ["", "요청 필드:"]
    if not tr.request_fields:
        lines.append("  (없음)")
    for f in tr.request_fields:
        mark = "*" if f.required else " "
        lines.append(f" {mark}{f.id:<16} {f.name}")
        if f.codes:
            codes = ", ".join(f"{k}={v}" for k, v in f.codes.items())
            lines.append(f"  {'':<16} 코드: {codes}")
        elif f.desc:
            lines.append(f"  {'':<16} {' '.join(f.desc.split())}")
    lines += ["  (* 필수)", "", "응답 필드:"]
    if not tr.response:
        lines.append("  (미확인)")
    for f in tr.response:
        label = f"{f.parent}[].{f.id}" if f.parent else f.id
        suffix = " (list)" if f.type == "list" else ""
        lines.append(f"  {label:<24} {f.name}{suffix}")
    return "\n".join(lines)


def field_names(api_id: str) -> dict[str, str]:
    """응답 필드 id → 한글명. 실시간 타입(``"0B"``)이면 FID(``"10"``) → ``"현재가"``.

    list 안팎을 가리지 않고 모두 담는다 (같은 id 가 여러 번 나오면 처음 것).
    DataFrame 열 이름을 바꿀 때 ``df.rename(columns=spec.field_names("ka10081"))``.
    """
    return dict(_field_names(api_id))


@cache
def _field_names(api_id: str) -> dict[str, str]:
    """:func:`field_names` 의 표를 TR 마다 한 번만 만든다 (공유하는 표라 고치지 않는다).

    실시간 콜백은 체결·호가 한 건마다 :func:`label` 을 부르므로, 건마다 응답 필드를
    처음부터 다시 훑지 않게 한다.
    """
    names: dict[str, str] = {}
    for f in get(api_id).response:
        if f.name:
            names.setdefault(f.id, f.name)
    return names


def label(api_id: str, record: Mapping[str, Any]) -> dict[str, Any]:
    """``record`` 의 키를 한글 필드명으로 바꾼 새 dict. 모르는 키는 그대로 둔다.

    실시간 콜백의 ``values`` 처럼 키가 FID 인 dict 에 쓴다::

        ws.on("0B", lambda d: print(spec.label("0B", d["values"])))
        # {'체결시간': '165208', '현재가': '-20800', ...}

    한글명이 겹치면 뒤에 오는 키를 ``"한글명(id)"`` 로 남겨 값을 잃지 않는다.
    """
    names = _field_names(api_id)
    out: dict[str, Any] = {}
    for key, value in record.items():
        new = names.get(key, key)
        if new in out:
            new = f"{new}({key})"
        out[new] = value
    return out
