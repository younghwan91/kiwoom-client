"""Read app keys that Kiwoom's official CLI (``kiwoomcli setup``) stored in the OS keychain.

Backs ``KiwoomAPI.from_keychain()`` / ``AsyncKiwoomAPI.from_keychain()``. Opt-in:
needs the ``keychain`` extra (``pip install "kiwoom-client[keychain]"``, which
brings ``keyring`` and ``platformdirs``); nothing here runs unless called.

Layout written by the official toolkit (Kiwoom-Securities/Kiwoom-REST-API,
``kiwoom/core/secrets.py`` and ``profiles.py``), reimplemented from these facts:

* Library: ``keyring`` — macOS Keychain, Windows Credential Manager, Linux
  Secret Service. Each entry has the usernames ``"appkey"`` and ``"secretkey"``.
* Per account alias (what ``kiwoomcli setup`` asks for): service
  ``"kiwoom-profile-" + sha256(alias)[:16]`` (hex). The alias's server is kept in
  ``settings.json`` under ``platformdirs.user_config_dir("kiwoom")`` as
  ``{"profiles": {alias: {"mode": "real"|"demo"}}, "current_profile": alias}``.
* Per server, without an alias: service ``"kiwoom-real"`` / ``"kiwoom-demo"``.

The keychain only ever gives the key and secret back to the caller; neither is
logged nor put in an exception message.
"""

from __future__ import annotations

import hashlib
import importlib
import json
from pathlib import Path
from types import ModuleType
from typing import Any, NamedTuple

from kiwoom_client._errors import KiwoomError
from kiwoom_client._redact import masked_repr

__all__ = [
    "SERVICE_DEMO",
    "SERVICE_REAL",
    "KeychainCredentials",
    "KiwoomKeychainError",
    "profile_service",
    "read_keychain",
]

SERVICE_REAL = "kiwoom-real"
SERVICE_DEMO = "kiwoom-demo"
_PROFILE_PREFIX = "kiwoom-profile-"
_USER_APPKEY = "appkey"
_USER_SECRET = "secretkey"
_CONFIG_APP_NAME = "kiwoom"
_SETTINGS_FILE = "settings.json"
_INSTALL_HINT = 'pip install "kiwoom-client[keychain]"'


class KiwoomKeychainError(KiwoomError):
    """The OS keychain could not give a Kiwoom app key and secret.

    Raised by ``from_keychain()`` when ``keyring`` is not installed, the
    keychain backend is unavailable, no entry exists for the requested
    alias/server, or the alias's server contradicts ``is_mock``. The message
    never contains the key or the secret.
    """


class KeychainCredentials(NamedTuple):
    app_key: str
    app_secret: str
    is_mock: bool
    #: Keychain service the pair came from (``kiwoom-demo``, ``kiwoom-profile-…``).
    service: str
    #: Account alias used, or None for a per-server entry.
    profile: str | None

    def __repr__(self) -> str:
        """The fields with the key masked and the secret hidden."""
        return masked_repr(self)


def profile_service(alias: str) -> str:
    """Keychain service name the official CLI uses for an account alias."""
    digest = hashlib.sha256(alias.strip().encode("utf-8")).hexdigest()[:16]
    return _PROFILE_PREFIX + digest


def _load_keyring() -> ModuleType:
    try:
        return importlib.import_module("keyring")
    except ImportError as exc:
        raise KiwoomKeychainError(
            f"OS 키체인을 읽으려면 keyring 이 필요합니다: {_INSTALL_HINT}"
        ) from exc


def default_settings_path() -> Path | None:
    """``settings.json`` of the official toolkit, or None without ``platformdirs``."""
    try:
        platformdirs = importlib.import_module("platformdirs")
    except ImportError:
        return None
    return Path(platformdirs.user_config_dir(_CONFIG_APP_NAME)) / _SETTINGS_FILE


def _read_settings(path: Path | None) -> dict[str, Any]:
    if path is None or not path.exists():
        return {}
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise KiwoomKeychainError(f"{path} 를 읽을 수 없습니다: {type(exc).__name__}") from exc
    return payload if isinstance(payload, dict) else {}


def _profile_modes(settings: dict[str, Any]) -> dict[str, str]:
    raw = settings.get("profiles")
    if not isinstance(raw, dict):
        return {}
    return {
        str(alias).strip(): entry["mode"]
        for alias, entry in raw.items()
        if isinstance(entry, dict) and entry.get("mode") in ("real", "demo")
    }


def _server(is_mock: bool) -> str:
    return "모의투자" if is_mock else "실전투자"


def _get_pair(keyring: Any, service: str) -> tuple[str, str] | None:
    try:
        app_key = keyring.get_password(service, _USER_APPKEY)
        app_secret = keyring.get_password(service, _USER_SECRET)
    except Exception as exc:  # keyring.errors.KeyringError, NoKeyringError, backend errors
        raise KiwoomKeychainError(
            f"OS 키체인을 읽지 못했습니다 ({type(exc).__name__}). "
            "키체인을 쓸 수 없는 환경이면 from_env() 를 쓰세요."
        ) from exc
    if not app_key or not app_secret:
        return None
    return app_key, app_secret


