"""Base HTTP clients for the Kiwoom REST API: auth, pagination, error handling."""

from __future__ import annotations

import asyncio
import inspect
import logging
import time
from collections.abc import AsyncIterator, Awaitable, Callable, Iterator, Mapping
from functools import partial
from typing import Any, NamedTuple, Protocol, TypeVar

import httpx

from kiwoom_client._errors import KiwoomError, error_hint, parse_error_code
from kiwoom_client._redact import mask_secret, server_label, token_state
from kiwoom_client.auth import AsyncTokenProvider, TokenProvider
from kiwoom_client.config import HTTP, SERVERS
from kiwoom_client.rate_limiter import AsyncPerKeyRateLimiter, PerKeyRateLimiter
from kiwoom_client.spec import _official_message

#: DEBUG-level request tracing: api-id, path, HTTP status, return_code, retries.
#: Never headers or bodies — the token travels in a header, account numbers
#: in bodies.
logger = logging.getLogger(__name__)

#: What a module method hands back — a dict for the sync client, an awaitable
#: of one for the async client. Lets both share the 15 endpoint modules.
ResponseT = TypeVar("ResponseT", covariant=True)

#: One page of a continuation query, as the caller's endpoint method types it.
PageT = TypeVar("PageT", bound=Mapping[str, Any])


class KiwoomAPIError(KiwoomError):
    """Kiwoom API error with return_code and return_msg.

    Raised for any non-zero ``return_code``. Where the code or the message
    says more, a subclass is raised instead (:class:`KiwoomTokenError`,
    :class:`KiwoomRateLimitError`, ...) — all of them are still
    ``KiwoomAPIError``, with the same ``code``/``message``/``response``.

    Attributes:
        code: ``return_code`` from the payload.
        message: ``return_msg`` from the payload, untouched.
        response: The whole payload.
        error_code: Kiwoom's 4-digit error code embedded in ``return_msg``
            (``"...[8005:Token이 유효하지 않습니다]"`` -> ``8005``), or None.
        official_message: Kiwoom's message for ``error_code`` from the
            official error-code table (``kiwoom_client.spec.error_code``),
            with ``{?}`` placeholders, or None when there is no code or the
            table does not list it.
        hint: One-line next step from the library, or None.
    """

    def __init__(
        self, code: int, message: str, response: dict[str, Any] | None = None
    ) -> None:
        """Build the error; ``str(exc)`` is ``"[<code>] <message>"``.

        Args:
            code: ``return_code`` from the payload.
            message: ``return_msg`` from the payload; ``error_code`` is parsed
                from it.
            response: The whole payload, if available.
        """
        self.code = code
        self.message = message
        self.response = response
        self.error_code: int | None = parse_error_code(message)
        #: The official table's text for ``error_code`` (``{?}`` = filled in by
        #: Kiwoom), or None. ``message`` keeps what the server actually sent.
        self.official_message: str | None = _official_message(self.error_code)
        #: One-line next step (e.g. "is_mock=True 로 바꾸세요"), or None. Also
        #: appended to ``str(exc)``; ``message`` keeps the raw return_msg.
        self.hint: str | None = None
        super().__init__(f"[{code}] {message}")

    def __reduce__(self) -> tuple[Any, ...]:
        """Pickle support that survives the formatted ``args``.

        Returns:
            ``(cls, (code, message, response), state)`` where ``state`` holds
            the instance ``__dict__`` plus ``args``.
        """
        # Exception's default pickling calls cls(*self.args) — args is the
        # formatted string, not (code, message, response). Rebuild from the
        # constructor arguments, then restore hint/error_code and ``args``
        # (which carries the hint text in str(exc)).
        state = {**self.__dict__, "args": self.args}
        return (type(self), (self.code, self.message, self.response), state)

    def _with_hint(self, hint: str | None) -> KiwoomAPIError:
        """Attach a hint and fold it into ``str(exc)``. Returns self.

        Args:
            hint: One-line next step, or None/empty to leave the error as is.

        Returns:
            This error, so the call can sit in a ``raise`` statement.
        """
        if hint:
            self.hint = hint
            self.args = (f"{self.args[0]}\n  힌트: {hint}",)
        return self


class KiwoomTokenError(KiwoomAPIError):
    """The access token was rejected (``return_code`` 3; 8003/8005/8010/8103).

    Raised only after the automatic reissue-and-retry has already been tried
    (or when no token provider is attached).
    """


