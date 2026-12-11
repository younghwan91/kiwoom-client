"""scripts/changelog.py — CHANGELOG 조각 검사·모으기 (#227)."""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import pytest

_ROOT = Path(__file__).resolve().parent.parent
_SCRIPT = _ROOT / "scripts" / "changelog.py"


@pytest.fixture(scope="module")
def cl():
    spec = importlib.util.spec_from_file_location("changelog_script", _SCRIPT)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules["changelog_script"] = module
    spec.loader.exec_module(module)
    return module


_BASE = """# 변경 이력

머리말.

## [Unreleased]

### Added

- 이미 있던 항목 (#1)

## [0.1.0] - 2026-01-01

### Added

- 첫 릴리스
"""


def _write(d: Path, name: str, body: str) -> None:
    d.mkdir(exist_ok=True)
    (d / name).write_text(body, encoding="utf-8")


def test_release_merges_existing_and_fragments(cl, tmp_path):
    log = tmp_path / "CHANGELOG.md"
    log.write_text(_BASE, encoding="utf-8")
    ch = tmp_path / "changes"
    _write(ch, "README.md", "안내")
    _write(ch, "12.added.md", "열두 번째 (#12)\n")
    _write(ch, "3.added.md", "- 세 번째 (#3)\n  이어지는 줄\n")
    _write(ch, "zz.fixed.md", "고친 것")
    _write(ch, "9.security.md", "보안")

    used = cl.release("0.2.0", "2026-02-02", log, ch)

    names = sorted(p.name for p in used)
    assert names == ["12.added.md", "3.added.md", "9.security.md", "zz.fixed.md"]
    assert [p.name for p in ch.iterdir()] == ["README.md"]
    assert log.read_text(encoding="utf-8") == """# 변경 이력

머리말.

## [Unreleased]

## [0.2.0] - 2026-02-02

### Added

- 이미 있던 항목 (#1)
- 세 번째 (#3)
  이어지는 줄
- 열두 번째 (#12)

### Fixed

- 고친 것

### Security

- 보안

## [0.1.0] - 2026-01-01

### Added

- 첫 릴리스
"""


def test_release_refuses_empty_and_duplicate(cl, tmp_path):
    log = tmp_path / "CHANGELOG.md"
    log.write_text(_BASE.replace("### Added\n\n- 이미 있던 항목 (#1)\n\n", "", 1), encoding="utf-8")
    with pytest.raises(SystemExit, match="비어"):
        cl.release("0.2.0", "2026-02-02", log, tmp_path / "changes")
    log.write_text(_BASE, encoding="utf-8")
    with pytest.raises(SystemExit, match="이미"):
        cl.release("0.1.0", "2026-02-02", log, tmp_path / "changes")
    with pytest.raises(SystemExit, match="버전"):
        cl.release("v0.2", "2026-02-02", log, tmp_path / "changes")


@pytest.mark.parametrize(
    ("name", "body", "msg"),
    [
        ("12.feature.md", "x", "종류"),
        ("12.md", "x", "이름"),
        ("12.added.txt", "x", "이름"),
        ("12.added.md", "  \n", "비었"),
        ("12.added.md", "## 제목", "제목"),
    ],
)
def test_bad_fragments_rejected(cl, tmp_path, name, body, msg):
    _write(tmp_path, name, body)
    with pytest.raises(cl.FragmentError, match=msg):
        cl.collect(tmp_path)


def test_repo_fragments_and_unreleased_parse(cl):
    """레포의 changes/ 와 CHANGELOG.md [Unreleased] 가 지금 모을 수 있는 모양인지."""
    _, body, _ = cl.merged_unreleased(cl.CHANGELOG.read_text(encoding="utf-8"))
    assert "### " in body or not body
