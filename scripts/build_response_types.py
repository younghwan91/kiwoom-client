"""모든 REST TR 의 응답 TypedDict (``src/kiwoom_client/spec/responses.py``) 를 카탈로그로 만든다.

실행 (레포 루트):

    uv run python scripts/build_response_types.py          # 다시 쓴다
    uv run python scripts/build_response_types.py --check  # 다르면 1 (tests/test_response_types.py)

클래스 이름은 메서드 이름에서 온다 (``stock_daily_chart`` → ``StockDailyChartResponse``,
목록 한 줄은 ``StockDailyChartItem``). 미국주식(``api.us.*``)은 국내와 메서드 이름이 겹치는 것이
있어 ``US`` 를 앞에 붙인다 (``USDailyChartResponse``). ``scripts/build_stubs.py`` 가
:func:`type_names` 로 같은 이름을 골라 ``TypedKiwoomAPI`` 스텁의 반환 타입에 쓴다.
"""

from __future__ import annotations

import argparse
import keyword
import sys
import unicodedata
from pathlib import Path

from kiwoom_client import spec
from kiwoom_client._registry import REST_MODULE_PATHS

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "src" / "kiwoom_client" / "spec" / "responses.py"

#: 모든 응답에 붙는 키 — :data:`KiwoomResponse`. ``cont-yn``·``next-key`` 는 클라이언트가 응답
#: 헤더에서 본문으로 옮겨 준다 (``base.py``).
ENVELOPE = (
    ("return_code", "int", "결과코드 (0 = 정상)"),
    ("return_msg", "str", "결과메시지"),
    ("cont-yn", "str", '연속조회여부 — "Y" 면 next-key 로 다음 페이지를 부른다'),
    ("next-key", "str", "연속조회키"),
)

HEADER = '''"""모든 REST TR 의 응답 TypedDict — IDE 자동완성·mypy 가 응답 키를 알게 한다.

자동 생성 — 고치지 말 것. ``scripts/build_response_types.py`` 가 TR 카탈로그로 만든다.

``KiwoomAPI`` 의 엔드포인트 메서드는 그대로 ``dict[str, Any]`` 를 돌려준다(기존 코드의 mypy 가
깨지지 않게). 응답 키 타입을 받으려면 :class:`kiwoom_client.typed.TypedKiwoomAPI` 로 만들거나
(메서드마다 이 모듈의 타입을 돌려준다), 한 번만 ``cast`` 한다::

    from kiwoom_client.typed import TypedKiwoomAPI

    api = TypedKiwoomAPI.from_env(is_mock=True)
    resp = api.chart.stock_daily_chart(stk_cd="005930", base_dt="20260326", upd_stkpc_tp="1")
    for bar in resp.get("stk_dt_pole_chart_qry", []):
        bar["cur_prc"]   # str — 숫자는 kiwoom_client.to_number() 로

모든 키는 선택(``total=False``, 키움은 값이 없는 필드를 빼기도 한다)이고 값은 키움이 보내는 그대로
문자열이다(``return_code`` 만 정수). 런타임에는 아무 일도 하지 않는다 — 응답은 언제나
평범한 dict 다. 키가 식별자가 아닌 필드(``250hgst``·``cont-yn``)는 함수형 문법의
``_...Keys`` 에 모아 상속한다.
"""

from __future__ import annotations

from typing import {imports}
'''


def _width(text: str) -> int:
    # ruff 의 E501 은 표시 폭으로 센다 — 한글(전각)은 2칸.
    return sum(2 if unicodedata.east_asian_width(ch) in "WF" else 1 for ch in text)


def _wrap(text: str, first: str, rest: str, width: int = 100) -> list[str]:
    """``text`` 를 표시 폭 ``width`` 안으로 접는다 (생성 파일도 ruff E501 을 받는다)."""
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


def _camel(name: str) -> str:
    return "".join(part.capitalize() for part in name.split("_"))


def type_names(module_path: str, method: str) -> tuple[str, str]:
    """``("chart", "stock_daily_chart")`` → ``StockDailyChartResponse``·``StockDailyChartItem``.

    미국주식 모듈(``"us.chart"``)이면 앞에 ``US`` 를 붙인다.
    """
    base = ("US" if module_path.startswith("us.") else "") + _camel(method)
    return f"{base}Response", f"{base}Item"


def _is_name(fid: str) -> bool:
    return fid.isidentifier() and not keyword.iskeyword(fid)


