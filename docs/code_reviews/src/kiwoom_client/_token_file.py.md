# `src/kiwoom_client/_token_file.py` — 코드 리뷰·데이터 흐름 명세

## 역할

선택형(opt-in) 디스크 토큰 캐시. 같은 파일을 쓰는 프로세스끼리 접근 토큰을 나눠 써서, 다음 스크립트·cron·`kiwoom` CLI 실행이 토큰을 새로 발급받지 않게 한다. `KiwoomAuth`/`AsyncKiwoomAuth` 의 `token_cache=` 인자와 `from_env()` 가 읽는 `KIWOOM_TOKEN_CACHE` 의 실체다(`src/kiwoom_client/_token_file.py:1-17`).

파일 형식(JSON, 가능하면 모드 0600):

```
{"v": 1, "tokens": {"<id>": {"token": "...", "expires_at": 1767225600.0}}}
```

`<id>` 는 서버 URL 과 앱키의 SHA-256 앞 32 hex 라 앱키 자체는 파일에 남지 않고, 앱 시크릿은 아예 닿지 않는다. 모든 실패(읽기 불가, 손상, 읽기 전용 위치)는 로그만 남기고 삼킨다 — 캐시는 편의 기능이라 요청을 막으면 안 된다.

호출자: `src/kiwoom_client/auth.py`(`_TokenCache._cache_key`·`_load_cached`·`_store`·`_forget`·`_clear`).

## 공개 인터페이스

모듈은 `_` 접두(패키지 내부용)이고 `__all__` 이 없다. 아래는 모듈 수준 이름 전부다.

| name | kind | signature | returns | raises |
|------|------|-----------|---------|--------|
| `ENV_TOKEN_CACHE` | constant | `"KIWOOM_TOKEN_CACHE"` | — | — |
| `entry_id` | function | `entry_id(base_url: str, app_key: str) -> str` | 32자 hex | 없음 |
| `load` | function | `load(path: Path, key: str) -> tuple[str, float] \| None` | `(token, expires_at)` 또는 None | 없음(실패는 로그 후 None) |
| `save` | function | `save(path: Path, key: str, token: str, expires_at: float) -> None` | None | 없음(실패는 로그) |
| `drop` | function | `drop(path: Path, key: str) -> None` | None | `path.exists()` 의 `OSError`(권한 등, 매우 드묾) |
| `_read` | private function | `_read(path: Path) -> dict[str, dict[str, Any]]` | 살아 있는 항목 dict | 없음 |
| `_write` | private function | `_write(path: Path, tokens: dict) -> None` | None | `OSError` 외 예외(`TypeError` 등)는 전파 |
| `logger`, `_VERSION` | 모듈 상수 | `logging.getLogger("kiwoom_client")`, `1` | — | — |

## 데이터 흐름

### 키 만들기 — `entry_id` (`src/kiwoom_client/_token_file.py:38-39`)

`f"{base_url.rstrip('/')}\n{app_key}"` 를 UTF-8 로 인코딩해 SHA-256, hex 앞 32자. 같은 앱키라도 실전·모의 서버가 다른 항목이 된다.

### 읽기 — `load` → `_read`

1. `src/kiwoom_client/_token_file.py:45` — 파일 전체를 UTF-8 로 읽어 JSON 파싱.
2. 없으면 `{}`(46-47행). 그 밖 `OSError`·`ValueError`(손상된 JSON 포함)는 WARNING 로그 후 `{}`(48-50행). 로그에는 경로와 예외 문자열만 남는다.
3. 최상위가 dict 이고 `tokens` 가 dict 일 때만 진행(51-53행). `v` 버전 필드는 읽지 않는다.
4. 항목마다 `token` 이 비지 않은 문자열이고 `expires_at` 이 int/float 이며 **지금보다 미래**인 것만 남긴다(54-63행). 만료된 항목은 이 단계에서 걸러져, 다음 쓰기 때 파일에서 사라진다(가지치기).
5. `load` 는 그중 `key` 항목을 `(token, expires_at)` 으로 돌려준다(85-89행).

