"""영어 필드 레퍼런스(docs/reference/*.en.md)의 번역표 — scripts/reference_en/*.json.

- 필드명 용어집: 카탈로그의 모든 필드 id 에 영어명이 있어야 한다(없으면 실패). 새 TR·필드를
  더하면 여기서 걸린다 — ``scripts/reference_en/field_names.json`` 에 영어명을 더하고
  ``python scripts/gen_docs.py``.
- 설명 번역표: 한국어 원문을 키로 쓴다. 원문이 바뀌거나 새 설명이 생기면 그 칸은 한국어로
  나가고 여기서 경고만 한다.
"""

from __future__ import annotations

import importlib.util
import re
import sys
import warnings
from pathlib import Path

from kiwoom_client import spec

ROOT = Path(__file__).resolve().parent.parent
HANGUL = re.compile(r"[가-힣ㄱ-ㆎ]")


def _load_gen_reference():
    sys.path.insert(0, str(ROOT / "scripts"))
    mod_spec = importlib.util.spec_from_file_location(
        "gen_reference", ROOT / "scripts" / "gen_reference.py"
    )
    assert mod_spec and mod_spec.loader
    module = importlib.util.module_from_spec(mod_spec)
    sys.modules.setdefault("gen_reference", module)
    mod_spec.loader.exec_module(module)
    return module


gen_reference = _load_gen_reference()


def _catalog_ids() -> set[str]:
    return {f.id for f in gen_reference.catalog_fields()}


def _catalog_descs() -> set[str]:
    return {gen_reference.normalize(f.desc) for f in gen_reference.catalog_fields() if f.desc}


def test_every_field_id_has_an_english_name():
    missing = sorted(_catalog_ids() - set(gen_reference.field_names_en()))
    assert not missing, (
        f"영어 필드명이 없는 id {len(missing)}개 — scripts/reference_en/field_names.json 에 "
        f"더하세요: {missing[:20]}"
    )


def test_field_name_glossary_has_no_unused_ids():
    unused = sorted(set(gen_reference.field_names_en()) - _catalog_ids())
    assert not unused, f"카탈로그에 없는 id — field_names.json 에서 지우세요: {unused[:20]}"


def test_english_texts_are_english():
    for table in (gen_reference.field_names_en(), gen_reference.descriptions_en()):
        bad = {k: v for k, v in table.items() if not v.strip() or HANGUL.search(v)}
        assert not bad, f"비었거나 한글이 섞인 번역: {list(bad.items())[:5]}"


def test_description_keys_are_normalized():
    table = gen_reference.descriptions_en()
    assert all(k == gen_reference.normalize(k) for k in table)


def test_description_coverage_warns_only():
    """설명 번역은 선택 — 빠지거나 원문이 바뀐 것은 경고만 한다(그 칸은 한국어로 나간다)."""
    table = set(gen_reference.descriptions_en())
    descs = _catalog_descs()
    missing = sorted(descs - table)
    stale = sorted(table - descs)
    if missing:
        warnings.warn(
            f"번역 없는 필드 설명 {len(missing)}/{len(descs)}개 (영어판에 한국어로 나감): "
            f"{missing[:5]}",
            stacklevel=1,
        )
    if stale:
        warnings.warn(
            f"카탈로그에 없는 설명 번역 {len(stale)}개 — 원문이 바뀌었나: {stale[:5]}",
            stacklevel=1,
        )


def test_every_korean_reference_page_has_an_english_page():
    ref = ROOT / "docs" / "reference"
    ko = {p.name[: -len(".md")] for p in ref.glob("*.md") if not p.name.endswith(".en.md")}
    en = {p.name[: -len(".en.md")] for p in ref.glob("*.en.md")}
    assert ko == en


def test_english_pages_keep_every_anchor_and_method():
    for (module, method), api_id in spec.endpoint_index().items():
        page = ROOT / gen_reference.page_path(module, en=True)
        text = page.read_text(encoding="utf-8")
        assert f'<a id="{api_id.lower()}"></a>' in text, f"{module}.{method} ({api_id})"
        assert f"`{method}()`" in text


def test_english_page_shows_english_and_korean_names():
    text = (ROOT / "docs" / "reference" / "order.en.md").read_text(encoding="utf-8")
    assert "| `trde_tp` | Trade type | 매매구분 | Y | 2 |" in text
    assert "## `kt10000` · `buy_order()` — " in text


def test_split_doc_line_handles_nested_parentheses():
    assert gen_reference.split_doc_line("주식일봉차트조회요청 (Stock Daily Chart)") == (
        "주식일봉차트조회요청",
        "Stock Daily Chart",
    )
    assert gen_reference.split_doc_line(
        "미국주식 거래량급등락(ETF) (US Volume Surge/Drop (ETF))"
    ) == ("미국주식 거래량급등락(ETF)", "US Volume Surge/Drop (ETF)")
    assert gen_reference.split_doc_line("이름만") == ("이름만", "")
