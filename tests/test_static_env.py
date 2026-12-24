"""Edge cases for kiwoom_client._env beyond test_env.py.

Every resolve_credentials() call passes ``environ=`` explicitly, so the real
process environment (which may hold live keys) is never read.
"""

from __future__ import annotations

import logging
from pathlib import Path

import pytest

from kiwoom_client._env import EnvCredentials, parse_bool, read_env_file, resolve_credentials

KEYS = {"KIWOOM_APP_KEY": "k", "KIWOOM_APP_SECRET": "s"}


def _env_file(tmp_path, text: str):
    path = tmp_path / ".env"
    path.write_text(text, encoding="utf-8")
    return path


class TestParseBoolEdges:
    @pytest.mark.parametrize("value", ["Yes", "YES", "On", "Y", "1\n", "\ttrue\t"])
    def test_true(self, value):
        assert parse_bool(value) is True

    @pytest.mark.parametrize("value", ["OFF", "No", "N", "0 ", "FALSE"])
    def test_false(self, value):
        assert parse_bool(value) is False

    @pytest.mark.parametrize(
        "value", [" ", "t", "f", "1.0", "-1", "00", "truee", "on off", "yes!", "참"]
    )
    def test_garbage_raises(self, value):
        with pytest.raises(ValueError):
            parse_bool(value)

    def test_error_names_the_variable_and_value(self):
        with pytest.raises(ValueError, match="MY_FLAG='maybe'"):
            parse_bool("maybe", name="MY_FLAG")

    @pytest.mark.parametrize("value", [True, 1, None])
    def test_non_str_is_rejected(self, value):
        with pytest.raises((AttributeError, TypeError)):
            parse_bool(value)


class TestReadEnvFileEdges:
    def test_duplicate_key_last_wins(self, tmp_path):
        assert read_env_file(_env_file(tmp_path, "A=1\nA=2\n")) == {"A": "2"}

    def test_value_may_contain_equals(self, tmp_path):
        assert read_env_file(_env_file(tmp_path, "URL=a=b=c\n")) == {"URL": "a=b=c"}

    def test_spaces_around_key_and_equals(self, tmp_path):
        assert read_env_file(_env_file(tmp_path, "   KEY   =   v   \n")) == {"KEY": "v"}

    def test_lines_without_key_are_skipped(self, tmp_path):
        assert read_env_file(_env_file(tmp_path, "=value\nexport\n   # c\n")) == {}

    def test_export_with_extra_spaces(self, tmp_path):
        assert read_env_file(_env_file(tmp_path, "export    KEY=v\n")) == {"KEY": "v"}

    def test_crlf_line_endings(self, tmp_path):
        path = tmp_path / ".env"
        path.write_bytes(b"A=1\r\nB='2'\r\n")
        assert read_env_file(path) == {"A": "1", "B": "2"}

    def test_mismatched_and_lone_quotes_are_kept(self, tmp_path):
        path = _env_file(tmp_path, "A='abc\"\nB=\"\nC=''\n")
        assert read_env_file(path) == {"A": "'abc\"", "B": '"', "C": ""}

    def test_hash_without_space_is_part_of_value(self, tmp_path):
        assert read_env_file(_env_file(tmp_path, "A=abc#def\n")) == {"A": "abc#def"}

    def test_empty_file(self, tmp_path):
        assert read_env_file(_env_file(tmp_path, "")) == {}

    def test_accepts_str_path(self, tmp_path):
        assert read_env_file(str(_env_file(tmp_path, "A=1\n"))) == {"A": "1"}

    def test_invalid_utf8_raises(self, tmp_path):
        path = tmp_path / ".env"
        path.write_bytes(b"A=\xff\xfe\n")
        with pytest.raises(UnicodeDecodeError):
            read_env_file(path)

    def test_directory_path_raises_os_error(self, tmp_path):
        with pytest.raises(OSError):
            read_env_file(tmp_path)

    def test_quoted_value_with_trailing_comment(self, tmp_path):
        path = _env_file(tmp_path, 'KIWOOM_IS_MOCK="true" # mock server\n')
        assert read_env_file(path) == {"KIWOOM_IS_MOCK": "true"}

    @pytest.mark.parametrize(
        ("line", "expected"),
        [
            ("A='v'   # note", "v"),
            ('A="a # b" # note', "a # b"),
            ('A="v"\t# tab before the comment', "v"),
            ('A="x" # a "quoted" comment', "x"),
            ('A="v"# no space: not a comment', '"v"# no space: not a comment'),
            ('A="a"b"', 'a"b'),  # first and last quote still match, as before
            ("A='a' 'b'", "a' 'b"),
        ],
    )
    def test_comment_after_closing_quote(self, tmp_path, line, expected):
        assert read_env_file(_env_file(tmp_path, line + "\n")) == {"A": expected}

    def test_quoted_comment_line_feeds_resolve_credentials(self, tmp_path):
        path = _env_file(tmp_path, 'KIWOOM_IS_MOCK="true" # mock server\n')
        assert resolve_credentials(path, environ=dict(KEYS)).is_mock is True


