# `src/kiwoom_client/auth.py` — 코드 리뷰·데이터 흐름 명세

## 역할

키움 REST API 의 OAuth2(client credentials) 토큰 발급(`POST /oauth2/token`)·폐기(`POST /oauth2/revoke`)와, 발급한 토큰의 메모리 캐시·만료 추적·자동 재발급을 맡는다. 동기 `KiwoomAuth` 와 비동기 `AsyncKiwoomAuth` 가 공통 부모 `_TokenCache` 를 공유하고, `BaseClient` 가 기대하는 `TokenProvider`/`AsyncTokenProvider` 프로토콜을 구현한다. 선택적으로 `_token_file` 을 통해 디스크 캐시를 쓴다.

호출자:
- `KiwoomAPI`/`AsyncKiwoomAPI` 생성자가 인스턴스를 만들어 `BaseClient.token_provider` 로 꽂는다(`src/kiwoom_client/__init__.py:189-194`, `src/kiwoom_client/__init__.py:440-444`). 파사드의 `login()`/`logout()`/`create_websocket()` 이 직접 부른다.
- `BaseClient`/`AsyncBaseClient` 가 요청마다 `get_valid_token()`, 토큰 거부 시 `refresh_token()` 을 부른다(`src/kiwoom_client/base.py:321-325`, `src/kiwoom_client/base.py:388`, `src/kiwoom_client/base.py:422`).
- `kiwoom_client.errors` 가 `KiwoomAuthError` 를 재수출한다(`src/kiwoom_client/errors.py:32`).

## 공개 인터페이스

| name | kind | signature | returns | raises |
|------|------|-----------|---------|--------|
| `KiwoomAuthError` | class (`KiwoomError`) | `KiwoomAuthError(*args, hint: str \| None = None)` | — | — |
| `KiwoomAuthError.error_code` | attribute | `int \| None` | — | — |
| `KiwoomAuthError.hint` | attribute | `str \| None` | — | — |
| `TokenProvider` | Protocol (`runtime_checkable`) | `get_valid_token() -> str`, `refresh_token() -> str` | — | — |
| `AsyncTokenProvider` | Protocol (`runtime_checkable`) | `async get_valid_token() -> str`, `async refresh_token() -> str` | — | — |
| `KiwoomAuth` | class (`_TokenCache`) | `KiwoomAuth(app_key, app_secret, base_url, expiry_margin=60.0, *, timeout=30.0, token_cache=None)` | — | — |
| `KiwoomAuth.close` | method | `close() -> None` | None | — |
| `KiwoomAuth.__enter__`/`__exit__` | method | 컨텍스트 매니저, 종료 시 `close()` | self / None | — |
| `KiwoomAuth.issue_token` | method | `issue_token() -> dict[str, Any]` | 토큰 응답 dict | `KiwoomAuthError`, `ValueError`(비 JSON 2xx 본문) |
| `KiwoomAuth.revoke_token` | method | `revoke_token(token: str) -> dict[str, Any]` | 응답 dict | `KiwoomAuthError`, `ValueError` |
| `KiwoomAuth.get_valid_token` | method | `get_valid_token() -> str` | 유효 토큰 | `KiwoomAuthError` |
| `KiwoomAuth.refresh_token` | method | `refresh_token() -> str` | 새 토큰 | `KiwoomAuthError` |
| `AsyncKiwoomAuth` | class (`_TokenCache`) | 같은 생성자 시그니처, 내부는 `httpx.AsyncClient`·`asyncio.Lock` | — | — |
| `AsyncKiwoomAuth.aclose` | async method | `aclose() -> None` | None | — |
| `AsyncKiwoomAuth.__aenter__`/`__aexit__` | async method | 비동기 컨텍스트 매니저 | self / None | — |
| `AsyncKiwoomAuth.issue_token`/`revoke_token`/`get_valid_token`/`refresh_token` | async method | 동기판과 같음 | 동기판과 같음 | 동기판과 같음 |
| `token` (두 클래스 공통) | property | `-> str \| None` | 캐시된 토큰 | — |
| `expires_at` (공통) | property | `-> float \| None` | 만료 unix 시각 | — |
| `expiry_margin` (공통) | attribute | `float` | — | — |
| `token_cache` (공통) | attribute | `Path \| None` (`~` 확장됨) | — | — |
| `DEFAULT_EXPIRY_MARGIN` | class constant | `60.0` 초 | — | — |

