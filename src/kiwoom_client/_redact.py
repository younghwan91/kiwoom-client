"""Masking for anything that might end up in a repr, a log line or a traceback.

App secrets and access tokens are never shown, not even partially. App keys
show their last four characters (enough to tell two keys apart) only when
they are long enough that four characters reveal little.
"""

from __future__ import annotations

from typing import Any

from kiwoom_client.config import SERVERS

__all__ = ["mask_secret", "masked_repr", "server_label", "token_state"]

_MASK = "****"


def mask_secret(value: str | None, visible: int = 4) -> str:
    """``"****AbCd"`` for a long value, ``"****"`` for a short one, ``"None"`` if unset.

    Pass ``visible=0`` for secrets and tokens — nothing is revealed.

    Args:
        value: The secret to mask, or None.
        visible: How many trailing characters to show. Only values of 16
            characters or more show any; ``0`` or less shows none.

    Returns:
        ``"None"`` for None, ``"''"`` for an empty string, ``"****"`` for a
        short value or ``visible <= 0``, otherwise ``"****"`` followed by the
        last ``visible`` characters.
    """
    if value is None:
        return "None"
    if not value:
        return "''"
    if visible <= 0 or len(value) < 16:
        return _MASK
    return _MASK + value[-visible:]


def masked_repr(credentials: Any) -> str:
    """``repr`` of a credentials ``NamedTuple``: app key masked, secret hidden.

    Args:
        credentials: A named tuple with ``app_key`` and ``app_secret`` fields.

    Returns:
        ``"Name(app_key='****AbCd', app_secret='****', ...)"``.
    """
    fields = credentials._asdict()
    fields["app_key"] = mask_secret(fields["app_key"])
    fields["app_secret"] = mask_secret(fields["app_secret"], 0)
    body = ", ".join(f"{name}={value!r}" for name, value in fields.items())
    return f"{type(credentials).__name__}({body})"


def token_state(token: str | None) -> str:
    """``"set"`` or ``"none"`` — the token itself is never shown.

    Args:
        token: The access token, or None.

    Returns:
        ``"set"`` if ``token`` is a non-empty string, else ``"none"``.
    """
    return "set" if token else "none"


def server_label(base_url: str) -> str:
    """``"mock"``, ``"live"``, ``"demo"`` or ``"custom"`` for a REST base URL.

    Args:
        base_url: The REST base URL a client talks to.

    Returns:
        ``"demo"`` for the offline demo host, ``"mock"`` for the mock-trading
        host, ``"live"`` for the production host and ``"custom"`` otherwise.
    """
    if "kiwoom-client.invalid" in base_url:
        return "demo"  # kiwoom_client.demo.DEMO_BASE_URL
    if SERVERS.mock_host in base_url:  # checked first: it contains the live host
        return "mock"
    if SERVERS.prod_host in base_url:
        return "live"
    return "custom"
