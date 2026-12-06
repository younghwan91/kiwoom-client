# `src/kiwoom_client/spec/validation.py` — 코드 리뷰·데이터 흐름 명세

## 역할

요청 바디를 TR 카탈로그와 대조해 "카탈로그에 없는 필드" 와 "빠진 필수 필드" 를 찾는다. 기본은 꺼져 있고, `KiwoomAPI(..., validate_params="warn")` 이면 경고만, `"error"`(또는 `True`)면 요청을 **보내기 전에** `KiwoomParamError` 를 낸다. 값의 타입·코드값은 보지 않는다 — 카탈로그가 코드값을 싣지 않고, 강제하면 유효한 값을 막을 수 있기 때문이다(`src/kiwoom_client/spec/validation.py:1-6`).

실주문 관점: `"error"` 모드는 오타 난 필드(`ord_qtyy`)나 빠진 필수 필드가 있는 주문 요청을 네트워크에 내보내지 않는다. 주문 금액·수량의 타당성은 보지 않으므로 주문 가드가 아니다.

호출자: 파사드 생성자(`src/kiwoom_client/__init__.py:61`, `src/kiwoom_client/__init__.py:127-130` 의 `_with_validation`), 예외 재수출(`src/kiwoom_client/errors.py:43`). MCP 쪽은 `spec` 을 직접 쓰고 이 모듈은 쓰지 않는다(Grep 기준).

## 공개 인터페이스

| name | kind | signature | returns | raises |
|------|------|-----------|---------|--------|
| `ValidateMode` | type alias | `Literal["warn", "error"]` | — | — |
| `KiwoomParamError` | class (`KiwoomError`, `ValueError`) | `KiwoomParamError(api_id: str, problems: list[ParamProblem])` | — | — |
| `KiwoomParamError.api_id`/`.problems` | attributes | `str`, `list[ParamProblem]` | — | — |
| `KiwoomParamWarning` | class (`UserWarning`) | — | — | — |
| `ParamProblem` | frozen dataclass | `ParamProblem(kind: Literal["unknown", "missing"], field: str, hint: str = "")` | — | — |
| `ParamProblem.__str__` | method | `-> str` | 한국어 설명 | — |
| `check_params` | function | `check_params(api_id: str, body: Mapping[str, Any] \| None) -> list[ParamProblem]` | 문제 목록(없으면 `[]`) | 없음 |
| `resolve_mode` | function | `resolve_mode(validate_params: bool \| str) -> ValidateMode \| None` | 모드 또는 None | `ValueError` |
| `ValidatingClient` | class (`Generic[ResponseT]`) | `ValidatingClient(inner: ClientProtocol[ResponseT], mode: ValidateMode)` | — | — |
| `ValidatingClient.request` | method | `request(resource_url, api_id, body=None, cont_yn="N", next_key="", extra_headers=None) -> ResponseT` | 감싼 클라이언트의 반환값 | `KiwoomParamError`(error 모드), `KiwoomParamWarning` 경고(warn 모드), 감싼 클라이언트의 예외 |
| `ValidatingClient.__getattr__` | method | `__getattr__(name) -> Any` | 감싼 클라이언트 속성 | `AttributeError` |

`__all__`(21-28행): `KiwoomParamError`, `KiwoomParamWarning`, `ParamProblem`, `ValidatingClient`, `check_params`, `resolve_mode`.

## 데이터 흐름

### 생성 시

1. 파사드가 `resolve_mode(validate_params)`(93-101행)를 부른다: `False`/`None` → `None`(검증 없음), `True`/`"error"` → `"error"`, `"warn"` → `"warn"`, 그 밖 → `ValueError`(오타 `"Error"`, `1` 등도 거절).
2. 모드가 있으면 `ValidatingClient(base_client, mode)` 로 감싸 엔드포인트 모듈의 `_client` 로 쓴다.

### 요청마다 — `ValidatingClient.request` (115-130행)

1. `check_params(api_id, body)`(65-90행):
   - `spec.get(api_id)` — 카탈로그에 없는 api_id 면 검사하지 않고 `[]`(73-76행).
   - 최상위 요청 필드를 `{id: Field}` 로(78행).
   - TR 출처가 `official` 일 때만 "모르는 필드" 를 찾는다. 바디 키마다 카탈로그에 없으면 `difflib.get_close_matches(key, known, n=1, cutoff=0.6)` 로 가장 비슷한 이름을 힌트(`"혹시 'ord_qty'?"`)로 붙인다(80-86행). 출처가 `repo`(필드 목록이 불완전할 수 있음)면 이 검사를 건너뛴다.
   - 필수 필드가 바디에 없으면 `missing` 문제(87-89행), 힌트는 그 필드의 한글명.
2. 문제가 있으면:
   - `"error"`: `KiwoomParamError(api_id, problems)` — 네트워크 호출 없음(126-127행).
   - `"warn"`: `warnings.warn("{api_id}: 문제1; 문제2", KiwoomParamWarning, stacklevel=3)`(128-129행). `stacklevel=3` 은 `ValidatingClient.request` ← 엔드포인트 메서드 ← 사용자 코드 순서라 경고 위치가 사용자 호출 줄을 가리킨다.
3. 감싼 클라이언트의 `request` 를 같은 인자로 부른다(130행).

비동기 파사드에서도 `ValidatingClient.request` 는 동기 함수다. 검증은 엔드포인트 메서드를 **호출하는 순간** 일어나고, 반환값은 감싼 `AsyncBaseClient.request` 의 코루틴이다. 그래서 `"error"` 모드에서는 `await` 전에 예외가 난다(`await api.x.y(...)` 문장에서는 차이가 없다).

