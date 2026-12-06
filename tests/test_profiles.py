"""Named auth profiles (#201): the file, from_profile() and the ``kiwoom`` CLI.

No real key, keychain or server: env files and the profiles file live in
tmp_path, the keychain is a fake ``keyring`` module, and no request is sent.
"""

from __future__ import annotations

import json
import stat
import sys
import types

import pytest

from kiwoom_client import AsyncKiwoomAPI, KiwoomAPI, cli
from kiwoom_client._keychain import profile_service
from kiwoom_client.errors import KiwoomError, KiwoomProfileError
from kiwoom_client.profiles import (
    ENV_PROFILES_FILE,
    Profile,
    default_profiles_path,
    get_profile,
    load_profiles,
    remove_profile,
    resolve_profile,
    save_profile,
)

PAPER_KEY, PAPER_SECRET = "paper-app-key-for-tests", "paper-app-secret-for-tests"
LIVE_KEY, LIVE_SECRET = "live-app-key-for-tests", "live-app-secret-for-tests"
SHELL_KEY = "shell-exported-key-for-tests"


def _env_file(path, key, secret, *extra):
    path.write_text("\n".join([f"KIWOOM_APP_KEY={key}", f"KIWOOM_APP_SECRET={secret}", *extra])
                    + "\n", encoding="utf-8")  # fmt: skip
    return path


@pytest.fixture
def profiles_file(tmp_path, monkeypatch):
    """A profiles file with a mock ``paper`` and a live ``main`` profile."""
    for name in ("KIWOOM_APP_KEY", "KIWOOM_APP_SECRET", "KIWOOM_IS_MOCK", "KIWOOM_TOKEN_CACHE"):
        monkeypatch.delenv(name, raising=False)
    path = tmp_path / "cfg" / "profiles.json"
    monkeypatch.setenv(ENV_PROFILES_FILE, str(path))
    paper = _env_file(tmp_path / "paper.env", PAPER_KEY, PAPER_SECRET, "KIWOOM_IS_MOCK=true")
    live = _env_file(tmp_path / "live.env", LIVE_KEY, LIVE_SECRET)
    save_profile(Profile("paper", is_mock=True, env_file=str(paper)))
    save_profile(Profile("main", is_mock=False, env_file=str(live)))
    return path


def _write_raw(path, payload, mode=0o600):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, ensure_ascii=False), encoding="utf-8")
    path.chmod(mode)