비공개: `_KST`, `_auth_failure`, `_http_failure`, `_TokenCache`(와 그 `_cache_key`, `_load_cached`, `_store`, `_forget`, `_clear`, `_is_expiring`, `_parse_expiry`, `__repr__`), `_token_request_body`, `_revoke_request_body`, `_JSON_HEADERS`.

## 데이터 흐름

### 토큰이 필요할 때 — `get_valid_token()` (`src/kiwoom_client/auth.py:330-340`)

1. 락을 잡는다(`threading.Lock` / `asyncio.Lock`).
2. 메모리 토큰이 있고 만료 여유(`expiry_margin`, 기본 60초) 밖이면 그대로 돌려준다(333-334행).
3. 아니면 `_load_cached()`(335행, 정의 114-125행): `token_cache` 가 설정돼 있고 **메모리 토큰이 없을 때만** 디스크 파일에서 `(base_url, app_key)` 해시 항목을 읽는다. 찾은 토큰도 만료 여유 안이면 버린다.
4. 그래도 없으면 `issue_token()`(338행).
5. `issue_token()`(276-300행):
   - `POST /oauth2/token`, JSON 본문 `{"grant_type": "client_credentials", "appkey", "secretkey"}`(216-221행), 헤더 `Content-Type: application/json;charset=UTF-8`(228행).
   - `raise_for_status()` 후 `resp.json()`. 전송 오류·HTTP 오류 상태는 `_http_failure` 로 `KiwoomAuthError` 가 된다(296-297행).
   - `_store(data)`(146-162행): `token` 또는 `access_token` 을 꺼낸다. 없으면 `return_msg` 로 `KiwoomAuthError` (HTTP 200 + `return_code != 0` 실패가 여기서 잡힌다). 만료는 `_parse_expiry` 로 계산한다. `token_cache` 가 있으면 만료를 알 때 `save`, 모를 때 `drop`(다른 프로세스가 유효성을 판단할 수 없으므로 저장하지 않음).
6. 토큰 문자열을 돌려준다.

### 만료 계산 — `_parse_expiry` (`src/kiwoom_client/auth.py:189-213`)

- `expires_dt`(`yyyyMMddHHmmss`, 한국 벽시계 시각)를 `_KST`(UTC+9, 9-20행)로 해석해 unix 시각으로. 호스트 시간대와 무관하다.
- 실패하거나 없으면 `expires_in`(초)을 `time.time() + float(...)` 로.
- 둘 다 안 되면 `None` — `_is_expiring()` 이 False 를 돌려 선제 재발급을 하지 않고, 401/`return_code 3` 이 재발급을 이끈다(179-187행).

### 강제 재발급 — `refresh_token()` (`src/kiwoom_client/auth.py:342-348`)

락 안에서 `_clear()`(메모리 + 디스크 항목 삭제) 후 `issue_token()`.

### 폐기 — `revoke_token(token)` (`src/kiwoom_client/auth.py:302-326`)

`POST /oauth2/revoke` 본문 `{"appkey", "secretkey", "token"}`(224-225행). HTTP 성공이면 `_forget(token)`(164-171행): 메모리 토큰과 같으면 `_clear()`, 다르면 디스크 캐시 항목이 그 토큰일 때만 지운다. **락을 잡지 않는다.**

### 상태

- 메모리: `_token`, `_expires_at`, `expiry_margin`, `token_cache`, `app_key`, `app_secret`, `base_url`(끝 `/` 제거), `_client`(httpx), `_lock`.
- 디스크(선택): `token_cache` 파일 — `src/kiwoom_client/_token_file.py` 참고.

