"""Shell completion scripts generated from an argparse parser.

``kiwoom completion bash`` and ``kiwoom-client-mcp completion zsh`` print a
script built from the live parser, so a new subcommand, option or choice is
completed as soon as it is added — there is no second list to keep in sync.
Standard library only: no ``argcomplete``, no network, no keys.

What is completed, per subcommand path:

- subcommand names (with their help text in fish);
- option strings (``--mock``, ``-n``);
- option values: ``choices``, a file name for options marked with
  :func:`complete_files`, or the words given to :func:`complete_words`;
- positional values: ``choices`` or :func:`complete_words` words.

Shells: ``bash``; ``zsh`` (the bash script through zsh's built-in
``bashcompinit``); ``fish``; ``powershell`` (``Register-ArgumentCompleter
-Native``).
"""

from __future__ import annotations

import argparse
import re
from collections.abc import Callable, Iterable
from dataclasses import dataclass, field

__all__ = ["SHELLS", "add_completion_command", "complete_files", "complete_words", "render"]

#: Shells :func:`render` can write a script for.
SHELLS: tuple[str, ...] = ("bash", "zsh", "fish", "powershell")

_HINT_ATTR = "_kiwoom_completion"
_FILE = "file"
# Words end up unquoted in case patterns and word lists; anything else would need
# per-shell escaping, so the generator refuses it instead.
_SAFE_WORD = re.compile(r"^[A-Za-z0-9_.,:/+=@-]+$")

WordSource = Iterable[str] | Callable[[], Iterable[str]]


def complete_words(action: argparse.Action, words: WordSource) -> argparse.Action:
    """Complete this argument's value from ``words``.

    Args:
        action: The action ``add_argument`` returned.
        words: The candidate words, or a zero-argument callable that returns
            them (called only when a script is rendered, so a costly lookup
            does not slow down normal runs).

    Returns:
        ``action``, for chaining.
    """
    setattr(action, _HINT_ATTR, words)
    return action


def complete_files(action: argparse.Action) -> argparse.Action:
    """Complete this argument's value as a file path.

    Args:
        action: The action ``add_argument`` returned.

    Returns:
        ``action``, for chaining.
    """
    setattr(action, _HINT_ATTR, _FILE)
    return action


@dataclass
class _Option:
    flags: list[str]
    help: str
    takes_value: bool
    words: list[str] = field(default_factory=list)
    files: bool = False


@dataclass
class _Command:
    path: str  # "" for the program itself, else subcommand names joined by spaces
    options: list[_Option] = field(default_factory=list)
    subcommands: dict[str, str] = field(default_factory=dict)  # name -> help
    positional_words: list[str] = field(default_factory=list)


def _hint(action: argparse.Action) -> tuple[list[str], bool]:
    """The value words and the file flag for one action."""
    hint = getattr(action, _HINT_ATTR, None)
    if hint == _FILE:
        return [], True
    if hint is not None:
        source = hint() if callable(hint) else hint
        return _checked(source), False
    if action.choices is not None and not isinstance(action, argparse._SubParsersAction):
        return _checked(str(c) for c in action.choices), False
    return [], False


def _checked(words: Iterable[str]) -> list[str]:
    """Deduplicated words, in order, each safe to place unquoted in a script.

    Raises:
        ValueError: For a word with spaces, quotes or other shell syntax.
    """
    out: list[str] = []
    for word in words:
        if not _SAFE_WORD.match(word):
            raise ValueError(f"completion word {word!r} needs shell quoting; not supported")
        if word not in out:
            out.append(word)
    return out


def _help_text(text: str | None) -> str:
    """One line of help, ``%%`` unescaped, ``argparse.SUPPRESS`` dropped."""
    if not text or text == argparse.SUPPRESS:
        return ""
    return " ".join(text.replace("%%", "%").split())


