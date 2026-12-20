"""Token-bucket boundaries for kiwoom_client.rate_limiter, on a fake clock.

test_rate_limiter.py measures real wall time (slow, ~1 s per test). Here the
module's ``time`` (and, for the async limiter, ``asyncio``) globals are swapped
for a fake clock, so burst/refill edges are checked exactly and instantly.
The real ``time``/``asyncio`` modules are never patched.
"""

from __future__ import annotations

import asyncio
import types

import pytest

from kiwoom_client import rate_limiter
from kiwoom_client.rate_limiter import (
    AsyncPerKeyRateLimiter,
    AsyncRateLimiter,
    PerKeyRateLimiter,
    RateLimiter,
)


class FakeClock:
    def __init__(self, start: float = 1000.0) -> None:
        self.now = start
        self.sleeps: list[float] = []

    def monotonic(self) -> float:
        return self.now

    def sleep(self, seconds: float) -> None:
        self.sleeps.append(seconds)
        self.now += seconds

    async def async_sleep(self, seconds: float) -> None:
        self.sleep(seconds)

    def advance(self, seconds: float) -> None:
        self.now += seconds


@pytest.fixture
def clock(monkeypatch):
    fake = FakeClock()
    monkeypatch.setattr(
        rate_limiter, "time", types.SimpleNamespace(monotonic=fake.monotonic, sleep=fake.sleep)
    )
    monkeypatch.setattr(
        rate_limiter,
        "asyncio",
        types.SimpleNamespace(Lock=asyncio.Lock, sleep=fake.async_sleep),
    )
    return fake


class TestRateLimiterFakeClock:
    def test_burst_up_to_capacity_never_sleeps(self, clock):
        limiter = RateLimiter(1, capacity=2)
        limiter.acquire()
        limiter.acquire()
        assert clock.sleeps == []

    def test_first_call_past_burst_waits_one_refill_period(self, clock):
        limiter = RateLimiter(1, capacity=2)
        for _ in range(3):
            limiter.acquire()
        assert clock.sleeps == [pytest.approx(1.0)]

    def test_steady_state_is_one_interval_per_call(self, clock):
        limiter = RateLimiter(2, capacity=2)
        for _ in range(5):
            limiter.acquire()
        assert clock.sleeps == [pytest.approx(0.5)] * 3

    def test_partial_refill_shortens_the_wait(self, clock):
        limiter = RateLimiter(1, capacity=2)
        limiter.acquire()
        limiter.acquire()
        clock.advance(0.25)
        limiter.acquire()
        assert clock.sleeps == [pytest.approx(0.75)]

    def test_exactly_one_refilled_token_needs_no_sleep(self, clock):
        limiter = RateLimiter(2, capacity=2)
        limiter.acquire()
        limiter.acquire()
        clock.advance(0.5)  # 0.5 s * 2 tok/s == exactly 1 token
        limiter.acquire()
        assert clock.sleeps == []
        limiter.acquire()
        assert clock.sleeps == [pytest.approx(0.5)]

    def test_refill_is_capped_at_capacity(self, clock):
        limiter = RateLimiter(1, capacity=2)
        limiter.acquire()
        limiter.acquire()
        clock.advance(1_000)
        limiter.acquire()
        limiter.acquire()
        assert clock.sleeps == []
        limiter.acquire()
        assert clock.sleeps == [pytest.approx(1.0)]

    def test_capacity_defaults_to_rate_and_is_float(self, clock):
        assert RateLimiter(3).capacity == 3.0
        assert type(RateLimiter(1, capacity=2).capacity) is float

    def test_fractional_default_capacity_waits_on_first_call(self, clock):
        # rate 0.5 with the default capacity (== rate) starts with half a token.
        limiter = RateLimiter(0.5)
        limiter.acquire()
        assert clock.sleeps == [pytest.approx(1.0)]

    @pytest.mark.parametrize("rate", [0, -1])
    def test_non_positive_rate_rejected_at_construction(self, clock, rate):
        with pytest.raises(ValueError):
            RateLimiter(rate, capacity=2)


LIMITERS = [RateLimiter, PerKeyRateLimiter, AsyncRateLimiter, AsyncPerKeyRateLimiter]


