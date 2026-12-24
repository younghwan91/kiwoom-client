"""Named auth profiles: several accounts, picked one at a time by name.

A small JSON file maps a profile name to **where its keys are** and **which
server it is for** — never the keys themselves::

    {
      "version": 1,
      "profiles": {
        "paper": {"is_mock": true,  "env_file": "~/.config/kiwoom/paper.env"},
        "main":  {"is_mock": false, "keychain": "실전계좌"}
      }
    }

- ``env_file`` — a ``.env`` file with ``KIWOOM_APP_KEY``/``KIWOOM_APP_SECRET``
  (``~`` is expanded; a relative path is relative to the profiles file). Only
  that file is read — process environment variables are **not** mixed in, so
  a key exported in the shell can't end up under another profile's name.
- ``keychain`` — an account alias saved by Kiwoom's official ``kiwoomcli setup``
  (read with :func:`kiwoom_client._keychain.read_keychain`, ``keychain`` extra).
- ``is_mock`` — required, a JSON boolean. It is the profile's declared server;
  a ``KIWOOM_IS_MOCK`` in the env file or the alias's server in kiwoomcli's
  ``settings.json`` that disagrees raises :class:`KiwoomProfileError`.

Use it with :meth:`kiwoom_client.KiwoomAPI.from_profile`, ``kiwoom --profile NAME``
or ``kiwoom-client-mcp --profile NAME``. There is no default profile: nothing
is read unless a name is given, so the old behaviour (environment variables)
is unchanged and nothing can silently switch to a live account.

The file lives at ``~/.kiwoom-client/profiles.json`` unless
``KIWOOM_PROFILES_FILE`` names another path. It is written ``0600`` (a
current-user-only ACL on Windows, the same helper as the token cache), and on
POSIX a file that other users can write is refused: it decides which account
an order goes to. Fields that look like secrets (``app_key``, ``secret`` ...)
are rejected — keys belong in the env file or the keychain.
"""

from __future__ import annotations

import contextlib
import json
import os
import re
import stat
import sys
import tempfile
from collections.abc import Mapping
from dataclasses import dataclass
from pathlib import Path
from typing import Any, NamedTuple

from kiwoom_client._errors import KiwoomError
from kiwoom_client._redact import masked_repr
from kiwoom_client.config import ENV_IS_MOCK, ENV_PROFILES_FILE, PROFILES_FILE

__all__ = [
    "ENV_PROFILES_FILE",
    "KiwoomProfileError",
    "Profile",
    "ProfileCredentials",
    "default_profiles_path",
    "get_profile",
    "load_profiles",
    "remove_profile",
    "resolve_profile",
    "save_profile",
]

_VERSION = 1
#: Letters (Hangul included), digits, ``_``, ``.``, ``-``; 1-64 characters.
_NAME = re.compile(r"^[\w.-]{1,64}$")
_FIELDS = frozenset({"is_mock", "env_file", "keychain"})
_SECRET_HINTS = ("key", "secret", "token", "password", "passwd")


class KiwoomProfileError(KiwoomError, ValueError):
    """A named profile could not be read or used.

    Raised for a missing or invalid profiles file, an unknown name, a field
    that looks like a secret, an unsafe file mode, or a server (mock/live)
    that contradicts the profile's ``is_mock``. The message never holds a key.
    """