### 부수효과

- 네트워크: `base_url` 의 `/oauth2/token`, `/oauth2/revoke`. 요청 본문에 앱키·시크릿이 실린다.
- 파일: `token_cache` 읽기·쓰기(실패는 `_token_file` 이 로그 후 삼킴).
- 시간: `time.time()`(만료 판정, `expires_in` 계산).
- 로깅: 이 모듈은 직접 로그를 남기지 않는다(`_token_file` 이 WARNING 을 남길 수 있음).
- 환경변수: 읽지 않는다.

## 의존 관계

- import(패키지): `kiwoom_client._token_file`(15행), `kiwoom_client._errors.KiwoomError`/`error_hint`/`parse_error_code`(16행), `kiwoom_client._redact.mask_secret`/`token_state`(17행). 외부: `httpx`.
- 이 모듈을 import 하는 모듈: `src/kiwoom_client/base.py:14`(프로토콜), `src/kiwoom_client/__init__.py:39`, `src/kiwoom_client/errors.py:32`(Grep 확인).

## 함수·클래스별 상세

### `_KST` — 20행

`timezone(timedelta(hours=9))`. 한국은 서머타임이 없어 고정 오프셋이 정확하다.

### `KiwoomAuthError` — 23-38행

- `error_code` 는 첫 인자가 문자열이면 `parse_error_code` 로 뽑는다(34행).
- `hint` 가 있고 인자가 있으면 첫 인자 끝에 `"\n  힌트: ..."` 를 붙여 `str(exc)` 에 보이게 한다(36-37행).
- `__reduce__` 를 따로 두지 않는다. 기본 pickle 은 `cls(*args)` 후 `__dict__` 를 복원하므로 `hint`·`error_code` 는 상태 복원으로 돌아온다(`tests/test_error_pickle.py` 가 확인).

### `_auth_failure(prefix, detail, return_code, base_url)` — 41-46행

`detail` 의 오류코드로 `error_hint` 를 계산해 `"{prefix}: {detail}"` 메시지의 `KiwoomAuthError` 를 만든다(던지지 않고 돌려준다).

### `_http_failure(prefix, exc, base_url)` — 49-65행

`httpx.HTTPStatusError` 면 응답 본문 JSON 의 `return_msg` 를 메시지에 덧붙이고 `return_code` 도 힌트에 쓴다. 본문이 JSON 이 아니면(`ValueError`) 원래 메시지만. 전송 오류(`ConnectError`, `TimeoutException`)는 `str(exc)` 만.

### `TokenProvider` / `AsyncTokenProvider` — 68-91행

`runtime_checkable` Protocol. 사용자가 Redis·파일·사이드카로 토큰을 공유하는 자체 구현을 꽂을 수 있게 하는 확장점이다. `runtime_checkable` 검사는 메서드 존재만 보고 sync/async 여부는 구분하지 못한다(Python Protocol 의 한계).

### `_TokenCache` — 94-213행

- `__init__`(99-109행): `token_cache` 를 `Path(...).expanduser()` 로.
- `_cache_key`(111-112행): 하위 클래스 속성 `base_url`·`app_key` 를 `getattr` 로 읽는다(부모가 자식 속성을 참조하는 구조라 `getattr` 기본값 `""` 를 둠).
- `_load_cached`(114-125행): 위 흐름 3단계.
- `__repr__`(127-134행): 앱키는 끝 4자, 시크릿은 전부 가림, 토큰은 `set`/`none` 만.
- `token`/`expires_at` property(136-144행).
- `_store`(146-162행), `_forget`(164-171행), `_clear`(173-177행), `_is_expiring`(179-187행), `_parse_expiry`(189-213행) — 위 흐름 참고.

### `_token_request_body` / `_revoke_request_body` / `_JSON_HEADERS` — 216-228행

요청 본문·헤더 상수. 시크릿이 본문에 들어가므로 이 dict 는 로그에 남기지 않는다(이 모듈은 로그를 남기지 않음).

