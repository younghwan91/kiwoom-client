"""ARCHITECTURE.md 의 환경변수 표가 ``src/`` 가 읽는 이름과 같은지 본다."""

from __future__ import annotations

import re
from pathlib import Path

from kiwoom_client import config

ROOT = Path(__file__).resolve().parent.parent


def test_architecture_lists_every_environment_variable():
    text = (ROOT / "ARCHITECTURE.md").read_text(encoding="utf-8")
    section = text.split("### 환경변수\n", 1)[1].split("\n## ", 1)[0]
    rows = [line for line in section.splitlines() if line.startswith("| `")]
    documented = {name for row in rows for name in re.findall(r"KIWOOM_[A-Z_]+", row.split("|")[1])}
    defined = {v for k, v in vars(config).items() if k.startswith("ENV_") and isinstance(v, str)}
    assert documented == defined