### 쓰기 — `save`/`drop` → `_write`

1. `save`(92-95행): `_read` 로 살아 있는 항목을 읽고 `key` 를 덮어쓴 뒤 `_write`.
2. `drop`(98-102행): `_read` 후 `key` 가 있거나 **파일이 있기만 하면** 다시 쓴다. 키가 없어도 다시 쓰므로 만료 항목 가지치기가 함께 일어난다. 파일이 없고 키도 없으면 아무것도 하지 않는다(파일을 새로 만들지 않음).
3. `_write`(67-82행):
   - 부모 디렉터리를 `mkdir(parents=True, exist_ok=True)` 로 만든다(70행). 디렉터리 권한은 umask 기본값.
   - 같은 디렉터리에 `tempfile.mkstemp(prefix=".token-", suffix=".tmp")` 로 임시 파일(0600)을 만들고(71행) JSON 을 쓴다(73-74행).
   - `os.chmod(tmp, 0o600)` 로 권한을 한 번 더 명시하고(75행) `os.replace` 로 원자적으로 교체한다(76행).
   - 중간 실패 시(모든 `BaseException`) 임시 파일을 지우고 다시 던진다(77-80행).
   - 바깥 `except OSError` 가 디스크·권한 오류를 WARNING 로그로 삼킨다(81-82행).

부수효과: 파일 시스템 읽기·쓰기(임시 파일, 원자적 교체), 로깅(WARNING). 시간 의존: `time.time()` 으로 만료 판정(54행). 네트워크·환경변수 접근은 없다(`ENV_TOKEN_CACHE` 는 이름만 정의하고 이 모듈은 읽지 않는다 — 읽는 곳은 `src/kiwoom_client/_env.py:147`).

## 의존 관계

- import: 표준 `contextlib`, `hashlib`, `json`, `logging`, `os`, `tempfile`, `time`, `pathlib.Path`, `typing.Any`. 패키지 내부 import 없음.
- 이 모듈을 import 하는 모듈: `src/kiwoom_client/auth.py:15` 뿐(Grep 확인).

## 함수·클래스별 상세

### `entry_id(base_url, app_key)` — 38-39행

해시 앞 128비트만 쓴다. 충돌 가능성은 무시할 수준이다. 앱키를 그대로 저장하지 않으려는 목적이고, 앱키 추측 공격에 대한 보호(솔트)는 아니다 — 파일을 읽을 수 있는 사람은 토큰 자체를 가지므로 의미 있는 차이는 아니다.

### `_read(path)` — 42-64행

- 반환은 항상 새 dict. 값은 `{"token": str, "expires_at": float}` 로 정규화(`int` 만료 시각도 `float` 로).
- `expires_at` 에 `bool` 이 들어오면 `isinstance(True, int)` 라 통과하지만 `True > now` 가 거짓이라 걸러진다.
- 키는 `str(key)` 로 강제한다.

### `_write(path, tokens)` — 67-82행

- `mkstemp` 가 이미 0600 이라 `chmod` 는 중복이지만, 주석대로 의도를 드러내려는 명시다. Windows 에서는 `chmod` 가 읽기 전용 비트만 다루므로 0600 의미가 없다("where the OS supports it").
- `os.replace` 는 같은 파일 시스템 안이라 원자적이다(임시 파일을 같은 디렉터리에 만드는 이유).
- `fsync` 를 하지 않아 전원 장애 시 빈 파일이 남을 수 있지만, 다음 읽기에서 `ValueError` → 빈 캐시로 처리된다.

### `load`/`save`/`drop` — 85-102행

위 데이터 흐름 참고. `save` 는 `expires_at` 이 이미 지난 값이어도 그대로 쓰고, 다음 `_read` 에서 걸러진다.

## 동시성·오류 처리

