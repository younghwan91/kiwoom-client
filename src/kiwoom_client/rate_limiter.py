"""Token-bucket rate limiters for Kiwoom REST API.

Kiwoom enforces request limits **independently per TR (api_id)**: empirically
about a burst of 2 with ~1 request/second sustained refill, returning HTTP 429
(`return_code=5`, "허용된 요청 개수를 초과하였습니다") when exceeded. A single
global limiter would needlessly throttle calls that target different TRs, so
``PerKeyRateLimiter`` keeps an independent bucket per key.
"""

from __future__ import annotations

import asyncio
import math
import threading
import time


def _check_rate(rate: float, capacity: float | None) -> None:
    """Reject a rate or burst that can't drive a token bucket.

    A rate of 0 used to fail only on the third request (``ZeroDivisionError``)
    and a negative one asked for a negative sleep; both now fail up front.

    Args:
        rate: Tokens per second.
        capacity: Burst size, or ``None`` (defaults to ``rate``).

    Raises:
        ValueError: If ``rate`` or ``capacity`` is not a positive finite number.
    """
    hint = "pass rate_limit=None to the client to turn throttling off"
    if not (math.isfinite(rate) and rate > 0):
        raise ValueError(
            f"rate (rate_limit) must be a positive number of requests per second, "
            f"got {rate!r} — {hint}"
        )
    if capacity is not None and not (math.isfinite(capacity) and capacity > 0):
        raise ValueError(f"capacity (rate_burst) must be positive, got {capacity!r} — {hint}")


class _TokenBucket:
    """Token-bucket arithmetic shared by :class:`RateLimiter` and
    :class:`AsyncRateLimiter` — no lock and no waiting, which is where they differ.
    """

    def __init__(self, rate: float, capacity: float | None = None) -> None:
        """Start with a full bucket.

        Args:
            rate: Token refill rate in tokens/second.
            capacity: Maximum tokens. Defaults to ``rate``.

        Raises:
            ValueError: If ``rate`` or ``capacity`` is not a positive finite number.
        """
        _check_rate(rate, capacity)
        self.rate = rate
        self.capacity = float(capacity) if capacity is not None else float(rate)
        self._tokens = self.capacity
        self._last_refill = time.monotonic()

    def _take(self) -> float | None:
        """Refill for the time that passed, then take a token if there is one.

        Returns:
            None when a token was taken; otherwise the seconds until the next
            one — wait that long, then call :meth:`_waited`.
        """
        now = time.monotonic()
        elapsed = now - self._last_refill
        self._tokens = min(self.capacity, self._tokens + elapsed * self.rate)
        self._last_refill = now

        if self._tokens < 1:
            return (1 - self._tokens) / self.rate
        self._tokens -= 1
        return None

    def _waited(self) -> None:
        """Spend the token that arrived during the wait :meth:`_take` asked for."""
        self._tokens = 0
        self._last_refill = time.monotonic()


class RateLimiter(_TokenBucket):
    """Token-bucket rate limiter.

    Args:
        rate: Token refill rate in tokens/second (== max sustained req/s).
        capacity: Maximum tokens, i.e. burst size. Defaults to ``rate``.
    """

    def __init__(self, rate: float, capacity: float | None = None) -> None:
        super().__init__(rate, capacity)
        self._lock = threading.Lock()

    def acquire(self) -> None:
        """Acquire a token, blocking until one is available."""
        with self._lock:
            wait = self._take()
            if wait is not None:
                time.sleep(wait)
                self._waited()


class PerKeyRateLimiter:
    """Maintains an independent :class:`RateLimiter` bucket per key.

    Mirrors Kiwoom's per-TR (api_id) limiting so that calls to different
    endpoints do not throttle one another.

    Args:
        rate: Token refill rate in tokens/second, applied per key.
        capacity: Burst size per key. Defaults to ``rate``.
    """

    def __init__(self, rate: float, capacity: float | None = None) -> None:
        _check_rate(rate, capacity)
        self.rate = rate
        self.capacity = capacity
        self._buckets: dict[str, RateLimiter] = {}
        self._lock = threading.Lock()

    def acquire(self, key: str) -> None:
        """Acquire a token for ``key``, blocking until one is available.

        Args:
            key: Bucket key (the api_id); a bucket is created on first use.
        """
        with self._lock:
            bucket = self._buckets.get(key)
            if bucket is None:
                bucket = RateLimiter(self.rate, self.capacity)
                self._buckets[key] = bucket
        # Sleep (if needed) outside the manager lock; each bucket self-locks.
        bucket.acquire()


class AsyncRateLimiter(_TokenBucket):
    """Token-bucket rate limiter for asyncio.

    Same algorithm as :class:`RateLimiter`, but it yields to the event loop
    while waiting instead of blocking the thread.

    Args:
        rate: Token refill rate in tokens/second (== max sustained req/s).
        capacity: Maximum tokens, i.e. burst size. Defaults to ``rate``.
    """

    def __init__(self, rate: float, capacity: float | None = None) -> None:
        super().__init__(rate, capacity)
        self._lock = asyncio.Lock()

    async def acquire(self) -> None:
        """Acquire a token, awaiting until one is available."""
        async with self._lock:
            wait = self._take()
            if wait is not None:
                await asyncio.sleep(wait)
                self._waited()


class AsyncPerKeyRateLimiter:
    """Maintains an independent :class:`AsyncRateLimiter` bucket per key.

    Args:
        rate: Token refill rate in tokens/second, applied per key.
        capacity: Burst size per key. Defaults to ``rate``.
    """

    def __init__(self, rate: float, capacity: float | None = None) -> None:
        _check_rate(rate, capacity)
        self.rate = rate
        self.capacity = capacity
        self._buckets: dict[str, AsyncRateLimiter] = {}

    async def acquire(self, key: str) -> None:
        """Acquire a token for ``key``, awaiting until one is available.

        Args:
            key: Bucket key (the api_id); a bucket is created on first use.
        """
        # No lock around the lookup: nothing awaits before the bucket is stored.
        bucket = self._buckets.get(key)
        if bucket is None:
            bucket = AsyncRateLimiter(self.rate, self.capacity)
            self._buckets[key] = bucket
        await bucket.acquire()
