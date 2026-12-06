"""Tests for response parsing helpers."""

from __future__ import annotations

import re

import pytest

from kiwoom_client.parsing import extract_records, normalize, to_dataframe, to_number


class TestToNumber:
    @pytest.mark.parametrize(
        "raw,expected",
        [
            ("+70000", 70000),
            ("-1500", -1500),
            ("70000", 70000),
            ("+1.23", 1.23),
            ("-1.23", -1.23),
            ("1,234,567", 1234567),
            ("-1,234", -1234),
            ("  +500  ", 500),
        ],
    )
    def test_parses_signed_numbers(self, raw, expected):
        assert to_number(raw) == expected

    @pytest.mark.parametrize("raw", ["", "   ", None])
    def test_blank_becomes_none(self, raw):
        assert to_number(raw) is None

    @pytest.mark.parametrize(
        "raw",
        [
            "005930",  # 종목코드 — 앞자리 0 이 의미를 가진다
            "0B",
            "삼성전자",
            "N",
            "+",
            "-",
            "1.2.3",
        ],
    )
    def test_leaves_non_numeric_and_coded_strings_alone(self, raw):
        assert to_number(raw) == raw

    def test_zero_itself_is_numeric(self):
        assert to_number("0") == 0
        assert to_number("0.5") == 0.5
        assert to_number("-0.5") == -0.5

    def test_non_strings_pass_through(self):
        assert to_number(42) == 42
        assert to_number(1.5) == 1.5
        assert to_number(True) is True

    def test_int_vs_float_types(self):
        assert isinstance(to_number("+70000"), int)
        assert isinstance(to_number("+1.0"), float)


class TestExtractRecords:
    def test_finds_the_list_payload(self):
        resp = {
            "return_code": 0,
            "return_msg": "OK",
            "stk_infr": [{"a": 1}, {"a": 2}],
        }
        key, records = extract_records(resp)
        assert key == "stk_infr"
        assert len(records) == 2

    def test_prefers_the_longest_list_of_dicts(self):
        resp = {
            "return_code": 0,
            "short": [{"a": 1}],
            "long": [{"a": 1}, {"a": 2}, {"a": 3}],
        }
        key, _ = extract_records(resp)
        assert key == "long"

    def test_explicit_key_wins(self):
        resp = {"short": [{"a": 1}], "long": [{"a": 1}, {"a": 2}]}
        key, records = extract_records(resp, key="short")
        assert key == "short"
        assert len(records) == 1

    def test_missing_explicit_key_raises(self):
        with pytest.raises(KeyError):
            extract_records({"a": [{"x": 1}]}, key="nope")

    def test_ignores_lists_of_scalars(self):
        resp = {"codes": ["005930", "000660"], "rows": [{"a": 1}]}
        key, _ = extract_records(resp)
        assert key == "rows"

    def test_a_bare_list_is_its_own_payload(self):
        records = [{"a": 1}, {"a": 2}]
        key, out = extract_records(records)
        assert key is None
        assert out == records

    def test_request_all_output_of_dicts(self):
        """request_all() 이 페이지 dict 를 그대로 쌓아준 경우도 받는다."""
        pages = [{"return_code": 0, "a": 1}, {"return_code": 0, "a": 2}]
        key, out = extract_records(pages)
        assert key is None
        assert len(out) == 2

    def test_no_records_returns_empty(self):
        key, out = extract_records({"return_code": 0, "return_msg": "OK"})
        assert key is None
        assert out == []


class TestNormalize:
    def test_converts_nested_values(self):
        resp = {
            "return_code": 0,
            "rows": [
                {"stk_cd": "005930", "cur_prc": "+70000", "flu_rt": "-1.23"},
            ],
        }
        out = normalize(resp)
        assert out["rows"][0]["cur_prc"] == 70000
        assert out["rows"][0]["flu_rt"] == -1.23
        assert out["rows"][0]["stk_cd"] == "005930", "종목코드는 문자열 유지"

    def test_does_not_mutate_input(self):
        resp = {"rows": [{"cur_prc": "+70000"}]}
        normalize(resp)
        assert resp["rows"][0]["cur_prc"] == "+70000"

    def test_handles_scalars_and_lists(self):
        assert normalize("+100") == 100
        assert normalize(["+1", "-2"]) == [1, -2]

    def test_exclude_keys_are_left_alone(self):
        out = normalize({"qty": "+10", "raw": "+10"}, exclude={"raw"})
        assert out["qty"] == 10
        assert out["raw"] == "+10"

    def test_date_and_code_keys_stay_strings(self):
        """앞자리 0 이 없어 숫자로 보이는 날짜/코드도 키 이름으로 지켜낸다."""
        resp = {
            "base_dt": "20260815",
            "dt": "20260815",
            "stk_cd": "123456",
            "acnt_no": "12345678",
            "trde_qty": "20260815",  # 같은 값이어도 수량 컬럼이면 숫자
        }
        out = normalize(resp)
        assert out["base_dt"] == "20260815"
        assert out["dt"] == "20260815"
        assert out["stk_cd"] == "123456"
        assert out["acnt_no"] == "12345678"
        assert out["trde_qty"] == 20260815