@dataclass(frozen=True)
class Profile:
    """One entry of the profiles file — where the keys are, not the keys.

    Attributes:
        name: The profile name.
        is_mock: True for the mock-trading server, False for the live one.
        env_file: Path of the ``.env`` file with the keys, or ``None``.
        keychain: kiwoomcli account alias, or ``None``.
    """

    name: str
    is_mock: bool
    env_file: str | None = None
    keychain: str | None = None

    def __post_init__(self) -> None:
        """Validate the name and that exactly one key source is set."""
        if not isinstance(self.name, str) or not _NAME.match(self.name):
            raise KiwoomProfileError(
                f"프로필 이름 {self.name!r} 은 쓸 수 없습니다 — 글자·숫자·_ . - 로 64자 이내"
            )
        if not isinstance(self.is_mock, bool):
            raise KiwoomProfileError(
                f"프로필 {self.name!r}: is_mock 은 true/false 여야 합니다 (모의/실전을 꼭 적습니다)"
            )
        sources = [s for s in (self.env_file, self.keychain) if s is not None]
        if len(sources) != 1:
            raise KiwoomProfileError(
                f"프로필 {self.name!r}: env_file 과 keychain 중 정확히 하나가 있어야 합니다"
            )
        if not isinstance(sources[0], str) or not sources[0].strip():
            raise KiwoomProfileError(f"프로필 {self.name!r}: 키 위치가 비어 있습니다")

    @property
    def server(self) -> str:
        """``"mock"`` or ``"live"``."""
        return "mock" if self.is_mock else "live"

    @property
    def server_label(self) -> str:
        """``"모의투자"`` or ``"실전투자"``."""
        return "모의투자" if self.is_mock else "실전투자"

    @property
    def source(self) -> str:
        """Where the keys are, for display: ``env-file:PATH`` or ``keychain:ALIAS``."""
        if self.env_file is not None:
            return f"env-file:{self.env_file}"
        return f"keychain:{self.keychain}"

    def to_json(self) -> dict[str, Any]:
        """The entry as stored in the file (without the name)."""
        entry: dict[str, Any] = {"is_mock": self.is_mock}
        if self.env_file is not None:
            entry["env_file"] = self.env_file
        else:
            entry["keychain"] = self.keychain
        return entry


class ProfileCredentials(NamedTuple):
    """Keys resolved for one profile by :func:`resolve_profile`.

    Attributes:
        app_key: App key.
        app_secret: App secret.
        is_mock: The profile's server.
        token_cache: ``KIWOOM_TOKEN_CACHE`` from the env file, or None.
        profile: The profile used.
    """

    app_key: str
    app_secret: str
    is_mock: bool
    token_cache: str | None
    profile: Profile

    def __repr__(self) -> str:
        """The fields with the key masked and the secret hidden."""
        return masked_repr(self)


def default_profiles_path(environ: Mapping[str, str] | None = None) -> Path:
    """The profiles file: ``KIWOOM_PROFILES_FILE`` or ``~/.kiwoom-client/profiles.json``.

    Args:
        environ: Mapping to read instead of ``os.environ``.

    Returns:
        The path with ``~`` expanded (the file need not exist).
    """
    source = os.environ if environ is None else environ
    raw = source.get(ENV_PROFILES_FILE, "").strip()
    return Path(raw or PROFILES_FILE).expanduser()


def _path(path: str | os.PathLike[str] | None) -> Path:
    return default_profiles_path() if path is None else Path(path).expanduser()


def _check_mode(path: Path) -> None:
    """Refuse a profiles file other users can write (POSIX only).

    Raises:
        KiwoomProfileError: if the group or others may write the file.
    """
    if sys.platform == "win32":
        return
    mode = path.stat().st_mode
    if mode & (stat.S_IWGRP | stat.S_IWOTH):
        raise KiwoomProfileError(
            f"{path} 를 다른 사용자가 고칠 수 있습니다(권한 {stat.S_IMODE(mode):o}) — "
            f"프로필 파일은 어느 계좌로 주문이 갈지 정하므로 chmod 600 {path} 뒤에 다시 하세요"
        )


