"""REST 엔드포인트 모듈의 ``.pyi`` 스텁을 TR 카탈로그로 만든다.

런타임 메서드는 그대로 ``(self, cont_yn="N", next_key="", **kwargs)`` 다. 스텁은 같은 시그니처에
카탈로그의 요청 필드를 키워드 전용 인자로 더해, IDE 자동완성과 mypy 가 필드명을 알게 한다.
``**kwargs: Any`` 는 남겨서 카탈로그에 없는 필드도 지금처럼 넘길 수 있다. 예약어 필드(``from``)는
런타임이 받는 철자 ``from_`` 으로 낸다. 필드는 모두
선택(``= ...``)이다 — 필수 여부는 독스트링과 ``validate_params`` 가 알려 준다.

반환 타입은 ``ResponseT`` 그대로다(``KiwoomAPI`` 는 ``dict[str, Any]``). 각 스텁 끝에는 스텁에만
있는 ``_Typed<클래스>``·``_AsyncTyped<클래스>`` 를 더해 같은 시그니처에 응답 TypedDict
(``spec/responses.py``, ``build_response_types.py``)를 돌려주게 하고, ``typed.pyi`` 가
``TypedKiwoomAPI``·``AsyncTypedKiwoomAPI`` 의 모듈 속성을 그 클래스로 좁힌다.

실행 (레포 루트):

    uv run python scripts/build_stubs.py          # domestic·overseas/*.pyi, typed.pyi 를 쓴다
    uv run python scripts/build_stubs.py --check  # 다르면 1 (tests/test_stubs.py 도 같은 검사)
"""

from __future__ import annotations

import argparse
import inspect
import sys
import textwrap
import unicodedata
from pathlib import Path
from typing import Any

from kiwoom_client import spec
from kiwoom_client._keyword_fields import arg_name
from kiwoom_client._registry import REST_MODULE_PATHS, ModuleRegistry, module_at

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_response_types import type_names

HEADER = (
    "# 자동 생성 — 고치지 말 것. scripts/build_stubs.py 가 spec/catalog.json 으로 만든다.\n"
    "# 런타임은 .py 그대로(**kwargs). 스텁은 요청 필드를 IDE·mypy 에 알려 줄 뿐이다.\n"
)

_RESERVED = {"self", "cont_yn", "next_key", "kwargs"}

_TYPED_DOC = (
    '"""타입 검사 전용 — ``kiwoom_client.typed`` 의 메서드가 응답 TypedDict 를 돌려준다."""'
)


def _width(text: str) -> int:
    # ruff 의 E501 은 표시 폭으로 센다 — 한글(전각)은 2칸.
    return sum(2 if unicodedata.east_asian_width(ch) in "WF" else 1 for ch in text)


def _wrap(text: str, first: str, rest: str, width: int = 100) -> list[str]:
    """한 필드 설명을 표시 폭 ``width`` 안으로 접는다 (스텁도 ruff E501 을 받는다)."""
    lines: list[str] = []
    line = ""
    for word in text.split():
        prefix = rest if lines else first
        joined = f"{line} {word}" if line else word
        if line and _width(prefix + joined) > width:
            lines.append(prefix + line)
            line = word
        else:
            line = joined
    lines.append((rest if lines else first) + line)
    return lines


def _docstring(summary: str, tr: spec.TRSpec, indent: str) -> str:
    lines = [summary, "", f"api_id ``{tr.api_id}`` · {tr.name} · ``{tr.method} {tr.url}``"]
    if tr.source != "official":
        note = _wrap(f"출처: {tr.source} — {tr.note}", indent, indent)
        lines += [ln[len(indent):] for ln in note]
    fields = tr.request_fields
    if fields:
        lines += ["", "Args:"]
        for f in fields:
            mark = " (필수)" if f.required else ""
            name = arg_name(f.id)
            if name != f.id:
                # 예약어 필드(usa21670 등의 ``from``)는 ``from_=`` 로 받아 ``from`` 으로 보낸다.
                mark += f' — 요청 필드 "{f.id}", 예약어라 {name}= 로 넘긴다'
            desc = f" — {' '.join(f.desc.split())}" if f.desc else ""
            # 폭은 독스트링 들여쓰기까지 넣고 재고, 줄에는 Args 아래 들여쓰기만 남긴다.
            wrapped = _wrap(f"{name}: {f.name}{mark}{desc}", indent + "    ", indent + "        ")
            lines += [ln[len(indent):] for ln in wrapped]
    body = "\n".join(lines).replace("\\", "\\\\").replace('"""', '\\"\\"\\"')
    return textwrap.indent(f'"""{body}\n"""', indent)


