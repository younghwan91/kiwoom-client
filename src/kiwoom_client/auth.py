"""OAuth2 authentication for Kiwoom REST API."""

from __future__ import annotations

import asyncio
import logging
import os
import threading
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Protocol, TypedDict, runtime_checkable

import httpx

from kiwoom_client import _token_file
from kiwoom_client._errors import KiwoomError, error_hint, parse_error_code
from kiwoom_client._redact import mask_secret, token_state
from kiwoom_client.config import TOKEN

logger = logging.getLogger(__name__)

#: Kiwoom's ``expires_dt`` is Korean wall time.
_KST = timezone(timedelta(hours=9))


class KiwoomAuthError(KiwoomError):
    """Token issuance or revocation failed.

    Attributes:
        error_code: Kiwoom's 4-digit code from the message (``[8030:...]``),
            or None.
        hint: One-line next step (e.g. which ``is_mock`` to use), or None.
            Also appended to ``str(exc)``.
    """

    def __init__(self, *args: object, hint: str | None = None) -> None:
        """Record the error code and hint, and append the hint to the message.

        Args:
            *args: Exception arguments; ``args[0]`` is the message, parsed for
                ``error_code``.
            hint: Optional next step, added as a ``"힌트:"`` line after the
                message.
        """
        self.error_code: int | None = parse_error_code(args[0]) if args else None
        self.hint = hint
        if hint and args:
            args = (f"{args[0]}\n  힌트: {hint}", *args[1:])
        super().__init__(*args)


def _auth_failure(
    prefix: str, detail: str, return_code: object, base_url: str | None
) -> KiwoomAuthError:
    """Build a KiwoomAuthError with a hint derived from Kiwoom's error code.

    Args:
        prefix: What failed, e.g. ``"토큰 발급 실패"``.
        detail: Kiwoom's message (``return_msg``) or other detail.
        return_code: The response's ``return_code``, if any.
        base_url: The auth client's base URL, used to name the server.

    Returns:
        An error whose message is ``"<prefix>: <detail>"`` (not raised here).
    """
    hint = error_hint(parse_error_code(detail), return_code, base_url)
    return KiwoomAuthError(f"{prefix}: {detail}", hint=hint)


def _http_failure(prefix: str, exc: httpx.HTTPError, base_url: str | None) -> KiwoomAuthError:
    """Like :func:`_auth_failure` for transport/status errors.

    For an HTTP error status the body's ``return_msg`` (if any) is added to the
    message, since httpx's own text doesn't include it.

    Args:
        prefix: What failed, e.g. ``"토큰 발급 요청 실패"``.
        exc: The httpx error raised by the request.
        base_url: The auth client's base URL, used to name the server.

    Returns:
        An error ready to raise ``from exc``.
    """
    detail = str(exc)
    return_code: object = None
    if isinstance(exc, httpx.HTTPStatusError):
        try:
            body = exc.response.json()
        except ValueError:
            body = None
        if isinstance(body, dict) and body.get("return_msg"):
            detail = f"{detail} — {body['return_msg']}"
            return_code = body.get("return_code")
    return _auth_failure(prefix, detail, return_code, base_url)


def _json_object(resp: httpx.Response, prefix: str, base_url: str | None) -> dict[str, Any]:
    """The JSON object in a successful token-endpoint reply.

    Args:
        resp: A 2xx response from ``/oauth2/token`` or ``/oauth2/revoke``.
        prefix: What failed, e.g. ``"토큰 발급 실패"``.
        base_url: The auth client's base URL, used to name the server.

    Returns:
        The parsed body.

    Raises:
        KiwoomAuthError: If the body is not JSON (e.g. an HTML maintenance
            page) or not a JSON object.
    """
    try:
        data = resp.json()
    except ValueError as exc:  # json.JSONDecodeError, UnicodeDecodeError
        raise _auth_failure(
            prefix, f"JSON 이 아닌 응답입니다 (HTTP {resp.status_code})", None, base_url
        ) from exc
    if not isinstance(data, dict):
        raise _auth_failure(
            prefix, f"JSON 객체가 아닌 응답입니다 ({type(data).__name__})", None, base_url
        )
    return data