### `KiwoomAuth` — 231-348행

- `__init__`(250-265행): `httpx.Client(base_url=..., timeout=...)` 를 만든다. `threading.Lock`.
- `close`/`__enter__`/`__exit__`(267-274행).
- `issue_token`(276-300행), `revoke_token`(302-326행), `get_valid_token`(330-340행), `refresh_token`(342-348행) — 위 흐름 참고.
- `issue_token` 은 락을 잡지 않는다. 파사드 `login()`(`src/kiwoom_client/__init__.py:285-296`)이 직접 부르면 디스크 캐시를 보지 않고 항상 새로 발급한다.

### `AsyncKiwoomAuth` — 351-455행

`KiwoomAuth` 와 줄 단위로 대응한다. 차이: `httpx.AsyncClient`, `asyncio.Lock`(384행), `aclose`. docstring 대로 동시에 기다리는 코루틴들은 락 덕분에 발급 한 번을 공유한다(첫 코루틴이 발급, 나머지는 락을 얻은 뒤 333행에 해당하는 조건으로 바로 반환). 디스크 캐시 I/O(`_token_file`)는 동기 파일 I/O 라 이벤트 루프를 잠깐 막는다(작은 JSON 이라 영향은 작다).

## 동시성·오류 처리

- 동기: `get_valid_token`·`refresh_token` 이 `threading.Lock` 안에서 HTTP 호출까지 한다(타임아웃 최대 30초). 다른 스레드는 그동안 막힌다 — 발급을 한 번으로 모으려는 의도된 설계다.
- 비동기: `asyncio.Lock` 으로 같은 효과. 락과 `httpx.AsyncClient` 는 처음 쓰인 이벤트 루프에 묶이므로, 한 인스턴스를 여러 `asyncio.run()` 사이에 재사용하면 `RuntimeError` 가 날 수 있다(Python 3.10+ 의 지연 바인딩 규칙).
- `refresh_token` 은 "거부된 토큰" 을 인자로 받지 않는다. 여러 스레드가 같은 만료 토큰으로 동시에 거부를 받으면 각자 `refresh_token()` 을 불러 락을 차례로 통과하며 **매번** 새로 발급한다(리뷰 소견 참고).
- `revoke_token`/`_forget` 은 락 밖에서 상태를 바꾼다.
- 던지는 예외: `KiwoomAuthError`(HTTP·전송 오류, 토큰 없는 응답). `resp.json()` 이 2xx 비 JSON 본문에서 내는 `json.JSONDecodeError`(`ValueError`)는 `httpx.HTTPError` 가 아니라 감싸지지 않고 그대로 나간다. 응답이 dict 가 아니면(`_store` 의 `data.get`) `AttributeError`.
- 잡는 예외: `httpx.HTTPError`(발급·폐기), `ValueError`(`_http_failure` 의 본문 파싱), `ValueError`/`TypeError`(`_parse_expiry`).

## 리뷰 소견

