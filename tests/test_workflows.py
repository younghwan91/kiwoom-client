"""git flow(작업 PR → develop, main 은 릴리스)에 워크플로가 맞물려 있는지 본다."""

from __future__ import annotations

import os
import re
import shutil
import subprocess
import sys
import textwrap
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
WORKFLOWS = ROOT / ".github" / "workflows"


def _read(name: str) -> str:
    return (WORKFLOWS / name).read_text(encoding="utf-8")


@pytest.mark.parametrize("name", ["ci.yml", "changelog.yml"])
def test_pull_request_checks_cover_develop(name):
    block = _read(name).split("pull_request:", 1)[1]
    assert re.search(r"branches: \[(.*?)\]", block).group(1) == "main, develop"


def test_dependabot_targets_develop():
    text = (ROOT / ".github" / "dependabot.yml").read_text(encoding="utf-8")
    ecosystems = text.count("- package-ecosystem:")
    assert ecosystems and text.count("target-branch: develop") == ecosystems


def test_publish_checks_the_tag_before_uploading():
    text = _read("publish.yml")
    upload = text.index("pypa/gh-action-pypi-publish")
    assert 0 < text.index('"v$version"') < upload
    assert 0 < text.index("--is-ancestor") < upload


def _identity(repo: Path, rev_range: str) -> int:
    script = textwrap.dedent(_read("commit-identity.yml").split("        run: |\n", 1)[1])
    head, tail = script.split("# PR이면", 1)
    script = f'{head}RANGE="{rev_range}"\n' + tail.split("\nfi\n", 1)[1]
    env = {**os.environ, "ALLOWED_EMAILS": "ok@example.com\n"}
    return subprocess.run(["bash", "-c", script], cwd=repo, env=env, capture_output=True).returncode


@pytest.mark.skipif(sys.platform == "win32" or not shutil.which("bash"), reason="bash 스크립트")
def test_identity_check_fails_on_a_bad_email_or_unreadable_range(tmp_path):
    def commit(email: str) -> None:
        who = {f"GIT_{r}_{k}": v for r in ("AUTHOR", "COMMITTER")
               for k, v in (("NAME", "t"), ("EMAIL", email))}  # fmt: skip
        command = ["git", "-c", "core.hooksPath=/dev/null", "-c", "commit.gpgsign=false",
                   "commit", "-q", "--allow-empty", "-m", "t"]  # fmt: skip
        subprocess.run(command, cwd=tmp_path, env={**os.environ, **who}, check=True)

    subprocess.run(["git", "init", "-q"], cwd=tmp_path, check=True)
    commit("ok@example.com")
    commit("ok@example.com")
    assert _identity(tmp_path, "HEAD~1..HEAD") == 0
    commit("other@example.com")
    assert _identity(tmp_path, "HEAD~1..HEAD") == 1
    assert _identity(tmp_path, "0123456789012345678901234567890123456789..HEAD") != 0
