"""Kiwoom REST API Python Wrapper (키움 REST API).

A comprehensive Python client for Kiwoom Securities REST API,
covering all domestic stock (국내주식) endpoints, plus the US stock (미국주식)
REST endpoints under ``api.us`` (not yet verified against the live server).

Usage:
    from kiwoom_client import KiwoomAPI

    api = KiwoomAPI(app_key="YOUR_KEY", app_secret="YOUR_SECRET")
    # or read KIWOOM_APP_KEY / KIWOOM_APP_SECRET / KIWOOM_IS_MOCK:
    # api = KiwoomAPI.from_env(".env")

    # Get stock info — the token is issued and refreshed for you
    info = api.stock_info.basic_stock_info(stk_cd="005930")

    # Place order
    result = api.order.buy_order(stk_cd="005930", ord_qty=10, ord_uv=70000, ...)

Asyncio:
    from kiwoom_client import AsyncKiwoomAPI

    async with AsyncKiwoomAPI(app_key="...", app_secret="...") as api:
        info = await api.stock_info.basic_stock_info(stk_cd="005930")
"""

from __future__ import annotations

import asyncio
import os
import threading
from collections.abc import AsyncIterator, Awaitable, Callable, Iterator, Mapping, Sequence
from importlib.metadata import PackageNotFoundError
from importlib.metadata import version as _package_version
from typing import Any, TypeVar

import httpx

from kiwoom_client import _paginate
from kiwoom_client._env import resolve_credentials
from kiwoom_client._redact import mask_secret, server_label, token_state
from kiwoom_client._registry import ModuleRegistry
from kiwoom_client.auth import AsyncKiwoomAuth, KiwoomAuth, KiwoomAuthError
from kiwoom_client.base import AsyncBaseClient, BaseClient, ClientProtocol, KiwoomAPIError
from kiwoom_client.codes import Exchange, OrderType, StockListMarket
from kiwoom_client.errors import (
    KiwoomError,
    KiwoomKeychainError,
    KiwoomParamError,
    KiwoomParamWarning,
    KiwoomProfileError,
    KiwoomRateLimitError,
    KiwoomRequestError,
    KiwoomServerMismatchError,
    KiwoomStockNotFoundError,
    KiwoomTokenError,
    KiwoomUnsupportedError,
)
from kiwoom_client.parsing import (
    extract_records,
    normalize,
    ohlcv_rows,
    to_dataframe,
    to_number,
    to_ohlcv,
)
from kiwoom_client.spec.validation import ValidatingClient, resolve_mode
from kiwoom_client.stocks import (
    DEFAULT_MARKETS,
    STOCK_LIST_API_ID,
    STOCK_LIST_KEY,
    STOCK_LIST_URL,
    StockCache,
    pick_stock_code,
    search_stocks,
)
from kiwoom_client.tick_size import (
    add_ticks,
    is_on_tick,
    round_to_tick,
    round_up_to_tick,
    tick_size,
    ticks_between,
    ticks_in,
)
from kiwoom_client.websocket import KiwoomWebSocket, KiwoomWebSocketError, Market

try:
    # Single source of truth is pyproject.toml — never hardcode it here.
    __version__ = _package_version("kiwoom-client")
except PackageNotFoundError:  # pragma: no cover - source tree without install
    __version__ = "0.0.0"

__all__ = [
    "AsyncKiwoomAPI",
    "Exchange",
    "KiwoomAPI",
    "KiwoomAPIError",
    "KiwoomAuthError",
    "KiwoomError",
    "KiwoomKeychainError",
    "KiwoomParamError",
    "KiwoomParamWarning",
    "KiwoomProfileError",
    "KiwoomRateLimitError",
    "KiwoomRequestError",
    "KiwoomServerMismatchError",
    "KiwoomStockNotFoundError",
    "KiwoomTokenError",
    "KiwoomUnsupportedError",
    "KiwoomWebSocket",
    "KiwoomWebSocketError",
    "OrderType",
    "__version__",
    "add_ticks",
    "extract_records",
    "is_on_tick",
    "normalize",
    "ohlcv_rows",
    "round_to_tick",
    "round_up_to_tick",
    "tick_size",
    "ticks_between",
    "ticks_in",
    "to_dataframe",
    "to_number",
    "to_ohlcv",
]

_SyncT = TypeVar("_SyncT", bound="KiwoomAPI")
_AsyncT = TypeVar("_AsyncT", bound="AsyncKiwoomAPI")
_R = TypeVar("_R")
_PageT = TypeVar("_PageT", bound=Mapping[str, Any])


