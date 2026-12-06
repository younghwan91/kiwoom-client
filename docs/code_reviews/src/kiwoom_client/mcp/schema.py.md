# `src/kiwoom_client/mcp/schema.py` — 코드 리뷰·데이터 흐름 명세

## 역할

REST TR 도구의 입력 스키마와 설명을 TR 카탈로그(`kiwoom_client.spec`)에서 만든다. 스키마 형태는 `{"cont_yn", "next_key", "params": {...}}` 이고 `params` 안에 카탈로그의 요청 필드를 `properties`/`required` 로 싣는다(`additionalProperties: true` — 조회 도구는 카탈로그에 없는 필드도 그대로 넘긴다). 도구 호출 인자를 요청 바디로 펼치는 `split_arguments` 도 여기에 있으며, 이는 주문 게이트가 검사할 바디를 만드는 함수이기도 하다.

## 공개 인터페이스

| name | kind | signature | returns | raises |
|---|---|---|---|---|
| `RESERVED_ARGUMENTS` | 상수 | `frozenset({"cont_yn", "next_key", "params"})` | — | — |
| `field_description` | 함수 | `(field: spec.Field) -> str` | `"한글명 (필수). 필드 설명"` — 필수·설명은 있을 때만(이름 없으면 id) | — |
| `params_schema` | 함수 | `(tr: spec.TRSpec) -> dict[str, Any]` | `params` JSON Schema | — |
| `generic_rest_input_schema` | 함수 | `() -> dict[str, Any]` | 카탈로그에 없는 메서드용 스키마 | — |
| `rest_input_schema` | 함수 | `(module_name: str, method_name: str) -> dict[str, Any]` | 도구 입력 스키마 | — |
| `split_arguments` | 함수 | `(arguments: dict[str, Any]) -> tuple[dict[str, Any], str, str]` | `(body, cont_yn, next_key)` | `ValueError`(`params` 가 객체 아님) |
| `response_summary` | 함수 | `(tr: spec.TRSpec) -> list[str]` | 응답 핵심 필드 줄 | — |
| `rest_tool_description` | 함수 | `(module_name: str, method_name: str, docstring: str) -> str` | 도구 설명 | — |

비공개: `_PAGING`, `_field_schema`, `_RESPONSE_PREVIEW`(=6), `_preview`.

## 데이터 흐름

### 스키마·설명 생성 (서버 기동 시)

1. `tools.discover_rest_tools` 가 메서드마다 `rest_tool_description(module, method, docstring)` 을 부른다(`src/kiwoom_client/mcp/tools.py:67-69`).
   - `spec.for_method` 로 TR 을 찾고, 없으면 docstring 전체를 돌린다(`src/kiwoom_client/mcp/schema.py:125-128`).
   - 있으면 `[docstring 첫 줄, "api_id · 이름 · METHOD url", 응답 요약..., (목록 응답이면) 연속조회 안내, (출처가 official 이 아니면) 출처 메모]` 를 줄바꿈으로 잇는다(`schema.py:130-136`).
2. `server._input_schema` 가 `rest_input_schema(module, method)` 를 부른다(`src/kiwoom_client/mcp/server.py:362`).
   - TR 이 없으면 `generic_rest_input_schema()`.
   - 있으면 `{type: object, properties: {cont_yn, next_key, params: params_schema(tr)}}`, `params` 에 필수 필드가 있으면 최상위 `required: ["params"]`(`schema.py:67-80`).
   - `params_schema` 는 예약 이름(`cont_yn`/`next_key`/`params`)과 겹치는 필드를 빼고, 모든 필드를 `{"type": "string", "description": ...}` 로, 필수 필드를 `required` 로 싣는다(`schema.py:41-53`).
3. 서버는 이 스키마에 조회 도구면 `max_rows`, 주문 도구면 `confirm_token` 을 더하고 `params` 를 `additionalProperties: false` 로 닫는다(`src/kiwoom_client/mcp/orders/gate.py:32-53`).

### 호출 인자 → 요청 바디 (매 호출)

`split_arguments` (`schema.py:83-94`):

1. `nested = arguments.get("params") or {}` — dict 가 아니면 `ValueError`.
2. `flat` = 최상위 인자 중 예약 이름이 아닌 것 전부.
3. `body = {**flat, **nested}` — 같은 키는 `params` 쪽이 이긴다.
4. `cont_yn`(기본 `"N"`), `next_key`(기본 `""`) 를 그대로 돌린다(타입 검사 없음).

주문 경로에서의 위치: raw TR 주문 도구 호출 시 서버는 `body_of=lambda clean: split_arguments(clean)[0]` 로 게이트에 바디를 넘기고(`src/kiwoom_client/mcp/server.py:200`), 실제 전송도 `dispatch_tool` 안에서 같은 함수를 다시 불러 만든다(`src/kiwoom_client/mcp/server.py:333`). 두 번 모두 같은 `clean` 인자에서 계산되므로 게이트가 검사한 바디와 전송되는 바디가 같다. 평평한(flat) 필드도 바디에 들어가므로 게이트의 "카탈로그 외 필드 거부" 검사는 flat 필드까지 본다.

