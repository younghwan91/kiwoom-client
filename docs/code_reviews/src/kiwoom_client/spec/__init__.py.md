# `src/kiwoom_client/spec/__init__.py` — 코드 리뷰·데이터 흐름 명세

## 역할

TR(api_id)별 요청·응답 필드 카탈로그를 코드에서 찾게 하는 모듈이다. 데이터는 같은 패키지의 `catalog.json`(키움 공식 저장소의 명세 파일에서 `scripts/build_spec_catalog.py` 로 사실 정보만 뽑아 만든 것, 출처는 `SOURCE.md`)이고, 이 모듈은 그것을 불변 dataclass(`TRSpec`, `Field`)로 읽어 조회·검색·도움말·필드명 라벨링 함수를 제공한다(`src/kiwoom_client/spec/__init__.py:1-15`). 카탈로그는 공식 문서를 대신하지 않는다 — 필드 뜻이 애매하면 `https://openapi.kiwoom.com` 이 기준이다.

또 엔드포인트 모듈 메서드를 가짜 클라이언트로 한 번씩 불러 `(모듈, 메서드) → api_id` 색인을 만든다(`endpoint_index`).

호출자: 파사드 `describe`(`src/kiwoom_client/_registry.py:55-63`), 요청 검증(`src/kiwoom_client/spec/validation.py` 의 `check_params`), WebSocket `named=True`(`src/kiwoom_client/websocket.py:64-71` — `label`), CLI `endpoints`(`src/kiwoom_client/cli.py:232-238`), 데모(`demo/backend.py`, `demo/websocket.py`), MCP(`mcp/schema.py`, `mcp/resources.py`, `mcp/masking.py`, `mcp/order_preview.py`, `mcp/orders/fields.py`).

## 공개 인터페이스

| name | kind | signature | returns | raises |
|------|------|-----------|---------|--------|
| `Field` | frozen dataclass | `Field(id: str, name: str, type: str, required: bool, length: int \| None = None, desc: str = "", codes: Mapping[str, str] = {}, parent: str \| None = None)` | — | — |
| `TRSpec` | frozen dataclass | `TRSpec(api_id, name, menu: tuple[str, ...], method, url, transport, source, request: tuple[Field, ...], response: tuple[Field, ...], note="")` | — | — |
| `TRSpec.request_fields` | property | `-> tuple[Field, ...]` | 최상위 요청 필드(list 자식 제외) | — |
| `TRSpec.required_fields` | property | `-> tuple[str, ...]` | 필수 최상위 필드 id | — |
| `TRSpec.request_field` | method | `request_field(field_id: str) -> Field \| None` | 최상위 요청 필드 | — |
| `get` | function | `get(api_id: str) -> TRSpec` | TR 명세 | `KeyError` |
| `api_ids` | function | `api_ids() -> list[str]` | 정렬된 api_id 전부 | — |
| `search` | function | `search(query: str) -> list[TRSpec]` | api_id·이름·메뉴에 질의가 든 TR | — |
| `catalog_source` | function | `catalog_source() -> dict[str, Any]` | `repository`, `path`, `commit`, `portal` | — |
| `endpoint_index` | function (`lru_cache`) | `endpoint_index() -> Mapping[tuple[str, str], str]` | `(모듈, 메서드) → api_id`, 읽기 전용 | 모듈 메서드가 예외를 내면 그 예외 |
| `for_method` | function | `for_method(module_name: str, method_name: str) -> TRSpec` | | `KeyError` |
| `method_for` | function | `method_for(api_id: str) -> tuple[str, str] \| None` | | — |
| `resolve` | function | `resolve(target: Any) -> TRSpec` | | `KeyError` |
| `describe` | function | `describe(target: Any) -> str` | 사람이 읽을 도움말 | `KeyError` |
| `field_names` | function | `field_names(api_id: str) -> dict[str, str]` | 응답 필드 id → 한글명 | `KeyError` |
| `label` | function | `label(api_id: str, record: Mapping[str, Any]) -> dict[str, Any]` | 키를 한글명으로 바꾼 새 dict | `KeyError`(모르는 api_id) |

`__all__`(27-41행)에 위 13개 이름. 비공개: `_field`, `_tr`, `_raw_catalog`, `_specs`, `_Recorder`, `_module_classes`.

## 데이터 흐름

### 카탈로그 로드 (지연, 1회)

1. `_raw_catalog()`(123-127행, `lru_cache(maxsize=1)`): `importlib.resources.files(__name__).joinpath("catalog.json").read_text("utf-8")` → `json.loads`. 휠·zip 설치에서도 동작하는 리소스 API 를 쓴다.
2. `_specs()`(130-132행, `lru_cache`): `data["trs"]` 의 각 항목을 `_tr`(108-120행)로 `TRSpec` 으로, 필드는 `_field`(95-105행)로 `Field` 로 바꿔 `MappingProxyType`(읽기 전용)으로 감싼다. 누락 키는 기본값(`name=""`, `type="string"`, `required=False`, `method="POST"`, `transport="rest"`, `source="official"`).
3. 이후 `get`/`api_ids`/`search` 는 이 캐시를 읽는다.

