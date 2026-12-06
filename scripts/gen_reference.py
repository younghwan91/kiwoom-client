"""TR 카탈로그로 ``docs/reference/`` 필드 레퍼런스를 만든다 — 모듈마다 한 페이지.

``scripts/gen_docs.py`` 가 이 모듈의 :func:`targets` 를 자기 ``TARGETS`` 에 합치므로 따로 돌릴 일은
없다 (``python scripts/gen_docs.py`` 가 같이 쓰고, ``--check``·``tests/test_generated_docs.py`` 가
같이 본다). 데이터는 ``kiwoom_client.spec`` (출처: ``src/kiwoom_client/spec/SOURCE.md``).

영어판(``docs/reference/*.en.md``)은 같은 데이터에 우리가 직접 옮긴 번역표 둘을 얹는다
(``scripts/reference_en/`` — 키움 명세 밖 텍스트라 Apache-2.0 데이터와 따로 둔다):

- ``field_names.json`` — 필드 id → 영어 필드명. 카탈로그의 모든 필드 id 가 있어야 한다
  (``tests/test_reference_en.py`` 가 빠진 id·안 쓰는 id 를 실패로 잡는다).
- ``descriptions.json`` — 한국어 설명 원문(공백 정규화) → 영어. 원문이 바뀌면 키가 안 맞아
  그 칸은 한국어로 나가고 테스트가 경고한다 — 기계 번역을 커밋해 두고 원문과 어긋나는 일이 없다.
"""

from __future__ import annotations

import inspect
import json
import re
import sys
from collections.abc import Callable, Iterator
from functools import cache
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from kiwoom_client import spec  # noqa: E402
from kiwoom_client._registry import REST_MODULE_PATHS, ModuleRegistry, module_at  # noqa: E402
from kiwoom_client.overseas import USStock  # noqa: E402

REFERENCE_DIR = "docs/reference"
OFFICIAL_PORTAL = "https://openapi.kiwoom.com"
SOURCE_DOC = (
    "https://github.com/younghwan91/kiwoom-client/blob/main/src/kiwoom_client/spec/SOURCE.md"
)
GENERATED_NOTE = (
    "<!-- 자동 생성 파일 — 손으로 고치지 마세요. "
    "`python scripts/gen_docs.py` 가 TR 카탈로그(kiwoom_client.spec)로 다시 만듭니다. -->"
)
ORDER_MODULES = frozenset({"order", "credit_order", "us.order"})
#: 실계좌에서 돈을 움직이는 미국주식 TR 중 주문 모듈 밖에 있는 것 (환전 신청).
LIVE_API_IDS = frozenset({"ust31302"})
US_NOTE = (
    "> 미국주식(`api.us.*`)은 **실서버 미검증**입니다 (not yet verified against the live "
    "server). MCP 서버는 미국주식 엔드포인트를 도구로 내놓지 않습니다."
)


US_NOTE_EN = (
    "> US stocks (`api.us.*`) are **not yet verified against the live server**. The MCP server "
    "does not expose US-stock endpoints as tools."
)
GENERATED_NOTE_EN = (
    "<!-- Generated file — do not edit by hand. `python scripts/gen_docs.py` rebuilds it from the "
    "TR catalog (kiwoom_client.spec) and scripts/reference_en/*.json. -->"
)
EN_DIR = ROOT / "scripts" / "reference_en"
FIELD_NAMES_EN = EN_DIR / "field_names.json"
DESCRIPTIONS_EN = EN_DIR / "descriptions.json"

#: 독스트링 첫 줄 ``"한글명 (English (detail))"`` — 괄호 한 겹까지 품은 맨 끝 괄호가 영어명.
_DOC_NAME = re.compile(r"^(?P<ko>.*?)\s*\((?P<en>[^()]*(?:\([^()]*\)[^()]*)*)\)\s*\.?$")


def split_doc_line(line: str) -> tuple[str, str]:
    """독스트링 첫 줄 → ``(한글명, 영어명)``.

    ``"일봉차트 (Daily Chart)"`` → ``("일봉차트", "Daily Chart")``.
    영어명이 없으면 ``(line, "")``.
    """
    m = _DOC_NAME.match(line.strip())
    if not m:
        return line.strip(), ""
    return m.group("ko").strip(), m.group("en").strip()


def normalize(text: str) -> str:
    """번역표 키 — 공백을 한 칸으로."""
    return " ".join(text.split())