def _with_validation(client: ClientProtocol[_R], validate_params: bool | str) -> ClientProtocol[_R]:
    """``validate_params`` 가 켜져 있으면 모듈과 클라이언트 사이에 검증 층을 끼운다.

    Args:
        client: 실제 요청을 보내는 클라이언트.
        validate_params: ``False``·``True``·``"warn"``·``"error"`` 중 하나.

    Returns:
        검증을 끄면 ``client`` 그대로, 켜면 그것을 감싼
        :class:`~kiwoom_client.spec.validation.ValidatingClient`.

    Raises:
        ValueError: ``validate_params`` 가 위 값 중 하나가 아닐 때.
    """
    mode = resolve_mode(validate_params)
    return client if mode is None else ValidatingClient(client, mode)


class KiwoomAPI(ModuleRegistry[dict[str, Any]]):
    """Unified facade for all Kiwoom REST API endpoints.

    Rate limiting (per-TR token bucket, ~1 req/s + burst 2) and automatic 429
    retry are enabled by default; pass ``rate_limit=None`` to disable.

    The access token is managed for you: it is issued on first use, reissued
    before it expires, and reissued again if the API answers 401. Calling
    ``login()`` explicitly is optional and simply issues the first token.

    Args:
        app_key: API app key from Kiwoom developer portal.
        app_secret: API app secret from Kiwoom developer portal.
        base_url: Override API base URL.
        is_mock: Use mock trading server if True.
        rate_limit: Per-TR sustained request rate (req/s). None disables.
        rate_burst: Per-TR burst capacity (max instantaneous requests).
        max_retries: Automatic retries on HTTP 429 / return_code 5.
        retry_backoff: Base seconds to wait before a retry (grows per attempt).
        expiry_margin: Reissue the token this many seconds before it expires.
        validate_params: Check request fields against the TR catalog
            (:mod:`kiwoom_client.spec`) before sending. ``False`` (default) sends
            as-is; ``"warn"`` emits :class:`~kiwoom_client.spec.validation.KiwoomParamWarning`;
            ``"error"``/``True`` raises
            :class:`~kiwoom_client.spec.validation.KiwoomParamError` and sends nothing.
        timeout: HTTP timeout in seconds (or an ``httpx.Timeout``) for API and
            token requests. Defaults to 30s.
        token_cache: Path of a JSON file to keep the access token in, so the
            next script, cron job or ``kiwoom`` CLI run with the same app key
            reuses it instead of issuing a new one. Mode 0600; never holds the
            app key or secret. ``from_env()`` reads ``KIWOOM_TOKEN_CACHE``.
            None (default) keeps the token in memory only.
    """

    def __init__(
        self,
        app_key: str,
        app_secret: str,
        base_url: str | None = None,
        is_mock: bool = False,
        rate_limit: float | None = BaseClient.DEFAULT_RATE_LIMIT,
        rate_burst: int = BaseClient.DEFAULT_RATE_BURST,
        max_retries: int = BaseClient.DEFAULT_MAX_RETRIES,
        retry_backoff: float = BaseClient.DEFAULT_RETRY_BACKOFF,
        expiry_margin: float = KiwoomAuth.DEFAULT_EXPIRY_MARGIN,
        validate_params: bool | str = False,
        *,
        timeout: float | httpx.Timeout = BaseClient.DEFAULT_TIMEOUT,
        token_cache: str | os.PathLike[str] | None = None,
    ):
        self._base_client = BaseClient(
            app_key, app_secret, base_url, is_mock,
            rate_limit=rate_limit, rate_burst=rate_burst, max_retries=max_retries,
            retry_backoff=retry_backoff, timeout=timeout,
        )
        self._client = _with_validation(self._base_client, validate_params)
        self._auth = KiwoomAuth(
            app_key, app_secret, self._base_client.base_url,
            expiry_margin=expiry_margin, timeout=timeout, token_cache=token_cache,
        )
        # Token lifecycle is delegated to the auth object from the start.
        self._base_client.token_provider = self._auth
        self._is_mock = is_mock
        self._stock_cache = StockCache()
        # Single-flight for stock_list: threads that find the cache cold wait
        # for one ka10099 download instead of each fetching every page.
        self._stock_lock = threading.Lock()
        #: Set by :meth:`demo` (``DemoBackend.attach``); None for a real client.
        self._demo_backend: Any = None
        self._init_modules()

    @classmethod
    def from_env(
        cls: type[_SyncT],
        env_file: str | os.PathLike[str] | None = None,
        *,
        is_mock: bool | None = None,
        **kwargs: Any,
    ) -> _SyncT:
        """Build a client from ``KIWOOM_APP_KEY`` / ``KIWOOM_APP_SECRET`` / ``KIWOOM_IS_MOCK``.

        The names match the MCP server, so one ``.env`` serves both. Process
        environment variables win over ``env_file``; an explicit ``is_mock``
        argument wins over both. ``KIWOOM_IS_MOCK`` accepts true/false, 1/0,
        yes/no, on/off — anything else raises rather than guessing.

        If ``KIWOOM_IS_MOCK`` is set nowhere and ``is_mock`` is not passed, the
        client connects to the **live** server (``is_mock=False``, the same
        default as the constructor and the MCP server) and logs a warning on
        the ``kiwoom_client`` logger. Set ``KIWOOM_IS_MOCK=true`` to practise
        on the mock server.

        Args:
            env_file: Optional path to a ``.env`` file, parsed without extra
                dependencies. Nothing is read from disk unless it is given.
            is_mock: Override the mock flag regardless of the environment.
            **kwargs: Passed through to the constructor (``rate_limit``,
                ``max_retries``, ...).

        Raises:
            ValueError: If the key or secret is missing, or ``KIWOOM_IS_MOCK``
                is not a boolean.
            FileNotFoundError: If ``env_file`` is given but does not exist.
        """
        creds = resolve_credentials(env_file, is_mock=is_mock)
        if creds.token_cache is not None:
            kwargs.setdefault("token_cache", creds.token_cache)
        return cls(creds.app_key, creds.app_secret, is_mock=creds.is_mock, **kwargs)

    @classmethod
    def from_keychain(
        cls: type[_SyncT],
        profile: str | None = None,
        *,
        is_mock: bool | None = None,
        **kwargs: Any,
    ) -> _SyncT:
        """Build a client from the keys Kiwoom's official CLI stored (``kiwoomcli setup``).

        Opt-in, needs the ``keychain`` extra: ``pip install "kiwoom-client[keychain]"``.
        Reads the OS keychain (macOS Keychain, Windows Credential Manager,
        Linux Secret Service) through ``keyring`` with the service names the
        official toolkit uses; nothing is written, logged or printed::

            api = KiwoomAPI.from_keychain(profile="모의계좌", is_mock=True)

        Which entry is read:

        1. ``profile`` (the alias typed in ``kiwoomcli setup``) → that entry;
           its server comes from the official ``settings.json``. Passing
           ``is_mock`` as well acts as a check — a mismatch raises.
        2. else ``is_mock`` → the per-server entry (``kiwoom-demo``/``kiwoom-real``),
           then the current alias, or the only alias, on that server — what a
           default ``kiwoomcli setup`` (alias ``모의계좌``/``실전계좌``) leaves.
        3. else the alias ``kiwoomcli`` marks as current, only if it is a mock alias.
        4. else it raises; the live server needs ``profile=`` or ``is_mock=False``.

        Args:
            profile: Account alias from ``kiwoomcli setup``.
            is_mock: Server to use, or a check on the alias's server.
            **kwargs: Passed through to the constructor.

        Raises:
            kiwoom_client.errors.KiwoomKeychainError: ``keyring`` missing, keychain
                unavailable, no entry, or a server mismatch.
        """
        from kiwoom_client._keychain import read_keychain

        creds = read_keychain(profile, is_mock=is_mock)
        return cls(creds.app_key, creds.app_secret, is_mock=creds.is_mock, **kwargs)

    @classmethod
    def from_profile(
        cls: type[_SyncT],
        name: str,
        *,
        is_mock: bool | None = None,
        profiles_file: str | os.PathLike[str] | None = None,
        **kwargs: Any,
    ) -> _SyncT:
        """Build a client from a named profile (several accounts, one picked by name).

        The profiles file (``~/.kiwoom-client/profiles.json`` or
        ``KIWOOM_PROFILES_FILE``) maps a name to an env file or a kiwoomcli
        keychain alias plus its server — never the keys themselves. See
        :mod:`kiwoom_client.profiles`::

            api = KiwoomAPI.from_profile("paper")              # its own .env, mock server
            api = KiwoomAPI.from_profile("main", is_mock=False)  # a check, not a switch

        The server is the one the profile declares. ``is_mock`` only checks it:
        a mismatch raises instead of switching. Only the profile's own env file
        is read, not the process environment. There is no default profile.

        Args:
            name: Profile name.
            is_mock: Optional check on the profile's server.
            profiles_file: Profiles file instead of the default.
            **kwargs: Passed through to the constructor (``token_cache`` defaults
                to the env file's ``KIWOOM_TOKEN_CACHE``).

        Raises:
            kiwoom_client.errors.KiwoomProfileError: unknown profile, invalid file,
                keys not found, or a server mismatch.
        """
        from kiwoom_client.profiles import resolve_profile

        creds = resolve_profile(name, is_mock=is_mock, path=profiles_file)
        if creds.token_cache is not None:
            kwargs.setdefault("token_cache", creds.token_cache)
        return cls(creds.app_key, creds.app_secret, is_mock=creds.is_mock, **kwargs)

    @classmethod
    def demo(
        cls: type[_SyncT], *, seed: int | None = None, validate_params: bool | str = False
    ) -> _SyncT:
        """A client on the built-in demo backend — no Kiwoom account, key or network.

        Every request is answered in the process by
        :class:`kiwoom_client.demo.DemoBackend`: real stock names and codes,
        **synthetic prices** (deterministic for a ``seed``), a made-up account
        and paper-trading orders kept in memory. Every response carries
        ``"_demo": "가상 데이터 — 실제 시세·계좌가 아닙니다"``. Nothing connects to
        the live server, the mock server or anywhere else, and no key is read::

            with KiwoomAPI.demo() as api:
                api.stock_info.basic_stock_info(stk_cd="005930")

        Order TRs (``api.order.*``) become paper trades; :meth:`create_websocket`
        returns a :class:`kiwoom_client.demo.DemoWebSocket`.
        """
        from kiwoom_client.demo import DEMO_BASE_URL, DemoBackend

        api = cls(
            "demo-app-key", "demo-app-secret", base_url=DEMO_BASE_URL,
            rate_limit=None, validate_params=validate_params,
        )  # fmt: skip
        return DemoBackend(seed=seed).attach(api)

    @property
    def is_demo(self) -> bool:
        """True for a client made by :meth:`demo` (synthetic data, nothing sent)."""
        return self._demo_backend is not None

    @property
    def demo_backend(self) -> Any:
        """The :class:`~kiwoom_client.demo.DemoBackend` of a demo client, else None."""
        return self._demo_backend

    def __repr__(self) -> str:
        """Server, base URL, masked app key and token state — never a secret.

        Returns:
            E.g. ``"KiwoomAPI(server='mock', base_url='...', app_key='****AbCd',
            token='none')"``.
        """
        # Never the secret or the token: see kiwoom_client._redact.
        client = self._base_client
        return (
            f"{type(self).__name__}(server={server_label(client.base_url)!r}, "
            f"base_url={client.base_url!r}, app_key={mask_secret(client.app_key)!r}, "
            f"token={token_state(self._auth.token)!r})"
        )

    def login(self) -> dict[str, Any]:
        """Authenticate and obtain an access token.

        Optional — the first API call issues a token on its own. Call this
        when you want to fail fast on bad credentials.

        Returns:
            Token response dict from the API.
        """
        result = self._auth.issue_token()
        self._base_client.access_token = self._auth.token
        return result

    def logout(self) -> dict[str, Any]:
        """Revoke the current access token."""
        token = self._auth.token
        if not token:
            raise RuntimeError("Not logged in")
        result = self._auth.revoke_token(token)
        self._base_client.access_token = None
        return result

    def close(self) -> None:
        """Close all connections."""
        self._base_client.close()
        self._auth.close()

    def __enter__(self) -> KiwoomAPI:
        """Use the client as a context manager; nothing is sent on entry.

        Returns:
            This client.
        """
        return self

    def __exit__(self, *args: Any) -> None:
        """Close the client on leaving the ``with`` block (the token is not revoked).

        Args:
            *args: Exception type, value and traceback; ignored, so exceptions
                propagate.
        """
        self.close()

    def create_websocket(self, market: Market = "domestic") -> KiwoomWebSocket:
        """Create a WebSocket client for real-time data.

        Args:
            market: ``"domestic"`` (default, ``/api/dostk/websocket``) or
                ``"us"`` — the US-stock socket ``/api/us/websocket`` with types
                FE·FT·F4·F5 and :func:`kiwoom_client.websocket.us_item` items
                (실서버 미검증, not yet verified live).

        Returns:
            KiwoomWebSocket instance configured with current auth.
        """
        if self._demo_backend is not None:
            return self._demo_backend.websocket(market=market)
        auth = self._auth
        return KiwoomWebSocket(
            auth.get_valid_token(), self._is_mock,
            # Reconnects call this, so a socket outliving its token logs in again.
            token_provider=lambda: asyncio.to_thread(auth.get_valid_token),
            # A token revoked elsewhere still looks valid here; only LOGIN can tell.
            token_refresher=lambda stale: asyncio.to_thread(auth.refresh_token, stale),
            market=market,
        )

    # --- 연속조회 (cont-yn/next-key, every page) ---

    def request_all(
        self,
        resource_url: str,
        api_id: str,
        body: dict[str, Any] | None = None,
        data_key: str | None = None,
        max_pages: int = BaseClient.DEFAULT_MAX_PAGES,
        *,
        strict: bool = False,
    ) -> list[dict[str, Any]]:
        """Every page of a continuation query (연속조회), joined into one list.

        Follows ``cont-yn``/``next-key`` like the low-level client's
        ``request_all()``, but goes through ``validate_params`` the way the
        endpoint methods do. Stopping at ``max_pages`` with pages left logs a
        warning on the ``kiwoom_client`` logger (``strict=True`` raises).

        Args:
            resource_url: Endpoint path — the module URL in the endpoint
                reference (e.g. ``/api/dostk/chart``).
            api_id: TR code (e.g. ``ka10081``).
            body: Request fields, sent unchanged on every page.
            data_key: Response key of the list to join (e.g.
                ``stk_dt_pole_chart_qry``). A page without it adds nothing;
                without ``data_key`` each whole page dict is one item.
            max_pages: Safety limit on the pages fetched.
            strict: Raise instead of warning when ``max_pages`` cuts the
                result short.

        Returns:
            The rows of every page, in order.

        Raises:
            KiwoomParamError: ``validate_params="error"`` and the body does not
                match the TR catalog; nothing is sent.
            KiwoomError: ``strict=True`` and pages were left after ``max_pages``.
        """
        client: Any = self._client  # BaseClient, or the ValidatingClient around it
        rows: list[dict[str, Any]] = client.request_all(
            resource_url, api_id, body, data_key, max_pages, strict=strict
        )
        return rows

    def paginate(
        self,
        method: Callable[..., _PageT],
        /,
        *,
        max_pages: int = BaseClient.DEFAULT_MAX_PAGES,
        strict: bool = False,
        **fields: Any,
    ) -> Iterator[_PageT]:
        """Pages of a continuation query (연속조회), one at a time, as they arrive.

        ``for page in api.paginate(api.chart.stock_daily_chart, stk_cd="005930"):``
        calls the endpoint method with ``cont_yn``/``next_key`` page after page
        (``api.us.*`` methods too). Nothing is sent until the first page is
        asked for; leave the loop to stop fetching. Each call goes through the
        client like a direct call (rate limiter, retries, ``validate_params``).
        Running out of ``max_pages`` with pages left logs a warning on the
        ``kiwoom_client`` logger (``strict=True`` raises), as ``request_all``.

        Args:
            method: The endpoint method, not called (``api.chart.stock_daily_chart``).
            max_pages: Safety limit on the pages fetched.
            strict: Raise instead of warning when ``max_pages`` cuts it short.
            **fields: Request fields, sent unchanged on every page.

        Returns:
            An iterator of response dicts (``"cont-yn"``/``"next-key"`` folded in).

        Raises:
            TypeError: ``fields`` holds ``cont_yn``/``next_key``, or ``method``
                is async (use :meth:`AsyncKiwoomAPI.paginate`).
            KiwoomError: ``strict=True`` and pages were left after ``max_pages``.
        """
        return _paginate.paginate(method, fields, max_pages, strict)

    def paginate_rows(
        self,
        method: Callable[..., Mapping[str, Any]],
        /,
        *,
        data_key: str | None = None,
        max_pages: int = BaseClient.DEFAULT_MAX_PAGES,
        strict: bool = False,
        **fields: Any,
    ) -> Iterator[dict[str, Any]]:
        """The rows of every page, one at a time — :meth:`paginate`, flattened.

        The rows are the items of the TR's list field, found in the TR catalog
        (``stk_dt_pole_chart_qry`` for ka10081), so no ``data_key`` is needed.
        ``to_ohlcv(api.paginate_rows(api.chart.stock_daily_chart, ...))`` and
        ``to_dataframe(...)`` take the iterator (or a list of its rows) as is.

        Args:
            method: The endpoint method, not called.
            data_key: Response key of the list to iterate; overrides the catalog.
            max_pages: Safety limit on the pages fetched.
            strict: Raise instead of warning when ``max_pages`` cuts it short.
            **fields: Request fields, sent unchanged on every page.

        Returns:
            An iterator of row dicts. A page without the list adds nothing.

        Raises:
            ValueError: No ``data_key`` and the TR's response has no list
                field, or several (the message names them). Raised at the
                call, before anything is sent.
            TypeError: As :meth:`paginate`, or ``method`` is not an endpoint
                method and no ``data_key`` was given.
            KiwoomError: ``strict=True`` and pages were left after ``max_pages``.
        """
        return _paginate.paginate_rows(method, fields, data_key, max_pages, strict)

    # --- 종목 검색 (ka10099 종목정보 리스트, cached) ---

    def stock_list(
        self,
        markets: Sequence[StockListMarket | str] = DEFAULT_MARKETS,
        *,
        refresh: bool = False,
        cache_ttl: float | None = None,
    ) -> list[dict[str, Any]]:
        """All listed stocks in ``markets`` (default 코스피+코스닥), cached.

        Fetched once per market with 종목정보 리스트 (ka10099, all pages) and
        kept on this client. ``refresh=True`` refetches; ``cache_ttl`` (s)
        refetches entries older than that. Records are the raw ka10099
        ``list`` items (``code``, ``name``, ``marketName``, ``state``, ...).
        """
        # Stale check, download and store under one lock: concurrent callers
        # on a cold cache re-check after the first download and hit the cache.
        with self._stock_lock:
            for market in self._stock_cache.stale(markets, refresh, cache_ttl):
                records = self._base_client.request_all(
                    STOCK_LIST_URL, STOCK_LIST_API_ID, {"mrkt_tp": market},
                    data_key=STOCK_LIST_KEY,
                )
                self._stock_cache.store(market, records)
            return self._stock_cache.records(markets)

    def find_stock(
        self,
        query: str,
        *,
        markets: Sequence[StockListMarket | str] = DEFAULT_MARKETS,
        limit: int | None = 10,
        refresh: bool = False,
        cache_ttl: float | None = None,
    ) -> list[dict[str, Any]]:
        """Search stocks by (part of) name or code: ``api.find_stock("삼성전자")``.

        Best match first — exact code, exact name, name prefix, code prefix,
        then substring; case and spaces are ignored. See :meth:`stock_list`
        for caching.
        """
        records = self.stock_list(markets, refresh=refresh, cache_ttl=cache_ttl)
        return search_stocks(records, query, limit)

    def stock_code(
        self,
        name: str,
        *,
        markets: Sequence[StockListMarket | str] = DEFAULT_MARKETS,
        refresh: bool = False,
        cache_ttl: float | None = None,
    ) -> str:
        """The code of the stock named exactly ``name`` (``"삼성전자"`` -> ``"005930"``).

        Raises:
            LookupError: If no stock or several stocks have that exact name;
                the message lists close candidates.
        """
        records = self.stock_list(markets, refresh=refresh, cache_ttl=cache_ttl)
        return pick_stock_code(records, name)