class TestFile:
    def test_default_path_and_env_override(self, tmp_path):
        assert default_profiles_path({}).name == "profiles.json"
        assert ".kiwoom-client" in str(default_profiles_path({}))
        custom = tmp_path / "p.json"
        assert default_profiles_path({ENV_PROFILES_FILE: str(custom)}) == custom

    def test_missing_file_means_no_profiles(self, tmp_path):
        assert load_profiles(tmp_path / "nope.json") == {}

    def test_round_trip_and_mode_0600(self, profiles_file):
        profiles = load_profiles()
        assert list(profiles) == ["main", "paper"]
        assert profiles["paper"].is_mock is True and profiles["main"].is_mock is False
        if sys.platform != "win32":
            assert stat.S_IMODE(profiles_file.stat().st_mode) == 0o600

    def test_file_never_holds_a_key(self, profiles_file):
        text = profiles_file.read_text(encoding="utf-8")
        for secret in (PAPER_KEY, PAPER_SECRET, LIVE_KEY, LIVE_SECRET):
            assert secret not in text

    @pytest.mark.parametrize("field", ["app_key", "appkey", "app_secret", "secretkey", "token",
                                       "password"])  # fmt: skip
    def test_secret_fields_are_refused(self, tmp_path, field):
        path = tmp_path / "p.json"
        _write_raw(path, {"profiles": {"x": {"is_mock": True, "keychain": "a", field: "v"}}})
        with pytest.raises(KiwoomProfileError, match="비밀값"):
            load_profiles(path)

    def test_unknown_field_is_refused(self, tmp_path):
        path = tmp_path / "p.json"
        _write_raw(path, {"profiles": {"x": {"is_mock": True, "keychain": "a", "colour": "b"}}})
        with pytest.raises(KiwoomProfileError, match="알 수 없는 필드"):
            load_profiles(path)

    @pytest.mark.parametrize("entry", [
        {"keychain": "a"},  # no is_mock: the server must be written down
        {"is_mock": "false", "keychain": "a"},  # a string is not a boolean
        {"is_mock": True},  # no key source
        {"is_mock": True, "keychain": "a", "env_file": "/x.env"},  # two sources
        {"is_mock": True, "keychain": "  "},
    ])  # fmt: skip
    def test_invalid_entries(self, tmp_path, entry):
        path = tmp_path / "p.json"
        _write_raw(path, {"profiles": {"x": entry}})
        with pytest.raises(KiwoomProfileError):
            load_profiles(path)

    @pytest.mark.parametrize("name", ["", "a b", "a/b", "x" * 65])
    def test_bad_names(self, name):
        with pytest.raises(KiwoomProfileError):
            Profile(name, is_mock=True, keychain="a")

    def test_korean_name_is_fine(self):
        assert Profile("모의계좌", is_mock=True, keychain="모의계좌").name == "모의계좌"

    @pytest.mark.skipif(sys.platform == "win32", reason="POSIX permission bits")
    def test_file_writable_by_others_is_refused(self, profiles_file):
        profiles_file.chmod(0o666)
        with pytest.raises(KiwoomProfileError, match="chmod 600"):
            load_profiles()

    def test_relative_env_file_is_relative_to_the_profiles_file(self, tmp_path):
        path = tmp_path / "cfg" / "p.json"
        _write_raw(path, {"profiles": {"x": {"is_mock": True, "env_file": "x.env"}}})
        assert load_profiles(path)["x"].env_file == str(tmp_path / "cfg" / "x.env")

    def test_add_existing_and_remove(self, profiles_file):
        with pytest.raises(KiwoomProfileError, match="이미 있습니다"):
            save_profile(Profile("paper", is_mock=False, keychain="a"))
        assert get_profile("paper").is_mock is True  # unchanged
        remove_profile("paper")
        assert list(load_profiles()) == ["main"]
        with pytest.raises(KiwoomProfileError):
            remove_profile("paper")

    def test_write_uses_the_shared_windows_acl_helper(self, tmp_path, monkeypatch):
        from kiwoom_client import _token_file

        protected = []
        monkeypatch.setattr(_token_file, "_protect",
                            lambda path, **kw: protected.append((path, kw)))  # fmt: skip
        save_profile(Profile("x", is_mock=True, keychain="a"), tmp_path / "new" / "p.json")
        assert {kw["what"] for _, kw in protected} == {"프로필 파일"}
        assert any(kw.get("is_dir") for _, kw in protected)  # the new directory too

    def test_unknown_profile(self, profiles_file):
        with pytest.raises(KiwoomProfileError, match="main, paper"):
            get_profile("nope")

    def test_error_is_a_kiwoom_error_and_a_value_error(self):
        assert issubclass(KiwoomProfileError, KiwoomError)
        assert issubclass(KiwoomProfileError, ValueError)