@cache
def field_names_en() -> dict[str, str]:
    """필드 id → 영어 필드명 (``scripts/reference_en/field_names.json``)."""
    data: dict[str, str] = json.loads(FIELD_NAMES_EN.read_text(encoding="utf-8"))
    return data


@cache
def descriptions_en() -> dict[str, str]:
    """한국어 설명(공백 정규화) → 영어 (``scripts/reference_en/descriptions.json``)."""
    data: dict[str, str] = json.loads(DESCRIPTIONS_EN.read_text(encoding="utf-8"))
    return data


def catalog_fields() -> Iterator[spec.Field]:
    """레퍼런스에 실리는 모든 REST TR 의 요청·응답 필드."""
    for api_id in sorted(set(spec.endpoint_index().values())):
        tr = spec.get(api_id)
        yield from tr.request
        yield from tr.response


def en_coverage() -> dict[str, int]:
    """영어판 번역 커버리지 — 필드명은 id 기준, 설명은 원문 기준(고유값·필드 수 둘 다)."""
    names = field_names_en()
    descs = descriptions_en()
    ids: set[str] = set()
    unique: set[str] = set()
    fields = with_desc = translated = 0
    for f in catalog_fields():
        fields += 1
        ids.add(f.id)
        if f.desc:
            with_desc += 1
            key = normalize(f.desc)
            unique.add(key)
            translated += key in descs
    return {
        "fields": fields,
        "field_ids": len(ids),
        "field_ids_named": len(ids & set(names)),
        "fields_with_desc": with_desc,
        "fields_desc_translated": translated,
        "unique_descs": len(unique),
        "unique_descs_translated": len(unique & set(descs)),
    }


def rest_modules() -> list[str]:
    """국내 모듈 다음 미국주식 모듈 (``"us.chart"``)."""
    return list(REST_MODULE_PATHS)


def module_title(module: str) -> str:
    """모듈 프로퍼티 독스트링 ``"계좌 (Account) endpoints."`` → ``"계좌 (Account)"``
    (미국주식은 ``"미국주식 계좌 (US Account)"``)."""
    owner, _, name = module.rpartition(".")
    cls = USStock if owner == "us" else ModuleRegistry
    doc = inspect.getdoc(getattr(cls, name)) or module
    return doc.splitlines()[0].split(" endpoints")[0].removesuffix(".").strip()


def module_title_en(module: str) -> str:
    """``"계좌 (Account)"`` → ``"Account"``, ``"ELW"`` → ``"ELW"``."""
    title = module_title(module)
    _ko, en = split_doc_line(title)
    return en or title


def page_path(module: str, *, en: bool = False) -> str:
    """``"chart"`` → ``reference/chart.md``, ``"us.chart"`` → ``reference/us_chart.md``
    (영어판은 ``.en.md``)."""
    return f"{REFERENCE_DIR}/{module.replace('.', '_')}{'.en' if en else ''}.md"


def anchor_link(module: str, api_id: str, *, from_dir: str = "docs") -> str:
    """``from_dir`` 기준 상대 링크 (``reference/account.md#kt00004``)."""
    rel = Path(page_path(module)).relative_to(from_dir)
    return f"{rel.as_posix()}#{api_id.lower()}"


def front_matter(seo_title: str, description: str) -> list[str]:
    """검색 결과용 제목·설명 front matter (overrides/main.html 이 <title>·meta description 에 쓴다).

    값은 JSON 문자열로 — 콜론·따옴표가 들어가도 YAML 이 깨지지 않는다.
    """
    return [
        "---",
        f"seo_title: {json.dumps(seo_title, ensure_ascii=False)}",
        f"description: {json.dumps(description, ensure_ascii=False)}",
        "---",
        "",
    ]


def _cell(text: str) -> str:
    return " ".join(text.split()).replace("|", "\\|") or " "


def _methods(module: str) -> list[tuple[str, str, spec.TRSpec]]:
    """(메서드 이름, 독스트링 첫 줄, TR) — api_id 순."""
    registry: ModuleRegistry = ModuleRegistry()
    registry._client = object()  # type: ignore[assignment]
    registry._init_modules()
    module_obj = module_at(registry, module)
    index = spec.endpoint_index()
    out = []
    for name, method in inspect.getmembers(module_obj, inspect.ismethod):
        if name.startswith("_"):
            continue
        first = (inspect.getdoc(method) or name).splitlines()[0]
        out.append((name, first, spec.get(index[(module, name)])))
    return sorted(out, key=lambda item: (item[2].api_id, item[0]))