### `__getattr__` (132-133행)

`ValidatingClient` 에 없는 속성(`request_all`, `base_url`, `token_provider`, `close` 등)은 감싼 클라이언트로 넘긴다. **`request_all` 은 감싼 클라이언트의 것이 불려 검증을 거치지 않는다.**

### 부수효과

경고 발생(`warnings` 모듈, 기본 필터는 같은 위치 1회 표시). 카탈로그 첫 로드(패키지 리소스). 네트워크·파일·환경변수·로깅·시간 없음.

## 의존 관계

- import(패키지): `_errors.KiwoomError`(16행), `base.ClientProtocol`/`ResponseT`(17행), 지연 `kiwoom_client.spec`(71행). 표준 `difflib`, `warnings`, `dataclasses`, `typing`.
- 이 모듈을 import 하는 모듈: `src/kiwoom_client/__init__.py:61`, `src/kiwoom_client/errors.py:43`(Grep 확인).

## 함수·클래스별 상세

### `KiwoomParamError` (31-42행)

- `KiwoomError` 와 `ValueError` 를 둘 다 상속한다 — 기존 `except ValueError` 코드도 잡는다. CLI 는 `ValueError` 를 잡으므로 깔끔한 오류로 나온다.
- 메시지: `"{api_id} 요청 필드 문제 N개:\n  - ...\n  - ..."`.
- `__reduce__`(40-42행): 기본 pickle 은 `cls(*args)`(포맷된 문자열 하나)로 복원하려다 실패하므로 `(api_id, problems)` 로 재생성하고 `__dict__` 를 복원한다. `ParamProblem` 은 frozen dataclass 라 pickle 된다.

### `KiwoomParamWarning` (45-46행)

`UserWarning` 하위. `KiwoomError` 계층이 아니다(경고라서).

### `ParamProblem` (49-62행)

`__str__`: `missing` → `"필수 필드 'x' 가 없다"`, `unknown` → `"카탈로그에 없는 필드 'x'"`, 힌트가 있으면 `" (힌트)"`.

### `check_params` (65-90행), `resolve_mode` (93-101행), `ValidatingClient` (104-133행)

위 흐름 참고. `check_params` 는 `body` 가 None 이면 `{}` 로 본다. 바디 값이 `None` 이어도 키가 있으면 "있음" 으로 친다.

## 동시성·오류 처리

상태는 `_inner`, `_mode` 뿐이고 요청마다 순수 계산이라 스레드·태스크 안전하다. 던지는 예외: `KiwoomParamError`, `ValueError`(`resolve_mode`). 잡는 예외: `spec.get` 의 `KeyError`(카탈로그에 없으면 검사 생략).

`__getattr__` 는 `_inner` 가 아직 없을 때(예: `copy.copy`/pickle 복원 중 `__init__` 을 거치지 않을 때) `self._inner` 접근이 다시 `__getattr__` 를 불러 무한 재귀(`RecursionError`)가 날 수 있는 일반적인 패턴이다. 패키지 안에서 `ValidatingClient` 를 복사·pickle 하는 곳은 없다.

## 리뷰 소견

- [Low] `src/kiwoom_client/spec/validation.py:132-133` — `request_all` 등 `request` 외 메서드는 `__getattr__` 로 감싼 클라이언트에 그대로 넘어가 검증을 건너뛴다. 엔드포인트 모듈은 `request` 만 쓰고(`ClientProtocol`), 파사드의 `stock_list` 는 처음부터 `_base_client` 를 쓰므로 패키지 안 경로에는 영향이 없다. 사용자가 `api._client.request_all(...)` 을 부르면 `validate_params="error"` 인데도 검증 없이 나간다. 비공개 속성 경유라 Low.
- [Low] `src/kiwoom_client/spec/validation.py:132-133` — `__getattr__` 가 `self._inner` 를 무조건 참조해, `__init__` 없이 만들어진 인스턴스(`copy.copy`, pickle 복원)에서 무한 재귀가 난다. `if name == "_inner": raise AttributeError(name)` 한 줄로 막는 것이 관례다. 현재 패키지는 복사하지 않아 잠재 위험이다.
- [Info] `src/kiwoom_client/spec/validation.py:80-86` — `repo` 출처 TR 은 모르는 필드를 보지 않는다(필드 목록이 불완전할 수 있다는 이유, docstring 68-69행). 그 TR 의 오타 필드는 `"error"` 모드에서도 통과한다. 의도된 완화다.
- [Info] `src/kiwoom_client/spec/validation.py:5` — 값의 타입·코드값을 보지 않는다는 것이 모듈 원칙이다. `trde_tp="99"` 같은 잘못된 코드나 0 수량 주문은 막지 않는다.

## 관련 테스트

- `tests/test_validate_params.py` — `check_params` 정상·모르는 필드(힌트)·누락, 카탈로그 밖 api_id 와 `repo` 출처의 모르는 필드는 무시, `resolve_mode`(오타 거절 포함), 기본값은 그대로 전송, `"error"` 는 보내기 전 오류, `"warn"` 은 경고 후 전송, 유효 요청 통과, 비동기 `"error"`·유효 요청.
- `tests/test_error_pickle.py` — `KiwoomParamError` 가 `api_id`·`problems` 를 보존하며 pickle 왕복(`test_param_error_keeps_fields`).
- `tests/test_docs_request_fields.py` — 문서 예제의 요청 필드가 `check_params` 를 통과하는지.
- 공백: `ValidatingClient` 를 직접 겨냥한 테스트(위임되는 `request_all` 이 검증을 건너뛰는지, `stacklevel` 이 사용자 줄을 가리키는지)는 찾지 못했다.
