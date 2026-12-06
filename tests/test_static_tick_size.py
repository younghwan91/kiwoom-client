"""Edge cases for kiwoom_client.tick_size not covered by test_tick_size / test_tick_math.

Covers fractional prices just below each band edge, tiny / huge / non-finite
prices, wrong input types, and the full tick ladder from 1 KRW to the top band.
"""

from __future__ import annotations

from decimal import Decimal

import pytest

from kiwoom_client.tick_size import (
    add_ticks,
    is_on_tick,
    round_to_tick,
    round_up_to_tick,
    tick_size,
    ticks_between,
    ticks_in,
)

# Valid quotes in (0, 500_000] are 2000 + 600 + 1500 + 600 + 1500 + 600 = 6800;
# from the first (1) to the last (500_000) is one fewer step.
TICKS_FROM_1_TO_500K = 6_799

WRONG_TYPES = [None, "abc", "", True, False, [70_000], object()]


class TestTickSizeEdges:
    @pytest.mark.parametrize(
        ("price", "expected"),
        [
            (Decimal("1999.999"), 1),
            (Decimal("4999.5"), 5),
            (Decimal("19999.5"), 10),
            (Decimal("49999.5"), 50),
            (Decimal("199999.5"), 100),
            (Decimal("499999.5"), 500),
            (1999.9, 1),  # float goes through str(), no binary noise
            (499999.9, 500),
        ],
    )
    def test_fraction_just_below_each_edge_stays_in_lower_band(self, price, expected):
        assert tick_size(price) == Decimal(expected)

    @pytest.mark.parametrize("price", [Decimal("0.0001"), 1e-9, 0.5])
    def test_tiny_positive_price_is_first_band(self, price):
        assert tick_size(price) == Decimal(1)

    @pytest.mark.parametrize("price", [10**18, Decimal("1E+30"), float("inf")])
    def test_huge_and_infinite_price_is_top_band(self, price):
        assert tick_size(price) == Decimal(1_000)

    @pytest.mark.parametrize("price", [Decimal("-0"), Decimal("-0.0001"), -1e-9, -(10**18)])
    def test_non_positive_rejected(self, price):
        with pytest.raises(ValueError, match="positive"):
            tick_size(price)

    def test_numeric_string_is_accepted(self):
        # Decimal(str(x)) is what the module does, so a clean string works.
        assert tick_size("70000") == Decimal(100)

    @pytest.mark.parametrize("bad", WRONG_TYPES)
    def test_wrong_type_is_rejected_not_silently_banded(self, bad):
        # Decimal(str(bad)) raises decimal.InvalidOperation (an ArithmeticError).
        with pytest.raises((ArithmeticError, TypeError, ValueError)):
            tick_size(bad)

    def test_returns_decimal(self):
        assert type(tick_size(70_000)) is Decimal

    @pytest.mark.parametrize("nan", [float("nan"), Decimal("NaN"), Decimal("sNaN"), "nan"])
    def test_nan_raises_value_error(self, nan):
        with pytest.raises(ValueError, match="NaN"):
            tick_size(nan)


NON_FINITE = [float("nan"), float("inf"), Decimal("sNaN"), Decimal("-Infinity")]


class TestNonFiniteSiblings:
    """NaN/infinity never leak as decimal.InvalidOperation from the tick helpers."""

    @pytest.mark.parametrize("price", NON_FINITE)
    def test_rounding_raises_value_error(self, price):
        with pytest.raises(ValueError):
            round_to_tick(price)
        with pytest.raises(ValueError):
            round_up_to_tick(price)

    @pytest.mark.parametrize("price", NON_FINITE)
    def test_is_on_tick_is_false(self, price):
        assert is_on_tick(price) is False

    @pytest.mark.parametrize("price", NON_FINITE)
    def test_tick_arithmetic_raises_value_error(self, price):
        with pytest.raises(ValueError):
            add_ticks(price, 1)
        with pytest.raises(ValueError):
            ticks_between(price, 70_000)
        with pytest.raises(ValueError):
            ticks_between(70_000, price)

    def test_nan_width_raises_value_error(self):
        with pytest.raises(ValueError):
            ticks_in(float("nan"), 70_000)