def _field_rows(fields: tuple[spec.Field, ...], *, request: bool) -> list[str]:
    if request:
        rows = ["| 필드 | 한글명 | 필수 | 길이 | 설명 |", "|---|---|:---:|---:|---|"]
    else:
        rows = ["| 필드 | 한글명 | 길이 | 설명 |", "|---|---|---:|---|"]
    for f in fields:
        name = f"`{f.parent}[].{f.id}`" if f.parent else f"`{f.id}`"
        if f.type == "list":
            name += " (list)"
        length = str(f.length) if f.length is not None else ""
        if request:
            rows.append(
                f"| {name} | {_cell(f.name)} | {'Y' if f.required else ''} | {length} | "
                f"{_cell(f.desc)} |"
            )
        else:
            rows.append(f"| {name} | {_cell(f.name)} | {length} | {_cell(f.desc)} |")
    return rows


def _field_rows_en(fields: tuple[spec.Field, ...], *, request: bool) -> list[str]:
    """영어판 표 — 필드 id·영어명·한글명·(필수)·길이·설명(번역 없으면 한국어 원문)."""
    names = field_names_en()
    descs = descriptions_en()
    if request:
        rows = [
            "| Field | Name | Korean name | Required | Length | Description |",
            "|---|---|---|:---:|---:|---|",
        ]
    else:
        rows = [
            "| Field | Name | Korean name | Length | Description |",
            "|---|---|---|---:|---|",
        ]
    for f in fields:
        name = f"`{f.parent}[].{f.id}`" if f.parent else f"`{f.id}`"
        if f.type == "list":
            name += " (list)"
        length = str(f.length) if f.length is not None else ""
        desc = descs.get(normalize(f.desc), f.desc) if f.desc else ""
        cells = [name, _cell(names.get(f.id, "")), _cell(f.name)]
        if request:
            cells.append("Y" if f.required else "")
        cells += [length, _cell(desc)]
        rows.append("| " + " | ".join(cells) + " |")
    return rows


def render_module(module: str) -> str:
    title = module_title(module)
    short = title.split(" (")[0]  # "차트 (Chart)" → "차트"
    methods = _methods(module)
    ids = "·".join(tr.api_id for _name, _first, tr in methods[:3])
    more = " 등" if len(methods) > 3 else ""
    lines = [
        *front_matter(
            f"키움 REST API {short} TR 요청·응답 필드 — api.{module}",
            f"키움증권 REST API {short} TR {len(methods)}개({ids}{more})의 "
            "요청·응답 필드 ID·한글명·필수·길이·설명과 kiwoom-client 파이썬 호출 예.",
        ),
        GENERATED_NOTE,
        "",
        f"# `api.{module}` — {title}",
        "",
        "요청·응답 필드는 키움 공식 REST API 명세에서 만든 TR 카탈로그"
        f"([출처·라이선스]({SOURCE_DOC}), Apache-2.0)에서 옮긴 "
        "필드 ID·한글명·필수·길이·설명입니다. "
        f"뜻이 애매하면 [키움 REST API 포털]({OFFICIAL_PORTAL})이 기준입니다"
        "(자주 쓰는 코드값은 `kiwoom_client.codes`). 값은 모두 문자열로 넘깁니다.",
        "",
        "공통 헤더(`api-id`·`cont-yn`·`next-key`·`authorization`)는 라이브러리가 채웁니다 — "
        "연속조회는 메서드의 `cont_yn`·`next_key` 인자나 `request_all()` 을 쓰세요.",
        "",
    ]
    if module in ORDER_MODULES:
        lines += [
            "> ⚠️ **실주문 모듈입니다.** `is_mock=False`(기본값)면 실계좌에 주문이 나갑니다.",
            "",
        ]
    if any(tr.api_id in LIVE_API_IDS for _name, _first, tr in methods):
        live = ", ".join(f"`{tr.api_id}`" for _n, _f, tr in methods if tr.api_id in LIVE_API_IDS)
        lines += [
            f"> ⚠️ {live} 는 `is_mock=False`(기본값)면 실계좌에서 실제로 환전합니다.",
            "",
        ]
    if module.startswith("us."):
        lines += [US_NOTE, ""]
    lines += ["| api_id | 메서드 | 이름 |", "|---|---|---|"]
    for name, _first, tr in methods:
        lines.append(f"| [`{tr.api_id}`](#{tr.api_id.lower()}) | `{name}()` | {_cell(tr.name)} |")
    lines.append("")

    for name, first, tr in methods:
        required = spec._call_args(tr.required_fields, "...")
        lines += [
            f'<a id="{tr.api_id.lower()}"></a>',
            "",
            f"## `{tr.api_id}` · `{name}()` — {_cell(tr.name)}",
            "",
            f"{_cell(first)} · `{tr.method} {tr.url}`",
            "",
            "```python",
            f"api.{module}.{name}({required})",
            "```",
            "",
        ]
        if tr.source != "official":
            lines += [f"> 출처 `{tr.source}`: {_cell(tr.note)}", ""]
        lines += ["**요청**", ""]
        lines += _field_rows(tr.request, request=True) if tr.request else ["요청 필드 없음."]
        lines += ["", "**응답**", ""]
        lines += _field_rows(tr.response, request=False) if tr.response else ["응답 필드 미확인."]
        lines.append("")
    return "\n".join(lines)


