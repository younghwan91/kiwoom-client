# `src/kiwoom_client/mcp/modes.py` — 코드 리뷰·데이터 흐름 명세

## 역할

서버의 `tools/list` 노출 모드(smart/full/discovery)를 정의하고 환경변수 `KIWOOM_MCP_MODE` 를 해석한다. `mcp` 패키지를 import 하지 않아 CLI 가 싸게 읽을 수 있다. 세 모드 모두 실주문 가드·toolset 필터가 이미 거른 같은 카탈로그에서 목록을 만들며, 모드는 도구를 숨길 수만 있고 되살릴 수 없다(모듈 docstring).

- `smart`(기본): 고수준 로컬 도구 + 메타 도구 3개.
- `full`: 카탈로그 전체(~180 TR 도구). 0.5.x 까지의 기본.
- `discovery`: 메타 도구 3개만.

## 공개 인터페이스

| name | kind | signature | returns | raises |
|---|---|---|---|---|
| `ENV_VAR` | 상수 | `"KIWOOM_MCP_MODE"` | — | — |
| `SMART` / `FULL` / `DISCOVERY` | 상수 | `"smart"` / `"full"` / `"discovery"` | — | — |
| `MODES` | 상수 | `tuple[str, ...] = (SMART, FULL, DISCOVERY)` | 기본값이 첫 번째 | — |
| `DEFAULT_MODE` | 상수 | `SMART` | — | — |
| `parse_mode` | 함수 | `(value: str \| None) -> str` | 소문자·공백 제거 값, 빈 값은 기본 | `ValueError`(알 수 없는 값) |
| `mode_from_env` | 함수 | `(env: Mapping[str, str] \| None = None) -> str` | env 해석 | `ValueError` |
| `discovery_from_env` | 함수 | `(env: Mapping[str, str] \| None = None) -> bool` | env 가 discovery 인지(구 호출자용) | — |

## 데이터 흐름

1. CLI: `--full`/`--discovery` 플래그가 없으면 `mode_from_env()` (`src/kiwoom_client/mcp/cli.py:327-333`), 잘못된 값이면 종료 1.
2. doctor: `flags.mode or parse_mode(env.get(ENV_VAR))` (`src/kiwoom_client/mcp/doctor.py:100`).
3. 서버: `run_server` 가 `mode or DEFAULT_MODE` 로 정하고(`src/kiwoom_client/mcp/server.py:393`), `build_server` 가 `MODES` 로 검증한 뒤(`src/kiwoom_client/mcp/server.py:137-138`) listing 과 호출 라우팅(`src/kiwoom_client/mcp/server.py:206-222`)에 쓴다.

주문 안전 관점: 모드는 listing 과 직접 호출 가능 여부만 바꾼다. smart/discovery 에서도 주문 TR 도구는 `call_tool` → `call_catalog_tool` → `OrderGate` 로 같은 검사를 받고, 가드가 뺀 도구는 어느 모드에서도 카탈로그에 없다.

부수 효과: env 읽기뿐.

## 의존 관계

- import: 표준 `os` 만.
- 이 모듈을 import 하는 곳: `src/kiwoom_client/mcp/server.py:37`, `src/kiwoom_client/mcp/cli.py:36-37`, `src/kiwoom_client/mcp/doctor.py:29-30`.

## 함수·클래스별 상세

### `parse_mode` (`src/kiwoom_client/mcp/modes.py:33-44`)
`(value or "").strip().lower()`. 빈 값 → `DEFAULT_MODE`. 오류 메시지는 한글이며 원래 값을 `repr` 로 보여 준다.

### `mode_from_env` (`modes.py:47-50`)
`parse_mode(source.get(ENV_VAR))`.

### `discovery_from_env` (`modes.py:53-56`)
값이 정확히 discovery 인지만 본다. 잘못된 값도 오류 없이 `False`. 현재 소스 코드에서는 호출하지 않고 `tests/test_mcp_discovery.py` 만 쓴다.

## 동시성·오류 처리

순수 함수. 오류는 `ValueError` 하나.

## 리뷰 소견

1. [Info] `src/kiwoom_client/mcp/modes.py:53-56` — `discovery_from_env` 는 "구 호출자용" 으로 남아 있으나 패키지 안에서 쓰는 곳이 없다. 공개 함수라 제거는 호환성 판단이 필요하다.
2. [Info] `src/kiwoom_client/mcp/modes.py:43` 와 `src/kiwoom_client/mcp/server.py:138` — 같은 검증의 오류 메시지가 한글/영어로 다르다. 경로가 달라(env/CLI 대 직접 호출) 실사용 혼동은 적다.

특이 사항 없음.

## 관련 테스트

- `tests/test_mcp_smart_mode.py` — 기본 smart, 대소문자·공백 무시, 알 수 없는 값, `build_server` 의 거부, smart 목록 구성·예산, 플래그·env.
- `tests/test_mcp_discovery.py` `test_env`(discovery_from_env), `test_flag_and_env_turn_it_on`.
- `tests/test_mcp_live_order_regression.py`(모드별 회귀), `tests/test_mcp_demo.py`, `tests/test_mcpb_bundle.py`.
- 공백: 특이 사항 없음.