class KiwoomServerMismatchError(KiwoomTokenError):
    """Mock/live mismatch: a mock key or token used on the live server, or
    the reverse (8030/8031). Check ``is_mock`` against the kind of key.
    """


class KiwoomRateLimitError(KiwoomAPIError):
    """Request quota exceeded (``return_code`` 5; 1700/1701/1702), after the
    automatic backoff retries ran out.
    """


class KiwoomRequestError(KiwoomAPIError):
    """The request itself is malformed — missing or invalid parameters,
    unknown api-id, bad headers (15xx, 1687).
    """


class KiwoomStockNotFoundError(KiwoomRequestError):
    """Unknown stock code or market/exchange for it (1901/1902/1903)."""


class KiwoomUnsupportedError(KiwoomAPIError):
    """The API is not offered for this account or server — e.g. not
    available on the mock server (8104) or for corporate customers (8200).
    """


_ERROR_CODE_CLASSES: dict[int, type[KiwoomAPIError]] = {
    **dict.fromkeys((8003, 8005, 8010, 8103), KiwoomTokenError),
    **dict.fromkeys((8030, 8031), KiwoomServerMismatchError),
    **dict.fromkeys((1700, 1701, 1702), KiwoomRateLimitError),
    **dict.fromkeys(
        (1501, 1504, 1505, 1511, 1512, 1513, 1514, 1515, 1516, 1517, 1687),
        KiwoomRequestError,
    ),
    **dict.fromkeys((1901, 1902, 1903), KiwoomStockNotFoundError),
    **dict.fromkeys((8104, 8200), KiwoomUnsupportedError),
}

_RETURN_CODE_CLASSES: dict[int, type[KiwoomAPIError]] = {
    3: KiwoomTokenError,
    5: KiwoomRateLimitError,
}


def api_error_class(return_code: Any, message: Any) -> type[KiwoomAPIError]:
    """Pick the most specific :class:`KiwoomAPIError` subclass for a payload.

    The 4-digit code inside ``return_msg`` wins; ``return_code`` is the
    fallback; anything unrecognised is a plain ``KiwoomAPIError``.
    """
    error_code = parse_error_code(message)
    if error_code is not None and error_code in _ERROR_CODE_CLASSES:
        return _ERROR_CODE_CLASSES[error_code]
    if isinstance(return_code, int) and return_code in _RETURN_CODE_CLASSES:
        return _RETURN_CODE_CLASSES[return_code]
    return KiwoomAPIError


class ClientProtocol(Protocol[ResponseT]):
    """The slice of a client that the endpoint modules actually use."""

    def request(
        self,
        resource_url: str,
        api_id: str,
        body: dict[str, Any] | None = None,
        cont_yn: str = "N",
        next_key: str = "",
        extra_headers: dict[str, str] | None = None,
    ) -> ResponseT:
        """Send a request to a Kiwoom REST API endpoint.

        Args:
            resource_url: API resource path (e.g. ``/api/dostk/acnt``).
            api_id: API endpoint identifier (e.g. ``ka10001``).
            body: Request body parameters.
            cont_yn: Continuation flag (``"N"`` or ``"Y"``).
            next_key: Pagination key for continuation queries.
            extra_headers: Additional headers to include.

        Returns:
            The response — a dict, or an awaitable of one for async clients.
        """


class _Retry(NamedTuple):
    """What :meth:`_ClientCore._settle` returns when the request must be sent again."""

    #: Seconds to wait first (rate limit), or None: the token sent was
    #: rejected, so reissue it and resend at once.
    delay: float | None


