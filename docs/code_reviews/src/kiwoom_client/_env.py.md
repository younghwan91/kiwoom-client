# `src/kiwoom_client/_env.py` — 코드 리뷰·데이터 흐름 명세

## 역할

환경변수나 `.env` 파일에서 키움 자격 증명(앱키·시크릿키)과 서버 선택 플래그(`KIWOOM_IS_MOCK`), 토큰 캐시 경로(`KIWOOM_TOKEN_CACHE`)를 읽는다. `KiwoomAPI.from_env()`/`AsyncKiwoomAPI.from_env()` 의 실체이고, 변수 이름을 MCP 서버와 맞춰 `.env` 하나로 둘 다 돌린다(`src/kiwoom_client/_env.py:1-10`). 런타임 의존성을 httpx·websockets 둘로 유지하려고 python-dotenv 대신 작은 파서를 직접 둔다.

호출자:
- `src/kiwoom_client/__init__.py:234`, `src/kiwoom_client/__init__.py:464` — `resolve_credentials`.
- MCP 쪽: `mcp/cli.py`(`ENV_IS_MOCK`, `parse_bool`), `mcp/doctor.py`(`ENV_APP_KEY`, `ENV_APP_SECRET`, `ENV_IS_MOCK`, `parse_bool`), `mcp/guard.py`, `mcp/demo.py`, `mcp/masking.py`, `mcp/orders/policy.py`(`parse_bool`).

## 공개 인터페이스

| name | kind | signature | returns | raises |
|------|------|-----------|---------|--------|
| `ENV_APP_KEY` | constant | `"KIWOOM_APP_KEY"` | — | — |
| `ENV_APP_SECRET` | constant | `"KIWOOM_APP_SECRET"` | — | — |
| `ENV_IS_MOCK` | constant | `"KIWOOM_IS_MOCK"` | — | — |
| `ENV_TOKEN_CACHE` | constant | `"KIWOOM_TOKEN_CACHE"` | — | — |
| `EnvCredentials` | NamedTuple | `(app_key: str, app_secret: str, is_mock: bool, token_cache: str \| None = None)` | — | — |
| `read_env_file` | function | `read_env_file(path: str \| os.PathLike[str]) -> dict[str, str]` | 키→값 dict | `FileNotFoundError`, 그 밖의 `OSError`, `UnicodeDecodeError` |
| `parse_bool` | function | `parse_bool(value: str, name: str = ENV_IS_MOCK) -> bool` | bool | `ValueError` (인식 못 한 값) |
| `resolve_credentials` | function | `resolve_credentials(env_file=None, *, is_mock: bool \| None = None, environ: Mapping[str, str] \| None = None) -> EnvCredentials` | `EnvCredentials` | `FileNotFoundError`, `ValueError` |

비공개: `logger`(`"kiwoom_client"`), `_TRUE`, `_FALSE`.

## 데이터 흐름

### `resolve_credentials` 전체 경로

1. `src/kiwoom_client/_env.py:111` — 조회 원천을 정한다. `environ` 인자가 없으면 `os.environ`(실제 프로세스 환경)을 쓴다. 테스트는 dict 를 넘겨 격리한다.
2. `src/kiwoom_client/_env.py:112` — `env_file` 이 주어졌을 때만 디스크를 읽는다(`read_env_file`). 없으면 빈 dict. 주어진 경로가 없으면 `FileNotFoundError` 가 그대로 올라간다.
3. `src/kiwoom_client/_env.py:114-120` — `lookup(name)`: 환경변수 값이 없거나 공백뿐이면 파일 값으로 넘어가고, 그것도 없거나 공백이면 `None`. 값은 `strip()` 해서 돌려준다. 우선순위는 프로세스 환경 > `.env`(python-dotenv 와 같은 규칙).
4. `src/kiwoom_client/_env.py:122-131` — 앱키·시크릿키를 찾고, 빠진 이름을 모아 `ValueError` 를 낸다. 메시지에는 변수 이름과(주어졌다면) 파일 경로만 들어가고 값은 들어가지 않는다.
5. `src/kiwoom_client/_env.py:132` — 타입 좁히기용 `assert`.
6. `src/kiwoom_client/_env.py:134-145` — `is_mock` 결정:
   - 인자가 주어지면 그 값이 이긴다.
   - 아니면 `KIWOOM_IS_MOCK` 을 `lookup` 한다. 어디에도 없으면 **실전 서버**(`is_mock=False`)로 정하고 `kiwoom_client` 로거에 WARNING 을 남긴다(`src/kiwoom_client/_env.py:137-143`). 생성자·MCP 서버 기본값과 같다.
   - 값이 있으면 `parse_bool` 로 엄격하게 해석한다. 오타(`"ture"`)는 `ValueError` 다 — "모르면 실전" 으로 흘러가지 않게 하는 장치다.
