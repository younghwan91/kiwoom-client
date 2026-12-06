# `src/kiwoom_client/mcp/guard.py` — 코드 리뷰·데이터 흐름 명세

## 역할

MCP 서버의 실주문 opt-in 가드다. 서버 기동 시 "주문 도구(order·credit_order TR 도구와 고수준 주문 도구)를 아예 등록할지" 를 결정한다. 등록 단계에서 빼므로 LLM 은 그 도구가 존재하는지도 모른다(설계 문서 "안전장치: 실주문 opt-in 가드"). 이 가드는 MCP 서버 경로에만 적용되고, 파이썬에서 `KiwoomAPI`/`AsyncKiwoomAPI` 를 직접 쓰는 경로는 막지 않는다(레포 CLAUDE.md 의 실계좌 위험 절과 일치). 레포 규칙상 이 가드를 없애거나 약하게 하는 변경은 하지 않는다.

## 공개 인터페이스

| name | kind | signature | returns | raises |
|---|---|---|---|---|
| `ENV_VAR` | 상수 | `"KIWOOM_MCP_ALLOW_LIVE_ORDERS"` | — | — |
| `READ_ONLY_ENV` | 상수 | `"KIWOOM_MCP_READ_ONLY"` | — | — |
| `live_orders_allowed` | 함수 | `(*, is_mock: bool, env: dict[str, str] \| None = None) -> bool` | 모의면 `True`, 실전이면 env 가 정확히 `"true"`(대소문자·앞뒤 공백 무시)일 때만 `True` | — |
| `read_only` | 함수 | `(env: Mapping[str, str] \| None = None) -> bool` | `KIWOOM_MCP_READ_ONLY` 파싱(미설정 = `False`) | `ValueError`(인식 못 하는 불리언) |
| `order_tools_allowed` | 함수 | `(*, is_mock: bool, env: Mapping[str, str] \| None = None) -> bool` | 읽기 전용이면 `False`, 아니면 `live_orders_allowed` | `ValueError`(READ_ONLY 파싱) |

## 데이터 흐름

`order_tools_allowed` (`src/kiwoom_client/mcp/guard.py:47-52`) 가 진입점이다.

1. `read_only(env)` (`guard.py:35-44`): `env`(기본 `os.environ`)의 `KIWOOM_MCP_READ_ONLY` 가 비어 있으면 `False`, 아니면 `parse_bool`(`true/false`, `1/0`, `yes/no`, `y/n`, `on/off`)로 엄격 해석. 인식 못 하는 값은 `ValueError` — 서버는 시작을 거부한다.
2. 읽기 전용이면 `False` 를 돌려 모의투자까지 포함해 주문 도구를 하나도 등록하지 않는다.
3. 아니면 `live_orders_allowed(is_mock=is_mock, env=None if env is None else dict(env))` (`guard.py:52`, 본체 `guard.py:23-32`):
   - `is_mock=True` 면 무조건 `True`(모의투자는 실체결이 없음).
   - 실전이면 `KIWOOM_MCP_ALLOW_LIVE_ORDERS` 를 `strip().lower() == "true"` 로만 비교. `1`, `yes`, `on`, 오타는 모두 `False`(fail-closed).

### 호출처와 주문 경로에서의 순서

- `server.client_and_order_settings` (`src/kiwoom_client/mcp/server.py:465`, 데모는 `474` 에서 `is_mock=True` 로) → `allow_live_orders` 가 `build_server` 에 전달되어 raw TR 주문 도구 필터(`src/kiwoom_client/mcp/server.py:143-145`)와 고수준 주문 도구 등록(`src/kiwoom_client/mcp/server.py:281-282`)을 결정한다. 같은 값이 `order_preview_tool(order_tools_enabled=...)` 에도 들어가 토큰 발급 여부를 정한다.
- `server.run_server` 가 기동 로그용으로 `read_only()` 를 다시 부른다(`src/kiwoom_client/mcp/server.py:412`).
- `cli.main` 이 기동 전 검증으로 `read_only()` 를 부른다(`src/kiwoom_client/mcp/cli.py:338`).
- `doctor.diagnose` 가 같은 함수로 상태를 보고한다(`src/kiwoom_client/mcp/doctor.py:211`, `215`).