class AsyncKiwoomAPI(ModuleRegistry[Awaitable[dict[str, Any]]]):
    """Asyncio facade for all Kiwoom REST API endpoints.

    Identical surface to :class:`KiwoomAPI`, except every endpoint call is
    awaited. Calls to *different* TRs run concurrently; the per-TR limiter
    still serializes calls to the same TR, matching Kiwoom's own limit.

    Args:
        app_key: API app key from Kiwoom developer portal.
        app_secret: API app secret from Kiwoom developer portal.
        base_url: Override API base URL.
        is_mock: Use mock trading server if True.
        rate_limit: Per-TR sustained request rate (req/s). None disables.
        rate_burst: Per-TR burst capacity (max instantaneous requests).
        max_retries: Automatic retries on HTTP 429 / return_code 5.
        retry_backoff: Base seconds to wait before a retry (grows per attempt).
        expiry_margin: Reissue the token this many seconds before it expires.
        validate_params: Check request fields against the TR catalog
            (:mod:`kiwoom_client.spec`) before sending. ``False`` (default) sends
            as-is; ``"warn"`` emits :class:`~kiwoom_client.spec.validation.KiwoomParamWarning`;
            ``"error"``/``True`` raises
            :class:`~kiwoom_client.spec.validation.KiwoomParamError` and sends nothing.
        timeout: HTTP timeout in seconds (or an ``httpx.Timeout``) for API and
            token requests. Defaults to 30s.
        token_cache: Path of a JSON file to keep the access token in, so the
            next script, cron job or ``kiwoom`` CLI run with the same app key
            reuses it instead of issuing a new one. Mode 0600; never holds the
            app key or secret. ``from_env()`` reads ``KIWOOM_TOKEN_CACHE``.
            None (default) keeps the token in memory only.
    """

    def __init__(
        self,
        app_key: str,
        app_secret: str,
        base_url: str | None = None,
        is_mock: bool = False,
        rate_limit: float | None = AsyncBaseClient.DEFAULT_RATE_LIMIT,
        rate_burst: int = AsyncBaseClient.DEFAULT_RATE_BURST,
        max_retries: int = AsyncBaseClient.DEFAULT_MAX_RETRIES,
        retry_backoff: float = AsyncBaseClient.DEFAULT_RETRY_BACKOFF,
        expiry_margin: float = AsyncKiwoomAuth.DEFAULT_EXPIRY_MARGIN,
        validate_params: bool | str = False,
        *,
        timeout: float | httpx.Timeout = AsyncBaseClient.DEFAULT_TIMEOUT,
        token_cache: str | os.PathLike[str] | None = None,
    ):
        self._base_client = AsyncBaseClient(
            app_key, app_secret, base_url, is_mock,
            rate_limit=rate_limit, rate_burst=rate_burst, max_retries=max_retries,
            retry_backoff=retry_backoff, timeout=timeout,
        )
        self._client = _with_validation(self._base_client, validate_params)
        self._auth = AsyncKiwoomAuth(
            app_key, app_secret, self._base_client.base_url,
            expiry_margin=expiry_margin, timeout=timeout, token_cache=token_cache,
        )
        self._base_client.token_provider = self._auth
        self._is_mock = is_mock
        self._stock_cache = StockCache()
        # Single-flight for stock_list (see KiwoomAPI). Since Python 3.10 an
        # asyncio.Lock binds to the running loop on first contended use, not
        # here, so creating it outside a loop is safe.
        self._stock_lock = asyncio.Lock()
        #: Set by :meth:`demo` (``DemoBackend.attach``); None for a real client.
        self._demo_backend: Any = None
        self._init_modules()

    @classmethod
    def from_env(
        cls: type[_AsyncT],
        env_file: str | os.PathLike[str] | None = None,
        *,
        is_mock: bool | None = None,
        **kwargs: Any,
    ) -> _AsyncT:
        """Build a client from the environment — see :meth:`KiwoomAPI.from_env`.

        Same variables, precedence and live-server default (with a warning)
        as the sync facade.
        """
        creds = resolve_credentials(env_file, is_mock=is_mock)
        if creds.token_cache is not None:
            kwargs.setdefault("token_cache", creds.token_cache)
        return cls(creds.app_key, creds.app_secret, is_mock=creds.is_mock, **kwargs)

    @classmethod
    def from_keychain(
        cls: type[_AsyncT],
        profile: str | None = None,
        *,
        is_mock: bool | None = None,
        **kwargs: Any,
    ) -> _AsyncT:
        """Build a client from keys saved by kiwoomcli — see :meth:`KiwoomAPI.from_keychain`.

        Same entry selection and errors as the sync facade.
        """
        from kiwoom_client._keychain import read_keychain

        creds = read_keychain(profile, is_mock=is_mock)
        return cls(creds.app_key, creds.app_secret, is_mock=creds.is_mock, **kwargs)

    @classmethod
    def from_profile(
        cls: type[_AsyncT],
        name: str,
        *,
        is_mock: bool | None = None,
        profiles_file: str | os.PathLike[str] | None = None,
        **kwargs: Any,
    ) -> _AsyncT:
        """Build a client from a named profile — see :meth:`KiwoomAPI.from_profile`.

        Same file, server check and errors as the sync facade.
        """
        from kiwoom_client.profiles import resolve_profile

        creds = resolve_profile(name, is_mock=is_mock, path=profiles_file)
        if creds.token_cache is not None:
            kwargs.setdefault("token_cache", creds.token_cache)
        return cls(creds.app_key, creds.app_secret, is_mock=creds.is_mock, **kwargs)

    @classmethod
    def demo(
        cls: type[_AsyncT], *, seed: int | None = None, validate_params: bool | str = False
    ) -> _AsyncT:
        """A client on the built-in demo backend — see :meth:`KiwoomAPI.demo`.

        No Kiwoom account, key or network; synthetic prices, paper orders,
        ``"_demo"`` in every response::

            async with AsyncKiwoomAPI.demo() as api:
                await api.stock_info.basic_stock_info(stk_cd="005930")
        """
        from kiwoom_client.demo import DEMO_BASE_URL, DemoBackend

        api = cls(
            "demo-app-key", "demo-app-secret", base_url=DEMO_BASE_URL,
            rate_limit=None, validate_params=validate_params,
        )  # fmt: skip
        return DemoBackend(seed=seed).attach(api)

    @property
    def is_demo(self) -> bool:
        """True for a client made by :meth:`demo` (synthetic data, nothing sent)."""
        return self._demo_backend is not None

    @property
    def demo_backend(self) -> Any:
        """The :class:`~kiwoom_client.demo.DemoBackend` of a demo client, else None."""
        return self._demo_backend

    def __repr__(self) -> str:
        """Server, base URL, masked app key and token state — never a secret.

        Returns:
            E.g. ``"AsyncKiwoomAPI(server='mock', base_url='...',
            app_key='****AbCd', token='none')"``.
        """
        # Never the secret or the token: see kiwoom_client._redact.
        client = self._base_client
        return (
            f"{type(self).__name__}(server={server_label(client.base_url)!r}, "
            f"base_url={client.base_url!r}, app_key={mask_secret(client.app_key)!r}, "
            f"token={token_state(self._auth.token)!r})"
        )

    async def login(self) -> dict[str, Any]:
        """Authenticate and obtain an access token (optional — see KiwoomAPI)."""
        result = await self._auth.issue_token()
        self._base_client.access_token = self._auth.token
        return result

    async def logout(self) -> dict[str, Any]:
        """Revoke the current access token."""
        token = self._auth.token
        if not token:
            raise RuntimeError("Not logged in")
        result = await self._auth.revoke_token(token)
        self._base_client.access_token = None
        return result

    async def close(self) -> None:
        """Close all connections."""
        await self._base_client.aclose()
        await self._auth.aclose()

    async def __aenter__(self) -> AsyncKiwoomAPI:
        """Use the client as an async context manager; nothing is sent on entry.

        Returns:
            This client.
        """
        return self

    async def __aexit__(self, *args: Any) -> None:
        """Close the client on leaving the ``async with`` block (the token is not revoked).

        Args:
            *args: Exception type, value and traceback; ignored, so exceptions
                propagate.
        """
        await self.close()

    async def create_websocket(self, market: Market = "domestic") -> KiwoomWebSocket:
        """Create a WebSocket client for real-time data.

        Args:
            market: ``"domestic"`` (default) or ``"us"`` — see
                :meth:`KiwoomAPI.create_websocket`.

        Returns:
            KiwoomWebSocket instance configured with current auth.
        """
        if self._demo_backend is not None:
            return self._demo_backend.websocket(market=market)
        return KiwoomWebSocket(
            await self._auth.get_valid_token(), self._is_mock,
            # Reconnects call this, so a socket outliving its token logs in again.
            token_provider=self._auth.get_valid_token,
            token_refresher=self._auth.refresh_token,
            market=market,
        )

    # --- 연속조회 — see KiwoomAPI ---

    async def request_all(
        self,
        resource_url: str,
        api_id: str,
        body: dict[str, Any] | None = None,
        data_key: str | None = None,
        max_pages: int = AsyncBaseClient.DEFAULT_MAX_PAGES,
        *,
        strict: bool = False,
    ) -> list[dict[str, Any]]:
        """Every page of a continuation query, joined — see :meth:`KiwoomAPI.request_all`.

        Goes through ``validate_params``; stopping at ``max_pages`` with pages
        left logs a warning (``strict=True`` raises).
        """
        client: Any = self._client  # AsyncBaseClient, or the ValidatingClient around it
        rows: list[dict[str, Any]] = await client.request_all(
            resource_url, api_id, body, data_key, max_pages, strict=strict
        )
        return rows

    def paginate(
        self,
        method: Callable[..., Awaitable[_PageT]],
        /,
        *,
        max_pages: int = AsyncBaseClient.DEFAULT_MAX_PAGES,
        strict: bool = False,
        **fields: Any,
    ) -> AsyncIterator[_PageT]:
        """Pages one at a time — ``async for page in api.paginate(api.chart.<method>, ...)``.

        Same arguments and behaviour as :meth:`KiwoomAPI.paginate`; not
        awaited itself, iterate it with ``async for``.
        """
        return _paginate.apaginate(method, fields, max_pages, strict)

    def paginate_rows(
        self,
        method: Callable[..., Awaitable[Mapping[str, Any]]],
        /,
        *,
        data_key: str | None = None,
        max_pages: int = AsyncBaseClient.DEFAULT_MAX_PAGES,
        strict: bool = False,
        **fields: Any,
    ) -> AsyncIterator[dict[str, Any]]:
        """Rows one at a time — ``async for row in api.paginate_rows(...)``.

        Same arguments and behaviour as :meth:`KiwoomAPI.paginate_rows`
        (the list key comes from the TR catalog unless ``data_key`` is given).
        """
        return _paginate.apaginate_rows(method, fields, data_key, max_pages, strict)

    # --- 종목 검색 (ka10099 종목정보 리스트, cached) — see KiwoomAPI ---

    async def stock_list(
        self,
        markets: Sequence[StockListMarket | str] = DEFAULT_MARKETS,
        *,
        refresh: bool = False,
        cache_ttl: float | None = None,
    ) -> list[dict[str, Any]]:
        """All listed stocks in ``markets``, cached — see :meth:`KiwoomAPI.stock_list`."""
        # One lock around check + fetch + store so concurrent tasks (e.g. MCP
        # parallel tool calls) share a single ka10099 download per market.
        async with self._stock_lock:
            for market in self._stock_cache.stale(markets, refresh, cache_ttl):
                records = await self._base_client.request_all(
                    STOCK_LIST_URL, STOCK_LIST_API_ID, {"mrkt_tp": market},
                    data_key=STOCK_LIST_KEY,
                )
                self._stock_cache.store(market, records)
            return self._stock_cache.records(markets)

    async def find_stock(
        self,
        query: str,
        *,
        markets: Sequence[StockListMarket | str] = DEFAULT_MARKETS,
        limit: int | None = 10,
        refresh: bool = False,
        cache_ttl: float | None = None,
    ) -> list[dict[str, Any]]:
        """Search stocks by name or code — see :meth:`KiwoomAPI.find_stock`."""
        records = await self.stock_list(markets, refresh=refresh, cache_ttl=cache_ttl)
        return search_stocks(records, query, limit)

    async def stock_code(
        self,
        name: str,
        *,
        markets: Sequence[StockListMarket | str] = DEFAULT_MARKETS,
        refresh: bool = False,
        cache_ttl: float | None = None,
    ) -> str:
        """Exact name -> code — see :meth:`KiwoomAPI.stock_code`."""
        records = await self.stock_list(markets, refresh=refresh, cache_ttl=cache_ttl)
        return pick_stock_code(records, name)