def _walk(parser: argparse.ArgumentParser, path: str = "") -> list[_Command]:
    """Every command reachable from ``parser``, depth first, the parser itself first.

    Args:
        parser: The parser to describe.
        path: Its subcommand path (``""`` for the top-level parser).

    Returns:
        One :class:`_Command` per parser.
    """
    command = _Command(path)
    children: list[_Command] = []
    for action in parser._actions:
        if isinstance(action, argparse._SubParsersAction):
            helps = {a.dest: _help_text(a.help) for a in action._choices_actions}
            for name, sub in action.choices.items():
                command.subcommands[name] = helps.get(name, "")
                children.extend(_walk(sub, f"{path} {name}".strip()))
            continue
        words, files = _hint(action)
        if action.option_strings:
            if action.help == argparse.SUPPRESS:
                continue
            command.options.append(
                _Option(
                    flags=list(action.option_strings),
                    help=_help_text(action.help),
                    takes_value=action.nargs != 0,
                    words=words,
                    files=files,
                )
            )
        else:
            command.positional_words.extend(w for w in words if w not in command.positional_words)
    return [command, *children]


def _function_name(prog: str) -> str:
    return "_" + re.sub(r"\W", "_", prog) + "_complete"


def _case_keys(keys: Iterable[str]) -> str:
    return "|".join(f'"{k}"' for k in keys)


# --- bash / zsh -----------------------------------------------------------------


def _bash(prog: str, commands: list[_Command], header: str) -> str:
    fn = _function_name(prog)
    takes = [f"{c.path}|{f}" for c in commands for o in c.options if o.takes_value for f in o.flags]
    transitions = [
        (f"{c.path}|{name}", f"{c.path} {name}".strip()) for c in commands for name in c.subcommands
    ]
    lines = [
        header,
        f"{fn}() {{",
        '    local cur="${COMP_WORDS[COMP_CWORD]}" path="" words="" w i skip=0',
        "    for ((i = 1; i < COMP_CWORD; i++)); do",
        '        w="${COMP_WORDS[i]}"',
        "        if ((skip)); then skip=0; continue; fi",
        '        case "$path|$w" in',
    ]
    if takes:
        lines.append(f"            {_case_keys(takes)}) skip=1; continue ;;")
    lines += [f'            "{key}") path="{target}" ;;' for key, target in transitions]
    lines += [
        "        esac",
        "    done",
        "    if ((skip)); then",
        '        case "$path|${COMP_WORDS[COMP_CWORD-1]}" in',
    ]
    bodies: dict[str, list[str]] = {}  # one case arm per distinct action, e.g. every --env-file
    for c in commands:
        for o in c.options:
            if o.files:
                body = (
                    "type compopt &>/dev/null && compopt -o filenames\n"
                    '                COMPREPLY=($(compgen -f -- "$cur")) ;;'
                )
            elif o.words:
                body = f'COMPREPLY=($(compgen -W "{" ".join(o.words)}" -- "$cur")) ;;'
            else:
                continue
            bodies.setdefault(body, []).extend(f"{c.path}|{f}" for f in o.flags)
    for body, keys in bodies.items():
        lines.append(f"            {_case_keys(keys)})")
        lines.append(f"                {body}")
    lines += [
        "        esac",
        "        return 0",
        "    fi",
        '    if [[ "$cur" == -* ]]; then',
        '        case "$path" in',
    ]
    for c in commands:
        flags = [f for o in c.options for f in o.flags]
        if flags:
            lines.append(f'            "{c.path}") words="{" ".join(flags)}" ;;')
    lines += [
        "        esac",
        "    else",
        '        case "$path" in',
    ]
    for c in commands:
        words = [*c.subcommands, *c.positional_words]
        if words:
            lines.append(f'            "{c.path}") words="{" ".join(words)}" ;;')
    lines += [
        "        esac",
        "    fi",
        '    COMPREPLY=($(compgen -W "$words" -- "$cur"))',
        "}",
        f"complete -F {fn} {prog}",
        "",
    ]
    return "\n".join(lines)


def _zsh(prog: str, commands: list[_Command], header: str) -> str:
    bash = _bash(prog, commands, "# (bash completion, run through zsh's bashcompinit)")
    return "\n".join(
        [
            header,
            "(( $+functions[compdef] )) || { autoload -U +X compinit && compinit; }",
            "autoload -U +X bashcompinit && bashcompinit",
            bash,
        ]
    )


# --- fish -----------------------------------------------------------------------


def _fish_quote(text: str) -> str:
    return "'" + text.replace("\\", "\\\\").replace("'", "\\'") + "'"


