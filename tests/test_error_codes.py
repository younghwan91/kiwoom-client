"""키움 공식 오류코드 표 (``spec/error_codes.json``) 와 예외·힌트의 연결.

명세를 새 커밋으로 올려 표에 코드가 생기면, 그 코드에 전용 예외 클래스나 힌트가 없을 때
``test_every_official_code_is_handled`` 가 실패한다 — ``kiwoom_client/_errors.py`` 의
``_CODE_HINTS`` 나 ``kiwoom_client/base.py`` 의 ``_ERROR_CODE_CLASSES`` 에 더하면 된다.
"""

from __future__ import annotations

import importlib.util
import json
import pickle
import sys
from importlib import resources
from pathlib import Path

import pytest

from kiwoom_client import spec
from kiwoom_client._errors import error_hint
from kiwoom_client.base import _ERROR_CODE_CLASSES, BaseClient, KiwoomAPIError, api_error_class
from kiwoom_client.errors import KiwoomServerMismatchError, KiwoomTokenError

ROOT = Path(__file__).resolve().parent.parent


@pytest.fixture(scope="module")
def build():
    module_spec = importlib.util.spec_from_file_location(
        "build_spec_catalog", ROOT / "scripts" / "build_spec_catalog.py"
    )
    assert module_spec is not None and module_spec.loader is not None
    module = importlib.util.module_from_spec(module_spec)
    sys.modules["build_spec_catalog"] = module
    module_spec.loader.exec_module(module)
    return module


def _raw() -> str:
    return resources.files("kiwoom_client.spec").joinpath("error_codes.json").read_text("utf-8")


class TestTable:
    def test_official_table_is_complete(self):
        codes = [e.code for e in spec.error_codes()]
        assert len(codes) == 37  # 9234fda 명세의 error_codes 행 수
        assert codes == sorted(codes)
        assert all(1000 <= c <= 9999 for c in codes)
        assert all(e.message for e in spec.error_codes())

    def test_same_source_as_the_catalog(self):
        assert json.loads(_raw())["source"] == spec.catalog_source()

    def test_file_is_in_generated_form(self, build):
        """손으로 고친 흔적이 없다 — 생성기의 출력 형식과 바이트 단위로 같다."""
        assert build.render_error_codes(json.loads(_raw())) == _raw()

    def test_lookup(self):
        assert spec.error_code(8005).message == "Token이 유효하지 않습니다"
        assert spec.error_code("8005") == spec.error_code(8005)
        with pytest.raises(KeyError):
            spec.error_code(9999)
        with pytest.raises(KeyError):
            spec.error_code("abc")

    def test_exception_and_hint_properties(self):
        assert spec.error_code(8030).exception is KiwoomServerMismatchError
        assert spec.error_code(8005).exception is KiwoomTokenError
        assert spec.error_code(1999).exception is KiwoomAPIError
        assert "is_mock" in spec.error_code(8030).hint


class TestCoverage:
    @pytest.mark.parametrize("entry", spec.error_codes(), ids=lambda e: str(e.code))
    def test_every_official_code_is_handled(self, entry):
        assert entry.exception is not KiwoomAPIError or error_hint(entry.code) is not None, (
            f"{entry.code} ({entry.message}) 에 전용 예외도 힌트도 없습니다 — "
            "_errors._CODE_HINTS 나 base._ERROR_CODE_CLASSES 에 더하세요"
        )

    def test_mapped_codes_exist_in_the_official_table(self):
        """클래스 매핑의 오타·없는 코드를 잡는다."""
        official = {e.code for e in spec.error_codes()}
        assert set(_ERROR_CODE_CLASSES) <= official


class TestAttachedToErrors:
    def test_official_message_from_request(self, httpx_mock):
        msg = "투자구분이 다릅니다[8031:투자구분(실전/모의)이 달라서 Token를 사용할수가 없습니다]"
        httpx_mock.add_response(
            url="https://mockapi.kiwoom.com/api/dostk/stkinfo",
            json={"return_code": 3, "return_msg": msg},
        )
        with BaseClient("k", "s", base_url="https://mockapi.kiwoom.com", rate_limit=None) as c:
            c.access_token = "t"
            with pytest.raises(KiwoomAPIError) as info:
                c.request("/api/dostk/stkinfo", "ka10001")
        exc = info.value
        assert type(exc) is KiwoomServerMismatchError  # 예외 클래스는 그대로
        assert exc.message == msg
        assert exc.official_message == spec.error_code(8031).message
        assert exc.hint is not None

    @pytest.mark.parametrize("message", ["x", "주문가능금액 부족", "[9999:없는 코드]"])
    def test_no_official_message_without_a_known_code(self, message):
        assert KiwoomAPIError(1, message).official_message is None

    def test_pickle_keeps_official_message(self):
        exc = KiwoomAPIError(1, "[1999:예기치 못한 에러가 발생했습니다]")
        assert pickle.loads(pickle.dumps(exc)).official_message == exc.official_message
        assert api_error_class(1, exc.message) is KiwoomAPIError


class TestBuild:
    def test_convert_error_codes(self, build):
        rows = [
            {"No.": "2", "오류코드": "8005", "오류메시지": " Token이 유효하지 않습니다 "},
            {"No.": "1", "오류코드": "1501", "오류메시지": "API ID가 없습니다"},
        ]
        assert build.convert_error_codes({"error_codes": rows}) == [
            {"code": 1501, "message": "API ID가 없습니다"},
            {"code": 8005, "message": "Token이 유효하지 않습니다"},
        ]

    @pytest.mark.parametrize(
        "rows",
        [
            [],
            [{"오류코드": "85", "오류메시지": "x"}],
            [{"오류코드": "8005", "오류메시지": "a"}, {"오류코드": "8005", "오류메시지": "b"}],
        ],
    )
    def test_convert_error_codes_rejects_bad_tables(self, build, rows):
        with pytest.raises(SystemExit):
            build.convert_error_codes({"error_codes": rows})
