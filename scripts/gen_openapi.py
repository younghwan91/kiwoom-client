"""TR 카탈로그로 OpenAPI 3.1 문서(``docs/openapi.json``)를 만든다.

``scripts/gen_docs.py`` 가 :func:`render` 를 자기 ``TARGETS`` 에 넣으므로 따로 돌릴 일은 없다
(``python scripts/gen_docs.py`` 가 쓰고, ``--check``·``tests/test_generated_docs.py`` 가 본다).
데이터는 ``kiwoom_client.spec`` 의 카탈로그(출처·라이선스: ``src/kiwoom_client/spec/SOURCE.md``) —
키움 서버에는 요청하지 않는다.

경로 설계: 키움은 한 URL(예 ``/api/dostk/stkinfo``)에 TR 수십 개를 두고 ``api-id`` 헤더로 가른다.
OpenAPI 의 ``paths`` 는 (경로, 메서드)마다 operation 하나라 그대로 적으면 부딪힌다. 그래서
경로 키를 ``/api/dostk/stkinfo#ka10001`` 처럼 **URL 조각(fragment)** 으로 나눈다.

- 조각은 HTTP 요청에 실리지 않는다(RFC 3986 §3.5) — Swagger UI·Postman·Insomnia·curl 이 이 경로로
  보내도 서버에는 진짜 경로만 간다.
- 진짜 경로는 ``x-real-path``, TR 코드는 ``x-kiwoom-api-id`` 와 ``operationId`` 에 따로 적고,
  ``api-id`` 헤더 파라미터는 그 TR 값 하나(``const``·``default``)라 가져온 도구가 채워 둔다.

WebSocket TR(실시간·조건검색)은 OpenAPI 로 적을 수 없어 뺀다.
"""

from __future__ import annotations

import json
import sys
from collections import defaultdict
from collections.abc import Iterable, Mapping
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from kiwoom_client import spec  # noqa: E402

OPENAPI_PATH = "docs/openapi.json"
REPO_URL = "https://github.com/younghwan91/kiwoom-client"
SITE_URL = "https://younghwan91.github.io/kiwoom-client/"
OFFICIAL_GUIDE = "https://openapi.kiwoom.com/guide/apiguide"
#: 키움 공식 Postman 컬렉션 (Apache-2.0, 공식 저장소).
POSTMAN_COLLECTION = (
    "https://github.com/Kiwoom-Securities/Kiwoom-REST-API/blob/main/postman/"
    "kiwoom-openapi.postman_collection.json"
)
SOURCE_DOC = f"{REPO_URL}/blob/main/src/kiwoom_client/spec/SOURCE.md"

#: 카탈로그 메뉴 첫 칸 → Redoc 의 태그 묶음(``x-tagGroups``) 순서.
GROUP_ORDER = ("OAuth 인증", "국내주식", "미국주식")
#: 토큰 발급·폐기 — 인증 헤더 없이 부른다.
NO_AUTH = frozenset({"au10001", "au10002"})

LIVE_WARNING = (
    "⚠️ **실주문·실환전** — 실서버(`api.kiwoom.com`)로 보내면 실계좌에서 그대로 체결됩니다. "
    "Places a real order (or currency exchange) on the live server."
)
REVOKE_WARNING = (
    "⚠️ 토큰을 폐기하면 같은 앱키의 토큰을 쓰는 다른 프로세스도 세션을 잃습니다. "
    "Revoking the token also logs out other processes that share the app key."
)
US_NOTE = (
    "미국주식은 kiwoom-client 에서 실서버 미검증입니다 (US stocks: not yet verified against "
    "the live server)."
)