부수효과: 패키지 리소스 파일 읽기(처음 한 번), 메모리 캐시. 네트워크·환경변수·로깅·시간 의존 없음.

### `endpoint_index()` (173-201행)

1. `_Recorder`(163-170행) — `request(resource_url, api_id, ...)` 를 받으면 `(url, api_id)` 만 기록하고 `None` 을 돌려주는 가짜 클라이언트.
2. `ModuleRegistry()` 를 직접 만들고 `_client` 에 레코더를 꽂은 뒤 `_init_modules()`(184-187행).
3. `MODULE_NAMES` 순서로 모듈을 꺼내(`condition_search` 는 WebSocket 이라 제외, 191-192행), `inspect.getmembers(module_obj, inspect.ismethod)` 로 바운드 메서드를 알파벳순으로 순회. `_` 로 시작하는 것은 제외.
4. 메서드를 **인자 없이** 호출하고(198행), 기록이 정확히 1건이면 색인에 넣는다. 0건이거나 2건 이상이면 조용히 제외.
5. `MappingProxyType` 으로 반환, `lru_cache` 로 프로세스당 한 번.

엔드포인트 메서드는 모두 `cont_yn="N", next_key="", **kwargs` 형태라(예: `src/kiwoom_client/domestic/stock_info.py`) 인자 없는 호출이 가능하다. 네트워크는 쓰지 않는다.

### `resolve(target)` (232-245행)

- 문자열에 `.` 이 있으면 `api.` 접두와 `()` 접미를 떼고 `module.method` 로 `for_method`.
- 점 없는 문자열은 `get(api_id)`.
- 그 밖(바운드 메서드)은 `__name__` 과 `__self__` 의 타입을 `_module_classes()`(204-212행, 모듈 클래스 → 이름, `lru_cache`)로 찾아 `for_method`. 동기·비동기 파사드의 모듈 인스턴스 타입이 같아 둘 다 된다.
- 해당 없으면 `KeyError`.

### `describe(target)` (248-274행)

`resolve` → `method_for` 로 호출 예(`api.module.method(필수필드="...")`) → `source != "official"` 이면 출처 표시 → 요청 필드(필수 `*`) → 응답 필드(list 자식은 `parent[].id`, list 필드는 `(list)` 표시, 비면 `(미확인)`).

### `field_names` / `label` (275-305행)

- `field_names(api_id)`: 응답 필드 중 이름 있는 것을 `id → name` 으로, 같은 id 는 처음 것. 실시간 타입(`"0B"`)이면 FID(`"10"`) → `"현재가"`.
- `label(api_id, record)`: 키를 한글명으로(모르면 원래 키). 한글명이 이미 쓰였으면 `"한글명(원래키)"` 로 남겨 값을 잃지 않는다.

## 의존 관계

- import: 표준 `json`, `collections.abc.Mapping`, `dataclasses`, `functools.lru_cache`, `importlib.resources`, `types.MappingProxyType`, `typing.Any`. 함수 안 지연 import: `inspect`(180행), `kiwoom_client._registry.MODULE_NAMES`/`ModuleRegistry`(182행, 207행).
- 이 모듈을 import 하는 모듈: `_registry.py`(지연), `cli.py`(지연), `websocket.py`(지연), `spec/validation.py`(지연), `demo/backend.py`, `demo/websocket.py`, `mcp/masking.py`, `mcp/order_preview.py`, `mcp/orders/fields.py`, `mcp/resources.py`, `mcp/schema.py`(Grep 확인). `spec/responses.py` 의 docstring 예제도 Grep 에 걸리지만 실제 import 는 아니다.
- 순환 회피: 최상위에서 `_registry` 를 import 하지 않는다(`_registry` → `domestic` → `base` 를 끌어오므로). `spec.validation` 은 `base` 를 import 하지만 `spec/__init__.py` 는 `validation` 을 import 하지 않는다.

## 함수·클래스별 상세

### `Field` (44-60행)

`desc`·`codes` 는 하위 호환용으로 남은 속성이고 카탈로그가 실지 않아 늘 빈 값이다(55-58행 docstring, `SOURCE.md`: 원문 설명과 코드값 목록은 저작권 문제로 2026-11 에 뺐다). `codes` 기본값은 `MappingProxyType({})`.

### `TRSpec` (63-92행)

`request` 에는 list 자식 필드(`parent` 있음)도 섞여 있어, 메서드 kwargs 가 되는 최상위 필드는 `request_fields` 로 거른다. `required_fields` 도 최상위만 본다.

### `get` / `api_ids` / `search` / `catalog_source` (135-160행)

- `get`: 원래 `KeyError` 를 한국어 메시지로 바꿔 다시 던지고 체인을 끊는다(`from None`).
- `search`: `strip().lower()` 후 부분 문자열. 빈 질의는 모든 TR 을 돌려준다.
- `catalog_source`: 얕은 사본.

### `_Recorder` (163-170행), `endpoint_index` (173-201행), `_module_classes` (204-212행), `for_method` (215-221행), `method_for` (224-229행), `resolve` (232-245행), `describe` (248-274행), `field_names` (275-285행), `label` (288-305행)

