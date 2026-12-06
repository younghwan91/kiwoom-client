"""Edge cases for kiwoom_client.parsing not covered by test_parsing / test_ohlcv.

Focus: zero/sign/padding corner cases of to_number, textual-key detection,
odd response shapes for extract_records, request_all() list input for
to_dataframe, and time-stamp width handling in to_ohlcv / ohlcv_rows.
"""

from __future__ import annotations

import types

import pytest

from kiwoom_client.parsing import (
    extract_records,
    is_textual_key,
    normalize,
    ohlcv_rows,
    to_dataframe,
    to_number,
    to_ohlcv,
)


def _bar(stamp, close="100", *, field="dt", **extra):
    row = {
        field: stamp,
        "open_pric": "100",
        "high_pric": "110",
        "low_pric": "90",
        "cur_prc": close,
        "trde_qty": "10",
    }
    row.update(extra)
    return row


class TestToNumberEdges:
    @pytest.mark.parametrize(
        ("raw", "expected"),
        [
            ("+0", 0),
            ("-0", 0),
            ("0.0", 0.0),
            ("+0.000", 0.0),
            ("1,2,3", 123),  # commas are dropped wherever they are
            ("1,234.50", 1234.5),
            ("\t+7\n", 7),
            ("99999999999999999999", 99999999999999999999),
        ],
    )
    def test_numbers(self, raw, expected):
        assert to_number(raw) == expected

    def test_negative_zero_float_keeps_type(self):
        assert isinstance(to_number("-0.0"), float)
        assert to_number("-0.0") == 0.0

    @pytest.mark.parametrize(
        "raw",
        ["00", "007", "-007", "00.5", ".5", "5.", "1e5", "+-5", "1 234", ",,,", "0x1F",
         "inf", "nan"],
    )
    def test_left_unchanged(self, raw):
        assert to_number(raw) == raw

    @pytest.mark.parametrize("raw", ["\t", "\n", " \t\n "])
    def test_whitespace_only_is_none(self, raw):
        assert to_number(raw) is None

    def test_non_str_objects_are_returned_as_is(self):
        for value in (b"+1", [1], {"a": "1"}, 1.5, None):
            assert to_number(value) is value

    def test_int_vs_float_with_commas(self):
        assert type(to_number("1,000")) is int
        assert type(to_number("1,000.0")) is float


class TestIsTextualKey:
    @pytest.mark.parametrize(
        "key",
        ["dt", "DT", "base_dt", "stk_cd", "acnt_no", "ord_no", "api_id", "stk_nm",
         "cntr_tm", "Code", "trade_time", "bsns_date", "ymd", "STK_CD"],
    )
    def test_textual(self, key):
        assert is_textual_key(key)

    @pytest.mark.parametrize(
        "key", ["cur_prc", "trde_qty", "atm", "width", "cdx", "ddt", "nos", "time_flag"]
    )
    def test_not_textual(self, key):
        assert not is_textual_key(key)


class TestNormalizeEdges:
    def test_tuple_becomes_list(self):
        assert normalize(("+1", "2")) == [1, 2]

    def test_textual_key_protects_list_items(self):
        assert normalize({"stk_cd": ["005930", "123456"]}) == {"stk_cd": ["005930", "123456"]}

    def test_uppercase_textual_keys(self):
        out = normalize({"STK_CD": "123456", "Base_Dt": "20260101", "QTY": "+5"})
        assert out == {"STK_CD": "123456", "Base_Dt": "20260101", "QTY": 5}

    def test_exclude_applies_at_every_depth_and_to_list_items(self):
        out = normalize({"a": {"raw": "+1"}, "raw": ["+2"], "n": "+3"}, exclude=["raw"])
        assert out == {"a": {"raw": "+1"}, "raw": ["+2"], "n": 3}

    def test_empty_and_none(self):
        assert normalize({}) == {}
        assert normalize([]) == []
        assert normalize(None) is None

    def test_any_mapping_becomes_plain_dict(self):
        out = normalize(types.MappingProxyType({"a": "+1"}))
        assert out == {"a": 1}
        assert type(out) is dict


