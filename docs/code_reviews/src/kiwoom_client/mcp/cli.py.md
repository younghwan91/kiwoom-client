# `src/kiwoom_client/mcp/cli.py` — 코드 리뷰·데이터 흐름 명세

## 역할

`kiwoom-client-mcp` 콘솔 스크립트(`pyproject.toml` `[project.scripts]`)의 진입점이다. 인자·환경변수를 해석해 (1) 클라이언트 설정 스니펫 출력(`config`), (2) 설정 점검(`doctor`), (3) stdio MCP 서버 실행(기본) 중 하나를 수행한다. `--help`·`--version`·`config` 는 `mcp` 패키지도 키도 없이 동작하도록 `mcp` 를 import 하는 모듈(`server`, `doctor`)을 지연 import 한다. 실주문 opt-in(`KIWOOM_MCP_ALLOW_LIVE_ORDERS`)을 켜는 CLI 옵션은 일부러 두지 않는다.

## 공개 인터페이스

| name | kind | signature | returns | raises |
|---|---|---|---|---|
| `resolve_is_mock` | 함수 | `(*, flag: bool, env: Mapping[str, str] \| None = None) -> bool` | `--mock` 이면 `True`, 아니면 `KIWOOM_IS_MOCK` 파싱 결과(미설정 = `False`) | `ValueError`(인식 못 하는 불리언) |
| `build_parser` | 함수 | `() -> argparse.ArgumentParser` | 서브커맨드 `config`/`doctor` 를 가진 파서 | — |
| `main` | 함수 | `(argv: Sequence[str] \| None = None) -> None` | 서버가 끝날 때까지 블록 | `SystemExit`(1: 설정 오류·키 없음·`mcp` 없음, doctor 결과 코드, argparse 오류 2) |

비공개: `_EPILOG`(`cli.py:44-74`), `_toolsets_arg`, `_max_rows_arg`, `_doctor`, `_print_config`.

## 데이터 흐름

`main` (`src/kiwoom_client/mcp/cli.py:274-371`):

1. `tolerate_legacy_encoding()` (`cli.py:276`) — 레거시 콘솔 인코딩(cp949 등)에서 출력 오류를 피한다.
2. `build_parser().parse_args(argv)` (`cli.py:277`). `--toolsets` 는 `_toolsets_arg` 로, `--max-rows` 는 `_max_rows_arg` 로 즉시 검증되어 잘못된 값은 argparse 사용 오류(종료 코드 2)가 된다.
3. `config` → `_print_config` 후 return (`cli.py:279-281`). 스니펫 본문은 stdout, 안내는 stderr.
4. `doctor` → `_doctor` 가 `sys.exit(run(...))` 로 종료 (`cli.py:282-283`).
5. 서버 실행 경로:
   - `KIWOOM_APP_KEY`/`KIWOOM_APP_SECRET` 를 `os.environ` 에서 읽는다(`cli.py:285-286`). 값은 어디에도 출력하지 않는다.
   - 데모 판정 (`cli.py:287-291`): `--demo` 또는 `demo_from_env(have_keys=...)`. 잘못된 `KIWOOM_MCP_DEMO` → 종료 1.
   - 데모면 키를 비우고 `is_mock=True` (`cli.py:293-301`), 키가 설정돼 있었으면 "쓰지 않는다" 경고를 stderr 에.
   - 실모드면 키가 둘 다 있어야 하고(`cli.py:303-310`), `resolve_is_mock(flag=args.mock)` 로 실전/모의를 정한다(`cli.py:312-316`). 기본은 **실전**.
   - toolsets: 플래그가 있으면 플래그(전체 집합이면 `None`), 없으면 `toolsets_from_env()` (`cli.py:317-325`).
   - mode: 플래그(`--full`/`--discovery`) 또는 `mode_from_env()` (`cli.py:327-333`).
   - fail-fast 검증 (`cli.py:335-342`): `OrderPolicy.from_env(is_mock)`, `read_only()`, `mask_from_env()` 를 미리 호출해 잘못된 값이면 서버를 띄우기 전에 종료 1. (`run_server` 가 같은 값을 다시 읽는다.)
   - max_rows: 플래그 또는 `max_rows_from_env()` (`cli.py:344-350`).
   - `from kiwoom_client.mcp.server import run_server` — `ImportError` 면 `pip install 'kiwoom-client[mcp]'` 안내 후 종료 1 (`cli.py:352-361`).
   - `run_server(...)` (`cli.py:363-371`). 데모일 때만 `demo=True` 키워드를 넘긴다.