@runtime_checkable
class TokenProvider(Protocol):
    """Anything that can hand :class:`BaseClient` a usable access token.

    :class:`KiwoomAuth` implements this. Supply your own to share a single
    token across processes (Redis, a file, a sidecar service).

    ``refresh_token`` may also take an optional ``stale`` argument (the token
    the rejected request sent); :class:`BaseClient` passes it only to
    providers whose ``refresh_token`` has a parameter named ``stale``, so a
    provider with the plain no-argument signature keeps working.
    """

    def get_valid_token(self) -> str:
        """Return a token that is valid now, issuing one if needed.

        Returns:
            The access token to send as ``Bearer``.
        """

    def refresh_token(self) -> str:
        """Discard the cached token and issue a fresh one.

        Returns:
            The newly issued access token.
        """


@runtime_checkable
class AsyncTokenProvider(Protocol):
    """Async counterpart of :class:`TokenProvider` (same optional ``stale``)."""

    async def get_valid_token(self) -> str:
        """Return a token that is valid now, issuing one if needed.

        Returns:
            The access token to send as ``Bearer``.
        """

    async def refresh_token(self) -> str:
        """Discard the cached token and issue a fresh one.

        Returns:
            The newly issued access token.
        """


class _TokenCache:
    """Credentials, token + expiry state and the optional on-disk cache shared
    by the sync and async auth clients.
    """

    #: Reissue this many seconds before expiry (kiwoom_client.config.TOKEN).
    DEFAULT_EXPIRY_MARGIN = TOKEN.expiry_margin
    #: Seconds before a token issue/revoke request gives up.
    DEFAULT_TIMEOUT = TOKEN.timeout

    def __init__(
        self,
        app_key: str,
        app_secret: str,
        base_url: str,
        expiry_margin: float = DEFAULT_EXPIRY_MARGIN,
        token_cache: str | os.PathLike[str] | None = None,
    ) -> None:
        """Start with no token.

        Args:
            app_key: API app key.
            app_secret: API app secret.
            base_url: API base URL (a trailing ``/`` is dropped).
            expiry_margin: Seconds before expiry at which a token counts as
                expiring.
            token_cache: Optional on-disk cache path (``~`` is expanded).
        """
        self.expiry_margin = expiry_margin
        self._token: str | None = None
        self._expires_at: float | None = None
        self.token_cache: Path | None = (
            Path(token_cache).expanduser() if token_cache is not None else None
        )
        self.app_key = app_key
        self.app_secret = app_secret
        self.base_url = base_url.rstrip("/")

    def _cache_key(self) -> str:
        """This client's entry id in ``token_cache`` (server URL + app key).

        Returns:
            The id from :func:`kiwoom_client._token_file.entry_id`.
        """
        return _token_file.entry_id(self.base_url, self.app_key)

    def _load_cached(self, rejected: str | None = None) -> bool:
        """Adopt a still-valid token from ``token_cache``; True if one was found.

        Callers use it when no usable token is held: none at all, one that is
        expiring, or one the server just refused. A held token is then
        replaced by a live cached one — another process using the same file
        may already have reissued. A cached token within ``expiry_margin`` of
        expiry, the token already held, and ``rejected`` are not adopted.

        Args:
            rejected: A token the server just refused; never adopted.

        Returns:
            True if a token was loaded into memory, else False.
        """
        if self.token_cache is None:
            return False
        found = _token_file.load(self.token_cache, self._cache_key())
        if found is None:
            return False
        token, expires_at = found
        if token in (self._token, rejected) or self._expiring_at(expires_at):
            return False
        self._token, self._expires_at = token, expires_at
        return True

    def _reuse(self, rejected: str | None = None) -> bool:
        """True if :attr:`token` can be handed out without asking Kiwoom.

        The in-memory token counts if it is not expiring (and is not
        ``rejected``); otherwise a live token from ``token_cache`` is adopted
        (:meth:`_load_cached`) — another process may already have reissued.

        Args:
            rejected: A token the server just refused; never reused.

        Returns:
            False when a new token has to be issued.
        """
        if self._token is not None and self._token != rejected and not self._is_expiring():
            return True
        return self._load_cached(rejected)

    def _discard(self, stale: str | None) -> None:
        """Before a forced reissue: forget the in-memory token and its expiry.

        The ``token_cache`` entry is dropped only if it still holds the token
        being replaced, so a newer token another process wrote is kept.

        Args:
            stale: The token a rejected request sent, or None for the one
                held in memory.
        """
        rejected = stale if stale is not None else self._token
        self._token = None
        self._expires_at = None
        if rejected is not None:
            self._drop_cached(rejected)

    def _drop_cached(self, token: str) -> None:
        """Drop the ``token_cache`` entry, but only if it still holds ``token``.

        Args:
            token: The token that must not be reused.
        """
        if self.token_cache is None:
            return
        found = _token_file.load(self.token_cache, self._cache_key())
        if found is not None and found[0] == token:
            _token_file.drop(self.token_cache, self._cache_key())

    def __repr__(self) -> str:
        """Base URL, masked app key and secret, token state and expiry.

        Returns:
            A repr that never shows the secret or the token.
        """
        # Never the secret or the token: see kiwoom_client._redact.
        return (
            f"{type(self).__name__}(base_url={self.base_url!r}, "
            f"app_key={mask_secret(self.app_key)!r}, "
            f"app_secret={mask_secret(self.app_secret, 0)!r}, "
            f"token={token_state(self._token)!r}, expires_at={self._expires_at!r})"
        )

    @property
    def token(self) -> str | None:
        """The cached access token, or None if never issued / revoked."""
        return self._token

    @property
    def expires_at(self) -> float | None:
        """Unix timestamp of token expiry, or None if the API didn't say."""
        return self._expires_at

    def _store(self, data: dict[str, Any]) -> str:
        """Cache the token from a token response, or raise if there isn't one.

        With ``token_cache`` set, the token is also saved to disk — or, when
        the response has no usable expiry, any cached entry is dropped.

        Args:
            data: The ``/oauth2/token`` response body; the token is read from
                ``token`` or ``access_token``.

        Returns:
            The stored access token.

        Raises:
            KiwoomAuthError: If the response carries no token.
        """
        token = data.get("token") or data.get("access_token")
        if not token:
            msg = data.get("return_msg") or "응답에 토큰이 없습니다"
            raise _auth_failure("토큰 발급 실패", msg, data.get("return_code"), self.base_url)
        self._token = token
        self._expires_at = self._parse_expiry(data)
        if self.token_cache is not None:
            if self._expires_at is None:
                # Without an expiry a later process could not tell if it is still good.
                _token_file.drop(self.token_cache, self._cache_key())
            else:
                _token_file.save(self.token_cache, self._cache_key(), token, self._expires_at)
        return token

    def _forget(self, token: str) -> None:
        """After revoking ``token``: drop it from memory and from ``token_cache``.

        Each is dropped only if it holds ``token`` — the cache may already
        carry a newer token another process issued.

        Args:
            token: The token that was revoked.
        """
        if token == self._token:
            self._token = None
            self._expires_at = None
        self._drop_cached(token)

    def _is_expiring(self) -> bool:
        """True if the token is within the margin of expiry.

        An unknown expiry (the API returned no expiry field) counts as *not*
        expiring — we let a 401 drive the refresh instead of reissuing blindly.

        Returns:
            True once ``now >= expires_at - expiry_margin``.
        """
        return self._expiring_at(self._expires_at)

    def _expiring_at(self, expires_at: float | None) -> bool:
        """True if a token expiring at ``expires_at`` is within the margin.

        Args:
            expires_at: Unix timestamp of expiry, or None (unknown: not
                expiring).

        Returns:
            True once ``now >= expires_at - expiry_margin``.
        """
        if expires_at is None:
            return False
        return time.time() >= expires_at - self.expiry_margin

    @staticmethod
    def _parse_expiry(data: dict[str, Any]) -> float | None:
        """Turn Kiwoom's expiry field into a unix timestamp.

        Kiwoom returns ``expires_dt`` as Korean wall time (KST)
        ``yyyyMMddHHmmss`` — read as KST whatever the host's time zone; some
        responses carry a plain ``expires_in`` in seconds instead. Anything
        unparseable yields None (expiry unknown).

        Args:
            data: The ``/oauth2/token`` response body.

        Returns:
            The expiry as a Unix timestamp (``expires_dt`` preferred over
            ``expires_in``), or None.
        """
        expires_dt = data.get("expires_dt")
        if expires_dt:
            try:
                stamp = datetime.strptime(str(expires_dt), "%Y%m%d%H%M%S")
                return stamp.replace(tzinfo=_KST).timestamp()
            except (ValueError, TypeError):
                pass

        expires_in = data.get("expires_in")
        if expires_in is not None:
            try:
                return time.time() + float(expires_in)
            except (ValueError, TypeError):
                pass

        return None


