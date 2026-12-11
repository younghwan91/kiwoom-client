"""CHANGELOG 조각(changes/*.md) 검사·모으기.

병렬 PR 이 모두 CHANGELOG.md 의 [Unreleased] 맨 위에 줄을 더하면 먼저 머지된 PR 뒤로 나머지가 전부
충돌한다(0.7.0 작업 때 6건, #227). 그래서 PR 은 CHANGELOG.md 대신 조각 파일 하나를 더한다:

    changes/<PR번호 또는 슬러그>.<added|changed|deprecated|removed|fixed|security>.md

본문은 Keep a Changelog 항목 하나(앞의 "- " 는 있어도 없어도 된다). 릴리스 때
`python scripts/changelog.py release X.Y.Z` 가 [Unreleased] 에 이미 있는 항목과 조각을 합쳐
`## [X.Y.Z] - 날짜` 절로 만들고 조각을 지운다.

    python scripts/changelog.py check              # 조각 이름·본문 검사
    python scripts/changelog.py check-pr BASE_REF  # src/ 를 바꿨는데 새 조각이 없으면 실패(CI)
    python scripts/changelog.py preview            # 모은 [Unreleased] 절을 출력만
    python scripts/changelog.py release 0.8.0 [--date 2026-12-31]
"""

from __future__ import annotations

import argparse
import datetime as dt
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CHANGES = ROOT / "changes"
CHANGELOG = ROOT / "CHANGELOG.md"
# Keep a Changelog 1.1.0 의 절 순서.
KINDS = ("added", "changed", "deprecated", "removed", "fixed", "security")
TITLES = {k: k.capitalize() for k in KINDS}
FRAGMENT_RE = re.compile(r"^(?P<name>[0-9A-Za-z][0-9A-Za-z_-]*)\.(?P<kind>[a-z]+)\.md$")
UNRELEASED = "## [Unreleased]"
VERSION_RE = re.compile(r"^\d+\.\d+\.\d+(?:(?:a|b|rc)\d+)?$")


class FragmentError(ValueError):
    pass


def _sort_key(name: str) -> tuple[int, int, str]:
    # 번호 조각은 PR 번호 순, 슬러그는 그 뒤 이름 순.
    return (0, int(name), "") if name.isdigit() else (1, 0, name)


def fragment_paths(changes: Path = CHANGES) -> list[Path]:
    if not changes.is_dir():
        return []
    skip = {"README.md", ".gitkeep"}
    return sorted(p for p in changes.iterdir() if p.is_file() and p.name not in skip)


def parse_fragment(path: Path) -> tuple[str, str, str]:
    """(kind, sort name, 항목 markdown) — 이름·본문이 틀리면 FragmentError."""
    m = FRAGMENT_RE.match(path.name)
    if not m:
        raise FragmentError(f"{path.name}: 이름은 <번호|슬러그>.<{'|'.join(KINDS)}>.md 여야 합니다")
    kind = m["kind"]
    if kind not in KINDS:
        raise FragmentError(f"{path.name}: 종류 {kind!r} 는 {', '.join(KINDS)} 중 하나여야 합니다")
    text = path.read_text(encoding="utf-8").strip()
    if not text:
        raise FragmentError(f"{path.name}: 본문이 비었습니다")
    if text.startswith("#"):
        raise FragmentError(f"{path.name}: 제목(#) 없이 항목 본문만 적습니다")
    if not text.startswith("- "):
        # 이어지는 줄은 목록 항목 안으로 들여쓴다.
        text = "- " + text.replace("\n", "\n  ")
    return kind, m["name"], text


def collect(changes: Path = CHANGES) -> dict[str, list[str]]:
    parsed = [parse_fragment(p) for p in fragment_paths(changes)]
    out: dict[str, list[str]] = {k: [] for k in KINDS}
    for kind, _name, text in sorted(parsed, key=lambda t: _sort_key(t[1])):
        out[kind].append(text)
    return out


def _split_unreleased(changelog: str) -> tuple[str, str, str]:
    """(머리말 ~ '## [Unreleased]' 줄까지, [Unreleased] 본문, 다음 '## [' 부터 끝)."""
    start = changelog.find(UNRELEASED + "\n")
    if start < 0:
        raise SystemExit(f"CHANGELOG.md 에 '{UNRELEASED}' 줄이 없습니다")
    body_start = start + len(UNRELEASED) + 1
    nxt = changelog.find("\n## [", body_start)
    end = len(changelog) if nxt < 0 else nxt + 1
    return changelog[:body_start], changelog[body_start:end], changelog[end:]