주문 안전 관점: CLI 는 실주문 가드를 켜는 경로를 갖지 않는다. 가드 판정은 전적으로 `run_server` → `client_and_order_settings` → `guard.order_tools_allowed` 가 env 로 한다. `resolve_is_mock` 은 인식 못 하는 값(`"ture"` 등)을 실전으로 해석하지 않고 거부한다(`cli.py:97-108`).

부수 효과: stdout/stderr 출력, `sys.exit`. 네트워크는 `doctor --check-auth`(토큰 1회 발급)와 서버 실행 시에만.

## 의존 관계

- import: `kiwoom_client.__version__`, `kiwoom_client._console.tolerate_legacy_encoding`, `kiwoom_client._env.ENV_IS_MOCK`/`parse_bool`, `.client_config`(`CLIENTS`, `LAUNCHERS`, `render`), `.demo`, `.guard`, `.masking`, `.modes`, `.orders.policy`(`REQUIRE_CONFIRM_ENV`, `OrderPolicy`), `.response_size`, `.toolsets`. 지연 import: `.doctor`(`cli.py:246`), `.server`(`cli.py:353`).
- `.orders.policy` 를 최상위에서 import 하지만 그 모듈은 `mcp` 패키지를 요구하지 않아 `mcp` 없이 `--help` 가 동작한다(`tests/test_mcp_cli.py` `test_help_and_config_work_without_the_mcp_package`).
- 이 모듈을 import 하는 곳: `pyproject.toml`(`kiwoom-client-mcp = "kiwoom_client.mcp.cli:main"`), `src/kiwoom_client/mcp/__main__.py:3`, `src/kiwoom_client/mcp/server.py:481`, `mcpb/src/server.py:10`(Claude Desktop 번들).

## 함수·클래스별 상세

### `_EPILOG` (`cli.py:44-74`)
`--help` 하단 환경변수 설명. 주문 한도·감사 로그·읽기 전용·마스킹을 모두 나열하고 "이 CLI 에는 그 가드를 켜는 옵션이 없습니다" 로 끝난다. 한도 변수명 일부(`KIWOOM_MCP_MAX_ORDER_AMOUNT` 등)는 상수가 아니라 문자열로 하드코딩돼 있다.

### `_toolsets_arg` (`cli.py:77-84`)
`parse_toolsets` 를 감싸 `ValueError` 를 `ArgumentTypeError` 로 바꾼다. `"all"` 은 `None` 대신 전체 `frozenset(TOOLSET_NAMES)` 로 돌려, 명시적 `--toolsets all` 이 env 보다 우선하도록 구분한다. `main`·`_doctor`·`_print_config` 가 이 전체 집합을 다시 `None` 으로 바꾼다.

### `_max_rows_arg` (`cli.py:87-94`)
`parse_max_rows` 를 감싸고, 빈 문자열(`None`)도 거부한다.

### `resolve_is_mock` (`cli.py:97-108`)
`--mock` 이 우선. 아니면 `KIWOOM_IS_MOCK` 을 `parse_bool` 로 엄격 해석, 빈 값은 실전.

### `build_parser` (`cli.py:111-242`)
- 최상위: `--version`, `--mock`, `--demo`, `--toolsets`, 상호배타 `--full`/`--discovery`(`dest="mode"`), `--max-rows`.
- `config` 서브파서: `client`(CLIENTS 중 하나), 상호배타 `--mock`(기본, `config_mock=True`)/`--live`/`--demo`, `--toolsets`, 상호배타 `--full`/`--discovery`(`config_mode`), `--launcher`(uvx 기본). 서브파서 플래그는 `config_*` dest 를 써 최상위 플래그와 충돌하지 않는다.
- `doctor` 서브파서: `--check-auth`. 서버 옵션은 `doctor` 앞에 써야 한다(설명에 명시).