class _TokenRequestBody(TypedDict):
    """JSON body of ``POST /oauth2/token`` (au10001). Type only: still a plain dict."""

    grant_type: str
    appkey: str
    secretkey: str


class _RevokeRequestBody(TypedDict):
    """JSON body of ``POST /oauth2/revoke`` (au10002). Type only: still a plain dict."""

    appkey: str
    secretkey: str
    token: str


def _token_request_body(app_key: str, app_secret: str) -> _TokenRequestBody:
    """JSON body for ``POST /oauth2/token`` (client-credentials grant).

    Args:
        app_key: API app key.
        app_secret: API app secret.

    Returns:
        ``{"grant_type", "appkey", "secretkey"}``.
    """
    return {
        "grant_type": "client_credentials",
        "appkey": app_key,
        "secretkey": app_secret,
    }


def _revoke_request_body(app_key: str, app_secret: str, token: str) -> _RevokeRequestBody:
    """JSON body for ``POST /oauth2/revoke``.

    Args:
        app_key: API app key.
        app_secret: API app secret.
        token: The access token to revoke.

    Returns:
        ``{"appkey", "secretkey", "token"}``.
    """
    return {"appkey": app_key, "secretkey": app_secret, "token": token}


def _warn_if_refused(data: dict[str, Any]) -> None:
    """Log a warning when Kiwoom answered a revoke with an error.

    The answer is HTTP 200 either way, so without this a refused revoke looks
    like a successful one.

    Args:
        data: The revoke response body.
    """
    code = data.get("return_code")
    if code in (None, 0, "0"):
        return
    message = data.get("return_msg")
    hint = error_hint(parse_error_code(message), code)
    logger.warning(
        "토큰 폐기가 거부됐습니다: return_code=%s %s%s",
        code, message or "", f" — {hint}" if hint else "",
    )  # fmt: skip