INFO_DESCRIPTION = f"""\
키움증권 REST API 의 TR(api_id) **{{count}}개**
(국내주식 {{domestic}}·미국주식 {{us}}·OAuth {{oauth}})를 kiwoom-client 의 TR 카탈로그에서 생성한
**비공식** OpenAPI 3.1 문서입니다. 키움증권과 무관합니다.
An **unofficial** OpenAPI 3.1 description of the Kiwoom Securities REST API, generated from
the kiwoom-client TR catalog. Not affiliated with Kiwoom Securities.

**경로 읽는 법 / Paths** — 키움은 한 URL 에 여러 TR 을 두고 `api-id` 헤더로 구분합니다.
그래서 경로를 `/api/dostk/stkinfo#ka10001` 처럼 URL 조각(`#api_id`)으로 나눴습니다.
조각은 요청에 실리지 않으므로 실제로는 `x-real-path` 경로로 가고,
`api-id` 헤더 값은 TR 마다 정해져 있습니다.
Kiwoom serves many TRs on one URL and tells them apart by the `api-id` header,
so each path carries the TR as a URL fragment (`#ka10001`).
Fragments are never sent; the request goes to `x-real-path`.

**공통 헤더 / Common headers** — `authorization: Bearer <token>`(au10001 로 발급).
연속조회는 응답 헤더의 `cont-yn`·`next-key` 를 다음 요청 헤더에 그대로 넣습니다.
본문 값은 숫자도 전부 문자열입니다.

**서버 / Servers** — `api.kiwoom.com` 은 **실서버**(실계좌)입니다.
모의투자 키는 `mockapi.kiwoom.com` 에서만 인증됩니다. 실주문 TR 에는 ⚠️ 를 달았습니다.

**출처 / Source** — 필드 이름·설명은 키움증권 공식 명세
([Kiwoom-Securities/Kiwoom-REST-API]({{repository}}) `{{path}}`, 커밋 `{{commit_short}}`,
Apache License 2.0, © Kiwoom Securities Co., Ltd.)를 kiwoom-client 가 변환한 것입니다.
변환 규칙과 NOTICE: [SOURCE.md]({SOURCE_DOC}).
필드 설명의 기준은 [키움 REST API 가이드]({OFFICIAL_GUIDE})입니다.
"키움증권"·"Kiwoom" 은 키움증권 주식회사의 상표입니다.

**Postman** — 키움 공식 Postman 컬렉션:
[kiwoom-openapi.postman_collection.json]({POSTMAN_COLLECTION}).
이 문서도 Postman·Insomnia 에서 *Import → OpenAPI* 로 가져올 수 있습니다.

파이썬에서는 `x-kiwoom-client-method` 의 메서드로 부릅니다 — [kiwoom-client 문서]({SITE_URL}).
"""


def _description(f: spec.Field) -> str:
    return f"{f.name}\n\n{f.desc}" if f.desc and f.desc != f.name else f.name


def _schema(f: spec.Field, children: Mapping[str | None, list[spec.Field]], depth: int) -> Any:
    out: dict[str, Any] = {"description": _description(f)}
    kids = children.get(f.id, []) if depth < 4 else []
    if f.type == "list":
        out["type"] = "array"
        out["items"] = _object(kids, children, depth + 1, required=False)
    elif f.type == "object":
        out.update(_object(kids, children, depth + 1, required=False))
        if not kids:
            out["additionalProperties"] = {"type": "string"}
    else:
        out["type"] = "string"
    if f.length is not None:
        # 키움 명세의 길이(바이트 기준일 수 있다). maxLength 로 강제하지 않는다.
        out["x-kiwoom-length"] = f.length
    return out


def _object(
    fields: Iterable[spec.Field],
    children: Mapping[str | None, list[spec.Field]],
    depth: int,
    *,
    required: bool,
) -> dict[str, Any]:
    props: dict[str, Any] = {}
    req: list[str] = []
    for f in fields:
        if f.id in props:  # 같은 수준의 중복 id — 첫 것만 (카탈로그 원문이 겹친 경우)
            continue
        props[f.id] = _schema(f, children, depth)
        if required and f.required:
            req.append(f.id)
    out: dict[str, Any] = {"type": "object", "properties": props}
    if req:
        out["required"] = req
    return out


def _children(fields: Iterable[spec.Field]) -> dict[str | None, list[spec.Field]]:
    out: dict[str | None, list[spec.Field]] = defaultdict(list)
    for f in fields:
        out[f.parent].append(f)
    return out


