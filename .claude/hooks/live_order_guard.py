#!/usr/bin/env python3
"""PreToolUse(Bash) 가드 — 에이전트가 실계좌로 주문·토큰 폐기를 실행하지 못하게 한다.

왜: 이 PC 에 있는 키움 키(~/git/quant-airflow/.env)는 실전투자용이고, 같은 앱키로 데몬이 돈다.
`KiwoomAPI(...)` 기본값은 `is_mock=False`(실서버)라 키를 불러 `api.order.buy_order(...)` 를 부르면
그대로 실주문이 나간다. 라이브러리 가드(`KIWOOM_MCP_ALLOW_LIVE_ORDERS`)는 MCP 경로에만 있다.

막는 것: 코드를 실행하는 Bash 명령 중, 명령 본문이나 명령이 가리키는 .py 파일에
  (1) 주문 식별자(buy/sell/modify/cancel 주문 메서드, kt10000~kt10009, 금현물 kt50000~kt50003, /api/dostk/(crd)ordr,
      미국주식 ust200xx·/api/us/ordr, 환전 신청 request_exchange·ust31302) 또는
      토큰 폐기(logout(, revoke_token, /oauth2/revoke) 가 있고
  (2) 키를 불러오는 흔적(.env·--env-file·KIWOOM_APP_KEY·--profile·from_profile·from_keychain)
      이 있는 경우.
그리고 MCP 실주문 opt-in(KIWOOM_MCP_ALLOW_LIVE_ORDERS=true) 을 켜는 명령.
pytest 단위 테스트(pytest-httpx 목)는 키를 불러오지 않으니 걸리지 않는다.

bypass 모드에서도 PreToolUse 의 deny 는 먹힌다. 오류가 나면 조용히 통과한다.
"""

from __future__ import annotations

import json
import os
import re
import sys

ORDER = re.compile(
    r"\b(?:(?:gold_spot_|margin_)?(?:buy|sell|modify|cancel)_order)\b"
    r"|\bkt1000[0-9]\b|\bkt5000[0-3]\b|/api/dostk/(?:crd)?ordr\b"
    r"|\bust200[0-9]{2}\b|/api/us/ordr\b|\brequest_exchange\b|\bust31302\b"
    r"|\blogout\s*\(|\brevoke_token\b|/oauth2/revoke\b"
    # MCP 도구 이름(order_buy_order 는 `_` 때문에 위 \b 에 안 걸린다)과 서버를 직접 조립하는 코드.
    r"|\bplace_order\b|\b(?:credit_)?order_\w+_order\b|\ballow_live_orders\s*=\s*True\b"
)
# 프로필(--profile·from_profile)과 kiwoomcli 키체인(from_keychain)도 실키를 불러온다.
CREDS = re.compile(
    r"\.env(?![A-Za-z])|--env-file|KIWOOM_APP_KEY|KIWOOM_APP_SECRET"  # .env_live·.env2 도
    r"|--profile\b|\bfrom_profile\b|\bfrom_keychain\b|KIWOOM_PROFILES_FILE"
    r"|\bresolve_profile\s*\(|\bread_keychain\s*\("
)
EXECS = re.compile(r"\b(?:python3?|ipython|uv\s+run|uvx|pytest|kiwoom-client-mcp|curl|wget|http|httpie)\b")
# opt-in 을 '켜는' 위치만: 명령 앞 환경변수 대입이나 export. grep 패턴·커밋 메시지·문서 heredoc 은 아님.
MCP_LIVE = re.compile(r"(?:^|[;&|\n(]\s*|\bexport\s+|\benv\s+)(?:[A-Za-z_]\w*=\S*\s+)*KIWOOM_MCP_ALLOW_LIVE_ORDERS=['\"]?true", re.I)
# MCP 서버를 띄우거나 등록하는 명령이면 opt-in 이 어디에 있든(따옴표 안·`bash -c`·`-e VAR=`·`then` 뒤) 막는다.
MCP_SERVER = re.compile(r"kiwoom-client-mcp|kiwoom_client\.mcp|\bmcp\s+add")
MCP_LIVE_ANYWHERE = re.compile(r"KIWOOM_MCP_ALLOW_LIVE_ORDERS\s*=[\s\\'\"]*true", re.I)
HEREDOC = re.compile(r"<<-?\s*(['\"]?)(\w+)\1[^\n]*\n(.*?)\n\2(?:\n|$)", re.S)
# Windows 경로(`C:\Users\...\live.py`)도 잡도록 백슬래시·콜론 포함.
PYFILE = re.compile(r"(?:^|[\s'\"=])([\w./\\:~-]+\.py)\b")
CD = re.compile(r"\bcd\s+([^\s;&|]+)")