class TestResolve:
    def test_env_file_profile(self, profiles_file):
        creds = resolve_profile("paper")
        assert (creds.app_key, creds.app_secret, creds.is_mock) == (PAPER_KEY, PAPER_SECRET, True)
        assert creds.profile.name == "paper"

    def test_shell_keys_are_not_mixed_in(self, profiles_file, monkeypatch):
        monkeypatch.setenv("KIWOOM_APP_KEY", SHELL_KEY)
        monkeypatch.setenv("KIWOOM_IS_MOCK", "false")
        creds = resolve_profile("paper")
        assert creds.app_key == PAPER_KEY and creds.is_mock is True

    def test_is_mock_is_a_check_never_a_switch(self, profiles_file):
        assert resolve_profile("main", is_mock=False).is_mock is False
        with pytest.raises(KiwoomProfileError, match="실전투자 프로필"):
            resolve_profile("main", is_mock=True)
        with pytest.raises(KiwoomProfileError, match="모의투자 프로필"):
            resolve_profile("paper", is_mock=False)

    def test_env_file_contradicting_the_profile(self, tmp_path, profiles_file):
        bad = _env_file(tmp_path / "bad.env", PAPER_KEY, PAPER_SECRET, "KIWOOM_IS_MOCK=false")
        save_profile(Profile("bad", is_mock=True, env_file=str(bad)))
        with pytest.raises(KiwoomProfileError, match="KIWOOM_IS_MOCK=false"):
            resolve_profile("bad")

    def test_missing_env_file_or_key(self, tmp_path, profiles_file):
        save_profile(Profile("gone", is_mock=True, env_file=str(tmp_path / "gone.env")))
        with pytest.raises(KiwoomProfileError, match="gone"):
            resolve_profile("gone")
        empty = tmp_path / "empty.env"
        empty.write_text("KIWOOM_IS_MOCK=true\n", encoding="utf-8")
        save_profile(Profile("empty", is_mock=True, env_file=str(empty)))
        with pytest.raises(KiwoomProfileError, match="KIWOOM_APP_KEY"):
            resolve_profile("empty")

    def test_token_cache_comes_from_the_env_file(self, tmp_path, profiles_file):
        env = _env_file(tmp_path / "c.env", PAPER_KEY, PAPER_SECRET,
                        f"KIWOOM_TOKEN_CACHE={tmp_path / 'tok.json'}")  # fmt: skip
        save_profile(Profile("cached", is_mock=True, env_file=str(env)))
        assert resolve_profile("cached").token_cache == str(tmp_path / "tok.json")

    def test_keychain_profile(self, tmp_path, profiles_file, monkeypatch):
        from kiwoom_client import _keychain

        settings = tmp_path / "kiwoom" / "settings.json"
        settings.parent.mkdir()
        settings.write_text(json.dumps({"profiles": {"실전계좌": {"mode": "real"}}}),
                            encoding="utf-8")  # fmt: skip
        monkeypatch.setattr(_keychain, "default_settings_path", lambda: settings)
        keyring = types.ModuleType("keyring")
        service = profile_service("실전계좌")
        store = {(service, "appkey"): LIVE_KEY, (service, "secretkey"): LIVE_SECRET}
        keyring.get_password = lambda s, u: store.get((s, u))  # type: ignore[attr-defined]
        save_profile(Profile("kc", is_mock=False, keychain="실전계좌"))
        creds = resolve_profile("kc", keyring_module=keyring)
        assert (creds.app_key, creds.is_mock) == (LIVE_KEY, False)
        # kiwoomcli says the alias is live; a profile that claims mock is refused.
        save_profile(Profile("kc-wrong", is_mock=True, keychain="실전계좌"))
        with pytest.raises(KiwoomProfileError, match="실전투자"):
            resolve_profile("kc-wrong", keyring_module=keyring)


class TestFromProfile:
    @pytest.mark.parametrize("cls", [KiwoomAPI, AsyncKiwoomAPI])
    def test_builds_on_the_profile_server(self, profiles_file, cls):
        api = cls.from_profile("paper")
        assert api._is_mock is True and "mockapi" in api._base_client.base_url
        assert api._base_client.app_key == PAPER_KEY
        live = cls.from_profile("main", is_mock=False)
        assert live._is_mock is False and live._base_client.app_key == LIVE_KEY

    @pytest.mark.parametrize("cls", [KiwoomAPI, AsyncKiwoomAPI])
    def test_mismatch_raises_instead_of_switching(self, profiles_file, cls):
        with pytest.raises(KiwoomProfileError):
            cls.from_profile("main", is_mock=True)

    def test_explicit_profiles_file(self, profiles_file, monkeypatch):
        monkeypatch.delenv(ENV_PROFILES_FILE)
        api = KiwoomAPI.from_profile("paper", profiles_file=profiles_file)
        assert api._base_client.app_key == PAPER_KEY

    def test_from_env_ignores_profiles(self, profiles_file, monkeypatch):
        # No implicit default: from_env() never consults the profiles file.
        monkeypatch.setenv("KIWOOM_APP_KEY", SHELL_KEY)
        monkeypatch.setenv("KIWOOM_APP_SECRET", "s")
        monkeypatch.setenv("KIWOOM_IS_MOCK", "true")
        assert KiwoomAPI.from_env()._base_client.app_key == SHELL_KEY