def render_module_en(module: str) -> str:
    title = module_title_en(module)
    methods = _methods(module)
    ids = ", ".join(tr.api_id for _name, _first, tr in methods[:3])
    more = ", ..." if len(methods) > 3 else ""
    lines = [
        *front_matter(
            f"Kiwoom REST API {title} TR fields — api.{module}",
            f"Fields of {len(methods)} Kiwoom REST API {title} TRs "
            f"({ids}{more}): field ID, English/Korean name, required, length, description and "
            "a Python call.",
        ),
        GENERATED_NOTE_EN,
        "",
        f"# `api.{module}` — {title}",
        "",
        "Request and response fields come from the TR catalog built from Kiwoom's official REST "
        f"API spec ([source and license]({SOURCE_DOC}), Apache-2.0): field ID, Korean name, "
        "required, length and description. The **Name** column and the English descriptions are "
        "this project's own translation; a description still shown in Korean has no translation "
        f"yet. When a meaning is unclear, the [Kiwoom REST API portal]({OFFICIAL_PORTAL}) is the "
        "reference (common coded values: `kiwoom_client.codes`). Pass every value as a string.",
        "",
        "The common headers (`api-id`, `cont-yn`, `next-key`, `authorization`) are filled in by "
        "the library — for continuation use the method's `cont_yn` / `next_key` arguments or "
        "`request_all()`.",
        "",
    ]
    if module in ORDER_MODULES:
        lines += [
            "> ⚠️ **This module places real orders.** With `is_mock=False` (the default) orders "
            "go to a real account.",
            "",
        ]
    if any(tr.api_id in LIVE_API_IDS for _name, _first, tr in methods):
        live = ", ".join(f"`{tr.api_id}`" for _n, _f, tr in methods if tr.api_id in LIVE_API_IDS)
        lines += [
            f"> ⚠️ {live} really exchanges currency on a real account when `is_mock=False` "
            "(the default).",
            "",
        ]
    if module.startswith("us."):
        lines += [US_NOTE_EN, ""]
    lines += ["| api_id | Method | Name | Korean name |", "|---|---|---|---|"]
    for name, first, tr in methods:
        en = split_doc_line(first)[1]
        lines.append(
            f"| [`{tr.api_id}`](#{tr.api_id.lower()}) | `{name}()` | {_cell(en)} | "
            f"{_cell(tr.name)} |"
        )
    lines.append("")

    for name, first, tr in methods:
        en = split_doc_line(first)[1] or tr.name
        required = spec._call_args(tr.required_fields, "...")
        lines += [
            f'<a id="{tr.api_id.lower()}"></a>',
            "",
            f"## `{tr.api_id}` · `{name}()` — {_cell(en)}",
            "",
            f"{_cell(tr.name)} · `{tr.method} {tr.url}`",
            "",
            "```python",
            f"api.{module}.{name}({required})",
            "```",
            "",
        ]
        if tr.source != "official":
            lines += [f"> Source `{tr.source}` (note in Korean): {_cell(tr.note)}", ""]
        lines += ["**Request**", ""]
        lines += _field_rows_en(tr.request, request=True) if tr.request else ["No request fields."]
        lines += ["", "**Response**", ""]
        lines += (
            _field_rows_en(tr.response, request=False)
            if tr.response
            else ["Response fields not confirmed."]
        )
        lines.append("")
    return "\n".join(lines)


