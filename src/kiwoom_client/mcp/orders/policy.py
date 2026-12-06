"""Order-safety settings for the MCP server, read from the environment.

No ``mcp`` import here: the CLI validates these before the server starts.
Every setting can only add checks on top of the live-order opt-in guard.

The variable names and default values are defined in :mod:`kiwoom_client.config`
(``ENV_MCP_*``, ``ORDER_SAFETY``); the names below are kept as aliases.
"""

from __future__ import annotations

import os
from collections.abc import Mapping
from dataclasses import dataclass

from kiwoom_client._env import parse_bool
from kiwoom_client.config import (
    ENV_MCP_ALLOWED_STOCKS,
    ENV_MCP_AUDIT_LOG,
    ENV_MCP_DAILY_ORDER_LIMIT,
    ENV_MCP_DUPLICATE_WINDOW,
    ENV_MCP_MAX_ORDER_AMOUNT,
    ENV_MCP_MAX_ORDER_QTY,
    ENV_MCP_REQUIRE_CONFIRM,
    ORDER_SAFETY,
)

#: Require a ``confirm_token`` from ``order_preview`` on the raw TR order
#: tools (``order_*``, ``credit_order_*``). Default: true on live, false on mock.
#: The high-level tools (``place_order`` ...) always require one.
REQUIRE_CONFIRM_ENV = ENV_MCP_REQUIRE_CONFIRM  # "KIWOOM_MCP_REQUIRE_CONFIRM"

#: Seconds a confirmation token stays valid (120).
DEFAULT_CONFIRM_TTL = ORDER_SAFETY.confirm_ttl

#: Largest amount (원, price * quantity) of one new order or change.
MAX_ORDER_AMOUNT_ENV = ENV_MCP_MAX_ORDER_AMOUNT  # "KIWOOM_MCP_MAX_ORDER_AMOUNT"
#: Largest quantity (주) of one new order or change.
MAX_ORDER_QTY_ENV = ENV_MCP_MAX_ORDER_QTY  # "KIWOOM_MCP_MAX_ORDER_QTY"
#: Comma-separated stock codes orders may name; anything else is refused.
ALLOWED_STOCKS_ENV = ENV_MCP_ALLOWED_STOCKS  # "KIWOOM_MCP_ALLOWED_STOCKS"
#: Orders (new, change and cancel) this server process may send per day (KST).
DAILY_ORDER_LIMIT_ENV = ENV_MCP_DAILY_ORDER_LIMIT  # "KIWOOM_MCP_DAILY_ORDER_LIMIT"
#: Seconds within which the exact same order is refused as a duplicate. 0 = off.
DUPLICATE_WINDOW_ENV = ENV_MCP_DUPLICATE_WINDOW  # "KIWOOM_MCP_DUPLICATE_WINDOW"
DEFAULT_DUPLICATE_WINDOW = ORDER_SAFETY.duplicate_window  # 10
#: JSONL file every order attempt is appended to. ``off`` (or false/0/no/none)
#: turns it off.
AUDIT_LOG_ENV = ENV_MCP_AUDIT_LOG  # "KIWOOM_MCP_AUDIT_LOG"
DEFAULT_AUDIT_LOG = ORDER_SAFETY.audit_log  # "~/.kiwoom-client/mcp-audit.jsonl"
_OFF = frozenset({"off", "false", "0", "no", "none"})


def _bool(env: Mapping[str, str], name: str, default: bool) -> bool:
    """Read a boolean setting.

    Args:
        env: Environment mapping.
        name: Variable name.
        default: Value when the variable is unset or blank.

    Returns:
        The parsed boolean, or ``default``.

    Raises:
        ValueError: if the value is not a recognised boolean.
    """
    value = env.get(name, "")
    return parse_bool(value, name) if value.strip() else default


def _positive_int(env: Mapping[str, str], name: str) -> int | None:
    """Read an optional positive limit; ``,`` and ``_`` separators are allowed.

    Args:
        env: Environment mapping.
        name: Variable name.

    Returns:
        The limit, or ``None`` (no limit) when unset or blank.

    Raises:
        ValueError: if the value is not a positive integer.
    """
    value = env.get(name, "").strip().replace(",", "").replace("_", "")
    if not value:
        return None
    if not value.isdigit() or int(value) <= 0:
        raise ValueError(f"{name}={env.get(name)!r} 는 양의 정수여야 합니다 (비우면 제한 없음)")
    return int(value)


