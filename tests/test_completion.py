"""Shell completion for ``kiwoom`` and ``kiwoom-client-mcp`` (``completion <shell>``).

The scripts are generated from the argparse parsers; these tests walk the same
parsers independently and require every subcommand, option and choice to show up,
so a parser change the generator misses fails here. Shell syntax is checked with
the real shells when they are installed.
"""

from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys

import pytest

from kiwoom_client import _completion, cli
from kiwoom_client.mcp import cli as mcp_cli

PROGRAMS = {"kiwoom": cli.build_parser, "kiwoom-client-mcp": mcp_cli.build_parser}


def _script(prog: str, shell: str, capsys) -> str:
    """Run the real entry point, as a user would, and return stdout."""
    if prog == "kiwoom":
        assert cli.main(["completion", shell]) == 0
    else:
        mcp_cli.main(["completion", shell])
    return capsys.readouterr().out


def _parsers(parser: argparse.ArgumentParser):
    """Yield ``(subcommand names, parser)`` for the parser and every subparser."""
    yield [], parser
    for action in parser._actions:
        if isinstance(action, argparse._SubParsersAction):
            for name, sub in action.choices.items():
                for names, p in _parsers(sub):
                    yield [name, *names], p


@pytest.fixture(autouse=True)
def _no_keys(monkeypatch):
    for var in ("KIWOOM_APP_KEY", "KIWOOM_APP_SECRET", "KIWOOM_IS_MOCK", "KIWOOM_MCP_DEMO"):
        monkeypatch.delenv(var, raising=False)


@pytest.mark.parametrize("shell", _completion.SHELLS)
@pytest.mark.parametrize("prog", PROGRAMS)
def test_script_covers_every_subcommand_option_and_choice(prog, shell, capsys, httpx_mock):
    script = _script(prog, shell, capsys)
    assert prog in script
    seen = 0
    for names, parser in _parsers(PROGRAMS[prog]()):
        for name in names:
            assert name in script, f"{prog} {shell}: subcommand {name!r} missing"
        for action in parser._actions:
            if isinstance(action, argparse._SubParsersAction):
                continue
            for flag in action.option_strings:
                token = flag
                if shell == "fish":  # fish spells options -l name / -s n
                    token = f"-l {flag[2:]}" if flag.startswith("--") else f"-s {flag[1:]}"
                assert token in script, f"{prog} {shell} {names}: option {flag!r} missing"
                seen += 1
            for choice in action.choices or ():
                assert str(choice) in script, f"{prog} {shell} {names}: choice {choice!r} missing"
    assert seen > 10
    assert not httpx_mock.get_requests()  # no network, no token


def test_completion_is_a_subcommand_of_both_programs():
    for build in PROGRAMS.values():
        assert "completion" in build()._subparsers._group_actions[0].choices


def test_endpoints_query_completes_api_ids_and_methods(capsys):
    script = _script("kiwoom", "bash", capsys)
    assert "ka10081" in script and "chart.stock_daily_chart" in script


def test_mcp_toolsets_complete_toolset_names(capsys):
    script = _script("kiwoom-client-mcp", "fish", capsys)
    assert "all market chart" in script or "'all " in script
    assert "claude-code" in script  # config client choices


def test_unknown_shell_is_a_usage_error(capsys):
    with pytest.raises(SystemExit) as exc:
        cli.main(["completion", "tcsh"])
    assert exc.value.code == 2


def test_render_rejects_words_needing_quotes():
    parser = argparse.ArgumentParser(prog="x")
    _completion.complete_words(parser.add_argument("--q"), ["two words"])
    with pytest.raises(ValueError, match="quoting"):
        _completion.render(parser, "bash")
    with pytest.raises(ValueError, match="unknown shell"):
        _completion.render(argparse.ArgumentParser(prog="x"), "tcsh")


def test_nested_subcommands_are_walked():
    parser = argparse.ArgumentParser(prog="x")
    sub = parser.add_subparsers(dest="a")
    inner = sub.add_parser("outer").add_subparsers(dest="b")
    inner.add_parser("inner").add_argument("--deep", choices=["p", "q"])
    script = _completion.render(parser, "bash")
    assert '"outer|inner") path="outer inner"' in script
    assert '"outer inner|--deep"' in script


def test_completion_works_as_a_subprocess_without_keys():
    out = subprocess.run(
        [sys.executable, "-m", "kiwoom_client", "completion", "bash"],
        capture_output=True,
        text=True,
        check=True,
        env={k: v for k, v in os.environ.items() if not k.startswith("KIWOOM_")},
    )
    assert "complete -F _kiwoom_complete kiwoom" in out.stdout


# --- the real shells --------------------------------------------------------------

_POSIX = sys.platform != "win32"
BASH = shutil.which("bash") if _POSIX else None
ZSH = shutil.which("zsh") if _POSIX else None
FISH = shutil.which("fish") if _POSIX else None
PWSH = shutil.which("pwsh")


@pytest.mark.skipif(not BASH, reason="bash not installed")
@pytest.mark.parametrize("prog", PROGRAMS)
def test_bash_syntax(prog, tmp_path, capsys):
    path = tmp_path / "c.bash"
    path.write_text(_script(prog, "bash", capsys), encoding="utf-8")
    subprocess.run([BASH, "-n", str(path)], check=True)