# kt00018 계좌평가잔고내역 모양: 금액·수량은 0 으로 채워 오고,
# 코드·날짜·구분은 그대로 온다.
KT00018 = {
    "return_code": 0,
    "return_msg": "조회가 완료되었습니다",
    "tot_pur_amt": "000000013000000",
    "tot_evlt_amt": "000000014800000",
    "tot_evlt_pl": "000000001800000",
    "tot_prft_rt": "+13.85",
    "acnt_evlt_remn_indv_tot": [
        {
            "stk_cd": "A005930", "stk_nm": "삼성전자", "rmnd_qty": "000000000100",
            "trde_able_qty": "000000000100", "cur_prc": "000000070000",
            "pur_pric": "000000060000", "evlt_amt": "000000007000000",
            "evltv_prft": "000000001000000", "prft_rt": "+16.67",
            "crd_tp": "00", "crd_loan_dt": "00000000",
        },
        {
            "stk_cd": "000660", "stk_nm": "SK하이닉스", "rmnd_qty": "000000000040",
            "trde_able_qty": "000000000000", "cur_prc": "000000195000",
            "pur_pric": "000000175000", "evlt_amt": "000000007800000",
            "evltv_prft": "-00000001200", "prft_rt": "+11.43",
            "crd_tp": "03", "crd_loan_dt": "20261201",
        },
    ],
}


class TestPaddedAmounts:
    """#178 — 0 으로 채운 금액은 normalize·to_dataframe 에서 숫자가 된다."""

    @pytest.mark.parametrize("raw", ["000000070000", "-00000001200", "007", "005930"])
    def test_to_number_default_is_unchanged(self, raw):
        assert to_number(raw) == raw

    @pytest.mark.parametrize(
        "raw,expected",
        [
            ("000000070000", 70000),
            ("-00000001200", -1200),
            ("+000000001200", 1200),
            ("000,070,000", 70000),
            ("0000.50", 0.5),
            ("00", 0),
            ("70000", 70000),
        ],
    )
    def test_to_number_padded(self, raw, expected):
        out = to_number(raw, padded=True)
        assert out == expected
        assert type(out) is type(expected)

    @pytest.mark.parametrize("raw", ["", "A005930", "삼성전자", "1.2.3"])
    def test_to_number_padded_leaves_non_numbers(self, raw):
        assert to_number(raw, padded=True) == (None if raw == "" else raw)

    def test_padded_must_be_keyword(self):
        with pytest.raises(TypeError):
            to_number("007", True)

    def test_normalize_kt00018(self):
        out = normalize(KT00018)
        assert out["tot_evlt_amt"] == 14800000
        assert out["tot_prft_rt"] == 13.85
        first, second = out["acnt_evlt_remn_indv_tot"]
        assert first["cur_prc"] == 70000
        assert first["rmnd_qty"] == 100
        assert second["trde_able_qty"] == 0
        assert second["evltv_prft"] == -1200
        assert second["stk_cd"] == "000660", "종목코드는 문자열 유지"
        assert first["crd_loan_dt"] == "00000000", "날짜는 문자열 유지"
        assert [first["crd_tp"], second["crd_tp"]] == ["00", "03"], "구분 코드는 문자열 유지"

    def test_to_dataframe_kt00018_amount_columns_are_numeric(self):
        pd = pytest.importorskip("pandas")
        df = to_dataframe(KT00018, key="acnt_evlt_remn_indv_tot")
        for column in ("rmnd_qty", "trde_able_qty", "cur_prc", "pur_pric", "evlt_amt",
                       "evltv_prft", "prft_rt"):
            assert pd.api.types.is_numeric_dtype(df[column]), column
        assert df["evlt_amt"].sum() == 14800000
        assert df["evltv_prft"].tolist() == [1000000, -1200]
        assert df["stk_cd"].tolist() == ["A005930", "000660"]
        assert df["crd_loan_dt"].tolist() == ["00000000", "20261201"]
        assert df["crd_tp"].tolist() == ["00", "03"]

    def test_order_numbers_stay_strings(self):
        rows = [{"ord_no": "0000123", "orig_ord_no": "0000000", "acnt_no": "0001234567",
                 "ord_qty": "000000000010", "ord_uv": "000000070000", "trde_tp": "00"}]
        (out,) = normalize(rows)
        assert out["ord_no"] == "0000123"
        assert out["orig_ord_no"] == "0000000"
        assert out["acnt_no"] == "0001234567"
        assert out["trde_tp"] == "00"
        assert out["ord_qty"] == 10
        assert out["ord_uv"] == 70000

    def test_websocket_frame_codes_and_times_stay_strings(self):
        frame = {
            "trnm": "REAL",
            "data": [{
                "type": "00", "name": "주문체결", "item": "005930",
                "values": {"9203": "0000123", "904": "0000000", "9001": "A005930",
                           "908": "090102", "20": "090102", "900": "000000010",
                           "910": "000070000"},
            }],
        }
        (entry,) = normalize(frame)["data"]
        assert entry["type"] == "00"
        assert entry["item"] == "005930"
        values = entry["values"]
        assert values["9203"] == "0000123"
        assert values["904"] == "0000000"
        assert values["908"] == "090102"
        assert values["20"] == "090102"
        assert values["900"] == 10
        assert values["910"] == 70000

    def test_unpadded_code_values_convert_as_before(self):
        out = normalize({"trde_tp": "3", "type": "10", "9203": "12345", "item": "5"})
        assert out == {"trde_tp": 3, "type": 10, "9203": 12345, "item": 5}

    def test_bare_values_keep_to_number_default(self):
        assert normalize("007") == "007"
        assert normalize(["007", "+1"]) == ["007", 1]

    def test_exclude_still_wins(self):
        assert normalize({"amt": "0007"}, exclude=["amt"]) == {"amt": "0007"}