- 파일 잠금이 없다. `save`/`drop` 은 "읽기 → 수정 → 원자적 교체" 라, 두 프로세스가 동시에 쓰면 나중에 교체한 쪽이 이긴다. 각 교체는 원자적이므로 **파일이 깨지지는 않지만** 다른 키의 항목이 사라질 수 있다(리뷰 소견 참고).
- 같은 프로세스 안의 스레드 동기화는 호출자(`KiwoomAuth._lock`, `src/kiwoom_client/auth.py:265`)가 한다. 단 `revoke_token` → `_forget` 경로는 락 밖에서 호출된다(`src/kiwoom_client/auth.py:325`).
- 삼키는 예외: 읽기의 `OSError`·`ValueError`(`json.JSONDecodeError`, `UnicodeDecodeError` 포함), 쓰기의 `OSError`. 그 밖(예: `tokens` 에 JSON 직렬화가 안 되는 값 → `TypeError`)은 전파되지만 호출자가 항상 `str`·`float` 만 넘긴다.

## 리뷰 소견

- [Low] `src/kiwoom_client/_token_file.py:92-102` — 프로세스 간 잠금 없는 read-modify-write. 앱키가 둘 이상이거나 실전·모의를 한 파일에 두고 여러 프로세스가 거의 동시에 토큰을 갱신하면, 한쪽이 쓴 항목을 다른 쪽이 옛 내용으로 덮어 지울 수 있다. 결과는 "다음 프로세스가 토큰을 한 번 더 발급" 하는 정도라 정확성 문제는 아니고 효율 문제다. 모듈 docstring 의 "shared by processes" 라는 표현에 비해 보장이 약하다는 점은 문서에 적어 둘 만하다.
- [Info] `src/kiwoom_client/_token_file.py:70` — 부모 디렉터리를 기본 권한으로 만든다. 파일은 0600 이라 토큰 내용은 보호되지만, 공유 디렉터리(`/tmp` 등)를 경로로 주면 다른 사용자가 같은 이름의 파일을 먼저 만들어 둘 수 있다. 그러면 그 파일의 (가짜) 토큰을 읽어 쓰게 되고, sticky 비트 디렉터리에서는 남의 파일을 `os.replace` 로 교체하지도 못한다(`OSError` → 로그). 가짜 토큰은 키움이 거부하므로 결과는 재발급과 경고 로그 정도다. 사용자가 경로를 고르는 opt-in 기능이라 Info 로 둔다.
- [Info] `src/kiwoom_client/_token_file.py:33` — `ENV_TOKEN_CACHE` 가 이 모듈에서는 쓰이지 않는다. 실제로 읽는 곳은 `src/kiwoom_client/_env.py:25` 에 정의된 같은 이름의 상수다. 중복 정의다.
- [Info] `src/kiwoom_client/_token_file.py:51-53` — 파일의 `"v"` 버전 필드를 읽지 않는다. 형식이 바뀌면 `tokens` 구조 검사(56-61행)가 사실상 버전 검사 역할을 한다.

## 관련 테스트

- `tests/test_token_cache.py` — 두 번째 프로세스(새 `KiwoomAuth`)가 캐시 토큰을 재사용, 파일에 시크릿이 없고 0600 인지, 만료 임박 캐시는 재발급, 앱키·서버별 항목 분리, `refresh` 가 캐시를 교체, `revoke` 가 캐시에서 지움, 만료 시각을 모르면 저장하지 않음, 손상 파일 무시, 쓸 수 없는 위치에서도 요청 성공, 부모 디렉터리 생성, 캐시 미사용 시 파일 없음, 만료 항목 가지치기, 파사드·`from_env`·async 공유, `~` 확장.
- 이 모듈을 직접 import 하는 테스트는 없다. 모두 `KiwoomAuth` 를 통해 간접 검증한다.
- 공백: 동시 쓰기(두 프로세스·두 키 경합)로 항목이 사라지는 시나리오에 대한 테스트는 없다.
