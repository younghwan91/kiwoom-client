"""The named auth profile an MCP server process runs under (``--profile NAME``).

The server shows it — name and mock/live — in its instructions, in every
``order_preview`` result, in ``doctor`` and on every order audit-log line, and
binds every ``confirm_token`` to it, so a token issued under one profile can
never place an order under another. Without ``--profile`` there is no active
profile and all of this is exactly as before.

Light module: no ``mcp`` import, so the CLI can use it before the server starts.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class ActiveProfile:
    """The profile a server process was started with.

    Attributes:
        name: Profile name from the profiles file.
        is_mock: The profile's server (True = mock trading).
    """

    name: str
    is_mock: bool

    @property
    def server(self) -> str:
        """``"mock"`` or ``"live"``."""
        return "mock" if self.is_mock else "live"

    @property
    def label(self) -> str:
        """``"NAME (모의투자)"`` / ``"NAME (실전투자)"``."""
        return f"{self.name} ({'모의투자' if self.is_mock else '실전투자'})"

    def fields(self) -> dict[str, str]:
        """``{"profile": name, "server": "mock"|"live"}`` for previews and audit lines."""
        return {"profile": self.name, "server": self.server}

    @property
    def token_scope(self) -> str:
        """What a confirm token's MAC is bound to besides the order itself."""
        return f"profile={self.name};server={self.server}"

    def instructions(self) -> str:
        """The paragraph put first in the server instructions."""
        warning = (
            "모의투자 서버입니다 — 실제 체결 없음."
            if self.is_mock
            else "실전투자 서버입니다 — 주문은 실제 계좌에서 체결됩니다."
        )
        return (
            f"활성 프로필: {self.label}. {warning} 주문·조회는 모두 이 프로필의 계좌로 갑니다. "
            "다른 계좌를 쓰려면 사용자가 서버를 그 프로필(--profile)로 다시 띄워야 하며, "
            "이 프로필에서 받은 confirm_token 은 다른 프로필에서 쓸 수 없습니다. "
            "주문을 제안하기 전에 사용자에게 이 프로필 이름과 모의/실전을 함께 알려 주세요.\n\n"
        )