위 흐름 참고. `method_for` 는 색인을 선형 탐색해 첫 일치를 돌려준다 — 같은 api_id 를 부르는 메서드가 둘이면 `MODULE_NAMES` 순서·알파벳순으로 먼저 나온 것이다.

## 동시성·오류 처리

- `lru_cache` 함수는 스레드 안전하게 호출되지만, 첫 호출이 동시에 일어나면 계산이 두 번 될 수 있다(결과는 같음). `endpoint_index` 는 모듈별 레코더 하나를 공유하므로 **같은 호출 안에서**만 쓰이고, 반환 후에는 상태가 없다.
- 던지는 예외: `KeyError`(모르는 api_id·메서드·대상). `endpoint_index` 는 메서드 호출 중 예외를 잡지 않는다 — 새 엔드포인트 메서드가 필수 위치 인자를 가지면 `TypeError` 로 색인 전체(그리고 그것을 쓰는 `describe`·CLI `endpoints`·MCP 도구 생성)가 실패한다.
- 잡는 예외: `get` 의 `KeyError`(재포장), `for_method` 의 `KeyError`(재포장).

## 리뷰 소견

- [Low] `src/kiwoom_client/spec/__init__.py:194-200` — 메서드를 인자 없이 호출해 색인을 만드는 방식은 모든 엔드포인트 메서드가 "필수 인자 없음 + 요청 1회" 라는 관례에 기댄다. 관례를 깨는 메서드가 생기면 (a) 필수 인자가 있으면 `TypeError` 로 색인 전체가 실패하고, (b) 요청을 0회나 2회 하면 **조용히** 빠진다. (b)는 `tests/test_spec_catalog.py` 의 `test_every_rest_method_is_indexed` 가 잡는 것으로 보인다. (a)도 같은 테스트가 실패로 드러내므로 실제 위험은 낮다.
- [Low] `src/kiwoom_client/spec/__init__.py:274-275` — `describe` 함수 끝(274행)과 `def field_names`(275행) 사이에 빈 줄이 없다. PEP 8(E302, 최상위 정의 사이 빈 줄 둘) 위반이다. `pyproject.toml` 의 ruff `select` 에 `"E"` 가 있지만 이 코드가 CI 를 통과하고 있으므로, ruff 에서 빈 줄 규칙(E30x)은 활성화돼 있지 않은 것으로 보인다(ruff 에서 이 계열이 preview 규칙인 것으로 알고 있으나 이 리뷰에서 버전별로 확인하지는 않았다). 동작에는 영향이 없다.
- [Info] `src/kiwoom_client/spec/__init__.py:148-155` — `search("")` 는 모든 TR 을 돌려준다. CLI `endpoints` 는 빈 질의를 따로 처리하므로 문제없다.
- [Info] `src/kiwoom_client/spec/__init__.py:123-127` — `_raw_catalog()` 가 돌려주는 dict 는 `lru_cache` 된 가변 객체다. `catalog_source()` 는 얕은 사본이지만 `_raw_catalog()` 를 직접 쓰는 곳이 결과를 바꾸면 이후 호출 전체에 남는다. 비공개 함수라 패키지 안 사용만 조심하면 된다.
- [Info] `src/kiwoom_client/spec/__init__.py:288-305` — `label` 은 한글명 충돌 시 **뒤에 오는** 키에 `(id)` 를 붙인다. 입력 dict 의 순서에 따라 같은 FID 의 결과 키가 달라질 수 있다(예: `"현재가"` 대 `"현재가(10)"`). 콜백에서 키를 고정해 쓰는 코드는 이 점을 알아야 한다. docstring 에 적혀 있다.

## 관련 테스트

- `tests/test_spec_catalog.py` — 스키마, `get`·`required_fields`, 모르는 api_id, list 자식은 요청 필드 아님, `search`, `for_method`·`method_for`·`resolve` 형식들, 모든 REST 메서드 색인(`test_every_rest_method_is_indexed`), REST 메서드는 REST TR 을 가리킴, 카탈로그 URL 과 모듈 `RESOURCE_URL` 일치, 코드에 쓰인 api_id 가 모두 카탈로그에 있음, `describe` 텍스트·양쪽 파사드 무네트워크, 응답 필드, 실시간 FID, `label`(이름 변환·모르는 키 유지·충돌 시 둘 다 보존), 출처 `repo` 표시, 설명·코드값 파싱(`desc`·`codes`), 출처 라이선스(Apache-2.0)·LICENSE/NOTICE 동봉, 예제·공통 헤더 없음, 실시간·조건검색 TR 수록.
- `tests/test_build_spec_catalog.py` — 생성 스크립트.
- `tests/test_docs_request_fields.py`, `tests/test_reference_docs.py`, `tests/test_mcp_schema.py`, `tests/test_mcp_resources.py` — 카탈로그를 쓰는 문서·MCP 생성물.
- 공백: `catalog_source()` 를 직접 확인하는 테스트는 찾지 못했다.