HOW = (
    " 실주문·토큰 폐기는 사용자만 한다 — 명령을 보여주고 사용자가 직접 `! <명령>` 으로 실행하게 하라."
    " 개발·검증은 pytest-httpx 목(단위 테스트)이나 조회 전용 스모크(주문 제외)로."
)


def deny(reason: str) -> None:
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "permissionDecision": "deny",
        "permissionDecisionReason": "[kiwoom live-order guard] " + reason + HOW,
    }}))  # ASCII escapes: a cp1252/cp949 console cannot fail to print it (fail-open)
    sys.exit(0)


def strip_heredocs(cmd: str) -> str:
    """파일에 쓰는 heredoc 본문을 지운다. 셸·파이썬에 먹이는 heredoc 은 명령이라 남긴다."""
    return HEREDOC.sub(lambda m: "" if not re.search(r"\b(?:bash|sh|python3?|uv\s+run)\b[^\n]*$", cmd[: m.start()].split("\n")[-1]) else m.group(0), cmd)


def strip_docs(cmd: str) -> str:
    """따옴표 안 글자와 파일에 쓰는 heredoc 본문을 지운다 — 명령이 아니라 글이다."""
    # `VAR='true'` 처럼 대입 값을 감싼 따옴표는 남긴다 — 지우면 opt-in 검사를 빠져나간다.
    return re.sub(r"(?<!=)'[^']*'|(?<!=)\"[^\"]*\"", "''", strip_heredocs(cmd))


def _cd_dirs(cmd: str, cwd: str) -> list[tuple[int, str]]:
    """명령 안 `cd <dir>` 마다 (끝 위치, 그 뒤 작업 디렉터리). 연속 cd 는 앞 cd 기준."""
    out, here = [], cwd
    for m in CD.finditer(cmd):
        here = os.path.normpath(os.path.join(here, os.path.expanduser(m.group(1).strip("'\""))))
        out.append((m.end(), here))
    return out


def script_text(cmd: str, cwd: str) -> str:
    """명령이 가리키는 .py 파일 내용.

    상대 경로는 그 경로 앞에 나온 마지막 `cd <dir>` 기준으로 먼저 푼다 — 실제로 실행될 파일이다
    (`cd <worktree> && uv run pytest tests/x.py` 가 세션 cwd 의 옛 파일로 막히지 않게).
    그 자리에 파일이 없으면 예전처럼 cwd 와 다른 `cd` 대상들에서도 찾는다.
    """
    cds = _cd_dirs(cmd, cwd)
    fallback = [cwd] + [d for _, d in cds] + [
        os.path.join(cwd, os.path.expanduser(m.group(1))) for m in CD.finditer(cmd)
    ]
    out = []
    for m in PYFILE.finditer(cmd):
        rel = os.path.expanduser(m.group(1))
        here = next((d for end, d in reversed(cds) if end <= m.start(1)), None)
        bases = ([here] if here else []) + [b for b in fallback if b != here]
        for base in ([""] if os.path.isabs(rel) else bases):
            p = os.path.join(base, rel)
            try:
                if os.path.isfile(p) and os.path.getsize(p) < 2_000_000:
                    with open(p, encoding="utf-8", errors="ignore") as f:
                        out.append(f.read())
                    break
            except OSError:
                pass
    return "\n".join(out)


def main() -> None:
    data = json.loads(sys.stdin.buffer.read().decode("utf-8"))  # whatever the locale
    if data.get("tool_name") != "Bash":
        return
    cmd = (data.get("tool_input") or {}).get("command") or ""
    bare = strip_heredocs(cmd)
    if MCP_LIVE.search(strip_docs(cmd)) or (
        MCP_SERVER.search(bare) and MCP_LIVE_ANYWHERE.search(bare)
    ):
        deny("MCP 실주문 opt-in(KIWOOM_MCP_ALLOW_LIVE_ORDERS=true)을 켜는 명령.")
    if not EXECS.search(cmd):
        return
    cwd = data.get("cwd") or os.getcwd()
    text = cmd + "\n" + script_text(cmd, cwd)
    m = ORDER.search(text)
    if m and CREDS.search(text):
        deny(f"실계좌 키를 불러 주문/토큰 폐기({m.group(0)})를 실행할 수 있는 명령.")


if __name__ == "__main__":
    try:
        main()
    except SystemExit:
        raise
    except Exception:
        pass