class _ClientCore:
    """URL resolution, headers, retry policy and response checking shared by both clients."""

    # Values come from kiwoom_client.config; these names stay as aliases.
    PROD_URL = SERVERS.rest_prod_url
    MOCK_URL = SERVERS.rest_mock_url

    # Defaults tuned to the measured Kiwoom per-TR limit (1 req/s, burst 2).
    DEFAULT_RATE_LIMIT = HTTP.rate_limit
    DEFAULT_RATE_BURST = HTTP.rate_burst
    #: Seconds before an HTTP request gives up (connect/read/write/pool).
    DEFAULT_TIMEOUT = HTTP.timeout
    #: Automatic retries on HTTP 429 / return_code 5.
    DEFAULT_MAX_RETRIES = HTTP.max_retries
    #: Base seconds before a retry (attempt n waits n times this).
    DEFAULT_RETRY_BACKOFF = HTTP.retry_backoff
    #: Safety limit on the pages ``request_all`` fetches.
    DEFAULT_MAX_PAGES = HTTP.max_pages

    # Statuses that mean "your token is no longer good" — refresh and retry.
    TOKEN_ERROR_STATUSES = (401,)

    # Kiwoom does not answer 401 for a bad token. Verified against
    # api.kiwoom.com on 2026-08-15, an invalid token comes back as
    #   HTTP 200 {"return_code": 3,
    #             "return_msg": "인증에 실패했습니다[8005:Token이 유효하지 않습니다]"}
    # so the refresh has to key off the payload, not the status line.
    TOKEN_ERROR_RETURN_CODES = frozenset({3})

    def __init__(
        self,
        app_key: str,
        app_secret: str,
        base_url: str | None,
        is_mock: bool,
        max_retries: int,
        retry_backoff: float,
    ) -> None:
        """Resolve the base URL and store the retry settings.

        Args:
            app_key: API app key.
            app_secret: API app secret.
            base_url: Explicit base URL (a trailing ``/`` is dropped), or None
                to pick :attr:`MOCK_URL`/:attr:`PROD_URL` from ``is_mock``.
            is_mock: Use the mock trading server when ``base_url`` is not given.
            max_retries: Automatic retries on HTTP 429 / return_code 5.
            retry_backoff: Base seconds to wait before a retry.
        """
        self.app_key = app_key
        self.app_secret = app_secret
        if base_url:
            self.base_url = base_url.rstrip("/")
        else:
            self.base_url = self.MOCK_URL if is_mock else self.PROD_URL
        self._access_token: str | None = None
        self._max_retries = max_retries
        self._retry_backoff = retry_backoff

    def __repr__(self) -> str:
        """Server, base URL, masked app key and secret, and token state.

        Returns:
            A repr that never shows the secret or the token.
        """
        # Never the secret or the token: see kiwoom_client._redact.
        return (
            f"{type(self).__name__}(server={server_label(self.base_url)!r}, "
            f"base_url={self.base_url!r}, app_key={mask_secret(self.app_key)!r}, "
            f"app_secret={mask_secret(self.app_secret, 0)!r}, "
            f"access_token={token_state(self._access_token)!r})"
        )

    @property
    def access_token(self) -> str | None:
        """The manually assigned access token, or None.

        Used only when no ``token_provider`` is attached; the facades also
        mirror the token here after ``login()``/``logout()``.
        """
        return self._access_token

    @access_token.setter
    def access_token(self, token: str | None) -> None:
        """Set (or clear with None) the manually assigned access token."""
        self._access_token = token

    def _build_headers(
        self,
        api_id: str,
        token: str | None,
        cont_yn: str = "N",
        next_key: str = "",
        extra_headers: dict[str, str] | None = None,
    ) -> dict[str, str]:
        """Headers for one request.

        Args:
            api_id: TR code sent as ``api-id``.
            token: Access token for ``authorization: Bearer``; omitted if falsy.
            cont_yn: Continuation flag sent as ``cont-yn``.
            next_key: Pagination key sent as ``next-key``.
            extra_headers: Merged last, so they override the defaults.

        Returns:
            The header dict.
        """
        headers = {
            "Content-Type": "application/json;charset=UTF-8",
            "api-id": api_id,
            "cont-yn": cont_yn,
            "next-key": next_key,
        }
        if token:
            headers["authorization"] = f"Bearer {token}"
        if extra_headers:
            headers.update(extra_headers)
        return headers

    @staticmethod
    def _check_return_code(data: dict[str, Any], base_url: str | None = None) -> None:
        """Raise if the payload carries a non-zero return_code.

        ``base_url`` only feeds the error's hint (which server we talked to).

        Args:
            data: The parsed response body; a missing ``return_code`` counts
                as 0.
            base_url: The server's base URL, for the hint.

        Raises:
            KiwoomAPIError: The subclass picked by :func:`api_error_class`,
                with a hint from :func:`kiwoom_client._errors.error_hint`.
        """
        return_code = data.get("return_code", 0)
        if return_code != 0:
            message = data.get("return_msg", "Unknown error")
            exc = api_error_class(return_code, message)(
                code=return_code,
                message=message,
                response=data,
            )
            raise exc._with_hint(error_hint(exc.error_code, return_code, base_url))

    @staticmethod
    def _json_object(resp: httpx.Response) -> dict[str, Any]:
        """Parse a response body that must be a JSON object.

        Args:
            resp: The HTTP response (status already checked).

        Returns:
            The parsed body.

        Raises:
            ValueError: If the body is not JSON (``json.JSONDecodeError``), as
                before.
            KiwoomAPIError: With ``code`` -1 if the body is JSON but not an
                object (a list, a string, a number).
        """
        data = resp.json()
        if not isinstance(data, dict):
            raise KiwoomAPIError(-1, f"JSON 객체가 아닌 응답입니다 ({type(data).__name__})")
        return data

    def _settle(
        self,
        resp: httpx.Response,
        api_id: str,
        resource_url: str,
        attempt: int,
        may_reissue: bool,
    ) -> dict[str, Any] | _Retry:
        """Decide what one HTTP reply means for ``request``'s retry loop.

        The whole retry policy, without the waiting or the reissue itself —
        those differ between the sync and async clients, which act on the
        returned :class:`_Retry`.

        Args:
            resp: The reply to this attempt.
            api_id: TR code, for the trace.
            resource_url: Request path, for the trace.
            attempt: 0-based attempt number; the last one never retries.
            may_reissue: A token provider is attached and has not reissued
                for this request yet.

        Returns:
            The payload (continuation headers folded in) when the request is
            done, else a :class:`_Retry`.

        Raises:
            KiwoomAPIError: Non-zero ``return_code`` with nothing left to retry.
            httpx.HTTPStatusError: Error status with nothing left to retry.
        """
        logger.debug(
            "%s %s -> HTTP %s (attempt %d)", api_id, resource_url, resp.status_code, attempt + 1
        )
        retries_left = attempt < self._max_retries
        can_reissue = may_reissue and retries_left
        backoff = self._retry_backoff * (attempt + 1)

        # HTTP 429: rate limit exceeded — back off and retry.
        if resp.status_code == 429 and retries_left:
            logger.debug("%s rate-limited (HTTP 429), retrying in %.1fs", api_id, backoff)
            return _Retry(delay=backoff)

        # HTTP 401: token expired — reissue once, then retry immediately.
        if resp.status_code in self.TOKEN_ERROR_STATUSES and can_reissue:
            logger.debug("%s token rejected (HTTP 401), reissuing", api_id)
            return _Retry(delay=None)

        resp.raise_for_status()
        data = self._json_object(resp)
        # Kiwoom returns pagination continuation as RESPONSE HEADERS, not
        # in the JSON body -- _next_page() below reads
        # data['cont-yn']/data['next-key'], so fold the headers in here.
        # (Found 2026-09-12: request_all() silently stopped after page 1
        # on every endpoint that actually needs continuation, since these
        # keys were never in the body to begin with.)
        if "cont-yn" not in data:
            data["cont-yn"] = resp.headers.get("cont-yn", "N")
        if "next-key" not in data:
            data["next-key"] = resp.headers.get("next-key", "")

        # return_code 5 also signals "허용된 요청 개수를 초과" — retry.
        if data.get("return_code") == 5 and retries_left:
            logger.debug("%s rate-limited (return_code 5), retrying in %.1fs", api_id, backoff)
            return _Retry(delay=backoff)

        # Expired token arrives here as a 200, not a 401.
        if data.get("return_code") in self.TOKEN_ERROR_RETURN_CODES and can_reissue:
            logger.debug("%s token rejected (return_code 3), reissuing", api_id)
            return _Retry(delay=None)

        logger.debug("%s return_code=%s", api_id, data.get("return_code", 0))
        self._check_return_code(data, self.base_url)
        return data

    @staticmethod
    def _takes_stale(refresh: Callable[..., Any]) -> bool:
        """True if a provider's ``refresh_token`` accepts ``stale=`` by keyword.

        :class:`~kiwoom_client.auth.KiwoomAuth` does; a custom provider with
        the plain ``refresh_token(self)`` signature is called without it.

        Args:
            refresh: The provider's bound ``refresh_token``.

        Returns:
            True if it has a parameter named ``stale`` that can be passed by
            keyword.
        """
        try:
            param = inspect.signature(refresh).parameters.get("stale")
        except (TypeError, ValueError):  # no introspectable signature
            return False
        return param is not None and param.kind in (
            inspect.Parameter.POSITIONAL_OR_KEYWORD,
            inspect.Parameter.KEYWORD_ONLY,
        )

    @staticmethod
    def _next_page(resp: Mapping[str, Any]) -> tuple[str, str] | None:
        """The ``(cont_yn, next_key)`` to send for the page after ``resp``, or None.

        Args:
            resp: One page's response (continuation keys already folded in).

        Returns:
            ``("Y", next_key)`` when the server says there is another page,
            otherwise None.
        """
        resp_cont = resp.get("cont_yn") or resp.get("cont-yn", "N")
        resp_next = resp.get("next_key") or resp.get("next-key", "")
        if resp_cont != "Y" or not resp_next:
            return None
        return "Y", resp_next

    @staticmethod
    def _pages_left(api_id: str, max_pages: int, rows: int, strict: bool, *, caller: str) -> None:
        """A page loop stopped at ``max_pages`` with pages left: warn, or raise.

        Args:
            api_id: TR code, for the message.
            max_pages: The limit that was reached.
            rows: Rows collected so far.
            strict: Raise instead of logging a warning.
            caller: Name shown in the message (``request_all``, ``paginate``, ...).

        Raises:
            KiwoomError: When ``strict`` is true.
        """
        message = (
            f"{caller}({api_id}): stopped at max_pages={max_pages} with more pages "
            f"left ({rows} rows so far); raise max_pages to fetch the rest"
        )
        if strict:
            raise KiwoomError(message)
        logger.warning(message)