def _entry(name: str, raw: Any, base: Path) -> Profile:
    """Validate one raw entry of the file.

    Raises:
        KiwoomProfileError: for a non-object entry, an unknown or secret-like
            field, or an invalid value.
    """
    if not isinstance(raw, dict):
        raise KiwoomProfileError(f"프로필 {name!r} 이 객체가 아닙니다")
    for field_name in raw:
        if field_name in _FIELDS:
            continue
        lowered = str(field_name).lower()
        if any(hint in lowered for hint in _SECRET_HINTS):
            raise KiwoomProfileError(
                f"프로필 {name!r} 에 비밀값처럼 보이는 필드 {field_name!r} 가 있습니다 — "
                "프로필 파일엔 키를 넣지 않습니다. env_file(.env 경로)이나 keychain(별칭)을 쓰세요"
            )
        raise KiwoomProfileError(
            f"프로필 {name!r} 에 알 수 없는 필드 {field_name!r} 가 있습니다 "
            f"(쓸 수 있는 필드: {', '.join(sorted(_FIELDS))})"
        )
    env_file = raw.get("env_file")
    if isinstance(env_file, str) and env_file.strip():
        resolved = Path(env_file.strip()).expanduser()
        env_file = str(resolved if resolved.is_absolute() else (base / resolved))
    keychain = raw.get("keychain")
    if isinstance(keychain, str):
        keychain = keychain.strip()
    if "is_mock" not in raw:
        raise KiwoomProfileError(
            f"프로필 {name!r} 에 is_mock 이 없습니다 — 모의(true)/실전(false)을 꼭 적습니다"
        )
    return Profile(name=name, is_mock=raw["is_mock"], env_file=env_file, keychain=keychain)