def read_keychain(
    profile: str | None = None,
    *,
    is_mock: bool | None = None,
    settings_path: Path | None = None,
    keyring_module: ModuleType | None = None,
) -> KeychainCredentials:
    """Look up the app key/secret ``kiwoomcli setup`` stored.

    Which entry is read (the official toolkit's order, minus its
    ``KIWOOM_PROFILE``/``KIWOOM_MODE`` environment variables — this stays explicit):

    1. ``profile`` given → that alias's entry. Its server comes from
       ``settings.json``; an ``is_mock`` that contradicts it raises. If
       ``settings.json`` does not know the alias, ``is_mock`` is required.
    2. Otherwise ``is_mock`` given → the per-server entry
       (``kiwoom-demo`` / ``kiwoom-real``). ``kiwoomcli setup`` itself stores
       per alias, so when that entry is empty the current alias is used if it
       is on the same server, else the only alias on that server.
    3. Otherwise the ``current_profile`` in ``settings.json``, only when it is a
       mock-server (``demo``) alias.
    4. Otherwise raise — the live server is used only when named explicitly.

    Raises:
        KiwoomKeychainError: keyring missing or unusable, no entry, or a
            server mismatch.
    """
    path = settings_path if settings_path is not None else default_settings_path()
    settings = _read_settings(path)
    modes = _profile_modes(settings)
    raw_current = settings.get("current_profile")
    current = raw_current.strip() if isinstance(raw_current, str) and raw_current.strip() else None

    alias = profile.strip() if profile is not None else None
    if alias is None and is_mock is None:
        if current is None:
            raise KiwoomKeychainError(
                "어느 키를 읽을지 정할 수 없습니다. from_keychain(is_mock=True) 또는 "
                "from_keychain(profile=\"별칭\") 처럼 지정하세요 "
                "(kiwoomcli setup 의 현재 별칭도 없습니다)."
            )
        if modes.get(current) != "demo":
            # The current alias may be a live account: never connect to the live
            # server unless the caller asked for it by name or with is_mock=False.
            raise KiwoomKeychainError(
                f"kiwoomcli 의 현재 별칭 {current!r} 이 모의투자 별칭이 아닙니다. 실전 서버는 "
                "from_keychain(profile=\"별칭\") 또는 from_keychain(is_mock=False) 처럼 "
                "직접 지정해야 씁니다."
            )
        alias = current

    # (service, alias) candidates, all on one server.
    candidates: list[tuple[str, str | None]]
    if alias is not None:
        if not alias:
            raise KiwoomKeychainError("profile 별칭이 비어 있습니다.")
        mode = modes.get(alias)
        if mode is not None:
            profile_mock = mode == "demo"
            if is_mock is not None and is_mock != profile_mock:
                raise KiwoomKeychainError(
                    f"별칭 {alias!r} 은 {_server(profile_mock)} 키인데 "
                    f"is_mock={is_mock} 로 요청했습니다."
                )
            resolved_mock = profile_mock
        elif is_mock is not None:
            resolved_mock = is_mock
        else:
            raise KiwoomKeychainError(
                f"별칭 {alias!r} 의 서버(모의/실전)를 settings.json 에서 찾지 못했습니다. "
                "is_mock 을 함께 지정하세요."
            )
        candidates = [(profile_service(alias), alias)]
    else:
        assert is_mock is not None
        resolved_mock = is_mock
        wanted = "demo" if is_mock else "real"
        candidates = [(SERVICE_DEMO if is_mock else SERVICE_REAL, None)]
        same_server = sorted(name for name, m in modes.items() if m == wanted)
        if current in same_server:
            candidates.append((profile_service(current), current))
        elif len(same_server) == 1:
            candidates.append((profile_service(same_server[0]), same_server[0]))

    keyring = keyring_module if keyring_module is not None else _load_keyring()
    for service, used_alias in candidates:
        pair = _get_pair(keyring, service)
        if pair is not None:
            return KeychainCredentials(pair[0], pair[1], resolved_mock, service, used_alias)

    tried = ", ".join(service for service, _ in candidates)
    target = f"별칭 {alias!r}" if alias is not None else f"{_server(resolved_mock)} 서버"
    hint = "kiwoomcli setup 으로 저장하거나 from_env() 를 쓰세요."
    if alias is None and modes:
        names = ", ".join(repr(name) for name in sorted(modes))
        hint = f"profile= 에 kiwoomcli setup 의 별칭({names})을 넘겨 보세요."
    raise KiwoomKeychainError(f"키체인에 {target} 의 앱키·시크릿이 없습니다 ({tried}). {hint}")