class TestExtractRecordsEdges:
    def test_equal_length_tie_goes_to_first_key(self):
        key, _ = extract_records({"a": [{"x": 1}], "b": [{"y": 1}]})
        assert key == "a"

    def test_list_input_drops_non_dicts(self):
        key, records = extract_records([{"a": 1}, "x", None, 3, {"b": 2}])
        assert key is None
        assert records == [{"a": 1}, {"b": 2}]

    def test_key_is_ignored_for_list_input(self):
        assert extract_records([{"a": 1}], key="nope") == (None, [{"a": 1}])

    @pytest.mark.parametrize("response", [None, "text", b"bytes", 42])
    def test_non_mapping_non_list_gives_nothing(self, response):
        assert extract_records(response) == (None, [])

    def test_any_iterable_of_rows_is_rows(self):
        # Since #193 a tuple or a generator (api.paginate_rows) counts like a list.
        assert extract_records(({"a": 1},)) == (None, [{"a": 1}])
        assert extract_records(r for r in [{"a": 1}, {"b": 2}]) == (None, [{"a": 1}, {"b": 2}])

    def test_explicit_key_with_non_sequence_value(self):
        assert extract_records({"k": None}, key="k") == ("k", [])
        assert extract_records({"k": {"a": 1}}, key="k") == ("k", [])

    def test_explicit_key_with_tuple_value(self):
        assert extract_records({"k": ({"a": 1},)}, key="k") == ("k", [{"a": 1}])

    def test_mixed_list_is_not_a_record_set(self):
        key, _ = extract_records({"mixed": [{"a": 1}, "x", "y"], "rows": [{"a": 1}]})
        assert key == "rows"

    def test_missing_key_message_lists_available_keys(self):
        with pytest.raises(KeyError, match="사용 가능한 키"):
            extract_records({"rows": []}, key="nope")

    def test_returned_list_is_a_copy(self):
        resp = {"rows": [{"a": 1}]}
        _, records = extract_records(resp)
        records.append({"a": 2})
        assert len(resp["rows"]) == 1

    def test_explicit_key_with_string_value_has_no_records(self):
        assert extract_records({"k": "abc"}, key="k") == ("k", [])

    @pytest.mark.parametrize("value", [b"abc", bytearray(b"abc"), ""])
    def test_explicit_key_with_bytes_or_empty_string_has_no_records(self, value):
        assert extract_records({"k": value}, key="k") == ("k", [])


class TestToDataFrameEdges:
    def test_request_all_list_input(self):
        pytest.importorskip("pandas")
        df = to_dataframe(
            [{"cur_prc": "+1", "stk_cd": "005930"}, "junk", {"cur_prc": "-2", "stk_cd": "000660"}]
        )
        assert df["cur_prc"].tolist() == [1, -2]
        assert df["stk_cd"].tolist() == ["005930", "000660"]

    def test_missing_fields_become_nan(self):
        pd = pytest.importorskip("pandas")
        df = to_dataframe([{"a": "1"}, {"b": "2"}])
        assert list(df.columns) == ["a", "b"]
        assert pd.isna(df.loc[0, "b"]) and pd.isna(df.loc[1, "a"])

    def test_padded_value_in_numeric_column_becomes_number(self):
        # Before #178 this stayed "007": to_dataframe now reads padded values
        # under quantity field names as numbers (codes are protected by name).
        pytest.importorskip("pandas")
        df = to_dataframe({"rows": [{"qty": "007"}]})
        assert df["qty"].tolist() == [7]

    @pytest.mark.parametrize("response", [None, [], {"rows": []}])
    def test_empty_inputs(self, response):
        pytest.importorskip("pandas")
        assert to_dataframe(response).empty


