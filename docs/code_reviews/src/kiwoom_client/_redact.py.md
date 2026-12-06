# `src/kiwoom_client/_redact.py` — 코드 리뷰·데이터 흐름 명세

## 역할

`repr`·로그·traceback 에 들어갈 수 있는 값을 가린다. 앱 시크릿과 접근 토큰은 일부도 보여 주지 않고, 앱키는 충분히 길 때만 끝 4글자를 보여 준다(두 키를 구분하는 정도). 서버 URL 을 `mock`/`live`/`demo`/`custom` 라벨로 바꾸는 함수도 둔다(`src/kiwoom_client/_redact.py:1-6`).

호출자: `KiwoomAuth`/`AsyncKiwoomAuth` 의 `__repr__`(`src/kiwoom_client/auth.py:127-134`), `BaseClient`/`AsyncBaseClient` 의 `__repr__`(`src/kiwoom_client/base.py:193-200`), `KiwoomAPI`/`AsyncKiwoomAPI` 의 `__repr__`(`src/kiwoom_client/__init__.py:276-283`, `src/kiwoom_client/__init__.py:499-506`).

## 공개 인터페이스

| name | kind | signature | returns | raises |
|------|------|-----------|---------|--------|
| `mask_secret` | function | `mask_secret(value: str \| None, visible: int = 4) -> str` | `"None"`, `"''"`, `"****"`, `"****AbCd"` 중 하나 | 없음 |
| `token_state` | function | `token_state(token: str \| None) -> str` | `"set"` 또는 `"none"` | 없음 |
| `server_label` | function | `server_label(base_url: str) -> str` | `"demo"`/`"mock"`/`"live"`/`"custom"` | `TypeError`(base_url 이 None 이면 `in` 연산에서) |

`__all__ = ["mask_secret", "server_label", "token_state"]` (`src/kiwoom_client/_redact.py:10`). 비공개 상수 `_MASK = "****"`.

## 데이터 흐름

상태 없는 순수 함수. 부수효과(네트워크·파일·환경변수·로깅·시간) 없음.

- `mask_secret(value, visible)`:
  1. `None` → 문자열 `"None"` (20-21행).
  2. 빈 문자열 → `"''"` (22-23행) — "설정은 됐지만 비었다" 를 구분해 보여 준다.
  3. `visible <= 0` 이거나 길이 16 미만 → `"****"` (24-25행). 짧은 값은 4글자만으로도 많이 드러나므로 전부 가린다.
  4. 그 밖 → `"****" + value[-visible:]` (26행).
- `token_state(token)` — 참이면 `"set"`, 아니면 `"none"` (29-31행). 토큰 자체는 절대 반환하지 않는다.
- `server_label(base_url)` — 부분 문자열 검사, 순서가 중요하다(34-42행):
  1. `"kiwoom-client.invalid"` → `"demo"` (데모 백엔드 URL `https://demo.kiwoom-client.invalid`, `src/kiwoom_client/demo/backend.py:57`).
  2. `"mockapi.kiwoom.com"` → `"mock"`.
  3. `"api.kiwoom.com"` → `"live"` (모의 호스트의 부분 문자열이라 반드시 2번 다음).
  4. 그 밖 → `"custom"`.

호출 쪽 사용 예: 앱키는 `mask_secret(app_key)`(기본 4글자), 시크릿은 `mask_secret(app_secret, 0)`, 토큰은 `token_state(token)`.

## 의존 관계

- import: 없음(`from __future__ import annotations` 만).
- 이 모듈을 import 하는 모듈: `src/kiwoom_client/auth.py:17`, `src/kiwoom_client/base.py:13`, `src/kiwoom_client/__init__.py:37`(Grep 확인).

## 함수·클래스별 상세

### `mask_secret(value, visible=4)` — `src/kiwoom_client/_redact.py:15-26`

- 매개변수: `value` 가릴 값, `visible` 보여 줄 끝 글자 수(0 이하면 전부 가림).
- 경계 사례:
  - 길이 정확히 16 → 끝 4글자 노출(16 미만만 전부 가림).
  - `visible` 이 길이보다 크면(예: `visible=20`, 길이 16) `value[-20:]` 이 값 전체를 돌려줘 **전체 노출**된다. 패키지 안 호출은 모두 기본값 4 또는 0 이라 실제로는 일어나지 않는다.
  - `visible` 이 음수면 0 과 같이 전부 가린다.

### `token_state(token)` — `src/kiwoom_client/_redact.py:29-31`

빈 문자열 토큰은 `"none"` 이다.

### `server_label(base_url)` — `src/kiwoom_client/_redact.py:34-42`

`BaseClient` 는 항상 `base_url` 을 채우므로(`src/kiwoom_client/base.py:185-188`) `None` 이 들어오지 않는다. 데모 URL 문자열을 `demo` 모듈에서 import 하지 않고 하드코딩한다 — `_redact` 가 import 없는 모듈로 남도록 한 선택이다(주석 37행이 출처를 적어 둠).

## 동시성·오류 처리

상태가 없어 스레드 안전하다. 예외를 던지는 경로는 `server_label(None)` 의 `TypeError` 뿐이고 패키지 안에서는 일어나지 않는다.

## 리뷰 소견

- [Low] `src/kiwoom_client/_redact.py:24-26` — `visible` 이 값 길이 이상이면 값 전체가 노출된다. 이름이 "mask" 인 함수가 큰 `visible` 에서 마스킹을 포기하는 셈이다. 현재 호출은 모두 `visible` 4 또는 0 이라 실제 노출은 없지만, `visible` 을 `len(value) - 1` 이하로 묶거나 상한을 두면 미래 호출자 실수를 막을 수 있다.
- [Info] `src/kiwoom_client/_redact.py:36-41` 와 `src/kiwoom_client/_errors.py:43-47` — 같은 호스트 판별 규칙이 두 곳에 있다. 둘 다 모의 호스트를 먼저 검사해 정확하다. 데모 URL 은 이 모듈에만 하드코딩돼 있어 `DEMO_BASE_URL` 이 바뀌면 같이 고쳐야 한다. `tests/test_demo_entry.py:19` 가 `repr(KiwoomAPI.demo())` 에 `server='demo'` 가 있는지 확인하므로 어긋나면 테스트가 잡는다.

## 관련 테스트

- `tests/test_repr.py` — `mask_secret` 값별 결과, `token_state`/`server_label`(`mock`/`live`/`custom`, `tests/test_repr.py:39-41`), 동기·비동기 파사드와 단독 클라이언트(`KiwoomAuth`, `BaseClient`), `KiwoomWebSocket` 의 `repr` 이 시크릿·토큰을 드러내지 않는지, 모든 포매팅 경로(`str`, `repr`, f-string)를 본다.
- `tests/test_demo_entry.py` — 데모 클라이언트의 `server='demo'` 라벨.
- 공백: `visible` 이 길이 이상인 경우에 대한 테스트는 없다. `server_label` 의 `demo` 분기를 함수 단위로 직접 부르는 테스트도 없다(파사드 `repr` 로만 간접 확인).
