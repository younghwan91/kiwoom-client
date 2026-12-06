"""MCP server under a named auth profile (#201).

The active profile (name + mock/live) must be visible everywhere an order is
decided — server instructions, ``order_preview``, ``doctor``, every audit
line — and a confirm token must only work under the profile that issued it.
The live-order opt-in guard must stay exactly as it is.

pytest-httpx mocks only; profiles and env files live in tmp_path.
"""

from __future__ import annotations

import json

import pytest

from kiwoom_client import AsyncKiwoomAPI
from kiwoom_client.mcp import cli, doctor
from kiwoom_client.mcp import server as mcp_server
from kiwoom_client.mcp.active_profile import ActiveProfile
from kiwoom_client.mcp.doctor import Overrides, diagnose
from kiwoom_client.mcp.guard import ENV_VAR as LIVE_ORDERS_ENV_VAR
from kiwoom_client.mcp.orders import confirm as confirm_module
from kiwoom_client.mcp.orders.audit import AuditLog
from kiwoom_client.mcp.orders.confirm import ConfirmError, ConfirmTokens
from kiwoom_client.mcp.orders.gate import OrderCall, OrderGate
from kiwoom_client.mcp.orders.policy import OrderPolicy
from kiwoom_client.mcp.server import build_server
from kiwoom_client.profiles import ENV_PROFILES_FILE, Profile, save_profile
from tests.mcp_order_helpers import (
    BUY,
    BUY_PARAMS,
    ORDR,
    listed,
    mock_lookups,
    mock_token,
    ok,
    order_requests,
    refused,
)

PAPER = ActiveProfile("paper", is_mock=True)
MAIN = ActiveProfile("main", is_mock=False)
PAPER_KEY, LIVE_KEY = "paper-app-key-for-tests", "live-app-key-for-tests"
STRICT = OrderPolicy(require_confirm=True)


@pytest.fixture
def profiles(tmp_path, monkeypatch):
    for name in ("KIWOOM_APP_KEY", "KIWOOM_APP_SECRET", "KIWOOM_IS_MOCK", "KIWOOM_MCP_DEMO",
                 "KIWOOM_MCP_SPEC_ONLY", "KIWOOM_MCP_TOOLSETS", "KIWOOM_MCP_MODE",
                 "KIWOOM_MCP_MAX_ROWS", LIVE_ORDERS_ENV_VAR):  # fmt: skip
        monkeypatch.delenv(name, raising=False)
    path = tmp_path / "profiles.json"
    monkeypatch.setenv(ENV_PROFILES_FILE, str(path))
    paper = tmp_path / "paper.env"
    paper.write_text(f"KIWOOM_APP_KEY={PAPER_KEY}\nKIWOOM_APP_SECRET=s1\n", encoding="utf-8")
    live = tmp_path / "live.env"
    live.write_text(f"KIWOOM_APP_KEY={LIVE_KEY}\nKIWOOM_APP_SECRET=s2\n", encoding="utf-8")
    save_profile(Profile("paper", is_mock=True, env_file=str(paper)), path)
    save_profile(Profile("main", is_mock=False, env_file=str(live)), path)
    return path


@pytest.fixture
async def api(httpx_mock):
    mock_token(httpx_mock)
    mock_lookups(httpx_mock)
    api = AsyncKiwoomAPI("app-key-PROFILE-TEST", "app-secret-PROFILE-TEST", is_mock=True)
    await api.login()
    yield api
    await api.close()


@pytest.fixture
def shared_secret(monkeypatch):
    """Every ConfirmTokens store gets the same HMAC key, as if processes shared one —
    so a refusal below can only come from the profile binding."""
    monkeypatch.setattr(confirm_module.secrets, "token_bytes", lambda n: b"k" * n)


def _lines(path) -> list[dict]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]