def _rows(page: Mapping[str, Any], key: str) -> list[Any]:
    """The rows of one page: the list under ``key``.

    Args:
        page: One page's response.
        key: Response key holding the list items.

    Returns:
        The list, or nothing when the key is missing or not a list (an empty
        last page) — never the page itself, which would mix a
        ``{"return_code": 0, ...}`` dict into the rows.
    """
    items = page.get(key)
    return items if isinstance(items, list) else []


def _items(page: Mapping[str, Any], key: str | None) -> list[Any]:
    """What one page adds to ``request_all``'s result, and to the row count.

    Args:
        page: One page's response.
        key: Response key holding the list items, or None.

    Returns:
        The page's rows (:func:`_rows`), or the whole page as one item when
        there is no ``key``.
    """
    return _rows(page, key) if key else [page]


def _iter_pages(
    fetch: Callable[[str, str], PageT],
    label: Callable[[], str],
    max_pages: int,
    strict: bool,
    key: str | None,
    caller: str,
) -> Iterator[PageT]:
    """Fetch page after page, following ``cont-yn``/``next-key``.

    The one continuation loop behind ``request_all`` and ``paginate``; the
    async clients use :func:`_aiter_pages`, the same loop with ``await``.

    Args:
        fetch: Sends one page request, given ``(cont_yn, next_key)``.
        label: The api_id for the cut-off message; called only for it.
        max_pages: Safety limit on the pages fetched.
        strict: Raise instead of warning when ``max_pages`` leaves pages.
        key: Response key of the rows, to count them for the message; None
            counts whole pages.
        caller: Public method named in the message (``request_all``,
            ``paginate``, ...).

    Yields:
        Each page as it arrives.

    Raises:
        KiwoomError: ``strict`` and pages were left after ``max_pages``.
    """
    nxt: tuple[str, str] | None = None
    rows = 0
    for _ in range(max_pages):
        page = fetch(*(nxt or ("N", "")))
        rows += len(_items(page, key))
        yield page
        nxt = _ClientCore._next_page(page)
        if nxt is None:
            return
    if nxt is not None:
        _ClientCore._pages_left(label(), max_pages, rows, strict, caller=caller)