def _bash_complete(script: str, words: list[str], tmp_path) -> list[str]:
    """Source ``script`` in bash and return COMPREPLY for the command line ``words``.

    The last word is the one being completed.
    """
    path = tmp_path / "c.bash"
    path.write_text(script, encoding="utf-8")
    fn = script.split("complete -F ", 1)[1].split()[0]
    quoted = " ".join("'" + w.replace("'", "'\\''") + "'" for w in words)
    probe = (
        f"source '{path}'; COMP_WORDS=({quoted}); COMP_CWORD={len(words) - 1}; "
        f'{fn}; printf "%s\\n" "${{COMPREPLY[@]}}"'
    )
    out = subprocess.run(
        [BASH, "-c", probe], capture_output=True, text=True, check=True, cwd=tmp_path
    )
    return [line for line in out.stdout.splitlines() if line]


@pytest.mark.skipif(not BASH, reason="bash not installed")
@pytest.mark.parametrize(
    ("words", "expected"),
    [
        (["kiwoom", ""],
         ["quote", "chart", "balance", "find", "endpoints", "call", "profiles",
          "completion"]),
        (["kiwoom", "ch"], ["chart"]),
        # call offers read-only targets only: never the order module's methods.
        (["kiwoom", "call", "order.b"], []),
        (["kiwoom", "call", "kt1000"], []),
        (["kiwoom", "call", "us.order."], ["us.order.orderable_quantity"]),
        (["kiwoom", "call", "chart.stock_d"], ["chart.stock_daily_chart"]),
        (["kiwoom", "call", "ka10081", "--max"], ["--max-pages"]),
        (["kiwoom", "chart", "005930", "--mi"], ["--minute"]),
        (["kiwoom", "--demo", "balance", "--exchange", ""], ["KRX", "NXT"]),
        (
            ["kiwoom", "--env-file", ".env", "endpoints", "ka1008"],
            [
                "ka10080",
                "ka10081",
                "ka10082",
                "ka10083",
                "ka10084",
                "ka10085",
                "ka10086",
                "ka10087",
                "ka10088",
            ],
        ),
        (["kiwoom", "endpoints", "chart.stock_d"], ["chart.stock_daily_chart"]),
        (["kiwoom", "completion", "p"], ["powershell"]),
        (["kiwoom", "quote", "005930", "--format", "j"], ["json", "jsonl"]),
        (["kiwoom-client-mcp", "config", "claude-"], ["claude-code", "claude-desktop"]),
        (["kiwoom-client-mcp", "config", "codex", "--launcher", ""], ["uvx", "installed"]),
        (["kiwoom-client-mcp", "--toolsets", "char"], ["chart"]),
        (["kiwoom-client-mcp", "doctor", "--ch"], ["--check-auth"]),
    ],
)
def test_bash_completes(words, expected, tmp_path, capsys):
    script = _script(words[0], "bash", capsys)
    assert _bash_complete(script, words, tmp_path) == expected


@pytest.mark.skipif(not BASH, reason="bash not installed")
def test_bash_completes_env_file_as_a_path(tmp_path, capsys):
    (tmp_path / "my.env").write_text("", encoding="utf-8")
    script = _script("kiwoom", "bash", capsys)
    assert _bash_complete(script, ["kiwoom", "quote", "--env-file", "my."], tmp_path) == ["my.env"]


@pytest.mark.skipif(not ZSH, reason="zsh not installed")
@pytest.mark.parametrize("prog", PROGRAMS)
def test_zsh_script_loads(prog, tmp_path, capsys):
    path = tmp_path / "c.zsh"
    path.write_text(_script(prog, "zsh", capsys), encoding="utf-8")
    subprocess.run([ZSH, "-n", str(path)], check=True)
    # Loading it for real runs compinit + bashcompinit and registers the function.
    out = subprocess.run(
        [ZSH, "-f", "-c", f"source '{path}' && print -r -- ${{_comps[{prog}]}}"],
        capture_output=True,
        text=True,
        check=True,
        cwd=tmp_path,
        env={"PATH": "/usr/bin:/bin", "HOME": str(tmp_path)},
    )
    fn = "_" + prog.replace("-", "_") + "_complete"
    assert out.stdout.split() == ["_bash_complete", "-F", fn]


@pytest.mark.skipif(not FISH, reason="fish not installed")
@pytest.mark.parametrize("prog", PROGRAMS)
def test_fish_syntax(prog, tmp_path, capsys):
    path = tmp_path / "c.fish"
    path.write_text(_script(prog, "fish", capsys), encoding="utf-8")
    subprocess.run([FISH, "-n", str(path)], check=True)


@pytest.mark.skipif(not PWSH, reason="pwsh not installed")
@pytest.mark.parametrize("prog", PROGRAMS)
def test_powershell_syntax(prog, tmp_path, capsys):
    path = tmp_path / "c.ps1"
    path.write_text(_script(prog, "powershell", capsys), encoding="utf-8")
    check = (
        "$e = $null; [System.Management.Automation.Language.Parser]::ParseFile("
        f"'{path}', [ref]$null, [ref]$e) | Out-Null; if ($e) {{ $e; exit 1 }}"
    )
    subprocess.run([PWSH, "-NoProfile", "-Command", check], check=True)
