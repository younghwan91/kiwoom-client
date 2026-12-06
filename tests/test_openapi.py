"""``docs/openapi.json`` (scripts/gen_openapi.py) — OpenAPI 3.1 로 유효하고 카탈로그와 맞는지.

내용이 코드와 같은지(신선도)는 ``tests/test_generated_docs.py`` 가 본다(``gen_docs.TARGETS``).
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest
from openapi_spec_validator import validate

from kiwoom_client import spec

ROOT = Path(__file__).resolve().parent.parent
OPENAPI = ROOT / "docs" / "openapi.json"


@pytest.fixture(scope="module")
def doc() -> dict:
    return json.loads(OPENAPI.read_text(encoding="utf-8"))


def _ops(doc: dict) -> list[tuple[str, dict]]:
    return [(path, item["post"]) for path, item in doc["paths"].items()]


def test_valid_openapi_31(doc):
    assert doc["openapi"].startswith("3.1.")
    validate(doc)


def test_every_rest_tr_once_and_no_websocket(doc):
    rest = {a for a in spec.api_ids() if spec.get(a).transport == "rest"}
    ids = [op["x-kiwoom-api-id"] for _, op in _ops(doc)]
    assert len(ids) == len(set(ids))
    assert set(ids) == rest
    assert all(set(item) == {"post"} for item in doc["paths"].values())


def test_path_fragment_matches_real_path_and_api_id_header(doc):
    for path, op in _ops(doc):
        tr = spec.get(op["x-kiwoom-api-id"])
        assert path == f"{tr.url}#{tr.api_id}"
        assert op["x-real-path"] == tr.url
        assert op["operationId"] == tr.api_id
        header = next(p for p in op["parameters"] if p.get("name") == "api-id")
        assert header["in"] == "header" and header["required"] is True
        assert header["schema"]["const"] == tr.api_id


def test_request_schema_follows_catalog(doc):
    for _, op in _ops(doc):
        tr = spec.get(op["x-kiwoom-api-id"])
        schema = op["requestBody"]["content"]["application/json;charset=UTF-8"]["schema"]
        assert set(schema["properties"]) == {f.id for f in tr.request_fields}
        assert schema.get("required", []) == [f.id for f in tr.request_fields if f.required]


def test_servers_auth_and_attribution(doc):
    assert [s["url"] for s in doc["servers"]] == [
        "https://api.kiwoom.com",
        "https://mockapi.kiwoom.com",
    ]
    assert doc["components"]["securitySchemes"]["bearerAuth"]["scheme"] == "bearer"
    token = doc["paths"]["/oauth2/token#au10001"]["post"]
    assert token["security"] == []
    assert doc["info"]["license"]["identifier"] == "Apache-2.0"
    source = doc["info"]["x-kiwoom-spec-source"]
    assert source["commit"] == spec.catalog_source()["commit"]
    assert source["license"] == "Apache-2.0"


def test_live_order_trs_are_flagged(doc):
    ops = {op["x-kiwoom-api-id"]: op for _, op in _ops(doc)}
    for api_id in ("kt10000", "kt10001", "ust20000", "ust31302"):
        assert "⚠️" in ops[api_id]["description"], api_id
    assert "⚠️" not in ops["ka10001"]["description"]


def test_not_in_wheel_package():
    """1 MB 넘는 생성물이라 패키지(src/)가 아니라 문서 사이트에만 싣는다."""
    assert not list((ROOT / "src").rglob("openapi.json"))