class TestConfirmTokenIsBoundToTheProfile:
    def test_token_from_another_profile_is_refused(self):
        tokens = ConfirmTokens(secret=b"s" * 32)  # one store, one key
        token = tokens.issue("order_buy_order", BUY_PARAMS, scope=PAPER.token_scope)
        with pytest.raises(ConfirmError, match="다른 프로필"):
            tokens.check(token, "order_buy_order", BUY_PARAMS, scope=MAIN.token_scope)
        with pytest.raises(ConfirmError):  # nor without a profile
            tokens.check(token, "order_buy_order", BUY_PARAMS)
        tokens.redeem(token, "order_buy_order", BUY_PARAMS, scope=PAPER.token_scope)

    def test_same_name_other_server_is_another_scope(self):
        assert ActiveProfile("x", True).token_scope != ActiveProfile("x", False).token_scope

    def test_no_profile_keeps_the_old_mac(self):
        tokens = ConfirmTokens(secret=b"s" * 32)
        token = tokens.issue("order_buy_order", BUY_PARAMS)
        expires, nonce, mac = token.split(".")
        assert mac == tokens._mac(int(expires), nonce, "order_buy_order", BUY_PARAMS, "")
        assert confirm_module.canonical("t", {"a": "1"}) == b'{"params":{"a":"1"},"tool":"t"}'

    async def test_gate_refuses_a_cross_profile_token_and_sends_nothing(self):
        tokens = ConfirmTokens(secret=b"s" * 32)
        gate_a = OrderGate(STRICT, tokens=tokens, profile=PAPER)
        gate_b = OrderGate(STRICT, tokens=tokens, profile=MAIN)
        call = OrderCall("order_buy_order", BUY_PARAMS)
        token = gate_a.issue(call)["confirm_token"]
        sent: list = []

        async def sender():
            sent.append(1)
            return {"return_code": 0}

        with pytest.raises(ValueError, match="다른 프로필"):
            await gate_b.send(call, token, require_token=True, sender=sender)
        assert sent == []
        await gate_a.send(call, token, require_token=True, sender=sender)
        assert sent == [1]

    async def test_server_refuses_a_token_from_another_profile(
        self, httpx_mock, api, shared_secret
    ):
        httpx_mock.add_response(url=ORDR, json={"return_code": 0, "ord_no": "1"})
        app_paper, _ = build_server(api, allow_live_orders=True, order_policy=STRICT,
                                    profile=PAPER)  # fmt: skip
        app_other, _ = build_server(api, allow_live_orders=True, order_policy=STRICT,
                                    profile=ActiveProfile("paper2", is_mock=True))  # fmt: skip
        token = (await ok(app_paper, "order_preview", BUY))["confirm_token"]
        text = await refused(app_other, "order_buy_order",
                             {"params": BUY_PARAMS, "confirm_token": token})  # fmt: skip
        assert "다른 프로필" in text
        assert order_requests(httpx_mock) == []
        # Another server process under the *same* profile accepts it: the key really is
        # shared here, so the refusal above came from the profile binding alone.
        app_same, _ = build_server(api, allow_live_orders=True, order_policy=STRICT,
                                   profile=PAPER)  # fmt: skip
        await ok(app_same, "order_buy_order", {"params": BUY_PARAMS, "confirm_token": token})
        assert len(order_requests(httpx_mock)) == 1


