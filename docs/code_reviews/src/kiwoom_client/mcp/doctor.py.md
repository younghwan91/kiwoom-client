# `src/kiwoom_client/mcp/doctor.py` — 코드 리뷰·데이터 흐름 명세

## 역할

`kiwoom-client-mcp doctor` 의 구현이다. 서버를 띄우지 않고 설정을 점검한다: Python·`mcp` 버전, 환경변수 설정 여부(값은 절대 출력하지 않음), 서버가 해석할 실전/모의/데모·모드·toolset·max_rows, 실주문 가드 상태, `tools/list` 의 도구 수와 크기. 기본은 네트워크 호출이 없고, `--check-auth` 일 때만 토큰을 1회 발급한다(폐기하지 않음 — 공유 앱키로 도는 데몬 보호).

## 공개 인터페이스

| name | kind | signature | returns | raises |
|---|---|---|---|---|
| `ENV_VARS` | 상수 | `tuple[str, ...]` | 설정 여부를 보고할 env 이름 9개 | — |
| `MCP_MAJOR` | 상수 | `int = 2` | — | — |
| `OK`, `WARN`, `ERROR`, `INFO` | 상수 | `str` | 보고 수준 | — |
| `Report` | dataclass | `Report(lines: list[tuple[str, str]] = [])` | — | — |
| `Report.add` | 메서드 | `(level: str, text: str) -> None` | — | — |
| `Report.failed` | property | `-> bool` | ERROR 가 하나라도 있으면 `True` | — |
| `Report.render` | 메서드 | `() -> str` | `[ok]  ...` 형식 줄들 + 개행 | `KeyError`(알 수 없는 level) |
| `Overrides` | frozen dataclass | `(mock=False, toolsets=None, toolsets_all=False, mode=None, max_rows=None, demo=False)` | — | — |
| `diagnose` | 함수 | `(*, env: Mapping[str, str], flags: Overrides = Overrides(), check_auth: bool = False, issue_token: Callable[..., Any] = _issue_token) -> Report` | 보고서 | `ImportError` 등(`_tool_listing` 의 예상 밖 실패) |
| `run` | 함수 | `(*, env, flags=Overrides(), check_auth=False) -> int` | 종료 코드(0/1) | — |

비공개: `_MARK`, `_mcp_version`, `_resolve`, `_tool_listing`, `_issue_token`.

## 데이터 흐름

`run` (`src/kiwoom_client/mcp/doctor.py:259-262`) → `diagnose` → `sys.stdout.write(report.render())` → `report.failed` 면 1.

`diagnose` (`doctor.py:159-256`):

1. 버전 줄(INFO) (`doctor.py:168`).
2. `mcp` 버전 (`doctor.py:169-179`): 미설치면 ERROR, major 가 2 가 아니면 ERROR, 아니면 OK 와 `mcp_ok=True`.
3. 키 존재 여부(`keys_present`, 공백 제외) (`doctor.py:181`).
4. 데모 판정 (`doctor.py:182-186`): `flags.demo or demo_from_env(env, have_keys)`. 잘못된 값이면 ERROR 후 `demo=False`.
5. env 보고 (`doctor.py:187-191`): `ENV_VARS` 마다 "설정됨/없음". 키 2개는 데모가 아닐 때 필수(없으면 ERROR), 나머지는 INFO. **값은 출력하지 않는다.**
6. 데모 OK 또는 키 없음 ERROR (`doctor.py:192-203`).
7. `_resolve` (`doctor.py:90-122`): `is_mock`(플래그 우선, `parse_bool`), mode, toolsets(`toolsets_all` → `None`), max_rows. 하나라도 실패하면 ERROR 를 남기고 보고서를 즉시 반환(`doctor.py:205-207`).
8. 가드 해석 (`doctor.py:209-215`): `is_mock = settings["is_mock"] or demo`, `read_only(dict(env))`(잘못된 값이면 ERROR 후 반환), `order_tools_allowed(is_mock, env=dict(env))`. 서버(`server.client_and_order_settings`)와 같은 함수를 쓰므로 판정이 일치한다.
9. 서버·모드·toolset·max_rows 보고 (`doctor.py:216-222`).
10. 주문 도구 상태 (`doctor.py:223-235`): 읽기 전용 → 데모 → 모의 → 실전+opt-in(**WARN**: 실제 주문이 나간다) → 실전+미설정 순.
11. `mcp_ok` 면 `_tool_listing` (`doctor.py:125-146`): `build_server(api=None, ...)` 로 서버를 오프라인 조립하고 등록된 `tools/list` 핸들러를 직접 호출해 도구 수와 JSON 직렬화 길이를 잰다. 네트워크 없음.
12. 인증 (`doctor.py:243-255`): 데모면 건너뜀, `check_auth` 가 아니면 건너뜀, 키 없으면 ERROR, 아니면 `asyncio.run(issue_token(...))` — `AsyncKiwoomAPI(...).login()` 후 `close()`(`doctor.py:149-156`). 실패는 예외 타입과 메시지를 ERROR 로 남긴다.

부수 효과: stdout 출력. `--check-auth` 일 때 키움 서버에 토큰 발급 요청 1회. 파일 쓰기 없음(`build_server` 는 `OrderPolicy()` 기본값으로 게이트를 만들며 감사 로그 경로가 없다).

## 의존 관계