async def _aiter_pages(
    fetch: Callable[[str, str], Awaitable[PageT]],
    label: Callable[[], str],
    max_pages: int,
    strict: bool,
    key: str | None,
    caller: str,
) -> AsyncIterator[PageT]:
    """Async counterpart of :func:`_iter_pages` (same arguments)."""
    nxt: tuple[str, str] | None = None
    rows = 0
    for _ in range(max_pages):
        page = await fetch(*(nxt or ("N", "")))
        rows += len(_items(page, key))
        yield page
        nxt = _ClientCore._next_page(page)
        if nxt is None:
            return
    if nxt is not None:
        _ClientCore._pages_left(label(), max_pages, rows, strict, caller=caller)


class BaseClient(_ClientCore):
    """Synchronous client handling authentication, requests, and pagination.

    Rate limiting is **on by default** and mirrors Kiwoom's per-TR (api_id)
    limit measured empirically (~1 req/s sustained, burst of 2). Requests that
    still hit HTTP 429 are retried automatically with backoff. Pass
    ``rate_limit=None`` to disable client-side throttling.

    Args:
        app_key: API app key from Kiwoom developer portal.
        app_secret: API app secret from Kiwoom developer portal.
        base_url: API base URL. Defaults to production.
        is_mock: Use mock trading server if True.
        rate_limit: Per-TR sustained request rate (req/s). None disables.
        rate_burst: Per-TR burst capacity (max instantaneous requests).
        max_retries: Automatic retries on HTTP 429 / return_code 5.
        retry_backoff: Base seconds to wait before a retry (grows per attempt).
        token_provider: Supplies (and refreshes) the access token. When set,
            an expired token is reissued automatically on HTTP 401. When
            omitted, the manually-assigned ``access_token`` is used as before.
        timeout: HTTP timeout in seconds (or an ``httpx.Timeout``) for every
            request. Defaults to 30s, as before.
    """

    def __init__(
        self,
        app_key: str,
        app_secret: str,
        base_url: str | None = None,
        is_mock: bool = False,
        rate_limit: float | None = _ClientCore.DEFAULT_RATE_LIMIT,
        rate_burst: int = _ClientCore.DEFAULT_RATE_BURST,
        max_retries: int = _ClientCore.DEFAULT_MAX_RETRIES,
        retry_backoff: float = _ClientCore.DEFAULT_RETRY_BACKOFF,
        token_provider: TokenProvider | None = None,
        *,
        timeout: float | httpx.Timeout = _ClientCore.DEFAULT_TIMEOUT,
    ) -> None:
        super().__init__(app_key, app_secret, base_url, is_mock, max_retries, retry_backoff)
        self._client = httpx.Client(base_url=self.base_url, timeout=timeout)
        self._rate_limiter: PerKeyRateLimiter | None = (
            PerKeyRateLimiter(rate_limit, rate_burst) if rate_limit is not None else None
        )
        self.token_provider = token_provider

    def close(self) -> None:
        """Close the HTTP connection pool."""
        self._client.close()

    def __enter__(self) -> BaseClient:
        """Use the client as a context manager.

        Returns:
            This client.
        """
        return self

    def __exit__(self, *args: Any) -> None:
        """Close the client on leaving the ``with`` block.

        Args:
            *args: Exception type, value and traceback; ignored.
        """
        self.close()

    def _current_token(self) -> str | None:
        """The token to authorize with: provider first, manual token otherwise.

        Returns:
            The provider's valid token (issued if needed), else the manually
            assigned ``access_token`` (may be None).
        """
        if self.token_provider is not None:
            return self.token_provider.get_valid_token()
        return self._access_token

    def _refresh(self, stale: str | None) -> None:
        """Ask the provider for a new token after ``stale`` was rejected.

        ``stale`` is passed only if the provider accepts it, so requests
        rejected together share one reissue; other providers are called as
        before.

        Args:
            stale: The token the rejected request sent.
        """
        assert self.token_provider is not None
        refresh: Callable[..., str] = self.token_provider.refresh_token
        if self._takes_stale(refresh):
            refresh(stale=stale)
        else:
            refresh()

    def request(
        self,
        resource_url: str,
        api_id: str,
        body: dict[str, Any] | None = None,
        cont_yn: str = "N",
        next_key: str = "",
        extra_headers: dict[str, str] | None = None,
    ) -> dict[str, Any]:
        """Send a POST request to a Kiwoom REST API endpoint.

        Args:
            resource_url: API resource path (e.g., /api/dostk/acnt).
            api_id: API endpoint identifier (e.g., ka10001).
            body: Request body parameters.
            cont_yn: Continuation flag ("N" or "Y").
            next_key: Pagination key for continuation queries.
            extra_headers: Additional headers to include.

        Returns:
            Parsed JSON response as a dictionary.

        Raises:
            KiwoomAPIError: If the API returns a non-zero return_code.
            httpx.HTTPStatusError: If still rate-limited (429) after retries,
                or still unauthorized (401) after a token refresh.
        """
        token_refreshed = False

        for attempt in range(self._max_retries + 1):
            # Rebuilt every attempt: the token may have been refreshed since.
            # Remember the one sent, so a rejection reissues only if it is
            # still the current token (#172).
            sent_token = self._current_token()
            headers = self._build_headers(api_id, sent_token, cont_yn, next_key, extra_headers)

            if self._rate_limiter is not None:
                self._rate_limiter.acquire(api_id)
            resp = self._client.post(resource_url, headers=headers, json=body or {})
            outcome = self._settle(
                resp, api_id, resource_url, attempt,
                may_reissue=self.token_provider is not None and not token_refreshed,
            )
            if isinstance(outcome, dict):
                return outcome
            if outcome.delay is None:
                token_refreshed = True
                self._refresh(sent_token)
            else:
                time.sleep(outcome.delay)

        # Reached only with max_retries < 0 (no attempt at all): the final
        # attempt always returns or raises inside _settle().
        raise RuntimeError("request retry loop exited unexpectedly")

    def request_all(
        self,
        resource_url: str,
        api_id: str,
        body: dict[str, Any] | None = None,
        data_key: str | None = None,
        max_pages: int = _ClientCore.DEFAULT_MAX_PAGES,
        *,
        strict: bool = False,
    ) -> list[dict[str, Any]]:
        """Auto-paginate through all pages of a Kiwoom API endpoint.

        Follows ``cont-yn``/``next-key`` until the server reports no next page
        or ``max_pages`` pages have been fetched. Stopping at ``max_pages``
        with pages left logs a warning on the ``kiwoom_client`` logger
        (``strict=True`` raises instead), so a cut-off list is never silent.

        Args:
            resource_url: API resource path.
            api_id: API endpoint identifier.
            body: Request body parameters.
            data_key: Key in response containing the list data to accumulate.
                A page without it (or where it is not a list) adds nothing.
                Without ``data_key`` each whole page dict is one item.
            max_pages: Safety limit on number of pages to fetch.
            strict: Raise instead of warning when ``max_pages`` cuts the
                result short.

        Returns:
            Accumulated list of all data items across pages.

        Raises:
            KiwoomError: ``strict=True`` and pages were left after ``max_pages``.
        """
        all_items: list[dict[str, Any]] = []
        fetch = partial(self.request, resource_url, api_id, body)
        pages = _iter_pages(fetch, lambda: api_id, max_pages, strict, data_key, "request_all")
        for page in pages:
            all_items += _items(page, data_key)
        return all_items