def _fish(prog: str, commands: list[_Command], header: str) -> str:
    fn = _function_name(prog)
    takes = [f"{c.path}|{f}" for c in commands for o in c.options if o.takes_value for f in o.flags]
    lines = [
        header,
        f"function {fn}_path",
        "    set -l tokens (commandline -opc)",
        "    set -e tokens[1]",
        "    set -l path ''",
        "    set -l skip 0",
        "    for tok in $tokens",
        "        if test $skip -eq 1",
        "            set skip 0",
        "            continue",
        "        end",
        '        switch "$path|$tok"',
    ]
    if takes:
        lines.append("            case " + " ".join(_fish_quote(k) for k in takes))
        lines.append("                set skip 1")
    for c in commands:
        for name in c.subcommands:
            lines.append(f"            case {_fish_quote(f'{c.path}|{name}')}")
            lines.append(f"                set path {_fish_quote(f'{c.path} {name}'.strip())}")
    lines += [
        "        end",
        "    end",
        '    echo "$path"',
        "end",
        "",
        f"function {fn}_at",
        f"    set -l path ({fn}_path)",
        '    test "$path" = "$argv[1]"',
        "end",
        "",
        f"complete -c {prog} -f",
    ]
    for c in commands:
        cond = f"-n {_fish_quote(f'{fn}_at {_fish_quote(c.path)}')}"
        for name, help_ in c.subcommands.items():
            desc = f" -d {_fish_quote(help_)}" if help_ else ""
            lines.append(f"complete -c {prog} {cond} -a {name}{desc}")
        if c.positional_words:
            lines.append(
                f"complete -c {prog} {cond} -a {_fish_quote(' '.join(c.positional_words))}"
            )
        for o in c.options:
            spec = []
            for flag in o.flags:
                if flag.startswith("--"):
                    spec.append(f"-l {flag[2:]}")
                elif len(flag) == 2:
                    spec.append(f"-s {flag[1:]}")
                else:
                    spec.append(f"-o {flag[1:]}")
            if o.files:
                spec.append("-r -F")
            elif o.words:
                spec.append(f"-x -a {_fish_quote(' '.join(o.words))}")
            elif o.takes_value:
                spec.append("-x")
            if o.help:
                spec.append(f"-d {_fish_quote(o.help)}")
            lines.append(f"complete -c {prog} {cond} {' '.join(spec)}")
    lines.append("")
    return "\n".join(lines)


# --- PowerShell -----------------------------------------------------------------


def _ps_list(words: Iterable[str]) -> str:
    return "@(" + ", ".join(f"'{w}'" for w in words) + ")"