- import: `kiwoom_client.__version__`, `kiwoom_client._env`(`ENV_APP_KEY`, `ENV_APP_SECRET`, `ENV_IS_MOCK`, `parse_bool`), `.demo`, `.guard`, `.modes`, `.response_size`, `.toolsets`. 지연 import: `mcp.types`, `.server.build_server`(`doctor.py:129-131`), `kiwoom_client.AsyncKiwoomAPI`(`doctor.py:150`).
- 이 모듈을 import 하는 곳: `src/kiwoom_client/mcp/cli.py:246`(지연). 테스트: `tests/test_mcp_doctor.py`, `tests/test_mcp_demo_cli.py`.

## 함수·클래스별 상세

### `Report` (`doctor.py:56-68`)
줄 목록과 렌더링. `failed` 는 ERROR 존재 여부.

### `Overrides` (`doctor.py:71-80`)
CLI 플래그. `toolsets_all` 은 명시적 `--toolsets all` 을 env 보다 우선시키기 위한 구분값이다.

### `_mcp_version` (`doctor.py:83-87`)
`importlib.metadata.version("mcp")`, 없으면 `None`.

### `_resolve` (`doctor.py:90-122`)
서버와 같은 우선순위로 설정을 해석한다. `KIWOOM_IS_MOCK` 은 `parse_bool` 로 엄격 해석.

### `_tool_listing` (`doctor.py:125-146`)
`app.get_request_handler("tools/list")` 로 핸들러를 꺼내 `handler.handler(None, PaginatedRequestParams())` 를 호출한다. `build_server` 의 핸들러가 컨텍스트를 쓰지 않는다는 점에 기대는 구현이다(주석 명시). `assert` 두 개로 형식을 확인한다.

### `_issue_token` (`doctor.py:149-156`)
토큰 발급만 하고 `logout`/`revoke` 를 부르지 않는다. 같은 앱키를 쓰는 데몬의 토큰을 폐기하지 않기 위해서다(레포 CLAUDE.md 의 "logout 은 데몬을 죽일 수 있다" 와 일치).

### `diagnose` / `run`
위 흐름 참고. `issue_token` 주입으로 테스트가 네트워크 없이 인증 분기를 검사한다.

## 동시성·오류 처리

동기 함수 안에서 `asyncio.run` 을 최대 두 번 호출한다(`_tool_listing`, 인증). 이미 이벤트 루프가 도는 컨텍스트에서 `diagnose` 를 부르면 `RuntimeError` 가 난다 — CLI 경로에서는 해당 없음. 인증 실패는 `except Exception` 으로 모두 보고로 바뀐다(`doctor.py:252`).

## 리뷰 소견

1. [Medium] `src/kiwoom_client/mcp/doctor.py:205-215` — doctor 는 `OrderPolicy.from_env` 와 `mask_from_env` 를 호출하지 않는다. 반면 서버 CLI 는 기동 전에 둘 다 검증하고 실패하면 종료한다(`src/kiwoom_client/mcp/cli.py:335-342`). 그래서 `KIWOOM_MCP_MAX_ORDER_AMOUNT=abc`, `KIWOOM_MCP_DUPLICATE_WINDOW=-1`, `KIWOOM_MCP_REQUIRE_CONFIRM=maybe`, `KIWOOM_MCP_ALLOWED_STOCKS=,`, `KIWOOM_MCP_MASK_ACCOUNTS=sometimes` 같은 값이 있으면 doctor 는 종료 코드 0 을 내지만 서버는 시작하지 않는다. "서버를 띄우지 않고 설정을 점검" 이라는 목적에 비춰 거짓 음성이다.
2. [Low] `src/kiwoom_client/mcp/doctor.py:37-47` — `ENV_VARS` 에 주문 정책 변수(`KIWOOM_MCP_REQUIRE_CONFIRM`, 한도 4종, `KIWOOM_MCP_DUPLICATE_WINDOW`, `KIWOOM_MCP_AUDIT_LOG`)와 `KIWOOM_MCP_MASK_ACCOUNTS` 가 없다. 실전+opt-in 상태에서 confirm 요구 여부·한도·감사 로그 경로가 보고되지 않아, 가장 위험한 구성에서 점검 정보가 가장 적다.
3. [Info] `src/kiwoom_client/mcp/doctor.py:235` — `KIWOOM_MCP_ALLOW_LIVE_ORDERS=1`(또는 `yes`)처럼 인식되지 않는 값이 설정된 경우에도 "미설정" 으로 보고한다. 가드는 정확히 `true` 만 받으므로 판정은 맞지만, 5번 줄에서 이 변수가 "설정됨" 으로 나온 뒤 "미설정" 이라고 말하는 셈이라 사용자가 혼동할 수 있다.
4. [Info] `src/kiwoom_client/mcp/doctor.py:238-241` — `_tool_listing` 은 `mcp_ok` 일 때만 돌지만 `build_server` import 중 다른 이유(예: 선택 의존성 누락)로 `ImportError` 가 나면 잡히지 않아 doctor 자체가 트레이스백으로 끝난다.

## 관련 테스트

- `tests/test_mcp_doctor.py` — 키 없을 때 실패, 값 미출력, 도구 수가 실제 서버 목록과 일치, 잘못된 값 오류, 가드 상태, 읽기 전용 우선, READ_ONLY 잘못된 값, 서버 플래그 적용, `mcp` major 불일치, `mcp` 미설치, 토큰 1회 발급·폐기 없음, 인증 실패, 키 없을 때 요청 없음.
- `tests/test_mcp_demo_cli.py` — `test_doctor_in_demo_needs_no_key_and_never_checks_auth`.
- 공백: 주문 정책 env·마스킹 env 의 잘못된 값(소견 1)을 doctor 가 잡는지 검사하는 테스트가 없다.