def load_profiles(path: str | os.PathLike[str] | None = None) -> dict[str, Profile]:
    """Read every profile in the file. Nothing in it is a secret.

    Args:
        path: Profiles file; ``None`` = :func:`default_profiles_path`.

    Returns:
        Profiles by name, sorted by name; empty when the file doesn't exist.

    Raises:
        KiwoomProfileError: unreadable or invalid file, unsafe file mode.
    """
    file = _path(path)
    if not file.exists():
        return {}
    _check_mode(file)
    try:
        payload = json.loads(file.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise KiwoomProfileError(f"{file} 를 읽을 수 없습니다: {type(exc).__name__}") from exc
    if not isinstance(payload, dict) or not isinstance(payload.get("profiles", {}), dict):
        raise KiwoomProfileError(f'{file}: {{"profiles": {{이름: {{...}}}}}} 형식이 아닙니다')
    raw = payload.get("profiles", {})
    return {name: _entry(name, raw[name], file.parent) for name in sorted(raw)}


def get_profile(name: str, path: str | os.PathLike[str] | None = None) -> Profile:
    """One profile by name (no key is read).

    Args:
        name: The profile name.
        path: Profiles file; ``None`` = :func:`default_profiles_path`.

    Returns:
        The profile.

    Raises:
        KiwoomProfileError: unknown name, or an invalid file.
    """
    file = _path(path)
    profiles = load_profiles(file)
    if name not in profiles:
        known = ", ".join(profiles) or "없음"
        raise KiwoomProfileError(
            f"프로필 {name!r} 이 {file} 에 없습니다 (있는 프로필: {known}). "
            "kiwoom profiles list 로 확인하세요"
        )
    return profiles[name]


def resolve_profile(
    name: str,
    *,
    is_mock: bool | None = None,
    path: str | os.PathLike[str] | None = None,
    keyring_module: Any = None,
) -> ProfileCredentials:
    """Read the keys of one profile, checking its server on the way.

    Args:
        name: The profile name.
        is_mock: Optional check — a value that contradicts the profile raises
            (it never switches the profile to the other server).
        path: Profiles file; ``None`` = :func:`default_profiles_path`.
        keyring_module: ``keyring`` stand-in for tests (keychain profiles).

    Returns:
        The keys, the profile's server and the env file's token cache path.

    Raises:
        KiwoomProfileError: unknown profile, a server contradiction, or keys
            that can't be read (the cause is chained).
    """
    from kiwoom_client._env import parse_bool, read_env_file, resolve_credentials

    profile = get_profile(name, path)
    if is_mock is not None and is_mock != profile.is_mock:
        raise KiwoomProfileError(
            f"프로필 {name!r} 은 {profile.server_label} 프로필인데 "
            f"{'모의투자' if is_mock else '실전투자'} 로 요청했습니다"
        )
    if profile.env_file is not None:
        env_file = Path(profile.env_file)
        try:
            declared = read_env_file(env_file).get(ENV_IS_MOCK, "").strip()
            if declared and parse_bool(declared) != profile.is_mock:
                raise KiwoomProfileError(
                    f"프로필 {name!r} 은 {profile.server_label} 인데 {env_file} 의 "
                    f"{ENV_IS_MOCK}={declared} 와 맞지 않습니다"
                )
            # environ={}: only the profile's file, never a key exported in the shell.
            creds = resolve_credentials(env_file, is_mock=profile.is_mock, environ={})
        except KiwoomProfileError:
            raise
        except (OSError, ValueError) as exc:
            raise KiwoomProfileError(f"프로필 {name!r} 의 키를 읽지 못했습니다: {exc}") from exc
        return ProfileCredentials(
            creds.app_key, creds.app_secret, profile.is_mock, creds.token_cache, profile
        )
    from kiwoom_client._keychain import KiwoomKeychainError, read_keychain

    assert profile.keychain is not None
    try:
        found = read_keychain(
            profile.keychain, is_mock=profile.is_mock, keyring_module=keyring_module
        )
    except KiwoomKeychainError as exc:
        raise KiwoomProfileError(f"프로필 {name!r} 의 키를 읽지 못했습니다: {exc}") from exc
    return ProfileCredentials(found.app_key, found.app_secret, profile.is_mock, None, profile)


def _write(file: Path, profiles: Mapping[str, Profile]) -> None:
    """Replace the profiles file atomically with a private (0600) file."""
    from kiwoom_client._token_file import _protect

    created_parent = not file.parent.exists()
    file.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    if created_parent:
        _protect(file.parent, is_dir=True, what="프로필 파일")
    payload = {
        "version": _VERSION,
        "profiles": {name: profiles[name].to_json() for name in sorted(profiles)},
    }
    fd, tmp = tempfile.mkstemp(prefix=".profiles-", suffix=".tmp", dir=file.parent)
    try:
        _protect(Path(tmp), what="프로필 파일")
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            json.dump(payload, handle, ensure_ascii=False, indent=2)
            handle.write("\n")
        os.chmod(tmp, 0o600)
        os.replace(tmp, file)
    except BaseException:
        with contextlib.suppress(OSError):
            os.unlink(tmp)
        raise


def save_profile(
    profile: Profile, path: str | os.PathLike[str] | None = None, *, replace: bool = False
) -> Path:
    """Add (or with ``replace``, overwrite) one profile; the file stays ``0600``.

    Args:
        profile: The profile to store.
        path: Profiles file; ``None`` = :func:`default_profiles_path`.
        replace: Whether an existing profile of that name may be overwritten.

    Returns:
        The profiles file written.

    Raises:
        KiwoomProfileError: the name exists and ``replace`` is false, or the
            existing file is invalid.
    """
    file = _path(path)
    profiles = load_profiles(file)
    if profile.name in profiles and not replace:
        raise KiwoomProfileError(
            f"프로필 {profile.name!r} 이 이미 있습니다 — 바꾸려면 먼저 지우세요"
        )
    profiles[profile.name] = profile
    _write(file, profiles)
    return file


def remove_profile(name: str, path: str | os.PathLike[str] | None = None) -> Path:
    """Delete one profile entry (the env file or keychain entry is left alone).

    Args:
        name: The profile name.
        path: Profiles file; ``None`` = :func:`default_profiles_path`.

    Returns:
        The profiles file written.

    Raises:
        KiwoomProfileError: unknown name, or an invalid file.
    """
    file = _path(path)
    get_profile(name, file)
    profiles = load_profiles(file)
    del profiles[name]
    _write(file, profiles)
    return file
