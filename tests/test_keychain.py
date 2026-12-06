"""KiwoomAPI.from_keychain() — reads what `kiwoomcli setup` stored, never a real keychain.

A fake ``keyring`` module is put in ``sys.modules``; ``settings.json`` lives in tmp_path.
"""

from __future__ import annotations

import hashlib
import json
import logging
import sys
import types

import pytest

from kiwoom_client import AsyncKiwoomAPI, KiwoomAPI, _keychain
from kiwoom_client._keychain import (
    SERVICE_DEMO,
    SERVICE_REAL,
    profile_service,
    read_keychain,
)
from kiwoom_client.errors import KiwoomError, KiwoomKeychainError

KEY = "fake-app-key-for-tests"
SECRET = "fake-app-secret-for-tests"


class FakeKeyring(types.ModuleType):
    def __init__(
        self,
        entries: dict[tuple[str, str], str] | None = None,
        fail: Exception | None = None,
    ):
        super().__init__("keyring")
        self.entries = dict(entries or {})
        self.fail = fail
        self.calls: list[tuple[str, str]] = []

    def get_password(self, service: str, username: str) -> str | None:
        self.calls.append((service, username))
        if self.fail is not None:
            raise self.fail
        return self.entries.get((service, username))

    def store(self, service: str) -> FakeKeyring:
        self.entries[(service, "appkey")] = KEY
        self.entries[(service, "secretkey")] = SECRET
        return self


@pytest.fixture
def settings(tmp_path, monkeypatch):
    path = tmp_path / "kiwoom" / "settings.json"
    monkeypatch.setattr(_keychain, "default_settings_path", lambda: path)

    def write(payload: dict) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(payload, ensure_ascii=False), encoding="utf-8")

    return write


@pytest.fixture
def keyring(monkeypatch, settings):
    fake = FakeKeyring()
    monkeypatch.setitem(sys.modules, "keyring", fake)
    return fake


def test_profile_service_matches_official_layout():
    digest = hashlib.sha256("모의계좌".encode()).hexdigest()[:16]
    assert profile_service("모의계좌") == f"kiwoom-profile-{digest}"
    assert profile_service("  모의계좌 ") == profile_service("모의계좌")
    assert (SERVICE_REAL, SERVICE_DEMO) == ("kiwoom-real", "kiwoom-demo")


def test_per_server_entry(keyring):
    keyring.store(SERVICE_DEMO)
    creds = read_keychain(is_mock=True)
    assert (creds.app_key, creds.app_secret, creds.is_mock) == (KEY, SECRET, True)
    assert creds.service == SERVICE_DEMO and creds.profile is None
    assert keyring.calls == [(SERVICE_DEMO, "appkey"), (SERVICE_DEMO, "secretkey")]


def test_real_entry_only_when_asked(keyring):
    keyring.store(SERVICE_REAL)
    assert read_keychain(is_mock=False).is_mock is False
    with pytest.raises(KiwoomKeychainError, match="모의투자 서버"):
        read_keychain(is_mock=True)


def test_profile_mode_from_settings(keyring, settings):
    settings({"profiles": {"모의계좌": {"mode": "demo"}}, "current_profile": "모의계좌"})
    keyring.store(profile_service("모의계좌"))
    creds = read_keychain(profile="모의계좌")
    assert creds.is_mock is True and creds.profile == "모의계좌"
    # is_mock that agrees is a passing check
    assert read_keychain(profile="모의계좌", is_mock=True).app_key == KEY


def test_profile_mismatch_raises(keyring, settings):
    settings({"profiles": {"실전계좌": {"mode": "real"}}})
    keyring.store(profile_service("실전계좌"))
    with pytest.raises(KiwoomKeychainError, match="실전투자 키인데"):
        read_keychain(profile="실전계좌", is_mock=True)
    assert keyring.calls == []  # refused before touching the keychain


def test_unknown_profile_needs_is_mock(keyring):
    keyring.store(profile_service("x"))
    with pytest.raises(KiwoomKeychainError, match="is_mock"):
        read_keychain(profile="x")
    assert read_keychain(profile="x", is_mock=True).is_mock is True


def test_current_mock_profile_used_when_nothing_given(keyring, settings):
    settings({"profiles": {"a": {"mode": "demo"}}, "current_profile": "a"})
    keyring.store(profile_service("a"))
    creds = read_keychain()
    assert creds.profile == "a" and creds.is_mock is True