# 카탈로그에서 이름이 코드·번호·구분·분류·유형·시간·시각·일자인 응답 필드는
# 접미사 규칙(is_textual_key)으로 못 잡으면 0 채움 예외(_is_code_key)가 지켜야 한다.
# 새 TR 때문에 깨지면 parsing._CODE_NAMES 에 더한다.
_CODE_LIKE_NAME = re.compile(
    r"(코드|번호)\d*$|구분$|분류$|유형$|시간\d*$|시각$|일자n?$|(대출|만기|상장)일$"
)


def test_catalog_code_like_fields_are_protected():
    from kiwoom_client import spec
    from kiwoom_client.parsing import _is_code_key, is_textual_key

    missing = set()
    for api_id in spec.api_ids():
        for field in spec.get(api_id).response:
            name = field.name.replace(" ", "")
            if not _CODE_LIKE_NAME.search(name):
                continue
            if not (is_textual_key(field.id) or _is_code_key(field.id)):
                missing.add(f"{field.id} ({field.name})")
    assert not missing, sorted(missing)


class TestToDataFrame:
    def test_builds_dataframe_with_numeric_columns(self):
        pd = pytest.importorskip("pandas")
        resp = {
            "return_code": 0,
            "rows": [
                {"stk_cd": "005930", "cur_prc": "+70000", "flu_rt": "-1.23"},
                {"stk_cd": "000660", "cur_prc": "+180000", "flu_rt": "+2.50"},
            ],
        }
        df = to_dataframe(resp)
        assert list(df.columns) == ["stk_cd", "cur_prc", "flu_rt"]
        assert len(df) == 2
        assert df["cur_prc"].tolist() == [70000, 180000]
        assert pd.api.types.is_numeric_dtype(df["flu_rt"])
        assert df["stk_cd"].tolist() == ["005930", "000660"]

    def test_numeric_false_keeps_raw_strings(self):
        pytest.importorskip("pandas")
        resp = {"rows": [{"cur_prc": "+70000"}]}
        df = to_dataframe(resp, numeric=False)
        assert df["cur_prc"].tolist() == ["+70000"]

    def test_explicit_key(self):
        pytest.importorskip("pandas")
        resp = {"a": [{"x": "1"}], "b": [{"y": "2"}, {"y": "3"}]}
        df = to_dataframe(resp, key="a")
        assert list(df.columns) == ["x"]

    def test_empty_response_gives_empty_frame(self):
        pytest.importorskip("pandas")
        df = to_dataframe({"return_code": 0, "return_msg": "OK"})
        assert df.empty

    def test_helpful_error_without_pandas(self, monkeypatch):
        """pandas 미설치 환경을 sys.modules 로 재현 (import pandas 가 ImportError)."""
        import sys

        monkeypatch.setitem(sys.modules, "pandas", None)
        with pytest.raises(ImportError) as exc:
            to_dataframe({"rows": [{"a": 1}]})
        assert "pandas" in str(exc.value)
        assert "kiwoom-client[pandas]" in str(exc.value)