def _params(tr: spec.TRSpec) -> str:
    params = ["self", 'cont_yn: str = "N"', 'next_key: str = ""']
    names = [arg_name(f.id) for f in tr.request_fields]
    names = [n for n in names if n not in _RESERVED]
    if names:
        params.append("*")
        params += [f"{n}: str = ..." for n in names]
    params.append("**kwargs: Any")
    return "".join(f"        {p},\n" for p in params)


def _method_stub(method_name: str, summary: str, tr: spec.TRSpec) -> str:
    return (
        f"    def {method_name}(\n{_params(tr)}    ) -> ResponseT:\n"
        f"{_docstring(summary, tr, '        ')}\n"
        f"        ...\n"
    )


def _import(module: str, names: list[str]) -> str:
    """ruff(isort) 와 같은 모양의 ``from module import ...`` — 이름은 대소문자 무시 정렬."""
    names = sorted(names, key=str.lower)
    line = f"from {module} import {', '.join(names)}\n"
    if _width(line.rstrip("\n")) <= 100:
        return line
    return f"from {module} import (\n" + "".join(f"    {n},\n" for n in names) + ")\n"


def _typed_class(name: str, base: str, methods: list[tuple[str, spec.TRSpec, str]]) -> str:
    """``TypedKiwoomAPI`` 쪽 모듈 — 같은 시그니처에 반환 타입만 응답 TypedDict 다.

    독스트링은 싣지 않는다(크기). IDE 는 부모 클래스 메서드의 독스트링을 보여 준다.
    """
    parts = [f"class {name}({base}):\n    {_TYPED_DOC}\n"]
    for method_name, tr, returns in methods:
        parts.append(f"\n    def {method_name}(\n{_params(tr)}    ) -> {returns}: ...\n")
    return "".join(parts)


def _module_class(module_name: str) -> tuple[Any, type]:
    registry: ModuleRegistry[Any] = ModuleRegistry()
    registry._client = object()  # type: ignore[assignment]
    registry._init_modules()
    module_obj = module_at(registry, module_name)
    return module_obj, type(module_obj)


def typed_class_names(module_name: str) -> tuple[str, str]:
    """``"chart"`` → ``("_TypedChart", "_AsyncTypedChart")`` — 스텁에만 있는 클래스."""
    cls_name = _module_class(module_name)[1].__name__
    return f"_Typed{cls_name}", f"_AsyncTyped{cls_name}"


def render_module(module_name: str) -> tuple[Path, str]:
    module_obj, cls = _module_class(module_name)
    path = Path(inspect.getfile(cls)).with_suffix(".pyi")

    index = spec.endpoint_index()
    methods: list[tuple[str, str, spec.TRSpec]] = []
    for method_name, method in inspect.getmembers(module_obj, inspect.ismethod):
        if method_name.startswith("_"):
            continue
        tr = spec.get(index[(module_name, method_name)])
        summary = (inspect.getdoc(method) or tr.name).splitlines()[0]
        methods.append((method_name, summary, tr))

    response_names = [type_names(module_name, m)[0] for m, _, _ in methods]
    parts = [
        HEADER,
        "from collections.abc import Awaitable\n",
        "from typing import Any, Generic\n\n",
        "from kiwoom_client.base import ClientProtocol, ResponseT\n",
        _import("kiwoom_client.spec.responses", response_names) + "\n",
        f"class {cls.__name__}(Generic[ResponseT]):\n",
        textwrap.indent(f'"""{inspect.getdoc(cls)}\n"""', "    ") + "\n\n",
        "    RESOURCE_URL: str\n\n",
        "    def __init__(self, client: ClientProtocol[ResponseT]) -> None: ...\n",
    ]
    for method_name, summary, tr in methods:
        parts.append("\n" + _method_stub(method_name, summary, tr))

    sync_name, async_name = typed_class_names(module_name)
    sync = [(m, tr, type_names(module_name, m)[0]) for m, _, tr in methods]
    parts.append("\n" + _typed_class(sync_name, f"{cls.__name__}[dict[str, Any]]", sync))
    async_ = [(m, tr, f"Awaitable[{r}]") for m, tr, r in sync]
    base = f"{cls.__name__}[Awaitable[dict[str, Any]]]"
    parts.append("\n" + _typed_class(async_name, base, async_))
    return path, "".join(parts)