class TestToOhlcvEdges:
    def test_twelve_digit_stamps_are_intraday(self):
        pd = pytest.importorskip("pandas")
        df = to_ohlcv([_bar("202603270901", field="cntr_tm")])
        assert df.index.name == "datetime"
        assert df.index[0] == pd.Timestamp("2026-03-27 09:01")

    def test_mixed_widths_raise(self):
        pytest.importorskip("pandas")
        with pytest.raises(ValueError, match="형식을 알 수 없습니다"):
            to_ohlcv([_bar("20260327"), _bar("202603270901")])

    def test_later_record_without_time_field_raises(self):
        pytest.importorskip("pandas")
        second = _bar("20260326")
        del second["dt"]
        with pytest.raises(ValueError):
            to_ohlcv([_bar("20260327"), second])

    def test_int_and_padded_stamps(self):
        pd = pytest.importorskip("pandas")
        df = to_ohlcv([_bar(20260327), _bar(" 20260326 ")])
        assert list(df.index) == [pd.Timestamp("2026-03-26"), pd.Timestamp("2026-03-27")]

    def test_duplicate_stamps_keep_input_order(self):
        pytest.importorskip("pandas")
        df = to_ohlcv([_bar("20260327", close="1"), _bar("20260327", close="2")])
        assert df["close"].tolist() == [1, 2]

    def test_unparseable_price_becomes_nan_and_float_is_kept(self):
        pd = pytest.importorskip("pandas")
        df = to_ohlcv([_bar("20260327", close="N/A"), _bar("20260326", close="70000.5")])
        assert df.loc[pd.Timestamp("2026-03-26"), "close"] == 70000.5
        assert pd.isna(df.loc[pd.Timestamp("2026-03-27"), "close"])

    def test_empty_list_keeps_extra_columns(self):
        pytest.importorskip("pandas")
        df = to_ohlcv([], keep=["trde_prica"])
        assert list(df.columns) == ["open", "high", "low", "close", "volume", "trde_prica"]
        assert df.index.name == "datetime"
        assert df.empty

    def test_fields_are_detected_from_the_first_record_only(self):
        pd = pytest.importorskip("pandas")
        second = _bar("20260326")
        second["cntr_pric"] = second.pop("cur_prc")  # alias only in a later row
        df = to_ohlcv([_bar("20260327"), second])
        assert pd.isna(df.loc[pd.Timestamp("2026-03-26"), "close"])

    def test_missing_explicit_key(self):
        pytest.importorskip("pandas")
        with pytest.raises(KeyError):
            to_ohlcv({"rows": [_bar("20260327")]}, key="nope")


class TestOhlcvRowsEdges:
    def test_twelve_digit_stamp_gets_zero_seconds(self):
        rows = ohlcv_rows([_bar("202603270901", field="cntr_tm")])
        assert rows[0]["datetime"] == "2026-03-27T09:01:00"
        assert "date" not in rows[0]

    def test_fourteen_digit_stamp_keeps_seconds(self):
        rows = ohlcv_rows([_bar("20260327090130", field="cntr_tm")])
        assert rows[0]["datetime"] == "2026-03-27T09:01:30"

    @pytest.mark.parametrize(
        "stamps", [["20260327", "202603270901"], ["2026032709"], ["2026-03-27"]]
    )
    def test_unknown_or_mixed_widths_raise(self, stamps):
        with pytest.raises(ValueError):
            ohlcv_rows([_bar(s) for s in stamps])

    def test_keep_is_signed_and_missing_is_none(self):
        rows = ohlcv_rows(
            [_bar("20260327", pred_pre="-100"), _bar("20260326")], keep=["pred_pre"]
        )
        assert [r["pred_pre"] for r in rows] == [None, -100]

    def test_duplicate_stamps_keep_input_order(self):
        rows = ohlcv_rows([_bar("20260327", close="1"), _bar("20260327", close="2")])
        assert [r["close"] for r in rows] == [1, 2]

    def test_list_input_with_junk_and_missing_price(self):
        second = _bar("20260326")
        del second["high_pric"]
        rows = ohlcv_rows([_bar("20260327"), None, second])
        assert [r["date"] for r in rows] == ["2026-03-26", "2026-03-27"]
        assert rows[0]["high"] is None

    @pytest.mark.parametrize("response", [None, [], {"x": []}, "text"])
    def test_empty_inputs(self, response):
        assert ohlcv_rows(response) == []

    def test_first_record_without_price_field_raises_key_error(self):
        first = _bar("20260327")
        del first["trde_qty"]
        with pytest.raises(KeyError, match="volume"):
            ohlcv_rows([first])