def _seconds(env: Mapping[str, str], name: str, default: int) -> int:
    """Read a non-negative number of seconds (0 = off).

    Args:
        env: Environment mapping.
        name: Variable name.
        default: Value when the variable is unset or blank.

    Returns:
        The seconds, or ``default``.

    Raises:
        ValueError: if the value is not a non-negative integer.
    """
    value = env.get(name, "").strip()
    if not value:
        return default
    if not value.isdigit():
        raise ValueError(f"{name}={env.get(name)!r} 는 0 이상의 정수(초)여야 합니다 (0 = 끔)")
    return int(value)


def _audit_path(env: Mapping[str, str]) -> str | None:
    """Read the audit log path from :data:`AUDIT_LOG_ENV`.

    Args:
        env: Environment mapping.

    Returns:
        :data:`DEFAULT_AUDIT_LOG` when unset or blank, ``None`` for an off
        value (``off``/``false``/``0``/``no``/``none``), otherwise the path.
    """
    value = env.get(AUDIT_LOG_ENV, "").strip()
    if not value:
        return DEFAULT_AUDIT_LOG
    if value.lower() in _OFF:
        return None
    return value


def _stocks(env: Mapping[str, str], name: str) -> frozenset[str] | None:
    """Read a comma-separated stock-code allowlist.

    Args:
        env: Environment mapping.
        name: Variable name.

    Returns:
        The upper-cased codes, or ``None`` (no restriction) when unset or blank.

    Raises:
        ValueError: if the value holds only separators and no code.
    """
    value = env.get(name, "")
    if not value.strip():
        return None
    codes = frozenset(c.strip().upper() for c in value.split(",") if c.strip())
    if not codes:
        raise ValueError(f"{name}={value!r} 에 종목코드가 없습니다 (비우면 제한 없음)")
    return codes


@dataclass(frozen=True)
class OrderPolicy:
    """What the order gate enforces. The defaults are the strict (live) ones.

    Attributes:
        require_confirm: Whether raw TR order tools need a ``confirm_token``.
        confirm_ttl: Seconds a confirmation token stays valid.
        max_order_amount: Largest amount (원) of one new order or change.
        max_order_qty: Largest quantity (주) of one new order or change.
        allowed_stocks: Stock codes orders may name.
        daily_order_limit: Orders this process may send per KST day.
        duplicate_window: Seconds within which the same order is refused.
        audit_log: Audit log path, or ``None`` for no log.
    """

    require_confirm: bool = True
    confirm_ttl: int = DEFAULT_CONFIRM_TTL
    #: ``None`` = no limit (the default for every limit below).
    max_order_amount: int | None = None
    max_order_qty: int | None = None
    allowed_stocks: frozenset[str] | None = None
    daily_order_limit: int | None = None
    #: Refuse the exact same order again within this many seconds (0 = off).
    duplicate_window: int = DEFAULT_DUPLICATE_WINDOW
    #: Audit log path; ``None`` = no log. (``from_env`` defaults to
    #: :data:`DEFAULT_AUDIT_LOG`; a bare ``OrderPolicy()`` writes nothing.)
    audit_log: str | None = None

    @classmethod
    def from_env(cls, *, is_mock: bool, env: Mapping[str, str] | None = None) -> OrderPolicy:
        """Read the ``KIWOOM_MCP_*`` order settings.

        ``confirm_ttl`` is not read from the environment; it keeps
        :data:`DEFAULT_CONFIRM_TTL`.

        Args:
            is_mock: Whether the server talks to the mock-trading server; sets
                the ``require_confirm`` default (on for live, off for mock).
            env: Environment to read; ``None`` reads ``os.environ``.

        Returns:
            The policy.

        Raises:
            ValueError: for a value that can't be parsed — the server refuses
                to start rather than guess.
        """
        source = os.environ if env is None else env
        return cls(
            require_confirm=_bool(source, REQUIRE_CONFIRM_ENV, not is_mock),
            max_order_amount=_positive_int(source, MAX_ORDER_AMOUNT_ENV),
            max_order_qty=_positive_int(source, MAX_ORDER_QTY_ENV),
            allowed_stocks=_stocks(source, ALLOWED_STOCKS_ENV),
            daily_order_limit=_positive_int(source, DAILY_ORDER_LIMIT_ENV),
            duplicate_window=_seconds(source, DUPLICATE_WINDOW_ENV, DEFAULT_DUPLICATE_WINDOW),
            audit_log=_audit_path(source),
        )