def _parse_sections(body: str) -> tuple[str, dict[str, list[str]]]:
    """[Unreleased] 본문 → (첫 '### ' 앞 머리글, 절별 항목 블록)."""
    sections: dict[str, list[str]] = {}
    lead: list[str] = []
    current: str | None = None
    for line in body.splitlines():
        h = re.match(r"^### (\w+)\s*$", line)
        if h:
            current = h[1].lower()
            if current not in KINDS:
                raise SystemExit(f"CHANGELOG.md [Unreleased] 의 모르는 절: {line}")
            sections.setdefault(current, [])
            continue
        if current is None:
            lead.append(line)
        elif line.startswith("- "):
            sections[current].append(line)
        elif sections[current]:
            # 항목 안의 이어지는 줄·빈 줄은 그대로 둔다(끝의 빈 줄은 아래에서 떼어 낸다).
            sections[current][-1] += "\n" + line
    for items in sections.values():
        items[:] = [item.rstrip() for item in items]
    return "\n".join(lead).strip(), sections


def render(lead: str, sections: dict[str, list[str]]) -> str:
    parts = [lead] if lead else []
    for kind in KINDS:
        items = sections.get(kind) or []
        if items:
            parts.append(f"### {TITLES[kind]}\n\n" + "\n".join(items))
    return "\n\n".join(parts)


def merged_unreleased(changelog: str, changes: Path = CHANGES) -> tuple[str, str, str]:
    head, body, tail = _split_unreleased(changelog)
    lead, sections = _parse_sections(body)
    for kind, items in collect(changes).items():
        sections.setdefault(kind, []).extend(items)
    return head, render(lead, sections), tail


def release(
    version: str, date: str, changelog_path: Path = CHANGELOG, changes: Path = CHANGES
) -> list[Path]:
    if not VERSION_RE.match(version):
        raise SystemExit(f"버전 모양이 아닙니다: {version}")
    text = changelog_path.read_text(encoding="utf-8")
    if f"## [{version}]" in text:
        raise SystemExit(f"CHANGELOG.md 에 이미 [{version}] 절이 있습니다")
    head, body, tail = merged_unreleased(text, changes)
    if not body.strip():
        raise SystemExit("[Unreleased] 와 changes/ 가 모두 비어 있습니다 — 릴리스할 변경 없음")
    new = f"{head}\n## [{version}] - {date}\n\n{body}\n\n{tail}"
    changelog_path.write_text(new, encoding="utf-8")
    used = fragment_paths(changes)
    for p in used:
        p.unlink()
    return used


def _git(*args: str) -> str:
    proc = subprocess.run(["git", *args], cwd=ROOT, check=True, capture_output=True, text=True)
    return proc.stdout


def check_pr(base: str) -> int:
    diff = _git("diff", "--name-status", "--no-renames", f"{base}...HEAD").splitlines()
    changed = [line.split("\t", 1) for line in diff if "\t" in line]
    touches_src = any(path.startswith("src/") for _, path in changed)
    added_fragments = [
        path for status, path in changed
        if status in {"A", "M"} and path.startswith("changes/") and path != "changes/README.md"
    ]
    if touches_src and not added_fragments:
        print(
            "src/ 를 바꾼 PR 에는 changes/<PR번호>.<종류>.md 조각이 필요합니다\n"
            "(changes/README.md).\n"
            "사용자에게 보이는 변화가 없으면 PR 에 skip-changelog 라벨을 붙입니다.",
            file=sys.stderr,
        )
        return 1
    print(f"ok — 조각 {len(added_fragments)}개" + ("" if touches_src else " (src/ 변경 없음)"))
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("check")
    pr = sub.add_parser("check-pr")
    pr.add_argument("base")
    sub.add_parser("preview")
    rel = sub.add_parser("release")
    rel.add_argument("version")
    rel.add_argument("--date", default=dt.date.today().isoformat())
    a = ap.parse_args(argv)

    try:
        if a.cmd == "check":
            n = len(fragment_paths())
            collect()
            print(f"ok — 조각 {n}개")
            return 0
        if a.cmd == "check-pr":
            collect()
            return check_pr(a.base)
        if a.cmd == "preview":
            _, body, _ = merged_unreleased(CHANGELOG.read_text(encoding="utf-8"))
            print(body)
            return 0
        used = release(a.version, a.date)
    except FragmentError as e:
        print(e, file=sys.stderr)
        return 1
    print(f"CHANGELOG.md 에 [{a.version}] - {a.date} 를 만들고 조각 {len(used)}개를 지웠습니다")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