_JSON_HEADERS = {"Content-Type": "application/json;charset=UTF-8"}


class KiwoomAuth(_TokenCache):
    """Handles OAuth2 token issuance, caching, expiry tracking and revocation.

    The issued token is cached together with its expiry. ``get_valid_token()``
    reissues automatically once the token is within ``expiry_margin`` seconds
    of expiring, so long-running processes don't die on an expired token.

    Args:
        app_key: API app key.
        app_secret: API app secret.
        base_url: API base URL.
        expiry_margin: Reissue this many seconds before actual expiry.
        timeout: HTTP timeout for the token endpoints (default 30s).
        token_cache: Optional path of a JSON file to keep the token in, so the
            next process with the same app key reuses it instead of asking
            Kiwoom for a new one. Written with mode 0600; holds the token but
            never the app key or secret. None (default) keeps it in memory only.
    """

    def __init__(
        self,
        app_key: str,
        app_secret: str,
        base_url: str,
        expiry_margin: float = _TokenCache.DEFAULT_EXPIRY_MARGIN,
        *,
        timeout: float | httpx.Timeout = _TokenCache.DEFAULT_TIMEOUT,
        token_cache: str | os.PathLike[str] | None = None,
    ) -> None:
        super().__init__(app_key, app_secret, base_url, expiry_margin, token_cache)
        self._client = httpx.Client(base_url=self.base_url, timeout=timeout)
        self._lock = threading.Lock()

    def close(self) -> None:
        """Close the HTTP client. The token is kept (not revoked)."""
        self._client.close()

    def __enter__(self) -> KiwoomAuth:
        """Use the auth client as a context manager.

        Returns:
            This auth client.
        """
        return self

    def __exit__(self, *args: Any) -> None:
        """Close the HTTP client on leaving the ``with`` block.

        Args:
            *args: Exception type, value and traceback; ignored.
        """
        self.close()

    def issue_token(self) -> dict[str, Any]:
        """접근토큰발급 (Access Token Issuance).

        POST /oauth2/token

        Returns:
            Dict with 'token' (access token string), 'token_type', and an
            expiry field ('expires_dt' or 'expires_in').

        Raises:
            KiwoomAuthError: If the request fails or carries no token.
        """
        try:
            resp = self._client.post(
                "/oauth2/token",
                json=_token_request_body(self.app_key, self.app_secret),
                headers=_JSON_HEADERS,
            )
            resp.raise_for_status()
        except httpx.HTTPError as exc:
            raise _http_failure("토큰 발급 요청 실패", exc, self.base_url) from exc

        data = _json_object(resp, "토큰 발급 실패", self.base_url)
        self._store(data)
        return data

    def revoke_token(self, token: str) -> dict[str, Any]:
        """접근토큰폐기 (Access Token Revocation).

        Args:
            token: The access token to revoke.

        Returns:
            API response dict.

        Raises:
            KiwoomAuthError: If the request fails.
        """
        try:
            resp = self._client.post(
                "/oauth2/revoke",
                json=_revoke_request_body(self.app_key, self.app_secret, token),
                headers=_JSON_HEADERS,
            )
            resp.raise_for_status()
        except httpx.HTTPError as exc:
            raise _http_failure("토큰 폐기 요청 실패", exc, self.base_url) from exc

        data = _json_object(resp, "토큰 폐기 실패", self.base_url)
        self._forget(token)
        _warn_if_refused(data)
        return data

    # --- TokenProvider protocol ---

    def get_valid_token(self) -> str:
        """Return a currently-valid token, issuing or reissuing as needed.

        Order: the in-memory token if not expiring, then a live token from
        ``token_cache``, then a new one from :meth:`issue_token`. Thread-safe.

        Returns:
            The access token.

        Raises:
            KiwoomAuthError: If a new token is needed and issuance fails.
        """
        with self._lock:
            if not self._reuse():
                self.issue_token()
            assert self._token is not None  # issue_token raises otherwise
            return self._token

    def refresh_token(self, stale: str | None = None) -> str:
        """Force a new token even if the cached one still looks valid.

        The old token is also dropped from ``token_cache`` (only if the file
        still holds it). Thread-safe.

        Args:
            stale: The token a rejected request sent. If it has already been
                replaced — by a concurrent caller, or by another process in
                ``token_cache`` — that newer token is returned and nothing is
                issued, so N requests rejected together cause one reissue.
                None (default) always reissues.

        Returns:
            The newly issued access token, or the one that already replaced
            ``stale``.

        Raises:
            KiwoomAuthError: If issuance fails.
        """
        with self._lock:
            if stale is None or not self._reuse(stale):
                self._discard(stale)
                self.issue_token()
            assert self._token is not None
            return self._token