class TestConstructionChecks:
    """rate <= 0 used to fail on the third request (ZeroDivisionError) or ask for
    a negative sleep; every limiter now refuses it up front."""

    @pytest.mark.parametrize("cls", LIMITERS)
    @pytest.mark.parametrize("rate", [0, 0.0, -1, -0.5, float("nan"), float("inf")])
    def test_bad_rate_points_to_rate_limit_none(self, cls, rate):
        with pytest.raises(ValueError, match="rate_limit=None"):
            cls(rate, capacity=2)

    @pytest.mark.parametrize("cls", LIMITERS)
    @pytest.mark.parametrize("capacity", [0, -1, float("nan")])
    def test_bad_capacity_rejected(self, cls, capacity):
        with pytest.raises(ValueError, match="rate_burst"):
            cls(1, capacity=capacity)

    @pytest.mark.parametrize("cls", LIMITERS)
    def test_valid_settings_still_accepted(self, cls):
        cls(0.5)
        cls(1, capacity=None)
        cls(1, capacity=0.5)

    def test_sync_client_rejects_zero_rate_limit(self):
        from kiwoom_client.base import BaseClient

        with pytest.raises(ValueError, match="rate_limit=None"):
            BaseClient("key", "secret", is_mock=True, rate_limit=0)

    async def test_async_client_rejects_negative_rate_limit(self):
        from kiwoom_client.base import AsyncBaseClient

        with pytest.raises(ValueError, match="rate_limit=None"):
            AsyncBaseClient("key", "secret", is_mock=True, rate_limit=-1)

    def test_rate_limit_none_still_disables(self):
        from kiwoom_client.base import BaseClient

        client = BaseClient("key", "secret", is_mock=True, rate_limit=None)
        try:
            assert client._rate_limiter is None
        finally:
            client.close()


class TestPerKeyRateLimiterFakeClock:
    def test_same_key_shares_one_bucket(self, clock):
        limiter = PerKeyRateLimiter(1, capacity=2)
        for _ in range(3):
            limiter.acquire("ka10001")
        assert clock.sleeps == [pytest.approx(1.0)]

    def test_other_key_is_not_throttled(self, clock):
        limiter = PerKeyRateLimiter(1, capacity=2)
        limiter.acquire("ka10001")
        limiter.acquire("ka10001")
        limiter.acquire("ka10004")
        limiter.acquire("ka10004")
        assert clock.sleeps == []

    def test_buckets_are_created_lazily_with_shared_settings(self, clock):
        limiter = PerKeyRateLimiter(1, capacity=None)
        assert limiter._buckets == {}
        limiter.acquire("a")
        assert list(limiter._buckets) == ["a"]
        assert limiter._buckets["a"].capacity == 1.0


class TestAsyncRateLimiterFakeClock:
    async def test_burst_then_wait(self, clock):
        limiter = AsyncRateLimiter(1, capacity=2)
        for _ in range(3):
            await limiter.acquire()
        assert clock.sleeps == [pytest.approx(1.0)]

    async def test_partial_refill(self, clock):
        limiter = AsyncRateLimiter(4, capacity=1)
        await limiter.acquire()
        clock.advance(0.125)  # half a token at 4 tok/s
        await limiter.acquire()
        assert clock.sleeps == [pytest.approx(0.125)]

    async def test_per_key_independent(self, clock):
        limiter = AsyncPerKeyRateLimiter(1, capacity=1)
        await limiter.acquire("a")
        await limiter.acquire("b")
        assert clock.sleeps == []
        await limiter.acquire("a")
        assert clock.sleeps == [pytest.approx(1.0)]


class TestSyncAsyncSameBucket:
    """The same call pattern gives the same waits from both limiters."""

    #: Seconds to let pass before each acquire(): burst, exact refill, wait,
    #: capped refill, wait, partial refill.
    GAPS = (0, 0, 0.5, 0, 1_000, 0, 0, 0.125)
    WAITS = (0.5, 0.5, 0.375)

    def test_sync(self, clock):
        limiter = RateLimiter(2, capacity=2)
        for gap in self.GAPS:
            clock.advance(gap)
            limiter.acquire()
        assert clock.sleeps == [pytest.approx(w) for w in self.WAITS]

    async def test_async(self, clock):
        limiter = AsyncRateLimiter(2, capacity=2)
        for gap in self.GAPS:
            clock.advance(gap)
            await limiter.acquire()
        assert clock.sleeps == [pytest.approx(w) for w in self.WAITS]
