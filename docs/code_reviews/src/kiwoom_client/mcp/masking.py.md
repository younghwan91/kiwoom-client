# `src/kiwoom_client/mcp/masking.py` — 코드 리뷰·데이터 흐름 명세

## 역할

MCP 서버가 돌려주거나 기록하는 데이터에서 계좌번호를 가린다(끝 4자리만 남김). 어떤 키가 계좌번호인지는 TR 카탈로그에서 한글 필드명이 "계좌번호" 인 요청·응답 필드를 모아 정하므로, 나중에 추가되는 TR 도 목록 관리 없이 적용된다. `KIWOOM_MCP_MASK_ACCOUNTS=false` 로 끌 수 있다(기본 켜짐). 공개 레포·공개 패키지에서 계좌번호가 에이전트 컨텍스트나 로그로 새지 않게 하는 장치다.

## 공개 인터페이스

| name | kind | signature | returns | raises |
|---|---|---|---|---|
| `ENV_VAR` | 상수 | `"KIWOOM_MCP_MASK_ACCOUNTS"` | — | — |
| `mask_from_env` | 함수 | `(env: Mapping[str, str] \| None = None) -> bool` | 미설정 = `True` | `ValueError`(인식 못 하는 불리언) |
| `account_fields` | 함수(`lru_cache(1)`) | `() -> frozenset[str]` | 계좌번호를 담는 키 집합 | 카탈로그 로드 예외 |
| `mask_account` | 함수 | `(value: Any) -> Any` | `"1234567890"` → `"******7890"`; 비문자열·공백은 그대로 | — |
| `mask_accounts` | 함수 | `(value: Any) -> Any` | dict/list 를 깊이 복사하며 계좌 키 값만 마스킹 | — |

비공개: `_ALWAYS = {"acnt_no", "acctNo", "acnt_print", "9201"}`.

## 데이터 흐름

1. 설정: `run_server` 가 `mask_accounts is None` 이면 `mask_from_env()` (`src/kiwoom_client/mcp/server.py:390-391`). CLI 가 기동 전에 같은 함수로 값을 검증한다(`src/kiwoom_client/mcp/cli.py:339`). 꺼져 있으면 기동 로그에 경고 성격의 INFO 를 남긴다(`src/kiwoom_client/mcp/server.py:410-411`).
2. 응답 마스킹: `on_call_tool` 이 도구 결과(행 제한 이후, 데모 표식 이전)에 `mask_accounts(result)` 를 적용한다(`src/kiwoom_client/mcp/server.py:240-241`). 모든 도구(TR·로컬·메타 `call_tool`)의 결과가 같은 지점을 지난다.
3. 감사 로그 마스킹: `orders/audit.py` 가 주문 파라미터·응답 요약을 기록할 때 `mask_accounts` 를 쓴다(`src/kiwoom_client/mcp/orders/audit.py:27`). 이 경로는 env 설정과 무관하게 항상 적용되는지는 `audit.py` 리뷰 범위다.
4. `mask_accounts` (`src/kiwoom_client/mcp/masking.py:57-66`): dict 면 각 키가 `account_fields()` 에 있으면 `mask_account(v)`, 아니면 재귀. list 면 원소마다 재귀. 그 밖은 그대로.
5. `account_fields` (`masking.py:37-46`): `_ALWAYS` + 카탈로그 전 TR 의 `request`·`response` 필드 중 이름(공백 제거)이 "계좌번호" 인 필드 id. 최초 1회 계산 후 캐시.
6. `mask_account` (`masking.py:49-54`): 공백 제거 후 `"*" * (len-4) + 끝 4자리`.

부수 효과: 없음(입력을 바꾸지 않고 새 객체를 만든다).

## 의존 관계

- import: `kiwoom_client.spec`, `kiwoom_client._env.parse_bool`.
- 이 모듈을 import 하는 곳: `src/kiwoom_client/mcp/server.py:35-36`, `src/kiwoom_client/mcp/cli.py:34-35`, `src/kiwoom_client/mcp/orders/audit.py:27`.

## 함수·클래스별 상세

### `mask_from_env` (`masking.py:23-31`)
빈 값·공백은 기본(켜짐). `parse_bool` 로 엄격 해석.

### `_ALWAYS` (`masking.py:34`)
카탈로그와 무관하게 항상 가리는 키. `9201` 은 실시간 프레임의 계좌번호 필드 id.

### `account_fields` (`masking.py:37-46`)
`lru_cache(maxsize=1)`. 카탈로그는 패키지 데이터라 프로세스 중 바뀌지 않는다.

### `mask_account` (`masking.py:49-54`)
4자 이하 값은 별표 없이 그대로 나온다(`max(len-4, 0)`). 앞뒤 공백은 제거되어 반환된다.

### `mask_accounts` (`masking.py:57-66`)
키가 계좌 필드이면 그 값이 dict/list 여도 재귀하지 않고 `mask_account` 에 넘긴다 — 비문자열이므로 그대로 통과한다.

## 동시성·오류 처리

순수 함수. `account_fields` 의 최초 계산이 동시에 일어나도 결과가 같으므로 문제없다.

## 리뷰 소견

1. [Low] `src/kiwoom_client/mcp/masking.py:51` — 문자열이 아닌 값은 마스킹하지 않는다. 키움 REST 응답은 숫자도 문자열로 주므로 현재는 해당 없지만, 데모 백엔드나 intent 도구가 계좌번호를 정수로 만들어 계좌 키에 넣으면 그대로 노출된다. 계좌 키의 값이 dict/list 인 경우도 같다(`masking.py:62`).
2. [Info] `src/kiwoom_client/mcp/masking.py:54` — 4자 이하 값은 원문 그대로다. 계좌번호 필드에 그런 값이 올 일은 사실상 없다.
3. [Info] 마스킹은 키 이름 기반이다. 자유 텍스트(예: 키움 `return_msg` 안의 계좌번호)나 오류 메시지(`src/kiwoom_client/mcp/server.py:235` 의 `str(exc)`)는 가리지 않는다.
4. [Info] `src/kiwoom_client/mcp/masking.py:32-34` — `_ALWAYS` 정의가 함수 정의 뒤에 빈 줄 하나로 붙어 있다(PEP 8 상 두 줄). 동작과 무관.

## 관련 테스트

- `tests/test_mcp_mask_accounts.py` — 기본 마스킹, `call_tool` 경유 마스킹, 해제, env 해석, 잘못된 env, `run_server` 의 env 읽기.
- `tests/test_mcp_order_audit.py` — 감사 로그의 계좌번호 마스킹.
- 공백: 비문자열 계좌 값(소견 1)과 중첩 dict 안의 계좌 키에 대한 명시적 테스트는 확인되지 않았다.