- [Medium] `src/kiwoom_client/auth.py:302-326` — `revoke_token` 은 HTTP 2xx 이기만 하면 응답의 `return_code` 를 보지 않고 성공으로 간주해 `_forget(token)` 으로 메모리·디스크 토큰을 지운다. 키움은 토큰 오류를 HTTP 200 + `return_code != 0` 으로 돌려주므로(`src/kiwoom_client/base.py:167-172` 주석), 폐기가 실제로는 실패했는데 호출자는 예외 없이 dict 를 받고, 라이브러리는 토큰을 잊는다. `issue_token` 은 `_store` 에서 토큰 부재를 검사해 같은 상황을 오류로 만드는 것과 비대칭이다. 공유 앱키 환경(CLAUDE.md 의 "logout 은 데몬을 죽일 수 있다")에서 폐기 성공 여부를 정확히 아는 것이 중요하므로, `return_code` 가 0 이 아니면 `_auth_failure` 를 던지는 편이 안전하다.
- [Low] `src/kiwoom_client/auth.py:342-348` — `refresh_token()` 이 거부된 토큰을 받지 않아, 동시 요청 N 개가 같은 만료 토큰으로 `return_code 3`/401 을 받으면 N 번 재발급한다(`src/kiwoom_client/base.py:414-423` 의 요청별 `token_refreshed` 플래그는 요청 단위라 이를 막지 못함). 토큰 발급 엔드포인트도 호출 한도가 있으므로 재발급이 한도에 걸릴 수 있다. "락 안에서 현재 토큰이 거부된 토큰과 다르면 재발급 생략" 같은 비교로 줄일 수 있다.
- [Low] `src/kiwoom_client/auth.py:114-117` — `_load_cached` 는 메모리 토큰이 있으면 즉시 False 를 돌려준다. 그래서 메모리 토큰이 만료 여유에 들어온 순간에는 다른 프로세스가 이미 디스크에 새 토큰을 써 두었어도 읽지 않고 직접 발급한다. 디스크 캐시로 발급 횟수를 줄이려는 목적에 비해 갱신 시점에는 효과가 없다. 동작은 정확하다(불필요한 발급만 생김).
- [Low] `src/kiwoom_client/auth.py:295`, `src/kiwoom_client/auth.py:321` — 2xx 비 JSON 본문(점검 페이지 등)은 `json.JSONDecodeError` 로 그대로 나간다. 모듈의 다른 실패는 모두 `KiwoomAuthError` 로 정규화되는데 이 경로만 빠진다. 호출자가 `except KiwoomError` 만 쓰면 놓친다. `cli.main` 은 `ValueError` 도 잡아서 CLI 에서는 문제가 드러나지 않는다(`src/kiwoom_client/cli.py:343`).
- [Info] `src/kiwoom_client/auth.py:276-300` — `issue_token()` 은 락을 잡지 않고 디스크 캐시도 보지 않는다. 파사드 `login()` 이 이것을 직접 부르므로 `token_cache` 를 켜도 `login()` 은 항상 새로 발급한다. docstring 에 "login 은 선택" 이라 적혀 있어 일반 사용 흐름(첫 요청 시 `get_valid_token`)에는 영향이 없다.
- [Info] `src/kiwoom_client/auth.py:384` — `asyncio.Lock`·`httpx.AsyncClient` 가 이벤트 루프에 묶인다. 한 인스턴스를 여러 루프에서 쓰지 않는다는 전제를 docstring 에 적어 두면 좋다.

## 관련 테스트

- `tests/test_auth.py` — `issue_token`, `revoke_token` 기본 경로.
- `tests/test_token_refresh.py` — `expires_dt` 파싱(호스트 시간대 무관 KST), `expires_in`, 만료 필드 없음/손상, `access_token` 별칭, 토큰 없는 응답 오류, HTTP 오류 → `KiwoomAuthError`, 첫 호출 발급·재사용·만료 임박 재발급·만료 미상이면 선제 재발급 없음, `refresh_token` 강제 재발급, 폐기 후 캐시 삭제, `BaseClient` 와의 401/`return_code 3` 재발급 연동.
- `tests/test_token_cache.py` — 디스크 캐시 전 경로(동기·비동기 공유 포함).
- `tests/test_async.py` — 비동기 발급·캐시·만료 재발급·강제 재발급·동시 호출 시 발급 1회(`test_concurrent_callers_issue_once`).
- `tests/test_error_hints.py` — 토큰 응답·HTTP 오류 본문에서 힌트 생성, async 경로.
- `tests/test_repr.py` — `repr` 에 시크릿·토큰이 없음.
- `tests/test_timeout_logging.py` — `timeout` 전달, 재발급 추적 로그.
- 공백: `revoke_token` 이 HTTP 200 + `return_code != 0` 을 받는 경우, 동기 다중 스레드에서 동시 거부 시 재발급 횟수, 2xx 비 JSON 본문에 대한 테스트는 없다.