def _label(field: spec.Field) -> str:
    desc = " ".join(field.desc.split())
    text = f"{field.name} — {desc}" if desc and desc != field.name else field.name
    return text.replace("\\", "\\\\").replace('"""', "'''")


def _keys_dict(name: str, fields: list[tuple[str, str, str]]) -> str:
    """식별자가 아닌 키들 — 함수형 문법, 설명은 주석."""
    body = []
    for fid, ftype, label in fields:
        body += _wrap(label, "        # ", "        # ")
        body.append(f'        "{fid}": {ftype},')
    return (
        f'{name} = TypedDict(\n    "{name}",\n    {{\n'
        + "\n".join(body)
        + ("\n    },\n    total=False,\n)\n\n\n")
    )


def _typed_dict(
    name: str, doc: str, fields: list[tuple[str, str, str]], bases: tuple[str, ...] = ()
) -> str:
    """식별자 키는 클래스 문법(독스트링이 IDE 에 보인다), 나머지는 ``_<name>Keys`` 로 상속."""
    out = []
    odd = [f for f in fields if not _is_name(f[0])]
    if odd:
        keys = f"_{name}Keys"
        out.append(_keys_dict(keys, odd))
        bases = (*bases, keys)
    q = '"""'
    head = ", ".join(bases or ("TypedDict",))
    lines = [f"class {name}({head}, total=False):", *_wrap(f"{q}{doc}{q}", "    ", "    "), ""]
    for fid, ftype, label in fields:
        if not _is_name(fid):
            continue
        lines.append(f"    {fid}: {ftype}")
        lines += _wrap(f"{q}{label}{q}", "    ", "    ")
    out.append("\n".join(lines).rstrip() + "\n\n\n")
    return "".join(out)


def _dedup(fields: list[tuple[str, str, str]], skip: set[str]) -> list[tuple[str, str, str]]:
    seen = set(skip)
    out = []
    for f in fields:
        if f[0] not in seen:
            seen.add(f[0])
            out.append(f)
    return out


def endpoints() -> list[tuple[str, str, str]]:
    """``(모듈 경로, 메서드, api_id)`` — ``REST_MODULE_PATHS`` 순서, 모듈 안은 메서드 이름 순."""
    order = {m: i for i, m in enumerate(REST_MODULE_PATHS)}
    items = sorted(spec.endpoint_index().items(), key=lambda kv: (order[kv[0][0]], kv[0][1]))
    return [(mod, method, api_id) for (mod, method), api_id in items]


def render() -> str:
    out: list[str] = []
    out.append(
        _typed_dict(
            "KiwoomResponse",
            "모든 TR 응답에 붙는 키 — 각 ``...Response`` 가 상속한다.",
            list(ENVELOPE),
        )
    )
    exported = ["KiwoomResponse"]
    envelope = {fid for fid, _, _ in ENVELOPE}
    for module_path, method, api_id in endpoints():
        tr = spec.get(api_id)
        name, item_name = type_names(module_path, method)
        lists = [f for f in tr.response if f.type == "list"]
        if len(lists) > 1:
            raise SystemExit(f"{api_id}: 목록이 둘 이상 — 이름 규칙을 넓힐 것")
        list_type = "list[dict[str, Any]]"
        if lists:
            children = _dedup(
                [(f.id, "str", _label(f)) for f in tr.response if f.parent == lists[0].id], set()
            )
            if children:
                doc = f"{api_id} {tr.name} — ``{lists[0].id}`` 목록의 한 줄."
                out.append(_typed_dict(item_name, doc, children))
                exported.append(item_name)
                list_type = f"list[{item_name}]"
        fields = _dedup(
            [
                (f.id, list_type if f.type == "list" else "str", _label(f))
                for f in tr.response
                if f.parent is None
            ],
            envelope,
        )
        doc = f"{api_id} {tr.name} — ``api.{module_path}.{method}()`` 응답."
        out.append(_typed_dict(name, doc, fields, ("KiwoomResponse",)))
        exported.append(name)
    imports = "Any, TypedDict" if any("dict[str, Any]" in part for part in out) else "TypedDict"
    out.insert(0, HEADER.format(imports=imports) + "\n")
    out.append("__all__ = [\n" + "".join(f'    "{n}",\n' for n in sorted(exported)) + "]\n")
    return "".join(out)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args(argv)
    text = render()
    current = OUT.read_text(encoding="utf-8") if OUT.exists() else None
    if args.check:
        if current != text:
            print("responses.py 가 카탈로그와 다르다 — build_response_types.py", file=sys.stderr)
            return 1
        return 0
    OUT.write_text(text, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
