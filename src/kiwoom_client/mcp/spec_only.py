"""Spec-only mode switch for the MCP server (``--spec-only`` / ``KIWOOM_MCP_SPEC_ONLY``).

In spec-only mode the server answers questions about the Kiwoom API from the
packaged TR catalog alone (:mod:`kiwoom_client.spec`): search TRs, show a TR's
fields, write a kiwoom-client call snippet, look up an error code. It needs no
key, builds no client, makes no network call and registers no order tool. Keys
that happen to be set are ignored.

It is explicit only. ``KIWOOM_MCP_DEMO=auto`` (no keys → demo) is unchanged:
spec-only never switches on by itself.

No ``mcp`` import here, so the CLI can read the switch cheaply; the tools and
the server live in :mod:`.spec_tools`.
"""

from __future__ import annotations

import os
from collections.abc import Mapping

from kiwoom_client._env import parse_bool
from kiwoom_client.config import ENV_MCP_SPEC_ONLY

ENV_VAR = ENV_MCP_SPEC_ONLY  # "KIWOOM_MCP_SPEC_ONLY"


def spec_only_from_env(env: Mapping[str, str] | None = None) -> bool:
    """``KIWOOM_MCP_SPEC_ONLY`` as a boolean; unset or empty is ``False``.

    Args:
        env: Environment to read; ``None`` reads ``os.environ``.

    Returns:
        Whether the server should run in spec-only mode.

    Raises:
        ValueError: a value that is not a recognised boolean — the server
            refuses to start rather than guess.
    """
    source = os.environ if env is None else env
    value = source.get(ENV_VAR, "")
    return parse_bool(value, ENV_VAR) if value.strip() else False