def render_index() -> str:
    source = spec.catalog_source()
    total = sum(len(_methods(m)) for m in rest_modules())
    lines = [
        *front_matter(
            "키움 REST API 필드 레퍼런스 — TR별 요청·응답 필드",
            f"키움증권 REST API TR {total}개의 요청·응답 필드(필드 ID·한글명·필수·길이·설명)를 "
            "모듈별로 모은 레퍼런스. 키움 공식 명세에서 만든 TR 카탈로그 기준입니다.",
        ),
        GENERATED_NOTE,
        "",
        "# 필드 레퍼런스 (Field reference)",
        "",
        "REST 엔드포인트마다 요청·응답 필드(필드명·한글명·필수·길이·설명)를 모은 페이지입니다. "
        "모듈별 표에서 api_id 를 누르면 그 TR 로 갑니다.",
        "",
        f"- 데이터: 키움 공식 명세 [`{source['repository'].removeprefix('https://github.com/')}`]"
        f"({source['repository']}) 커밋 `{source['commit'][:7]}` 을 변환한 TR 카탈로그 "
        f"([출처·라이선스]({SOURCE_DOC}))",
        "- 코드에서: `kiwoom_client.spec.get(\"ka10001\")`, IDE 에서는 메서드 키워드 인자 자동완성",
        "- 보내기 전에 검사하려면 `KiwoomAPI(..., validate_params=\"warn\")`",
        "",
        "| 모듈 | 이름 | 개수 |",
        "|---|---|---:|",
    ]
    for module in rest_modules():
        lines.append(
            f"| [`api.{module}`]({Path(page_path(module)).name}) | {module_title(module)} | "
            f"{len(_methods(module))} |"
        )
    lines.append("")
    return "\n".join(lines)


def render_index_en() -> str:
    source = spec.catalog_source()
    total = sum(len(_methods(m)) for m in rest_modules())
    cov = en_coverage()
    lines = [
        *front_matter(
            "Kiwoom REST API field reference — request and response fields by TR",
            f"Request and response fields (ID, English and Korean name, required, length, "
            f"description) of all {total} Kiwoom REST API TRs, by module, from Kiwoom's official "
            "spec.",
        ),
        GENERATED_NOTE_EN,
        "",
        "# Field reference",
        "",
        "Request and response fields (field ID, name, required, length, description) for every "
        "REST endpoint. Click an api_id in a module table to jump to that TR.",
        "",
        f"- Data: a TR catalog converted from Kiwoom's official spec "
        f"[`{source['repository'].removeprefix('https://github.com/')}`]"
        f"({source['repository']}) at commit `{source['commit'][:7]}` "
        f"([source and license]({SOURCE_DOC}))",
        '- In code: `kiwoom_client.spec.get("ka10001")`, or keyword-argument completion in '
        "your IDE",
        '- To check requests before sending: `KiwoomAPI(..., validate_params="warn")`',
        "",
        "## Translation",
        "",
        "Kiwoom publishes field names and descriptions in Korean only. The English **Name** column "
        "and English descriptions are this project's own translation, kept in "
        "[`scripts/reference_en/`](https://github.com/younghwan91/kiwoom-client/tree/main/"
        "scripts/reference_en): a field-name glossary keyed by field ID and a description table "
        "keyed by the Korean source text. The Korean name stays next to the English one, because a "
        "field ID can mean slightly different things in different TRs.",
        "",
        f"- Field names: {cov['field_ids_named']} of {cov['field_ids']} field IDs",
        f"- Descriptions: {cov['unique_descs_translated']} of {cov['unique_descs']} distinct "
        f"descriptions ({cov['fields_desc_translated']} of {cov['fields_with_desc']} fields)"
        + (
            "; the rest are shown in Korean until translated"
            if cov["unique_descs_translated"] < cov["unique_descs"]
            else ""
        ),
        "",
        "| Module | Name | TRs |",
        "|---|---|---:|",
    ]
    for module in rest_modules():
        lines.append(
            f"| [`api.{module}`]({Path(page_path(module)).name}) | {module_title_en(module)} | "
            f"{len(_methods(module))} |"
        )
    lines.append("")
    return "\n".join(lines)


def targets() -> dict[str, Callable[[], str]]:
    """레포 안 경로 → 생성 함수 (gen_docs.TARGETS 에 합친다)."""
    out: dict[str, Callable[[], str]] = {
        f"{REFERENCE_DIR}/index.md": render_index,
        f"{REFERENCE_DIR}/index.en.md": render_index_en,
    }
    for module in rest_modules():
        out[page_path(module)] = lambda m=module: render_module(m)  # type: ignore[misc]
        out[page_path(module, en=True)] = lambda m=module: render_module_en(m)  # type: ignore[misc]
    return out