def render_typed() -> tuple[Path, str]:
    """``kiwoom_client/typed.pyi`` — 모듈 속성을 위의 ``_Typed...`` 클래스로 좁힌다."""
    import kiwoom_client.typed as typed_module

    path = Path(inspect.getfile(typed_module)).with_suffix(".pyi")
    imports: dict[str, list[str]] = {
        "kiwoom_client": ["AsyncKiwoomAPI", "KiwoomAPI"],
        "kiwoom_client.overseas": ["USStock"],
    }
    props: dict[str, list[tuple[str, str, str]]] = {"": [], "us.": []}
    for module_name in REST_MODULE_PATHS:
        sync_name, async_name = typed_class_names(module_name)
        cls = _module_class(module_name)[1]
        imports[cls.__module__] = [async_name, sync_name]
        prefix = "us." if module_name.startswith("us.") else ""
        props[prefix].append((module_name.removeprefix(prefix), sync_name, async_name))
    props[""].append(("us", "_TypedUSStock", "_AsyncTypedUSStock"))

    def prop_block(entries: list[tuple[str, str, str]], which: int) -> str:
        return "".join(
            f"    @property\n    def {e[0]}(self) -> {e[which]}: ...\n" for e in entries
        )

    sync_res = "dict[str, Any]"
    async_res = "Awaitable[dict[str, Any]]"
    parts = [
        HEADER,
        "from collections.abc import Awaitable\n",
        "from typing import Any\n\n",
        "from typing_extensions import Self\n\n",
        *(_import(module, imports[module]) for module in sorted(imports)),
        "\n",
        "__all__ = [\"AsyncTypedKiwoomAPI\", \"TypedKiwoomAPI\"]\n\n",
        f"class _TypedUSStock(USStock[{sync_res}]):\n",
        prop_block(props["us."], 1),
        f"\nclass _AsyncTypedUSStock(USStock[{async_res}]):\n",
        prop_block(props["us."], 2),
        "\nclass TypedKiwoomAPI(KiwoomAPI):\n",
        textwrap.indent(f'"""{inspect.getdoc(typed_module.TypedKiwoomAPI)}\n"""', "    "),
        "\n\n",
        prop_block(props[""], 1),
        "    def __enter__(self) -> Self: ...\n",
        "\nclass AsyncTypedKiwoomAPI(AsyncKiwoomAPI):\n",
        textwrap.indent(f'"""{inspect.getdoc(typed_module.AsyncTypedKiwoomAPI)}\n"""', "    "),
        "\n\n",
        prop_block(props[""], 2),
        "    async def __aenter__(self) -> Self: ...\n",
    ]
    return path, "".join(parts)


def render_all() -> dict[Path, str]:
    return dict([*(render_module(m) for m in REST_MODULE_PATHS), render_typed()])


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true", help="쓰지 않고 다르면 1 로 끝낸다")
    args = parser.parse_args(argv)

    stale = []
    for path, text in render_all().items():
        current = path.read_text(encoding="utf-8") if path.exists() else None
        if current == text:
            continue
        stale.append(path)
        if not args.check:
            path.write_text(text, encoding="utf-8")
    if args.check and stale:
        names = ", ".join(p.name for p in stale)
        print(f"스텁이 카탈로그와 다르다: {names} — build_stubs.py 를 돌릴 것", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