전체 주문 안전 장치 중 이 모듈은 1단계(등록 여부)다. 2단계 이후(toolset 필터, listing 모드, 주문 게이트의 한도·중복·확인 토큰)는 "제거만" 할 수 있고 이 결정을 뒤집지 못한다.

부수 효과: 환경변수 읽기뿐. 쓰기·네트워크·로깅 없음.

## 의존 관계

- import: `kiwoom_client._env.parse_bool`, 표준 `os`.
- 이 모듈을 import 하는 곳: `src/kiwoom_client/mcp/server.py:32`(`order_tools_allowed`, `read_only`), `src/kiwoom_client/mcp/cli.py:32-33`(`ENV_VAR`, `READ_ONLY_ENV`, `read_only`), `src/kiwoom_client/mcp/doctor.py:27-28`. 문서상 참조: `annotations.py`, `tools.py`, `orders/__init__.py` docstring.

## 함수·클래스별 상세

### `live_orders_allowed` (`guard.py:23-32`)
`env` 타입 힌트가 `dict[str, str] | None` 로 다른 함수(`Mapping`)와 다르다. `order_tools_allowed` 가 `dict(env)` 로 바꿔 넘기는 이유다.

### `read_only` (`guard.py:35-44`)
공백만 있는 값도 미설정으로 본다.

### `order_tools_allowed` (`guard.py:47-52`)
READ_ONLY 가 opt-in 보다 우선한다. 데모 모드도 READ_ONLY 를 따른다(`tests/test_mcp_demo.py` `test_read_only_still_removes_order_tools`).

## 동시성·오류 처리

순수 함수(env 읽기만). 기동 시 1회 판정이므로 런타임에 env 를 바꿔도 이미 등록된 도구 집합은 변하지 않는다 — 설계 의도("서버 실행 시 한 번만 의식적으로 허용").

## 리뷰 소견

1. [Info] `src/kiwoom_client/mcp/guard.py:32` — opt-in 값은 정확히 `true` 만 인정하고, 인식되지 않는 값을 거부하지도 경고하지도 않는다. 다른 불리언 env(`KIWOOM_IS_MOCK`, `KIWOOM_MCP_READ_ONLY`, `KIWOOM_MCP_MASK_ACCOUNTS`)가 `parse_bool` 로 `1/yes/on` 을 받아들이고 오타는 기동 거부하는 것과 규칙이 다르다. 실패 방향이 "주문 도구 없음" 이라 안전하며 `tests/test_mcp_guard.py` `test_live_with_unrelated_env_value_is_blocked` 가 이 동작을 고정한다. 바꾼다면 `1/yes` 를 받아들이는 쪽이 아니라 인식 못 하는 값에 경고 로그를 남기는 쪽이 레포의 "가드를 약하게 하지 않는다" 원칙과 맞는다.
2. [Info] `src/kiwoom_client/mcp/guard.py:23` — `env` 타입 힌트 불일치(`dict` vs `Mapping`). 동작 영향 없음.

가드 로직 자체: 특이 사항 없음. 모의/실전 판정이 `is_mock` 인자 하나에 달려 있으므로, 그 값이 엄격하게 해석되는지(`cli.resolve_is_mock` 의 `parse_bool`)가 함께 중요하다 — 현재 엄격하다.

## 관련 테스트

- `tests/test_mcp_guard.py` — 모의 항상 허용, 실전 env 없음 차단, `true` 허용, 대소문자 무시, `false`·무관한 값 차단, 기본 `os.environ`.
- `tests/test_mcp_read_only.py` — 값 해석, 잘못된 값 거부, 읽기 전용이 모의·opt-in 보다 우선, 기존 가드 유지, 주문 도구 없음, 미리보기의 이유 안내.
- `tests/test_mcp_live_order_regression.py` `test_guard_decision`, `test_opt_in_exposes_order_tools_everywhere`, `tests/test_mcp_server.py`(가드에 따른 등록), `tests/test_mcp_toolsets.py` `test_naming_order_cannot_bypass_the_live_order_guard`, `tests/test_mcp_cli.py` `test_there_is_no_flag_that_enables_live_orders`.
- 레포 훅: `tests/test_live_order_guard_hook.py` 는 이 모듈이 아니라 `.claude/hooks/live_order_guard.py`(에이전트가 `KIWOOM_MCP_ALLOW_LIVE_ORDERS=true` 를 실행하지 못하게 막는 훅)를 검사한다.
- 공백: 특이 사항 없음.