class TestProfileIsShown:
    async def test_instructions_name_the_profile_and_server(self, api):
        app, _ = build_server(api, allow_live_orders=False, profile=MAIN)
        assert app.instructions.startswith("활성 프로필: main (실전투자)")
        assert "실제 계좌" in app.instructions
        paper, _ = build_server(api, allow_live_orders=True, profile=PAPER)
        assert paper.instructions.startswith("활성 프로필: paper (모의투자)")

    async def test_no_profile_means_unchanged_instructions(self, api):
        app, _ = build_server(api, allow_live_orders=True)
        assert "활성 프로필" not in app.instructions

    async def test_order_preview_shows_the_profile(self, api):
        app, _ = build_server(api, allow_live_orders=True, order_policy=STRICT, profile=PAPER)
        preview = await ok(app, "order_preview", BUY)
        assert preview["profile"] == {"name": "paper", "server": "mock"}
        assert preview["summary"].startswith("[프로필 paper · 모의투자] ")

    async def test_order_preview_without_profile_has_no_profile_field(self, api):
        app, _ = build_server(api, allow_live_orders=True, order_policy=STRICT)
        assert "profile" not in await ok(app, "order_preview", BUY)

    async def test_every_audit_line_carries_profile_and_server(self, httpx_mock, api, tmp_path):
        httpx_mock.add_response(url=ORDR, json={"return_code": 0, "ord_no": "1"})
        log = tmp_path / "audit.jsonl"
        app, _ = build_server(api, allow_live_orders=True, profile=PAPER,
                              order_policy=OrderPolicy(require_confirm=True,
                                                       audit_log=str(log)))  # fmt: skip
        token = (await ok(app, "order_preview", BUY))["confirm_token"]
        await ok(app, "order_buy_order", {"params": BUY_PARAMS, "confirm_token": token})
        await refused(app, "order_buy_order", {"params": BUY_PARAMS, "confirm_token": token})
        await refused(app, "place_order", {"stock": "005930", "side": "buy", "qty": -1})
        events = _lines(log)
        assert [e["event"] for e in events] == ["preview", "sent", "rejected", "rejected"]
        assert all(e["profile"] == "paper" and e["server"] == "mock" for e in events)

    def test_audit_without_profile_is_unchanged(self, tmp_path):
        log = tmp_path / "a.jsonl"
        gate = OrderGate(OrderPolicy(), audit=AuditLog(log))
        gate.audit_refused("place_order", {}, ["x"], token_given=False)
        (line,) = _lines(log)
        assert "profile" not in line and "server" not in line


class TestLiveGuardUnchanged:
    def _capture_build(self, monkeypatch):
        built: list[dict] = []

        def fake_build(api, **kw):
            built.append(kw)
            return build_server(None, **{k: v for k, v in kw.items() if k != "session"})

        monkeypatch.setattr(mcp_server, "build_server", fake_build)
        monkeypatch.setattr(mcp_server.asyncio, "run", lambda coro: coro.close())
        return built

    def test_live_profile_without_opt_in_registers_no_order_tools(self, profiles, monkeypatch):
        built = self._capture_build(monkeypatch)
        mcp_server.run_server(app_key=LIVE_KEY, app_secret="s2", is_mock=False, profile="main")
        (kw,) = built
        assert kw["allow_live_orders"] is False
        assert kw["profile"] == MAIN

    def test_live_profile_needs_the_same_opt_in(self, profiles, monkeypatch):
        built = self._capture_build(monkeypatch)
        monkeypatch.setenv(LIVE_ORDERS_ENV_VAR, "true")
        mcp_server.run_server(app_key=LIVE_KEY, app_secret="s2", is_mock=False, profile="main")
        assert built[0]["allow_live_orders"] is True

    def test_mock_profile_is_mock(self, profiles, monkeypatch):
        built = self._capture_build(monkeypatch)
        mcp_server.run_server(app_key=PAPER_KEY, app_secret="s1", is_mock=True, profile="paper")
        assert built[0]["allow_live_orders"] is True and built[0]["profile"] == PAPER

    async def test_live_profile_lists_no_order_tool(self):
        app, _ = build_server(None, allow_live_orders=False, profile=MAIN, mode="full")
        names = set(await listed(app))
        assert "order_buy_order" not in names and "place_order" not in names


@pytest.fixture
def captured_run(monkeypatch):
    calls: list[dict] = []
    monkeypatch.setattr(mcp_server, "run_server", lambda **kw: calls.append(kw))
    return calls


