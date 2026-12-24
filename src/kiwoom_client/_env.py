"""Read Kiwoom credentials from the environment or a ``.env`` file.

Backs ``KiwoomAPI.from_env()`` / ``AsyncKiwoomAPI.from_env()``. The variable
names match the MCP server (``KIWOOM_APP_KEY``, ``KIWOOM_APP_SECRET``,
``KIWOOM_IS_MOCK``) so one ``.env`` drives both.

The ``.env`` parser is deliberately small — ``KEY=VALUE`` lines, optional
``export`` prefix, single/double quotes, ``#`` comments — so the package keeps
its two runtime dependencies.
"""

from __future__ import annotations

import logging
import os
import re
from collections.abc import Mapping
from pathlib import Path
from typing import NamedTuple

from kiwoom_client._redact import masked_repr

# The variable names are defined (and documented) in kiwoom_client.config;
# importing them here keeps ``kiwoom_client._env.ENV_APP_KEY`` & co. working.
from kiwoom_client.config import ENV_APP_KEY, ENV_APP_SECRET, ENV_IS_MOCK, ENV_TOKEN_CACHE

logger = logging.getLogger("kiwoom_client")

_TRUE = frozenset({"1", "true", "yes", "y", "on"})
_FALSE = frozenset({"0", "false", "no", "n", "off"})


class EnvCredentials(NamedTuple):
    """Credentials and settings resolved by :func:`resolve_credentials`.

    Attributes:
        app_key: ``KIWOOM_APP_KEY``.
        app_secret: ``KIWOOM_APP_SECRET``.
        is_mock: True for the mock-trading server, False for the live one.
        token_cache: ``KIWOOM_TOKEN_CACHE`` path, or None.
    """

    app_key: str
    app_secret: str
    is_mock: bool
    #: ``KIWOOM_TOKEN_CACHE`` — path of the on-disk token cache, or None.
    token_cache: str | None = None

    def __repr__(self) -> str:
        """The fields with the key masked and the secret hidden."""
        return masked_repr(self)


def read_env_file(path: str | os.PathLike[str]) -> dict[str, str]:
    """Parse a ``.env`` file into a dict.

    Supports ``KEY=VALUE``, ``export KEY=VALUE``, values wrapped in single or
    double quotes, full-line ``#`` comments and `` #`` trailing comments
    (after an unquoted value or a closing quote; ``#`` inside quotes is kept).
    Variable expansion (``${OTHER}``) is not performed.
    A UTF-8 BOM is ignored; lines without ``=`` or with an empty key are
    skipped, and a later line wins over an earlier one with the same key.

    Args:
        path: Path of the ``.env`` file.

    Returns:
        The parsed ``{name: value}`` pairs.

    Raises:
        FileNotFoundError: If ``path`` does not exist.
    """
    values: dict[str, str] = {}
    text = Path(path).read_text(encoding="utf-8-sig")
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        line = re.sub(r"^export\s+", "", line)
        key, sep, value = line.partition("=")
        key = key.strip()
        if not sep or not key:
            continue
        values[key] = _unquote(value)
    return values


def _unquote(value: str) -> str:
    """One ``.env`` value without its quotes or trailing `` #`` comment.

    ``"v" # note`` is ``v``: the comment after a closing quote is cut before
    the quotes are taken off, while ``#`` inside the quotes stays
    (``"a # b"`` is ``a # b``). Unquoted values lose a ``#`` comment that
    follows a space or tab, so ``KEY= # note`` is empty; lone or mismatched
    quotes are kept as written.

    Args:
        value: The text after ``=``.

    Returns:
        The value.
    """
    comment = re.search(r"\s#", value)
    unquoted = (value[: comment.start()] if comment else value).strip()
    value = value.strip()
    if value[:1] in ("'", '"'):
        close = value.find(value[0], 1)
        if close != -1:
            rest = value[close + 1 :]
            if not rest or (rest[0].isspace() and rest.lstrip().startswith("#")):
                return value[1:close]
    if len(value) >= 2 and value[0] == value[-1] and value[0] in ("'", '"'):
        return value[1:-1]
    return unquoted


def parse_bool(value: str, name: str = ENV_IS_MOCK) -> bool:
    """Parse a boolean environment value strictly.

    Accepts ``true/false``, ``1/0``, ``yes/no``, ``y/n``, ``on/off`` (any case).
    Anything else raises instead of silently meaning "live trading".

    Args:
        value: The raw value; surrounding whitespace is ignored.
        name: Variable name used in the error message.

    Returns:
        The parsed boolean.

    Raises:
        ValueError: If the value is not a recognised boolean.
    """
    lowered = value.strip().lower()
    if lowered in _TRUE:
        return True
    if lowered in _FALSE:
        return False
    raise ValueError(
        f"{name}={value!r} 를 해석할 수 없습니다. true/false (또는 1/0, yes/no) 로 지정하세요."
    )


def resolve_credentials(
    env_file: str | os.PathLike[str] | None = None,
    *,
    is_mock: bool | None = None,
    environ: Mapping[str, str] | None = None,
) -> EnvCredentials:
    """Collect app key, secret and the mock flag.

    Process environment variables win over the ``.env`` file (same rule as
    python-dotenv), and an explicit ``is_mock`` argument wins over both.

    When ``KIWOOM_IS_MOCK`` is set nowhere and ``is_mock`` is not passed, the
    result is ``is_mock=False`` — the **live** server, the same default as the
    ``KiwoomAPI`` constructor and the MCP server — and a warning is logged.

    Args:
        env_file: Optional ``.env`` file read as a fallback for variables that
            are unset or blank in the environment.
        is_mock: Explicit server choice; overrides ``KIWOOM_IS_MOCK``.
        environ: Mapping to read instead of ``os.environ`` (for tests).

    Returns:
        The resolved credentials, with ``token_cache`` from
        ``KIWOOM_TOKEN_CACHE`` (None if unset).

    Raises:
        FileNotFoundError: If ``env_file`` is given but does not exist.
        ValueError: If the key/secret are missing or ``KIWOOM_IS_MOCK`` is not
            a recognised boolean.
    """
    source = os.environ if environ is None else environ
    file_values = read_env_file(env_file) if env_file is not None else {}

    def lookup(name: str) -> str | None:
        """The stripped value of ``name`` (environment first), or None if blank."""
        value = source.get(name)
        if value is None or not value.strip():
            value = file_values.get(name)
        if value is None or not value.strip():
            return None
        return value.strip()

    app_key = lookup(ENV_APP_KEY)
    app_secret = lookup(ENV_APP_SECRET)
    missing = [
        name
        for name, value in ((ENV_APP_KEY, app_key), (ENV_APP_SECRET, app_secret))
        if value is None
    ]
    if missing:
        where = "환경변수" + (f" 또는 {os.fspath(env_file)}" if env_file is not None else "")
        raise ValueError(f"{', '.join(missing)} 가 {where} 에 없습니다.")
    assert app_key is not None and app_secret is not None

    if is_mock is None:
        raw_mock = lookup(ENV_IS_MOCK)
        if raw_mock is None:
            logger.warning(
                "%s 가 설정되지 않아 실전투자 서버(api.kiwoom.com)에 연결합니다. "
                "모의투자라면 %s=true 로 지정하세요.",
                ENV_IS_MOCK,
                ENV_IS_MOCK,
            )
            is_mock = False
        else:
            is_mock = parse_bool(raw_mock)

    return EnvCredentials(app_key, app_secret, is_mock, lookup(ENV_TOKEN_CACHE))
