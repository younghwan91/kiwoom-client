# `src/kiwoom_client/mcp/demo.py` — 코드 리뷰·데이터 흐름 명세

## 역할

MCP 서버의 데모 모드 스위치(`--demo` / `KIWOOM_MCP_DEMO`)를 해석한다. 데모 모드에서 서버는 `AsyncKiwoomAPI.demo()` 로 돌며 가상 데이터·메모리 안 종이 주문만 쓰고 어디에도 연결하지 않는다. `KIWOOM_MCP_DEMO` 는 불리언 또는 `auto`(앱키·시크릿이 없을 때만 데모)를 받는다. Claude Desktop 번들은 `auto` 를 써서 설치 직후 바로 동작하고 키를 넣으면 실서버로 넘어간다.

## 공개 인터페이스

| name | kind | signature | returns | raises |
|---|---|---|---|---|
| `ENV_VAR` | 상수 | `"KIWOOM_MCP_DEMO"` | — | — |
| `AUTO` | 상수 | `"auto"` | — | — |
| `demo_from_env` | 함수 | `(env: Mapping[str, str] \| None = None, *, have_keys: bool = True) -> bool` | 미설정·빈 값 = `False`; `auto` = `not have_keys`; 그 밖은 `parse_bool` | `ValueError`(auto 도 불리언도 아님) |

## 데이터 흐름

1. `demo_from_env` (`src/kiwoom_client/mcp/demo.py:22-36`): env(기본 `os.environ`)에서 값을 읽어 strip. 비면 `False`, `auto`(대소문자 무시)면 `not have_keys`, 아니면 `parse_bool(value, ENV_VAR)`.
2. CLI: `demo = args.demo or demo_from_env(have_keys=bool(app_key and app_secret))` (`src/kiwoom_client/mcp/cli.py:288`). 데모면 키를 비우고 `is_mock=True` 로 `run_server(..., demo=True)`.
3. doctor: `flags.demo or demo_from_env(env, have_keys=keys_present)` (`src/kiwoom_client/mcp/doctor.py:183`).
4. 서버: `client_and_order_settings(demo=True)` 가 키를 쓰지 않는 데모 클라이언트를 만들고 `is_demo` 를 확인한다(`src/kiwoom_client/mcp/server.py:466-476`). 주문 도구는 모의투자처럼 등록되며(READ_ONLY 는 여전히 우선), 감사 로그는 기본 off.

주문 안전 관점: 데모 판정이 참이면 키움 서버에 닿는 클라이언트를 만들지 않으므로, 데모에서 등록되는 주문 도구는 실주문을 낼 수 없다. 판정이 거짓이면 일반 경로(실전 기본 + opt-in 가드)로 간다. `auto` 는 "키가 없을 때만" 이므로 키가 있는 실사용 환경을 데모로 바꾸지 않는다.

부수 효과: env 읽기뿐.

## 의존 관계

- import: `kiwoom_client._env.parse_bool`, 표준 `os`.
- 이 모듈을 import 하는 곳: `src/kiwoom_client/mcp/cli.py:30-31`, `src/kiwoom_client/mcp/doctor.py:25-26`. 테스트: `tests/test_mcpb_bundle.py`, `tests/test_mcp_demo_cli.py`.

## 함수·클래스별 상세

### `demo_from_env` (`demo.py:22-36`)
- `have_keys` 기본값이 `True` 라서 호출자가 인자를 빠뜨리면 `auto` 는 항상 `False`(데모 아님)로 해석된다 — 실서버 쪽으로 기우는 기본값이지만, 키가 없으면 CLI 가 어차피 키 누락으로 종료하므로 위험한 방향은 아니다.
- 키 존재 판단은 호출자 몫이다. CLI 는 `bool(app_key and app_secret)`(공백만 있는 값도 "있음"), doctor 는 `strip()` 후 판단한다.

## 동시성·오류 처리

순수 함수. 오류는 `ValueError` 하나(CLI·doctor 가 오류로 보고).

## 리뷰 소견

1. [Info] `src/kiwoom_client/mcp/cli.py:288` 와 `src/kiwoom_client/mcp/doctor.py:181` — `have_keys` 계산이 다르다. 키가 공백 문자열이면 CLI 는 "키 있음"(→ `auto` 가 데모 아님 → 공백 키로 실서버 기동 시도), doctor 는 "키 없음"(→ 데모)으로 판단해 두 결과가 갈린다. 이 모듈의 결함은 아니고 호출자 간 불일치다. 실제로 공백 키를 넣는 경우는 드물다.

특이 사항 없음.

## 관련 테스트

- `tests/test_mcp_demo_cli.py` — `--demo` 키 불필요, env 데모, 데모가 키보다 우선·경고, 잘못된 env 종료, 키 누락 안내에 데모 언급, 실모드는 demo 인자 없음, `test_auto_is_demo_only_without_keys`, doctor 데모.
- `tests/test_mcpb_bundle.py` — 번들의 `auto` 설정.
- `tests/test_mcp_demo.py` — 데모 서버 동작(설정·표식·종이 주문·READ_ONLY).
- 공백: 공백 키에서의 CLI/doctor 불일치(소견 1)는 테스트되지 않는다.