class TestCli:
    def test_profile_supplies_keys_and_server(self, profiles, captured_run, monkeypatch, capsys):
        monkeypatch.setenv("KIWOOM_APP_KEY", "shell-key")
        monkeypatch.setenv("KIWOOM_APP_SECRET", "shell-secret")
        cli.main(["--profile", "main"])
        (call,) = captured_run
        assert call["app_key"] == LIVE_KEY and call["is_mock"] is False
        assert call["profile"] == "main"
        err = capsys.readouterr().err
        assert "활성 프로필 main (실전투자)" in err and "shell-key" not in err

    def test_without_profile_the_call_is_unchanged(self, profiles, captured_run, monkeypatch):
        monkeypatch.setenv("KIWOOM_APP_KEY", "k")
        monkeypatch.setenv("KIWOOM_APP_SECRET", "s")
        cli.main([])
        assert "profile" not in captured_run[0]

    @pytest.mark.parametrize(("argv", "env"), [
        (["--profile", "main", "--mock"], {}),
        (["--profile", "main"], {"KIWOOM_IS_MOCK": "true"}),
        (["--profile", "paper"], {"KIWOOM_IS_MOCK": "false"}),
        (["--profile", "paper", "--demo"], {}),
        (["--profile", "paper"], {"KIWOOM_MCP_DEMO": "true"}),
        (["--profile", "paper", "--spec-only"], {}),
        (["--profile", "nope"], {}),
    ])  # fmt: skip
    def test_contradictions_refuse_to_start(self, profiles, captured_run, monkeypatch, capsys,
                                            argv, env):  # fmt: skip
        for name, value in env.items():
            monkeypatch.setenv(name, value)
        with pytest.raises(SystemExit) as exc:
            cli.main(argv)
        assert exc.value.code == 1
        assert captured_run == []
        assert "Error:" in capsys.readouterr().err

    def test_no_flag_enables_live_orders(self):
        assert "--allow-live-orders" not in cli.build_parser().format_help()


class TestDoctor:
    def _env(self, profiles):
        return {ENV_PROFILES_FILE: str(profiles)}

    def test_shows_profile_and_live_server(self, profiles, httpx_mock):
        report = diagnose(env=self._env(profiles), flags=Overrides(profile="main"))
        text = report.render()
        assert "프로필 main: 실전투자" in text and "활성 프로필: main (실전투자)" in text
        assert "실전 (api.kiwoom.com)" in text
        assert f"등록 안 됨 (실전 + {LIVE_ORDERS_ENV_VAR} 미설정)" in text
        assert not report.failed
        assert LIVE_KEY not in text
        assert httpx_mock.get_requests() == []

    def test_mock_profile(self, profiles):
        text = diagnose(env=self._env(profiles), flags=Overrides(profile="paper")).render()
        assert "활성 프로필: paper (모의투자)" in text and "모의투자 (mockapi" in text

    @pytest.mark.parametrize(("flags", "env"), [
        (Overrides(profile="nope"), {}),
        (Overrides(profile="main", mock=True), {}),
        (Overrides(profile="main"), {"KIWOOM_IS_MOCK": "true"}),
        (Overrides(profile="paper", demo=True), {}),
    ])  # fmt: skip
    def test_problems_fail(self, profiles, flags, env):
        assert diagnose(env={**self._env(profiles), **env}, flags=flags).failed

    def test_check_auth_uses_the_profile_keys(self, profiles):
        seen: list = []

        async def issue(app_key, app_secret, *, is_mock):
            seen.append((app_key, is_mock))

        report = diagnose(env=self._env(profiles), flags=Overrides(profile="paper"),
                          check_auth=True, issue_token=issue)  # fmt: skip
        assert seen == [(PAPER_KEY, True)] and not report.failed

    def test_cli_passes_profile_to_doctor(self, profiles, monkeypatch):
        seen: list = []
        monkeypatch.setattr(doctor, "run", lambda **kw: seen.append(kw) or 0)
        with pytest.raises(SystemExit):
            cli.main(["--profile", "paper", "doctor"])
        assert seen[0]["flags"].profile == "paper"