class AsyncBaseClient(_ClientCore):
    """Asyncio counterpart of :class:`BaseClient`.

    Same semantics — per-TR rate limiting, 429 backoff, 401 token refresh —
    but nothing blocks the event loop while waiting.

    Args:
        app_key: API app key from Kiwoom developer portal.
        app_secret: API app secret from Kiwoom developer portal.
        base_url: API base URL. Defaults to production.
        is_mock: Use mock trading server if True.
        rate_limit: Per-TR sustained request rate (req/s). None disables.
        rate_burst: Per-TR burst capacity (max instantaneous requests).
        max_retries: Automatic retries on HTTP 429 / return_code 5.
        retry_backoff: Base seconds to wait before a retry (grows per attempt).
        token_provider: Supplies (and refreshes) the access token.
        timeout: HTTP timeout in seconds (or an ``httpx.Timeout``) for every
            request. Defaults to 30s, as before.
    """

    def __init__(
        self,
        app_key: str,
        app_secret: str,
        base_url: str | None = None,
        is_mock: bool = False,
        rate_limit: float | None = _ClientCore.DEFAULT_RATE_LIMIT,
        rate_burst: int = _ClientCore.DEFAULT_RATE_BURST,
        max_retries: int = _ClientCore.DEFAULT_MAX_RETRIES,
        retry_backoff: float = _ClientCore.DEFAULT_RETRY_BACKOFF,
        token_provider: AsyncTokenProvider | None = None,
        *,
        timeout: float | httpx.Timeout = _ClientCore.DEFAULT_TIMEOUT,
    ) -> None:
        super().__init__(app_key, app_secret, base_url, is_mock, max_retries, retry_backoff)
        self._client = httpx.AsyncClient(base_url=self.base_url, timeout=timeout)
        self._rate_limiter: AsyncPerKeyRateLimiter | None = (
            AsyncPerKeyRateLimiter(rate_limit, rate_burst)
            if rate_limit is not None
            else None
        )
        self.token_provider = token_provider

    async def aclose(self) -> None:
        """Close the HTTP connection pool."""
        await self._client.aclose()

    async def __aenter__(self) -> AsyncBaseClient:
        """Use the client as an async context manager.

        Returns:
            This client.
        """
        return self

    async def __aexit__(self, *args: Any) -> None:
        """Close the client on leaving the ``async with`` block.

        Args:
            *args: Exception type, value and traceback; ignored.
        """
        await self.aclose()

    async def _current_token(self) -> str | None:
        """The token to authorize with: provider first, manual token otherwise.

        Returns:
            The provider's valid token (issued if needed), else the manually
            assigned ``access_token`` (may be None).
        """
        if self.token_provider is not None:
            return await self.token_provider.get_valid_token()
        return self._access_token

    async def _refresh(self, stale: str | None) -> None:
        """Async counterpart of :meth:`BaseClient._refresh`.

        Args:
            stale: The token the rejected request sent.
        """
        assert self.token_provider is not None
        refresh: Callable[..., Awaitable[str]] = self.token_provider.refresh_token
        if self._takes_stale(refresh):
            await refresh(stale=stale)
        else:
            await refresh()

    async def request(
        self,
        resource_url: str,
        api_id: str,
        body: dict[str, Any] | None = None,
        cont_yn: str = "N",
        next_key: str = "",
        extra_headers: dict[str, str] | None = None,
    ) -> dict[str, Any]:
        """Send a POST request to a Kiwoom REST API endpoint.

        Args:
            resource_url: API resource path (e.g., /api/dostk/acnt).
            api_id: API endpoint identifier (e.g., ka10001).
            body: Request body parameters.
            cont_yn: Continuation flag ("N" or "Y").
            next_key: Pagination key for continuation queries.
            extra_headers: Additional headers to include.

        Returns:
            Parsed JSON response as a dictionary.

        Raises:
            KiwoomAPIError: If the API returns a non-zero return_code.
            httpx.HTTPStatusError: If still rate-limited (429) after retries,
                or still unauthorized (401) after a token refresh.
        """
        token_refreshed = False

        for attempt in range(self._max_retries + 1):
            sent_token = await self._current_token()
            headers = self._build_headers(api_id, sent_token, cont_yn, next_key, extra_headers)

            if self._rate_limiter is not None:
                await self._rate_limiter.acquire(api_id)
            resp = await self._client.post(resource_url, headers=headers, json=body or {})
            outcome = self._settle(
                resp, api_id, resource_url, attempt,
                may_reissue=self.token_provider is not None and not token_refreshed,
            )
            if isinstance(outcome, dict):
                return outcome
            if outcome.delay is None:
                token_refreshed = True
                await self._refresh(sent_token)
            else:
                await asyncio.sleep(outcome.delay)

        raise RuntimeError("request retry loop exited unexpectedly")

    async def request_all(
        self,
        resource_url: str,
        api_id: str,
        body: dict[str, Any] | None = None,
        data_key: str | None = None,
        max_pages: int = _ClientCore.DEFAULT_MAX_PAGES,
        *,
        strict: bool = False,
    ) -> list[dict[str, Any]]:
        """Auto-paginate through all pages — see :meth:`BaseClient.request_all`.

        Args:
            resource_url: API resource path.
            api_id: API endpoint identifier.
            body: Request body parameters.
            data_key: Key in response containing the list data to accumulate.
                A page without it (or where it is not a list) adds nothing.
                Without ``data_key`` each whole page dict is one item.
            max_pages: Safety limit on number of pages to fetch.
            strict: Raise instead of warning when ``max_pages`` cuts the
                result short.

        Returns:
            Accumulated list of all data items across pages.

        Raises:
            KiwoomError: ``strict=True`` and pages were left after ``max_pages``.
        """
        all_items: list[dict[str, Any]] = []
        fetch = partial(self.request, resource_url, api_id, body)
        pages = _aiter_pages(fetch, lambda: api_id, max_pages, strict, data_key, "request_all")
        async for page in pages:
            all_items += _items(page, data_key)
        return all_items
