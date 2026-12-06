# `src/kiwoom_client/mcp/orders/policy.py` — 코드 리뷰·데이터 흐름 명세

## 역할

MCP 서버의 주문 안전 설정을 `KIWOOM_MCP_*` 환경변수에서 읽어 불변 dataclass `OrderPolicy`로 만든다. `mcp` 패키지를 import하지 않으므로 CLI가 서버를 띄우기 전에 값을 싸게 검증할 수 있다(`src/kiwoom_client/mcp/orders/policy.py:3`). 모든 설정은 실주문 opt-in 가드 위에 검사를 **더하기만** 한다(`:4`). 잘못된 값은 추측하지 않고 `ValueError`를 던져 서버가 시작하지 않게 한다.

## 공개 인터페이스

| name | kind | signature | returns | raises |
|---|---|---|---|---|
| `REQUIRE_CONFIRM_ENV` | 상수 | `"KIWOOM_MCP_REQUIRE_CONFIRM"` | — | — |
| `DEFAULT_CONFIRM_TTL` | 상수 | `120` | — | — |
| `MAX_ORDER_AMOUNT_ENV` | 상수 | `"KIWOOM_MCP_MAX_ORDER_AMOUNT"` | — | — |
| `MAX_ORDER_QTY_ENV` | 상수 | `"KIWOOM_MCP_MAX_ORDER_QTY"` | — | — |
| `ALLOWED_STOCKS_ENV` | 상수 | `"KIWOOM_MCP_ALLOWED_STOCKS"` | — | — |
| `DAILY_ORDER_LIMIT_ENV` | 상수 | `"KIWOOM_MCP_DAILY_ORDER_LIMIT"` | — | — |
| `DUPLICATE_WINDOW_ENV` | 상수 | `"KIWOOM_MCP_DUPLICATE_WINDOW"` | — | — |
| `DEFAULT_DUPLICATE_WINDOW` | 상수 | `10` | — | — |
| `AUDIT_LOG_ENV` | 상수 | `"KIWOOM_MCP_AUDIT_LOG"` | — | — |
| `DEFAULT_AUDIT_LOG` | 상수 | `"~/.kiwoom-client/mcp-audit.jsonl"` | — | — |
| `OrderPolicy` | frozen dataclass | 필드 8개(아래) | — | — |
| `OrderPolicy.from_env` | classmethod | `(*, is_mock: bool, env: Mapping[str, str] \| None = None) -> OrderPolicy` | 정책 | `ValueError` |

`OrderPolicy` 필드(`:87-98`): `require_confirm: bool = True`, `confirm_ttl: int = 120`, `max_order_amount: int | None = None`, `max_order_qty: int | None = None`, `allowed_stocks: frozenset[str] | None = None`, `daily_order_limit: int | None = None`, `duplicate_window: int = 10`, `audit_log: str | None = None`. 기본값은 엄격한(실서버) 쪽이고, `None`은 "제한 없음"이다.

## 데이터 흐름

입력: `env`(없으면 `os.environ`)와 `is_mock`. 처리(`from_env`, `src/kiwoom_client/mcp/orders/policy.py:100-117`):

| 필드 | 파서 | 빈 값 | 유효 값 | 오류 |
|---|---|---|---|---|
| `require_confirm` | `_bool` `:41-43` | `not is_mock`(실서버 True, 모의 False) | `parse_bool`: `1/true/yes/y/on`, `0/false/no/n/off`(대소문자 무시) | 그 밖 → `ValueError` |
| `max_order_amount` | `_positive_int` `:46-52` | `None` | `,`·`_`를 뺀 양의 정수 | 0, 음수, 비숫자 → `ValueError` |
| `max_order_qty` | `_positive_int` | `None` | 위와 같음 | 위와 같음 |
| `allowed_stocks` | `_stocks` `:73-80` | `None` | `,`로 나눠 strip·대문자화한 집합 | 쉼표만 있을 때(코드 0개) → `ValueError` |
| `daily_order_limit` | `_positive_int` | `None` | 양의 정수 | 위와 같음 |
| `duplicate_window` | `_seconds` `:55-61` | `10` | 0 이상 정수(0 = 끔) | 비숫자 → `ValueError` |
| `audit_log` | `_audit_path` `:64-70` | `DEFAULT_AUDIT_LOG` | 경로 문자열. `off/false/0/no/none`이면 `None` | — |
| `confirm_ttl` | (환경변수 없음) | `120` | — | — |

출력: `OrderPolicy` 인스턴스. 부수 효과는 없다(환경 읽기만).

사용 지점:
- CLI가 시작 전에 한 번 검증한다: `src/kiwoom_client/mcp/cli.py:337`(`ValueError`면 오류를 출력하고 종료 코드 1).
- `run_server` 준비 단계에서 다시 읽는다: `src/kiwoom_client/mcp/server.py:463`. 데모 모드는 감사 로그가 비어 있으면 `"off"`로 바꾼 뒤 읽는다(`server.py:467-475`). 빈 값이면 기본 경로, 즉 실제 로그 파일에 쓰게 되기 때문이다.
- 게이트가 정책을 들고 검사한다(`src/kiwoom_client/mcp/orders/gate.py:148-152`).

## 의존 관계