### `_doctor` (`cli.py:245-256`)
`doctor.Overrides` 를 만들어 `doctor.run(env=os.environ, ...)` 결과로 종료한다. `args.toolsets == set(TOOLSET_NAMES)` 비교는 `frozenset` 과 `set` 이 원소로 비교되므로 의도대로 동작한다.

### `_print_config` (`cli.py:259-271`)
toolsets 를 정렬 리스트로 바꿔 `render` 에 넘기고 note 는 stderr, body 는 stdout.

### `main` (`cli.py:274-371`)
위 데이터 흐름 참고.

## 동시성·오류 처리

- 단일 스레드 동기 코드. 모든 설정 오류는 `Error: ...` 를 stderr 에 쓰고 `sys.exit(1)`.
- `OrderPolicy.from_env` 검증은 `is_mock` 에 따라 기본 `require_confirm` 이 달라질 뿐 파싱 규칙은 같다.

## 리뷰 소견

1. [Info] `src/kiwoom_client/mcp/cli.py:335-342` — 기동 전 검증 대상에 `KIWOOM_MCP_ALLOW_LIVE_ORDERS` 는 없다. 이 변수는 `guard.live_orders_allowed` 가 정확히 `true` 일 때만 참으로 보므로 `1`/`yes`/`ture` 는 조용히 "꺼짐" 이 된다. 실패 방향이 안전(fail-closed)이라 위험은 없지만, 다른 불리언 env(`KIWOOM_IS_MOCK`, `KIWOOM_MCP_READ_ONLY`)는 잘못된 값을 거부하는 것과 규칙이 다르다. `tests/test_mcp_guard.py` `test_live_with_unrelated_env_value_is_blocked` 가 이 동작을 의도로 고정한다.
2. [Info] `src/kiwoom_client/mcp/cli.py:370` — `**({"demo": True} if demo else {})` 는 실모드에서 `demo` 키워드를 아예 넘기지 않는다. `tests/test_mcp_demo_cli.py` `test_real_mode_does_not_pass_demo` 가 이를 검사하므로 의도된 형태다. 읽는 사람에게는 낯선 표현이다.
3. [Info] `src/kiwoom_client/mcp/cli.py:60-66` — 한도·감사 로그 변수명이 `orders.policy` 상수(`MAX_ORDER_AMOUNT_ENV` 등) 대신 문자열 리터럴이다. 이름이 바뀌면 도움말만 어긋날 수 있다.

특이 사항: 키 값은 어느 경로에서도 출력되지 않고, 키 누락·잘못된 env 는 서버 기동 전에 종료한다(설계 문서 "필수 환경변수 누락 시 기동 시점에 즉시 종료" 와 일치).

## 관련 테스트

- `tests/test_mcp_cli.py` — 버전, 도움말의 가드 문구, `python -m` 진입, `mcp` 없이 help/config, `mcp` 없을 때 안내, 키 누락, 기본 실전·전체 toolset, `--toolsets all` 우선, 잘못된 toolset/주문 env/READ_ONLY env 종료, 실주문을 켜는 플래그 부재, config 스니펫 전반.
- `tests/test_mcp_demo_cli.py` — `--demo`/env 데모, 데모가 키보다 우선, auto, doctor 데모.
- `tests/test_mcp_is_mock_env.py` — `resolve_is_mock` 파싱.
- `tests/test_mcp_smart_mode.py`, `tests/test_mcp_discovery.py`, `tests/test_mcp_response_size.py` — 모드·max_rows 플래그/env.
- `tests/test_mcp_doctor.py` — `doctor` 경유.
- `tests/test_mcpb_bundle.py`, `tests/test_mcp_packaging.py` — 번들·콘솔 스크립트 연결.
- 공백: `KIWOOM_MCP_MASK_ACCOUNTS` 잘못된 값으로 `main` 이 종료하는 경로(`cli.py:339`)를 CLI 수준에서 검사하는 테스트는 확인되지 않았다(`test_mcp_mask_accounts.py` 는 `mask_from_env` 단위만 본다).