def _powershell(prog: str, commands: list[_Command], header: str) -> str:
    takes = [f"{c.path}|{f}" for c in commands for o in c.options if o.takes_value for f in o.flags]
    lines = [
        header,
        f"Register-ArgumentCompleter -Native -CommandName '{prog}' -ScriptBlock {{",
        "    param($wordToComplete, $commandAst, $cursorPosition)",
        "    $ordinal = [System.StringComparer]::Ordinal",
        "    $takes = [System.Collections.Generic.HashSet[string]]::new($ordinal)",
    ]
    lines += [f"    [void]$takes.Add('{k}')" for k in takes]
    lines.append(
        "    $next = [System.Collections.Generic.Dictionary[string,string]]::new($ordinal)"
    )
    for c in commands:
        for name in c.subcommands:
            lines.append(f"    $next['{c.path}|{name}'] = '{f'{c.path} {name}'.strip()}'")
    lines.append(
        "    $values = [System.Collections.Generic.Dictionary[string,object]]::new($ordinal)"
    )
    for c in commands:
        for o in c.options:
            if o.takes_value:
                value = "'file'" if o.files else _ps_list(o.words)
                for f in o.flags:
                    lines.append(f"    $values['{c.path}|{f}'] = {value}")
    lines.append(
        "    $options = [System.Collections.Generic.Dictionary[string,object]]::new($ordinal)"
    )
    lines.append(
        "    $words = [System.Collections.Generic.Dictionary[string,object]]::new($ordinal)"
    )
    for c in commands:
        lines.append(
            f"    $options['{c.path}'] = {_ps_list(f for o in c.options for f in o.flags)}"
        )
        lines.append(f"    $words['{c.path}'] = {_ps_list([*c.subcommands, *c.positional_words])}")
    lines += [
        "    $tokens = @($commandAst.CommandElements |",
        "        Where-Object { $_.Extent.EndOffset -lt $cursorPosition -or",
        "            ($_.Extent.EndOffset -eq $cursorPosition -and $wordToComplete -eq '') } |",
        "        ForEach-Object { $_.ToString() })",
        "    $path = ''",
        "    $skip = $false",
        "    $last = $null",
        "    foreach ($tok in ($tokens | Select-Object -Skip 1)) {",
        "        if ($skip) { $skip = $false; $last = $null; continue }",
        '        $key = "$path|$tok"',
        "        if ($takes.Contains($key)) { $skip = $true; $last = $key; continue }",
        "        if ($next.ContainsKey($key)) { $path = $next[$key] }",
        "    }",
        "    if ($skip) {",
        "        $candidates = $values[$last]",
        "        # 'file': return nothing so PowerShell falls back to its own path completion",
        "        if ($candidates -is [string]) { return }",
        "    } elseif ($wordToComplete.StartsWith('-')) {",
        "        $candidates = $options[$path]",
        "    } else {",
        "        $candidates = $words[$path]",
        "    }",
        "    $cmp = [System.StringComparison]::Ordinal",
        "    $candidates | Where-Object { $_.StartsWith($wordToComplete, $cmp) } |",
        "        ForEach-Object {",
        "            [System.Management.Automation.CompletionResult]::new(",
        "                $_, $_, 'ParameterValue', $_)",
        "        }",
        "}",
        "",
    ]
    return "\n".join(lines)


_RENDERERS: dict[str, Callable[[str, list[_Command], str], str]] = {
    "bash": _bash,
    "zsh": _zsh,
    "fish": _fish,
    "powershell": _powershell,
}

_INSTALL = {
    "bash": 'eval "$({prog} completion bash)"   # ~/.bashrc',
    "zsh": 'eval "$({prog} completion zsh)"    # ~/.zshrc',
    "fish": "{prog} completion fish > ~/.config/fish/completions/{prog}.fish",
    "powershell": "{prog} completion powershell | Out-String | Invoke-Expression   # $PROFILE",
}


def render(parser: argparse.ArgumentParser, shell: str) -> str:
    """The completion script for ``parser`` in ``shell``.

    Args:
        parser: The program's top-level parser; ``parser.prog`` is the
            command name the script registers.
        shell: One of :data:`SHELLS`.

    Returns:
        The script text, ending with a newline.

    Raises:
        ValueError: For an unknown shell, or a completion word that would
            need shell quoting.
    """
    if shell not in _RENDERERS:
        raise ValueError(f"unknown shell {shell!r}; expected one of {', '.join(SHELLS)}")
    prog = parser.prog
    if not _SAFE_WORD.match(prog):
        raise ValueError(f"program name {prog!r} needs shell quoting; not supported")
    header = (
        f"# {shell} completion for {prog} — generated by `{prog} completion {shell}`.\n"
        f"# Install: {_INSTALL[shell].format(prog=prog)}"
    )
    return _RENDERERS[shell](prog, _walk(parser), header)


def add_completion_command(
    subparsers: argparse._SubParsersAction[argparse.ArgumentParser], prog: str
) -> argparse.ArgumentParser:
    """Add the ``completion <shell>`` subcommand.

    Args:
        subparsers: The program's ``add_subparsers()`` result.
        prog: The command name, for the help text.

    Returns:
        The new subparser; its ``shell`` destination names the shell.
    """
    p = subparsers.add_parser(
        "completion",
        help="셸 자동완성 스크립트 출력 (bash·zsh·fish·powershell, 키 불필요)",
        description=(
            "셸 자동완성 스크립트를 stdout 에 출력합니다. 키·네트워크가 필요 없습니다. 예:\n"
            + "\n".join(f"  {_INSTALL[s].format(prog=prog)}" for s in SHELLS)
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    p.add_argument("shell", choices=SHELLS, help="셸 종류")
    return p