class TestRoundToTickEdges:
    @pytest.mark.parametrize("price", [0, -1, Decimal("-0.0"), -70_000])
    def test_non_positive_rejected(self, price):
        with pytest.raises(ValueError):
            round_to_tick(price)

    def test_sub_one_won_rounds_down_to_zero(self):
        # Documented as "rounds down"; below 1 KRW that lands on 0 (not a quote).
        assert round_to_tick(Decimal("0.5")) == Decimal(0)
        assert not is_on_tick(round_to_tick(Decimal("0.5")))

    def test_huge_price(self):
        assert round_to_tick(10**15 + 999) == Decimal(10**15)

    def test_float_input_returns_exact_decimal(self):
        assert round_to_tick(70_100.0) == Decimal(70_100)
        assert round_to_tick(2004.9) == Decimal(2_000)

    @pytest.mark.parametrize("price", [Decimal("1999.5"), Decimal("4999.99"), Decimal("49999.9")])
    def test_fraction_below_edge_never_jumps_to_edge(self, price):
        assert round_to_tick(price) < Decimal(int(price) + 1)
        assert round_to_tick(price) <= price

    def test_sweep_invariants(self):
        for price in range(1, 600_000, 997):
            rounded = round_to_tick(price)
            assert is_on_tick(rounded)
            assert rounded <= price
            assert price - rounded < tick_size(price)


class TestRoundUpToTickEdges:
    @pytest.mark.parametrize("price", [-1, Decimal("-0.5")])
    def test_negative_rejected(self, price):
        with pytest.raises(ValueError):
            round_up_to_tick(price)

    def test_tiny_positive_rounds_up_to_one(self):
        assert round_up_to_tick(Decimal("0.0001")) == Decimal(1)

    @pytest.mark.parametrize(
        ("price", "expected"),
        [
            (Decimal("4999.5"), 5_000),
            (Decimal("19999.5"), 20_000),
            (Decimal("49999.5"), 50_000),
            (Decimal("199999.5"), 200_000),
            (Decimal("499999.5"), 500_000),
        ],
    )
    def test_fraction_below_edge_rounds_onto_edge(self, price, expected):
        assert round_up_to_tick(price) == Decimal(expected)


class TestTicksInEdges:
    def test_zero_width(self):
        assert ticks_in(0, 70_000) == Decimal(0)

    def test_price_on_edge_uses_upper_band(self):
        assert ticks_in(100, 1_999) == Decimal(100)
        assert ticks_in(100, 2_000) == Decimal(20)

    def test_float_width_is_exact(self):
        assert ticks_in(0.1, 1_000) == Decimal("0.1")

    @pytest.mark.parametrize("price", [0, -100])
    def test_non_positive_price_rejected(self, price):
        with pytest.raises(ValueError):
            ticks_in(100, price)


class TestIsOnTickEdges:
    @pytest.mark.parametrize(
        ("price", "expected"),
        [
            ("70100", True),
            ("70150", False),
            (10**15, True),
            (10**15 + 500, False),
            (Decimal("-0"), False),
            (Decimal("0.0001"), False),
            (Decimal("2000.000"), True),
        ],
    )
    def test_values(self, price, expected):
        assert is_on_tick(price) is expected


class TestAddTicksEdges:
    def test_full_ladder_from_one_won_to_top_band(self):
        assert add_ticks(1, TICKS_FROM_1_TO_500K) == Decimal(500_000)
        assert add_ticks(500_000, -TICKS_FROM_1_TO_500K) == Decimal(1)

    def test_lands_exactly_on_one_but_not_below(self):
        assert add_ticks(2_000, -1_999) == Decimal(1)
        with pytest.raises(ValueError):
            add_ticks(2_000, -2_000)

    def test_very_large_move_in_top_band(self):
        assert add_ticks(500_000, 1_000_000) == Decimal(500_000 + 1_000_000 * 1_000)

    @pytest.mark.parametrize("price", [70_100.0, "70100", Decimal("70100.00")])
    def test_non_int_on_tick_price_is_accepted(self, price):
        assert add_ticks(price, 1) == Decimal(70_200)

    def test_trailing_zero_decimal_at_edge(self):
        assert add_ticks(Decimal("2000.00"), -1) == Decimal(1_999)

    @pytest.mark.parametrize("price", [0, -100])
    def test_non_positive_price_message(self, price):
        with pytest.raises(ValueError, match="price must be positive"):
            add_ticks(price, 1)

    def test_off_tick_message_names_the_tick(self):
        with pytest.raises(ValueError, match="호가단위 100원"):
            add_ticks(70_150, 1)

    @pytest.mark.parametrize("bad", [None, Decimal(1), 1.5])
    def test_non_int_ticks(self, bad):
        with pytest.raises(TypeError):
            add_ticks(70_100, bad)


class TestTicksBetweenEdges:
    def test_full_ladder_both_directions(self):
        assert ticks_between(1, 500_000) == TICKS_FROM_1_TO_500K
        assert ticks_between(500_000, 1) == -TICKS_FROM_1_TO_500K

    def test_top_band(self):
        assert ticks_between(500_000, 1_000_000) == 500

    def test_negative_result_is_int(self):
        result = ticks_between(5_000, 2_000)
        assert result == -600
        assert type(result) is int

    def test_string_inputs(self):
        assert ticks_between("49900", "50100") == 3