class TestKiwoomCli:
    def test_list_never_prints_keys(self, profiles_file, capsys):
        assert cli.main(["profiles", "list"]) == 0
        out = capsys.readouterr().out
        assert "paper" in out and "main" in out and "모의투자" in out and "실전투자" in out
        for secret in (PAPER_KEY, PAPER_SECRET, LIVE_KEY, LIVE_SECRET):
            assert secret not in out
        assert cli.main(["--format", "json", "profiles"]) == 0
        listed = json.loads(capsys.readouterr().out)
        assert {p["name"]: p["server"] for p in listed["profiles"]} == {"main": "live",
                                                                       "paper": "mock"}

    def test_list_empty(self, tmp_path, monkeypatch, capsys):
        monkeypatch.setenv(ENV_PROFILES_FILE, str(tmp_path / "none.json"))
        assert cli.main(["profiles"]) == 0
        assert "프로필이 없습니다" in capsys.readouterr().out

    def test_add_requires_the_server_and_remove(self, profiles_file, tmp_path, capsys):
        with pytest.raises(SystemExit):
            cli.main(["profiles", "add", "x", "--keychain", "a"])  # no --mock/--live
        env = _env_file(tmp_path / "x.env", PAPER_KEY, PAPER_SECRET)
        assert cli.main(["profiles", "add", "x", "--env-file", str(env), "--mock"]) == 0
        assert get_profile("x").is_mock is True and get_profile("x").env_file == str(env)
        assert cli.main(["profiles", "add", "x", "--keychain", "a", "--live"]) == 1
        assert "이미 있습니다" in capsys.readouterr().err
        assert cli.main(["profiles", "remove", "x"]) == 0
        assert "x" not in load_profiles()

    def _opened(self, monkeypatch):
        opened: list = []
        real = KiwoomAPI.from_profile

        def spy(name, **kw):
            api = real(name, **kw)
            opened.append(api)
            return api

        monkeypatch.setattr(KiwoomAPI, "from_profile", staticmethod(spy))
        monkeypatch.setitem(cli._COMMANDS, "quote", lambda api, args: None)
        return opened

    def test_profile_picks_keys_and_server(self, profiles_file, monkeypatch, capsys):
        opened = self._opened(monkeypatch)
        monkeypatch.setenv("KIWOOM_APP_KEY", SHELL_KEY)
        monkeypatch.setenv("KIWOOM_APP_SECRET", "s")
        assert cli.main(["--profile", "paper", "quote", "005930"]) == 0
        (api,) = opened
        assert api._base_client.app_key == PAPER_KEY and api._is_mock is True
        assert "프로필 paper (모의투자)" in capsys.readouterr().err

    @pytest.mark.parametrize("argv", [
        ["--profile", "main", "--mock", "quote", "005930"],
        ["--profile", "paper", "--live", "quote", "005930"],
        ["--profile", "paper", "--demo", "quote", "005930"],
        ["--profile", "paper", "--env-file", "x.env", "quote", "005930"],
        ["--profile", "nope", "quote", "005930"],
    ])  # fmt: skip
    def test_contradictions_fail_before_any_client(self, profiles_file, monkeypatch, argv,
                                                   capsys):  # fmt: skip
        opened = self._opened(monkeypatch)
        assert cli.main(argv) == 1
        assert opened == []
        assert capsys.readouterr().err.startswith("kiwoom:")

    def test_is_mock_variable_contradicting_the_profile(self, profiles_file, monkeypatch):
        opened = self._opened(monkeypatch)
        monkeypatch.setenv("KIWOOM_IS_MOCK", "true")
        assert cli.main(["--profile", "main", "quote", "005930"]) == 1
        assert opened == []
