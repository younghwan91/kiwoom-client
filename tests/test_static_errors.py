"""Edge cases for kiwoom_client._errors (parse_error_code / error_hint /
describe_server) and KiwoomAuthError construction, beyond test_errors and
test_error_hints. Pure functions: no HTTP at all.
"""

from __future__ import annotations

import pytest

from kiwoom_client._errors import describe_server, error_hint, parse_error_code
from kiwoom_client.auth import KiwoomAuthError

PROD = "https://api.kiwoom.com"
MOCK = "https://mockapi.kiwoom.com"


class TestParseErrorCodeMalformed:
    @pytest.mark.parametrize(
        ("message", "expected"),
        [
            ("[8005:a][1902:b]", 8005),  # first code wins
            ("[\t8005\t: tabs]", 8005),
            ("no close bracket [1700:", 1700),  # only "[dddd:" is required
            ("[0000:zero]", 0),
            ("[800:three digits]", None),
            ("[80051:five digits]", None),
            ("8005: no bracket", None),
            ("[8005] no colon", None),
            ("[abcd:letters]", None),
            ("", None),
            ("\n\n", None),
        ],
    )
    def test_messages(self, message, expected):
        assert parse_error_code(message) == expected

    @pytest.mark.parametrize("message", [b"[8005:bytes]", 8005, ["[8005:x]"], {"m": "[8005:x]"}])
    def test_non_str_is_none(self, message):
        assert parse_error_code(message) is None

    def test_zero_code_is_int_zero_not_none(self):
        assert parse_error_code("[0000:x]") == 0
        assert parse_error_code("[0000:x]") is not None


class TestDescribeServer:
    def test_mock_url_is_not_mistaken_for_live(self):
        # "mockapi.kiwoom.com" contains "api.kiwoom.com"; the mock check must win.
        text = describe_server(MOCK + "/api/dostk/stkinfo")
        assert "모의투자" in text
        assert "실전투자" not in text

    def test_live_url_with_port_and_path(self):
        assert "실전투자" in describe_server("https://api.kiwoom.com:443/oauth2/token")

    def test_empty_string_is_none(self):
        assert describe_server("") is None


class TestErrorHintEdges:
    def test_mismatch_on_unknown_server_names_it(self):
        hint = error_hint(8031, base_url="https://proxy.local")
        assert "https://proxy.local" in hint
        assert "키 종류에 맞는 서버를 쓰세요" in hint

    def test_bad_key_without_server_has_no_location(self):
        hint = error_hint(8001)
        assert "앱키" in hint
        assert "지금" not in hint

    def test_bad_key_names_the_mock_server(self):
        assert "모의투자 서버" in error_hint(8002, base_url=MOCK)

    @pytest.mark.parametrize(
        ("code", "needle"),
        [(8003, "토큰"), (8103, "토큰"), (1701, "rate_limit"), (1702, "rate_limit"),
         (1901, "_NX"), (1903, "_NX")],
    )
    def test_codes_not_in_the_existing_table(self, code, needle):
        assert needle in error_hint(code)

    def test_error_code_beats_return_code(self):
        # 8030 is a server mismatch even when the payload says return_code 3.
        hint = error_hint(8030, 3, PROD)
        assert "is_mock=True" in hint
        assert "토큰이 거부됐습니다" not in hint

    def test_unknown_error_code_falls_back_to_return_code(self):
        assert "rate_limit" in error_hint(1999, 5)
        assert "토큰" in error_hint(1999, 3)

    @pytest.mark.parametrize("return_code", ["5", "3", None, 0])
    def test_non_int_or_zero_return_code_without_error_code(self, return_code):
        assert error_hint(None, return_code) is None

    def test_zero_error_code_has_no_hint(self):
        assert error_hint(0) is None


class TestKiwoomAuthErrorConstruction:
    def test_non_str_first_arg_has_no_error_code(self):
        exc = KiwoomAuthError(8005)
        assert exc.error_code is None
        assert exc.args == (8005,)

    def test_hint_without_args_is_kept_but_not_formatted(self):
        exc = KiwoomAuthError(hint="do x")
        assert exc.hint == "do x"
        assert exc.args == ()
        assert str(exc) == ""

    def test_hint_only_touches_first_arg(self):
        exc = KiwoomAuthError("[8030:x]", "second", hint="h")
        assert exc.args == ("[8030:x]\n  힌트: h", "second")
        assert exc.error_code == 8030

    def test_empty_hint_is_not_appended(self):
        exc = KiwoomAuthError("msg", hint="")
        assert str(exc) == "msg"