class TestResolveCredentialsEdges:
    def test_returns_named_tuple(self):
        creds = resolve_credentials(is_mock=True, environ=dict(KEYS))
        assert isinstance(creds, EnvCredentials)
        assert creds.token_cache is None

    def test_values_are_stripped(self):
        creds = resolve_credentials(
            environ={"KIWOOM_APP_KEY": "  k  ", "KIWOOM_APP_SECRET": "\ts\n",
                     "KIWOOM_IS_MOCK": " true "}
        )
        assert creds == ("k", "s", True, None)

    def test_is_mock_from_file_only(self, tmp_path):
        path = _env_file(tmp_path, "KIWOOM_IS_MOCK=yes\n")
        assert resolve_credentials(path, environ=dict(KEYS)).is_mock is True

    def test_blank_environ_is_mock_falls_back_to_file(self, tmp_path):
        path = _env_file(tmp_path, "KIWOOM_IS_MOCK=1\n")
        creds = resolve_credentials(path, environ={**KEYS, "KIWOOM_IS_MOCK": "   "})
        assert creds.is_mock is True

    def test_blank_everywhere_means_live_with_warning(self, tmp_path, caplog):
        path = _env_file(tmp_path, "KIWOOM_IS_MOCK=\n")
        with caplog.at_level(logging.WARNING, logger="kiwoom_client"):
            creds = resolve_credentials(path, environ={**KEYS, "KIWOOM_IS_MOCK": ""})
        assert creds.is_mock is False
        assert "KIWOOM_IS_MOCK" in caplog.text

    def test_explicit_is_mock_skips_invalid_env_value(self):
        creds = resolve_credentials(is_mock=True, environ={**KEYS, "KIWOOM_IS_MOCK": "garbage"})
        assert creds.is_mock is True

    def test_invalid_is_mock_error_names_variable(self):
        with pytest.raises(ValueError, match="KIWOOM_IS_MOCK"):
            resolve_credentials(environ={**KEYS, "KIWOOM_IS_MOCK": "mock"})

    def test_blank_token_cache_is_none_and_file_value_is_used(self, tmp_path):
        assert resolve_credentials(
            is_mock=True, environ={**KEYS, "KIWOOM_TOKEN_CACHE": "  "}
        ).token_cache is None
        path = _env_file(tmp_path, "KIWOOM_TOKEN_CACHE=/tmp/t.json\n")
        assert resolve_credentials(path, is_mock=True, environ=dict(KEYS)).token_cache == (
            "/tmp/t.json"
        )

    def test_missing_secret_only(self):
        with pytest.raises(ValueError) as info:
            resolve_credentials(is_mock=True, environ={"KIWOOM_APP_KEY": "k"})
        assert "KIWOOM_APP_SECRET" in str(info.value)
        assert "KIWOOM_APP_KEY" not in str(info.value)

    def test_blank_key_counts_as_missing(self):
        environ = {"KIWOOM_APP_KEY": " ", "KIWOOM_APP_SECRET": "s"}
        with pytest.raises(ValueError, match="KIWOOM_APP_KEY"):
            resolve_credentials(is_mock=True, environ=environ)

    def test_missing_env_file_raises_even_with_full_environ(self, tmp_path):
        with pytest.raises(FileNotFoundError):
            resolve_credentials(tmp_path / "nope.env", is_mock=True, environ=dict(KEYS))


@pytest.mark.parametrize(
    ("line", "expected"),
    [
        ("A= # note", {"A": ""}),
        ("A=\t# note", {"A": ""}),
        ("A=PSfake\t# note", {"A": "PSfake"}),
        ("A=#abc", {"A": "#abc"}),  # 앞에 공백이 없으면 값이다
        ("export\tA=v", {"A": "v"}),
        ("export   A=v", {"A": "v"}),
        ("exported=v", {"exported": "v"}),
    ],
)
def test_comments_and_export_with_any_whitespace(tmp_path, line, expected):
    assert read_env_file(_env_file(tmp_path, line + "\n")) == expected


def test_env_example_has_no_quotes():
    """``docker run --env-file`` 은 이 파서와 달리 따옴표를 값에 넣을 수 있다 — 따옴표 없이 둔다."""
    example = Path(__file__).resolve().parent.parent / ".env.example"
    lines = example.read_text(encoding="utf-8").splitlines()
    values = [line for line in lines if line and not line.startswith("#")]
    assert values and not [line for line in values if '"' in line or "'" in line]