def test_current_live_profile_is_not_used_implicitly(keyring, settings):
    """A live alias marked current in kiwoomcli must be named to be used."""
    settings({"profiles": {"a": {"mode": "real"}}, "current_profile": "a"})
    keyring.store(profile_service("a"))
    with pytest.raises(KiwoomKeychainError, match="모의투자 별칭이 아닙니다"):
        read_keychain()
    assert keyring.calls == []
    assert read_keychain(profile="a").is_mock is False
    assert read_keychain(is_mock=False).profile == "a"


def test_nothing_to_go_on_raises_instead_of_guessing_live(keyring):
    keyring.store(SERVICE_REAL)
    with pytest.raises(KiwoomKeychainError, match="정할 수 없습니다"):
        read_keychain()
    assert keyring.calls == []


def test_is_mock_falls_back_to_default_setup_alias(keyring, settings):
    # A plain `kiwoomcli setup` stores under the alias, never under kiwoom-demo.
    settings({"profiles": {"모의계좌": {"mode": "demo"}}, "current_profile": "모의계좌"})
    keyring.store(profile_service("모의계좌"))
    creds = read_keychain(is_mock=True)
    assert creds.profile == "모의계좌" and creds.is_mock is True
    assert keyring.calls[0] == (SERVICE_DEMO, "appkey")  # per-server entry still wins first


def test_is_mock_fallback_never_crosses_servers(keyring, settings):
    settings({"profiles": {"실전계좌": {"mode": "real"}}, "current_profile": "실전계좌"})
    keyring.store(profile_service("실전계좌"))
    with pytest.raises(KiwoomKeychainError, match="'실전계좌'"):
        read_keychain(is_mock=True)


def test_is_mock_fallback_prefers_current_then_sole_alias(keyring, settings):
    settings({
        "profiles": {"a": {"mode": "demo"}, "b": {"mode": "demo"}, "r": {"mode": "real"}},
        "current_profile": "r",
    })
    keyring.store(profile_service("a")).store(profile_service("b"))
    with pytest.raises(KiwoomKeychainError):  # two demo aliases, none current: ambiguous
        read_keychain(is_mock=True)
    settings({"profiles": {"a": {"mode": "demo"}, "b": {"mode": "demo"}}, "current_profile": "b"})
    assert read_keychain(is_mock=True).profile == "b"


def test_half_entry_counts_as_missing(keyring):
    keyring.entries[(SERVICE_DEMO, "appkey")] = KEY
    with pytest.raises(KiwoomKeychainError, match="없습니다") as info:
        read_keychain(is_mock=True)
    assert KEY not in str(info.value)


def test_backend_error_is_wrapped_without_secrets(monkeypatch, settings):
    class NoKeyringError(RuntimeError):
        pass

    fake = FakeKeyring(fail=NoKeyringError("no backend"))
    monkeypatch.setitem(sys.modules, "keyring", fake)
    with pytest.raises(KiwoomKeychainError, match="NoKeyringError") as info:
        read_keychain(is_mock=True)
    assert isinstance(info.value, KiwoomError)


def test_keyring_not_installed(monkeypatch, settings):
    monkeypatch.setitem(sys.modules, "keyring", None)  # import raises ImportError
    with pytest.raises(KiwoomKeychainError, match=r"kiwoom-client\[keychain\]"):
        read_keychain(is_mock=True)


def test_broken_settings_json(keyring, tmp_path, monkeypatch):
    path = tmp_path / "settings.json"
    path.write_text("{not json", encoding="utf-8")
    monkeypatch.setattr(_keychain, "default_settings_path", lambda: path)
    with pytest.raises(KiwoomKeychainError, match=r"settings\.json"):
        read_keychain(is_mock=True)


def test_without_platformdirs_settings_are_skipped(keyring, monkeypatch):
    monkeypatch.setattr(_keychain, "default_settings_path", lambda: None)
    keyring.store(SERVICE_DEMO)
    assert read_keychain(is_mock=True).app_key == KEY


def test_facades_build_clients_without_leaking(keyring, caplog):
    keyring.store(SERVICE_DEMO)
    with caplog.at_level(logging.DEBUG):
        api = KiwoomAPI.from_keychain(is_mock=True, rate_limit=None)
        aapi = AsyncKiwoomAPI.from_keychain(is_mock=True)
    assert api._is_mock is True and aapi._is_mock is True
    assert "mockapi" in api._base_client.base_url
    for text in (repr(api), repr(aapi), caplog.text):
        assert KEY not in text and SECRET not in text