def _tag(tr: spec.TRSpec) -> str:
    if tr.menu[0] == "OAuth 인증" or len(tr.menu) < 2:
        return tr.menu[0]
    return f"{tr.menu[0]} / {tr.menu[1]}"


def _operation(
    tr: spec.TRSpec, methods: Mapping[str, tuple[str, str]], live: frozenset[str]
) -> dict[str, Any]:
    call, name_en = methods.get(tr.api_id, ("", ""))
    lines = [f"**{tr.name}**" + (f" ({name_en})" if name_en else "")]
    if tr.api_id in live:
        lines.append(LIVE_WARNING)
    if tr.api_id == "au10002":
        lines.append(REVOKE_WARNING)
    if tr.menu[0] == "미국주식":
        lines.append(US_NOTE)
    if call:
        lines.append(f"kiwoom-client: `{call}(...)`")
    if tr.note:
        lines.append(tr.note)

    req = _children(tr.request)
    body = _object(req.get(None, []), req, 1, required=True)
    resp = _children(tr.response)
    result = _object(resp.get(None, []), resp, 1, required=False)
    result["properties"] = {
        "return_code": {"$ref": "#/components/schemas/ReturnCode"},
        "return_msg": {"$ref": "#/components/schemas/ReturnMsg"},
        **result["properties"],
    }

    params: list[dict[str, Any]] = [
        {
            "name": "api-id",
            "in": "header",
            "required": True,
            "description": f"TR 코드 — 이 operation 은 `{tr.api_id}` 고정",
            "schema": {"type": "string", "const": tr.api_id, "default": tr.api_id},
            "example": tr.api_id,
        }
    ]
    if tr.api_id not in NO_AUTH:
        params += [
            {"$ref": "#/components/parameters/ContYn"},
            {"$ref": "#/components/parameters/NextKey"},
        ]

    op: dict[str, Any] = {
        "operationId": tr.api_id,
        "summary": f"{tr.api_id} {tr.name}",
        "description": "\n\n".join(lines),
        "tags": [_tag(tr)],
        "parameters": params,
        "requestBody": {
            "required": True,
            "content": {"application/json;charset=UTF-8": {"schema": body}},
        },
        "responses": {
            "200": {
                "description": "응답 본문의 `return_code` 가 0 이면 성공, 아니면 키움 오류",
                "headers": {
                    "api-id": {"$ref": "#/components/headers/ApiId"},
                    "cont-yn": {"$ref": "#/components/headers/ContYn"},
                    "next-key": {"$ref": "#/components/headers/NextKey"},
                },
                "content": {"application/json;charset=UTF-8": {"schema": result}},
            }
        },
        "x-kiwoom-api-id": tr.api_id,
        "x-real-path": tr.url,
    }
    if tr.api_id in NO_AUTH:
        op["security"] = []
    if call:
        op["x-kiwoom-client-method"] = call
    if tr.source != "official":
        op["x-kiwoom-spec-source"] = tr.source
    return op