- 가져오는 것: `os`, `dataclasses.dataclass`, `kiwoom_client._env.parse_bool`.
- 가져다 쓰는 곳(grep 확인):
  - `src/kiwoom_client/mcp/orders/confirm.py:27` — `DEFAULT_CONFIRM_TTL`
  - `src/kiwoom_client/mcp/orders/gate.py:26` — `OrderPolicy`
  - `src/kiwoom_client/mcp/server.py:41` — `AUDIT_LOG_ENV`, `OrderPolicy`
  - `src/kiwoom_client/mcp/cli.py:38` — `REQUIRE_CONFIRM_ENV`, `OrderPolicy`
  - 테스트: `tests/test_mcp_order_limits.py`, `tests/test_mcp_order_dedupe.py`, `tests/test_mcp_order_audit.py`, `tests/test_mcp_order_confirm.py`, `tests/test_mcp_order_fields.py`, `tests/test_mcp_order_checks.py`, `tests/test_mcp_order_safety_regression.py`

## 함수·클래스별 상세

### `_bool(env, name, default)` (`:41-43`)
값이 공백뿐이면 `default`, 아니면 `parse_bool(value, name)`. `parse_bool`은 모르는 값을 "실거래"로 조용히 해석하지 않고 `ValueError`를 던진다(`src/kiwoom_client/_env.py:72-84`).

### `_positive_int(env, name)` (`:46-52`)
strip한 뒤 `,`와 `_`를 지운다(`"1,000,000"`, `"1_000"` 허용). 비었으면 `None`. `isdigit()`가 아니거나 0 이하면 원래 값을 담은 `ValueError`. 경계: `isdigit()`는 `"²"` 같은 문자를 True로 보는데, 이때 `int()`가 일반 `ValueError`를 낸다. 결과적으로 `ValueError`라 CLI는 종료한다(메시지만 영문).

### `_seconds(env, name, default)` (`:55-61`)
strip만 한다(`,`·`_`는 지우지 않는다). `isdigit()`가 아니면 `ValueError`. 0은 허용한다(끔).

### `_audit_path(env)` (`:64-70`)
빈 값 → 기본 경로. `_OFF`(`:38`)에 들면 `None`. 그 밖은 원래 문자열이다(`~` 확장은 `AuditLog`가 한다).

### `_stocks(env, name)` (`:73-80`)
쉼표로 나눠 strip·대문자화한다. 코드 형식은 검증하지 않는다.

### `OrderPolicy` (`:83-98`)
frozen이므로 서버 수명 동안 바뀌지 않는다. 맨 `OrderPolicy()`는 엄격한 기본값(토큰 필수)이지만 감사 로그는 쓰지 않는다(`:96-97` 주석).

### `OrderPolicy.from_env` (`:100-117`)
위 표를 참고한다. `confirm_ttl`은 항상 기본값이다.

## 동시성·오류 처리

- 순수 함수와 불변 dataclass라 동시성 문제가 없다.
- 모든 파싱 오류는 `ValueError`로 나오고, CLI(`cli.py:335-342`)와 `run_server`가 시작을 거부한다. 잘못된 설정으로 느슨하게 도는 일은 없다.

## 리뷰 소견

1. **[Low] 허용 목록에 종목명을 넣으면 모든 주문이 조용히 막힌다** — `src/kiwoom_client/mcp/orders/policy.py:73-80`. `_stocks`는 형식을 검증하지 않는다. `KIWOOM_MCP_ALLOWED_STOCKS=삼성전자`로 설정하면 게이트가 `stk_cd`(코드)와 비교하므로(`src/kiwoom_client/mcp/orders/gate.py:191`) 모든 주문이 거부된다. fail-closed라 안전하지만, 시작할 때 "코드 형식이 아닌 항목"을 경고하거나 거부하면 설정 실수를 바로 알 수 있다.
2. **[Info] 숫자 파서끼리 허용 형식이 다르다** — `_positive_int`는 `,`·`_`를 허용하고(`:47`) `_seconds`는 허용하지 않는다(`:56`). 문서화돼 있다면 문제는 아니다.
3. **[Info] `confirm_ttl`은 환경변수로 바꿀 수 없다** — `src/kiwoom_client/mcp/orders/policy.py:88`, `:109-117`. 사용자 확인이 120초보다 오래 걸리는 흐름에서는 미리보기를 다시 불러야 한다. 의도된 고정값으로 보인다.
4. **[Info] `isdigit()` 기반 검사** — `:50`, `:59`. 유니코드 숫자에서 `int()`가 일반 `ValueError`를 내지만 결과는 시작 거부로 같다.

정책이 가드를 약하게 만드는 경로는 없다. 모든 필드가 검사를 더하는 방향이고, `require_confirm=false`도 원시 TR 도구에만 적용되며 고수준 도구는 항상 토큰을 요구한다(`src/kiwoom_client/mcp/orders/tools.py:153`).

## 관련 테스트

- `tests/test_mcp_order_limits.py` — `test_unset_means_no_limit`, `test_values`, `test_bad_value_refuses_to_start`.
- `tests/test_mcp_order_dedupe.py` — `test_default_is_ten_seconds`, `test_env`, `test_bad_value`.
- `tests/test_mcp_order_audit.py` — `test_default_path_when_unset`, `test_can_be_turned_off`, `test_custom_path`, `test_bare_policy_writes_nothing`.
- `tests/test_mcp_order_confirm.py` — `test_require_confirm`, `test_bad_value_refuses_to_start`, `test_build_server_default_is_strict`.
- 빈틈: `KIWOOM_MCP_ALLOWED_STOCKS`에 공백·소문자·중복이 섞인 입력, `_positive_int`의 `_` 구분자, 유니코드 숫자 입력을 다루는 테스트는 찾지 못했다.