7. `src/kiwoom_client/_env.py:147` — `KIWOOM_TOKEN_CACHE` 를 같은 규칙으로 찾아 `EnvCredentials` 를 만든다.

출력: `EnvCredentials(app_key, app_secret, is_mock, token_cache)`.

부수효과: 파일 읽기(`env_file` 지정 시), 로깅(WARNING 1건, `KIWOOM_IS_MOCK` 미설정 시). 환경변수에 **쓰지 않는다**(python-dotenv 의 `load_dotenv` 와 다르게 `os.environ` 을 건드리지 않음). 네트워크·시간 의존 없음.

### `read_env_file` 파싱 규칙 (`src/kiwoom_client/_env.py:49-69`)

1. `utf-8-sig` 로 읽어 BOM 을 떼어 낸다(50행).
2. 줄마다 `strip()`; 빈 줄과 `#` 로 시작하는 줄은 건너뛴다(52-54행).
3. `export ` 접두를 떼어 낸다(55-56행).
4. 첫 `=` 에서 나눈다. `=` 가 없거나 키가 비면 건너뛴다(57-60행).
5. 값이 같은 따옴표(`'` 또는 `"`)로 시작하고 끝나면 따옴표만 벗긴다. 이스케이프(`\"`, `\n`)는 해석하지 않는다(62-63행).
6. 따옴표가 없으면 처음 나오는 `" #"`(공백+샵)부터 뒤를 주석으로 잘라 낸다(64-67행). 공백 없는 `#`(`abc#def`)는 값의 일부다.
7. 같은 키가 여러 번 나오면 마지막 값이 이긴다(68행).
8. `${OTHER}` 같은 변수 확장은 하지 않는다.

## 의존 관계

- import: 표준 `logging`, `os`, `collections.abc.Mapping`, `pathlib.Path`, `typing.NamedTuple`. 패키지 내부 import 없음.
- 이 모듈을 import 하는 모듈: `src/kiwoom_client/__init__.py:36`, `src/kiwoom_client/mcp/cli.py`, `src/kiwoom_client/mcp/doctor.py`, `src/kiwoom_client/mcp/guard.py`, `src/kiwoom_client/mcp/demo.py`, `src/kiwoom_client/mcp/masking.py`, `src/kiwoom_client/mcp/orders/policy.py`(Grep 확인).

## 함수·클래스별 상세

### 상수 — `src/kiwoom_client/_env.py:20-28`

- `logger = logging.getLogger("kiwoom_client")` — 패키지 최상위 로거 이름을 직접 쓴다(`__name__` 이 아님). `from_env()` docstring 이 "`kiwoom_client` 로거에 경고" 라고 약속한 것과 맞춘 것이다.
- `ENV_*` 네 개 — 변수 이름의 단일 출처. 단 `ENV_TOKEN_CACHE` 는 `src/kiwoom_client/_token_file.py:33` 에도 같은 값으로 따로 정의돼 있다(리뷰 소견 참고).
- `_TRUE`/`_FALSE` — `1/true/yes/y/on`, `0/false/no/n/off`. 소문자 비교라 대소문자 무관.

### `EnvCredentials` — `src/kiwoom_client/_env.py:31-36`

`NamedTuple` 이라 불변이고 위치 언패킹이 된다. `token_cache` 는 기본값 `None` 이라 3-튜플로 만들던 예전 코드와 호환된다. `repr` 을 따로 정의하지 않아 `print(creds)` 하면 시크릿이 그대로 찍힌다(리뷰 소견 참고).

### `read_env_file(path)` — `src/kiwoom_client/_env.py:39-69`

- 매개변수: 경로(문자열 또는 PathLike).
- 반환: `dict[str, str]`. 빈 값(`EMPTY=`)도 `""` 로 담긴다.
- 오류: 파일이 없으면 `FileNotFoundError`, 권한 문제 등은 `OSError`, UTF-8 이 아니면 `UnicodeDecodeError`.
- 경계 사례:
  - `KEY="abc" # note` — 따옴표 판정은 값 전체의 첫·끝 글자로 하므로 끝 글자가 `e` 라 따옴표 분기를 타지 않는다. 주석 분기에서 `" #"` 앞을 잘라 `"abc"` 가 **따옴표째** 남는다(리뷰 소견 참고).
  - `KEY='a'b'` 처럼 양끝만 같은 따옴표면 안쪽 그대로 `a'b` 가 된다.
  - 줄 끝 `\r` 은 `splitlines()` 와 `strip()` 이 처리한다.