def build(methods: Mapping[str, tuple[str, str]], live: Iterable[str]) -> dict[str, Any]:
    """OpenAPI 문서(dict).

    Args:
        methods: api_id → (``"api.<모듈>.<메서드>"``, 영어 이름).
            감싼 메서드가 없는 TR 은 빠져도 된다.
        live: 실주문·실환전 TR 의 api_id — 설명에 ⚠️ 를 단다.
    """
    live_ids = frozenset(live)
    trs = [spec.get(a) for a in spec.api_ids()]
    rest = [tr for tr in trs if tr.transport == "rest"]
    unknown = {tr.menu[0] for tr in rest} - set(GROUP_ORDER)
    if unknown:
        raise ValueError(f"GROUP_ORDER 에 없는 메뉴: {sorted(unknown)}")
    rest.sort(key=lambda tr: (GROUP_ORDER.index(tr.menu[0]), _tag(tr), tr.api_id))

    paths: dict[str, Any] = {}
    tags: dict[str, str] = {}
    for tr in rest:
        paths[f"{tr.url}#{tr.api_id}"] = {"post": _operation(tr, methods, live_ids)}
        tags.setdefault(_tag(tr), tr.menu[0])

    src = spec.catalog_source()
    by_group = {g: sum(1 for tr in rest if tr.menu[0] == g) for g in GROUP_ORDER}
    description = INFO_DESCRIPTION.format(
        count=len(rest),
        domestic=by_group["국내주식"],
        us=by_group["미국주식"],
        oauth=by_group["OAuth 인증"],
        repository=src["repository"],
        path=src["path"],
        commit_short=src["commit"][:7],
    )
    return {
        "openapi": "3.1.0",
        "info": {
            "title": "Kiwoom Securities REST API (unofficial, kiwoom-client)",
            "summary": "키움증권 REST API TR 명세 — kiwoom-client 카탈로그로 만든 비공식 문서",
            "description": description,
            "version": f"spec-{src['commit'][:7]}",
            "license": {"name": "Apache-2.0", "identifier": "Apache-2.0"},
            "x-kiwoom-spec-source": {
                **src,
                "notice": f"{REPO_URL}/blob/main/src/kiwoom_client/spec/NOTICE",
                "generator": f"{REPO_URL}/blob/main/scripts/gen_openapi.py (MIT)",
            },
            "x-postman-collection": POSTMAN_COLLECTION,
        },
        "externalDocs": {"description": "kiwoom-client 문서", "url": SITE_URL},
        "servers": [
            {"url": "https://api.kiwoom.com", "description": "실서버 (live — real account)"},
            {"url": "https://mockapi.kiwoom.com", "description": "모의투자 (paper trading)"},
        ],
        "security": [{"bearerAuth": []}],
        "tags": [{"name": t, "description": f"{t} TR"} for t in tags],
        "x-tagGroups": [
            {"name": g, "tags": [t for t, grp in tags.items() if grp == g]} for g in GROUP_ORDER
        ],
        "paths": paths,
        "components": {
            "securitySchemes": {
                "bearerAuth": {
                    "type": "http",
                    "scheme": "bearer",
                    "description": "au10001(`/oauth2/token`)로 받은 접근토큰",
                }
            },
            "parameters": {
                "ContYn": {
                    "name": "cont-yn",
                    "in": "header",
                    "required": False,
                    "description": "연속조회 여부 — 직전 응답 헤더의 `cont-yn` 이 `Y` 면 `Y`",
                    "schema": {"type": "string", "enum": ["N", "Y"]},
                },
                "NextKey": {
                    "name": "next-key",
                    "in": "header",
                    "required": False,
                    "description": "연속조회 키 — 직전 응답 헤더의 `next-key` 그대로",
                    "schema": {"type": "string"},
                },
            },
            "headers": {
                "ApiId": {"description": "요청한 TR 코드", "schema": {"type": "string"}},
                "ContYn": {
                    "description": "다음 데이터가 있으면 `Y`",
                    "schema": {"type": "string", "enum": ["N", "Y"]},
                },
                "NextKey": {
                    "description": "다음 요청의 `next-key` 헤더에 넣을 값",
                    "schema": {"type": "string"},
                },
            },
            "schemas": {
                "ReturnCode": {
                    "type": "integer",
                    "description": "0 이면 성공. 아니면 키움 오류 (오류코드 표: "
                    f"{SITE_URL}error-codes/)",
                },
                "ReturnMsg": {"type": "string", "description": "처리 메시지"},
            },
        },
    }


def _compact(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"))


def render(methods: Mapping[str, tuple[str, str]], live: Iterable[str]) -> str:
    """``docs/openapi.json`` 내용 — 카탈로그처럼 최상위 키와 경로(TR)마다 한 줄, 한글은 그대로.

    들여쓰기를 다 하면 1.7 MB 라, TR 단위로 diff 가 읽히는 만큼만 줄을 나눈다(약 1.2 MB).
    """
    doc = build(methods, live)
    parts = []
    for key, value in doc.items():
        if key == "paths":
            rows = ",\n".join(f"{_compact(k)}:{_compact(v)}" for k, v in value.items())
            parts.append(f'"paths":{{\n{rows}\n}}')
        else:
            parts.append(f"{_compact(key)}:{_compact(value)}")
    return "{\n" + ",\n".join(parts) + "\n}\n"