부수 효과: 없음.

## 의존 관계

- import: `kiwoom_client.spec`.
- 이 모듈을 import 하는 곳: `src/kiwoom_client/mcp/server.py:45`(`rest_input_schema`, `split_arguments`), `src/kiwoom_client/mcp/tools.py:16`(`rest_tool_description`). 테스트: `tests/test_mcp_schema.py`.

## 함수·클래스별 상세

### `_PAGING` (`schema.py:23-26`)
`cont_yn`(기본 N), `next_key`(기본 "") 스키마. 도구 182개에 반복되므로 설명을 짧게 유지한다(주석).

### `field_description` / `_field_schema` (`schema.py:29-38`)
모든 요청 필드를 문자열 타입으로 둔다. 코드값은 `enum` 으로 강제하지 않는다(모듈 docstring).

### `params_schema` (`schema.py:41-53`)
`additionalProperties: True`. 필수 필드가 없으면 `required` 키를 넣지 않는다.

### `generic_rest_input_schema` (`schema.py:56-64`)
예전 형태 — `params` 는 자유 객체.

### `rest_input_schema` (`schema.py:67-80`)
위 흐름 참고.

### `split_arguments` (`schema.py:83-94`)
위 흐름 참고. `params` 가 `[]`, `""`, `0` 처럼 거짓 값이면 `or {}` 때문에 오류 없이 빈 객체로 취급된다.

### `_preview` / `response_summary` (`schema.py:102-119`)
최상위 비목록 필드와 목록 필드별 자식 필드를 최대 6개씩 `id(한글명)` 으로 보여 주고 나머지는 "외 N개".

### `rest_tool_description` (`schema.py:122-136`)
요청 필드는 입력 스키마에 있으므로 설명에는 응답만 싣는다.

## 동시성·오류 처리

순수 함수. 오류는 `split_arguments` 의 `ValueError` 하나이며, 서버가 `is_error` 결과로 돌린다.

## 리뷰 소견

1. [Low] `src/kiwoom_client/mcp/schema.py:92` — 예약 이름이 아닌 최상위 인자는 모두 요청 바디로 들어간다. 조회 도구에서 에이전트가 오타 인자나 다른 도구의 인자(예: `confirm_token`)를 최상위에 넣으면 그대로 키움 요청 필드로 전송된다. 주문 도구는 게이트가 토큰을 먼저 빼고(`src/kiwoom_client/mcp/orders/gate.py:72-83`) 카탈로그 외 필드를 거부하므로 영향이 없고, 조회 도구는 키움이 모르는 필드를 무시하거나 오류를 낼 뿐이다. 서버가 `max_rows` 를 미리 빼는 것(`src/kiwoom_client/mcp/server.py:191`)도 이 동작 때문이다.
2. [Info] `src/kiwoom_client/mcp/schema.py:133` — 연속조회 안내가 "응답 cont_yn=Y" 라고 쓰지만, 응답 dict 의 실제 키는 헤더를 접어 넣은 `cont-yn`/`next-key` 다(`src/kiwoom_client/base.py:399-402`). `kiwoom://guide` 는 하이픈 표기를 쓴다(`src/kiwoom_client/mcp/resources.py:62`).
3. [Info] `src/kiwoom_client/mcp/schema.py:89` — `params` 에 `[]` 같은 거짓 값이 오면 오류 없이 무시된다. 객체가 아닌 참 값(`"x"`, `[1]`)만 거부한다.
4. [Info] `src/kiwoom_client/mcp/schema.py:128` — 카탈로그에 없는 메서드는 docstring 전체를 설명으로 쓰고, 있는 메서드는 첫 줄만 쓴다. 의도된 폴백이며 `tests/test_mcp_schema.py` `test_unknown_method_keeps_docstring` 이 고정한다.

## 관련 테스트

- `tests/test_mcp_schema.py` — 카탈로그 필드·필수, 페이징 인자 최상위 유지, 모든 REST 도구의 카탈로그 스키마, 알 수 없는 메서드 폴백, `split_arguments`(우선순위·비객체 거부), `tools/list` 의 스키마, flat 필드 전달, 설명의 TR 이름·응답, 스칼라 응답에 페이징 안내 없음, 모든 설명에 api_id, 주문 경고가 설명 끝에 유지, 저장소 출처 표기, docstring 유지.
- `tests/test_mcp_order_fields.py` — 게이트가 `split_arguments` 바디의 카탈로그 외 필드를 거부.
- 공백: `params` 가 거짓 비객체 값(`[]`)일 때의 동작은 테스트되지 않는다.