### `parse_bool(value, name=ENV_IS_MOCK)` — `src/kiwoom_client/_env.py:72-88`

- `strip().lower()` 후 `_TRUE`/`_FALSE` 와 비교한다.
- 실패 시 메시지에 `name=value!r` 를 넣는다. `name` 인자로 다른 변수(MCP 의 `KIWOOM_MCP_ALLOW_LIVE_ORDERS` 등)에 재사용된다.
- 빈 문자열은 어느 쪽에도 없어 `ValueError` 다. `resolve_credentials` 는 빈 값을 미리 `None` 으로 걸러 이 경로로 보내지 않는다.

### `resolve_credentials(env_file=None, *, is_mock=None, environ=None)` — `src/kiwoom_client/_env.py:91-147`

위 데이터 흐름 참고. 내부 클로저 `lookup`(114-120행)은 `source` 와 `file_values` 를 캡처한다. 키·시크릿 누락 오류가 `is_mock` 해석보다 먼저라, 둘 다 틀린 설정이면 키 누락이 먼저 보고된다.

## 동시성·오류 처리

동시성 없음(순수 함수 + 파일 1회 읽기). 이 모듈은 예외를 잡지 않는다. 밖으로 나가는 예외: `FileNotFoundError`/`OSError`/`UnicodeDecodeError`(파일), `ValueError`(키 누락·불리언 해석 실패). 메시지에 비밀 값은 들어가지 않는다 — `parse_bool` 은 `KIWOOM_IS_MOCK` 값만 보여 준다.

## 리뷰 소견

- [Low] `src/kiwoom_client/_env.py:62-67` — 따옴표 값 뒤에 줄 끝 주석이 붙은 `KEY="value" # comment` 는 따옴표가 벗겨지지 않은 `"value"` 로 읽힌다. 양끝 글자로만 따옴표를 판정하고, 주석 분기에서는 따옴표를 다시 보지 않기 때문이다. python-dotenv 는 이 형태를 `value` 로 읽으므로 같은 `.env` 를 공유할 때 결과가 다르다. 앱키·시크릿에 이 형태를 쓰면 따옴표가 섞인 키로 토큰 발급이 실패한다(8001/8002 계열). `tests/test_env.py` 의 `test_parses_common_forms` 는 이 조합을 다루지 않는다.
- [Low] `src/kiwoom_client/_env.py:31-36` — `EnvCredentials` 는 `NamedTuple` 기본 `repr` 을 써서 `app_secret` 을 평문으로 보여 준다. 패키지의 다른 객체(`KiwoomAuth`, `BaseClient`, `KiwoomAPI`)는 `_redact` 로 가린다(`src/kiwoom_client/auth.py:127-134`). 반환값을 로그에 찍거나 traceback 지역변수로 남기면 시크릿이 노출될 수 있다. 내부 모듈이고 `from_env()` 가 곧바로 생성자에 넘기므로 실제 노출 경로는 좁다.
- [Info] `src/kiwoom_client/_env.py:25` 와 `src/kiwoom_client/_token_file.py:33` — `ENV_TOKEN_CACHE` 상수가 두 곳에 같은 값으로 정의돼 있다. 지금은 값이 같아 동작 차이는 없다.
- [Info] `src/kiwoom_client/_env.py:137-143` — `KIWOOM_IS_MOCK` 미설정 시 실서버 + WARNING. 로깅이 설정되지 않은 스크립트에서는 Python 의 last-resort 핸들러가 WARNING 을 stderr 에 찍으므로 경고는 보통 보인다. 의도된 설계(CLAUDE.md 의 "기본은 실서버" 와 일치)다.

## 관련 테스트

- `tests/test_env.py` — `read_env_file`(일반 형태, BOM, 없는 파일), `parse_bool`(참/거짓/잘못된 값), `resolve_credentials`(환경 우선, 빈 환경값이면 파일로 폴백, 명시 `is_mock` 우선, 누락 메시지, 미설정 시 실서버+경고, 설정 시 경고 없음, 잘못된 값), `KiwoomAPI.from_env` 경로.
- `tests/test_token_cache.py` — `from_env` 가 `KIWOOM_TOKEN_CACHE` 를 읽는지, 명시 인자가 이기는지.
- `tests/test_mcp_is_mock_env.py`, `tests/test_mcpb_bundle.py` — MCP 쪽에서 같은 변수 규칙을 쓰는지.
- 공백: 따옴표 값 + 줄 끝 주석, 중복 키(마지막 값 우선), `export` 뒤 여러 공백, 비 UTF-8 파일에 대한 테스트는 없다.