class AsyncKiwoomAuth(_TokenCache):
    """Asyncio counterpart of :class:`KiwoomAuth`.

    Concurrent callers awaiting ``get_valid_token()`` share a single issuance:
    the first one through issues, the rest await it and reuse the result.

    Args:
        app_key: API app key.
        app_secret: API app secret.
        base_url: API base URL.
        expiry_margin: Reissue this many seconds before actual expiry.
        timeout: HTTP timeout for the token endpoints (default 30s).
        token_cache: Optional path of a JSON file to keep the token in, so the
            next process with the same app key reuses it instead of asking
            Kiwoom for a new one. Written with mode 0600; holds the token but
            never the app key or secret. None (default) keeps it in memory only.
    """

    def __init__(
        self,
        app_key: str,
        app_secret: str,
        base_url: str,
        expiry_margin: float = _TokenCache.DEFAULT_EXPIRY_MARGIN,
        *,
        timeout: float | httpx.Timeout = _TokenCache.DEFAULT_TIMEOUT,
        token_cache: str | os.PathLike[str] | None = None,
    ) -> None:
        super().__init__(app_key, app_secret, base_url, expiry_margin, token_cache)
        self._client = httpx.AsyncClient(base_url=self.base_url, timeout=timeout)
        self._lock = asyncio.Lock()

    async def aclose(self) -> None:
        """Close the HTTP client. The token is kept (not revoked)."""
        await self._client.aclose()

    async def __aenter__(self) -> AsyncKiwoomAuth:
        """Use the auth client as an async context manager.

        Returns:
            This auth client.
        """
        return self

    async def __aexit__(self, *args: Any) -> None:
        """Close the HTTP client on leaving the ``async with`` block.

        Args:
            *args: Exception type, value and traceback; ignored.
        """
        await self.aclose()

    async def issue_token(self) -> dict[str, Any]:
        """접근토큰발급 (Access Token Issuance).

        POST /oauth2/token

        Returns:
            Dict with 'token' (access token string), 'token_type', and an
            expiry field ('expires_dt' or 'expires_in').

        Raises:
            KiwoomAuthError: If the request fails or carries no token.
        """
        try:
            resp = await self._client.post(
                "/oauth2/token",
                json=_token_request_body(self.app_key, self.app_secret),
                headers=_JSON_HEADERS,
            )
            resp.raise_for_status()
        except httpx.HTTPError as exc:
            raise _http_failure("토큰 발급 요청 실패", exc, self.base_url) from exc

        data = _json_object(resp, "토큰 발급 실패", self.base_url)
        self._store(data)
        return data

    async def revoke_token(self, token: str) -> dict[str, Any]:
        """접근토큰폐기 (Access Token Revocation).

        Args:
            token: The access token to revoke.

        Returns:
            API response dict.

        Raises:
            KiwoomAuthError: If the request fails.
        """
        try:
            resp = await self._client.post(
                "/oauth2/revoke",
                json=_revoke_request_body(self.app_key, self.app_secret, token),
                headers=_JSON_HEADERS,
            )
            resp.raise_for_status()
        except httpx.HTTPError as exc:
            raise _http_failure("토큰 폐기 요청 실패", exc, self.base_url) from exc

        data = _json_object(resp, "토큰 폐기 실패", self.base_url)
        self._forget(token)
        _warn_if_refused(data)
        return data

    # --- AsyncTokenProvider protocol ---

    async def get_valid_token(self) -> str:
        """Return a currently-valid token, issuing or reissuing as needed.

        Same order as :meth:`KiwoomAuth.get_valid_token`; concurrent callers
        share one issuance through an ``asyncio.Lock``.

        Returns:
            The access token.

        Raises:
            KiwoomAuthError: If a new token is needed and issuance fails.
        """
        async with self._lock:
            if not self._reuse():
                await self.issue_token()
            assert self._token is not None  # issue_token raises otherwise
            return self._token

    async def refresh_token(self, stale: str | None = None) -> str:
        """Force a new token even if the cached one still looks valid.

        Same as :meth:`KiwoomAuth.refresh_token`; concurrent callers share
        one reissue through an ``asyncio.Lock``.

        Args:
            stale: The token a rejected request sent. If it has already been
                replaced, that newer token is returned and nothing is issued.
                None (default) always reissues.

        Returns:
            The newly issued access token, or the one that already replaced
            ``stale``.

        Raises:
            KiwoomAuthError: If issuance fails.
        """
        async with self._lock:
            if stale is None or not self._reuse(stale):
                self._discard(stale)
                await self.issue_token()
            assert self._token is not None
            return self._token
