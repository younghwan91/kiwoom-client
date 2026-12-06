# `src/kiwoom_client/_errors.py` — 코드 리뷰·데이터 흐름 명세

## 역할

라이브러리 예외 계층의 뿌리 `KiwoomError` 와, 키움 오류 메시지를 해석하는 헬퍼 세 개(`parse_error_code`, `describe_server`, `error_hint`)를 둔다. 패키지 내부 import 가 하나도 없어 `auth`·`base`·`websocket`·`spec.validation` 어디서든 순환 import 없이 쓸 수 있다(`src/kiwoom_client/_errors.py:1-4`). 계층 전체의 공개 창구는 `kiwoom_client.errors` 다.

호출자: `src/kiwoom_client/auth.py:16`, `src/kiwoom_client/base.py:12`, `src/kiwoom_client/websocket.py:31`, `src/kiwoom_client/spec/validation.py:16`, `src/kiwoom_client/errors.py:31`, `src/kiwoom_client/cli.py:42`.

## 공개 인터페이스

| name | kind | signature | returns | raises |
|------|------|-----------|---------|--------|
| `KiwoomError` | class (`Exception`) | `KiwoomError(*args)` | — | — |
| `parse_error_code` | function | `parse_error_code(message: object) -> int \| None` | 4자리 오류코드 또는 None | 없음 |
| `describe_server` | function | `describe_server(base_url: str \| None) -> str \| None` | 서버 설명 문자열 또는 None | 없음 |
| `error_hint` | function | `error_hint(error_code: int \| None, return_code: object = None, base_url: str \| None = None) -> str \| None` | 한 줄 조언 또는 None | 없음 |

`__all__ = ["KiwoomError", "describe_server", "error_hint", "parse_error_code"]` (`src/kiwoom_client/_errors.py:10`). 비공개: `_ERROR_CODE`, `_PROD_HOST`, `_MOCK_HOST`, `_mismatch_hint`.

## 데이터 흐름

이 모듈은 상태가 없는 순수 함수 묶음이다. 네트워크·파일·환경변수·로깅·시간 의존이 없다.

전형적인 흐름(`base._check_return_code` 기준):

1. 키움 응답 `return_msg`, 예: `"인증에 실패했습니다[8005:Token이 유효하지 않습니다]"`.
2. `parse_error_code(return_msg)` — 정규식 `\[\s*(\d{4})\s*:`(`src/kiwoom_client/_errors.py:24`)로 대괄호 안 4자리 숫자를 뽑아 `8005` 를 돌려준다.
3. 예외 클래스가 `error_code` 속성에 저장한다(`src/kiwoom_client/base.py:47`, `src/kiwoom_client/auth.py:34`).
4. `error_hint(8005, return_code=3, base_url=...)` — 코드별 한 줄 조언을 만든다. 모의/실전 불일치 코드(8030/8031)와 인증 실패(8001/8002)는 `describe_server(base_url)` 로 "지금 어느 서버에 붙어 있는지" 를 덧붙인다.
5. 예외가 그 문자열을 `hint` 속성과 `str(exc)` 끝(`"\n  힌트: ..."`)에 붙인다(`src/kiwoom_client/base.py:61-66`, `src/kiwoom_client/auth.py:33-38`).

## 의존 관계

- import: 표준 `re` 뿐.
- 이 모듈을 import 하는 모듈: `auth.py`, `base.py`, `websocket.py`, `spec/validation.py`, `errors.py`, `cli.py`(Grep 확인).

## 함수·클래스별 상세

### `KiwoomError` — `src/kiwoom_client/_errors.py:13-19`

본문이 docstring 뿐인 `Exception` 하위 클래스다. `except KiwoomError` 하나로 API·토큰·WebSocket·파라미터 오류를 다 잡게 하는 공통 부모다. 기존 `except KiwoomAPIError`/`except Exception` 코드의 동작은 바뀌지 않는다.

### `_ERROR_CODE` — `src/kiwoom_client/_errors.py:24`

`\[\s*(\d{4})\s*:` — `[` 다음 공백 허용, 정확히 4자리, 공백, `:`. `[12345:...]`(5자리)나 `[8005]`(콜론 없음)는 잡지 않는다. `search` 라 메시지 안 첫 번째 일치를 쓴다.

### `parse_error_code(message)` — `src/kiwoom_client/_errors.py:27-32`

- 문자열이 아니면(`None`, dict 등) `None`. `KiwoomAuthError(*args)` 처럼 첫 인자가 무엇이든 들어올 수 있는 곳에서 안전하게 쓰려는 것이다.
- 반환 `int` — 선행 0 은 사라진다(키움 오류코드는 1xxx·8xxx 라 문제없음).

### `_PROD_HOST`/`_MOCK_HOST` — `src/kiwoom_client/_errors.py:35-36`

`"api.kiwoom.com"`, `"mockapi.kiwoom.com"`. 앞의 것이 뒤의 것의 부분 문자열이라 아래 함수들은 항상 모의 서버를 먼저 검사한다.

### `describe_server(base_url)` — `src/kiwoom_client/_errors.py:39-47`

- 빈 값/None → None.
- `mockapi.kiwoom.com` 포함 → `"모의투자 서버(mockapi.kiwoom.com, is_mock=True)"`.
- `api.kiwoom.com` 포함 → `"실전투자 서버(api.kiwoom.com, is_mock=False)"`.
- 그 밖(데모 URL, 사용자 지정 프록시) → `base_url` 그대로.
- 부분 문자열 검사라 `https://api.kiwoom.com.example` 같은 URL 도 실전으로 표시된다. 힌트 문구에만 쓰이므로 영향은 없다.

### `_mismatch_hint(base_url)` — `src/kiwoom_client/_errors.py:50-60`

8030/8031 용. 서버를 모르면 일반 문구, 알면 "지금 X 에 연결돼 있습니다. (반대쪽) 키라면 is_mock=... (KIWOOM_IS_MOCK) 로 바꾸세요." 를 만든다. `describe_server` 결과 문자열에 호스트명이 들어 있다는 점을 이용해 분기한다(54-59행). 모의 검사를 먼저 해서 부분 문자열 문제를 피한다.

### `error_hint(error_code, return_code=None, base_url=None)` — `src/kiwoom_client/_errors.py:63-110`

검사 순서와 결과:

| 순서 | 조건 | 힌트 요지 | 행 |
|-----|------|----------|----|
| 1 | 8030, 8031 | 모의/실전 키·서버 불일치 → `_mismatch_hint` | 72-73 |
| 2 | 8001, 8002 | 앱키·시크릿 확인, 키 종류와 `is_mock` 짝 + 현재 서버 | 74-79 |
| 3 | 8010 | 토큰 발급 IP 와 요청 IP 가 다름 (프록시·NAT) | 80-84 |
| 4 | 8040, 8050 | 단말기 인증 실패 — 포털에 등록한 IP 인지 | 85-89 |
| 5 | 8104 | 모의투자 미지원 API | 90-94 |
| 6 | 1700-1702 또는 `return_code == 5` | 호출 한도 — `rate_limit` 낮추기, 여러 프로세스 동시 호출 | 95-99 |
| 7 | 1901-1903 | 종목코드 확인, NXT/SOR 접미 형식 | 100-104 |
| 8 | 8005, 8003, 8103 또는 `return_code == 3` | 토큰 거부(자동 재발급 후에도 실패) | 105-109 |
| — | 그 밖 | `None` | 110 |

- "Hints only add advice — they never change which exception is raised." — 이 함수는 예외 클래스 선택(`base.api_error_class`)과 독립이다.
- `return_code` 를 `object` 로 받아 `==` 비교만 하므로 문자열 `"5"` 는 6번 조건에 걸리지 않는다. 키움은 정수로 보낸다.

## 동시성·오류 처리

상태가 없어 스레드 안전하다. 이 모듈의 함수는 예외를 던지지 않는다(정규식 검색과 문자열 연산만 한다).

## 리뷰 소견

- [Low] `src/kiwoom_client/_errors.py:105-109` — 8003/8005/8103·`return_code == 3` 힌트는 "자동 재발급 후에도 실패" 라고 단정한다. 그러나 `BaseClient` 에 `token_provider` 가 없을 때(수동 `access_token` 모드, `src/kiwoom_client/base.py:414-419` 조건 불충족)나 `max_retries=0` 일 때는 재발급을 시도하지 않고 바로 이 힌트가 붙는다. 토큰 발급 응답(`auth._store`)에서 `return_code` 3 이 오면 같은 문구가 붙는 것도 같은 문제다. 조언 자체(키 종류·폐기 여부 확인)는 여전히 유효하므로 혼란 수준이다.
- [Info] `src/kiwoom_client/_errors.py:43-46` — 부분 문자열 기반 서버 판별. 모의 호스트를 먼저 검사하는 순서가 정확성의 전제다. `src/kiwoom_client/_redact.py:36-41` 의 `server_label` 도 같은 순서를 지킨다. 두 곳이 같은 규칙을 따로 구현하고 있다.
- [Info] `src/kiwoom_client/_errors.py:24` — 4자리 고정. 키움이 다른 형식(`[ERR-8005]` 등)을 쓰면 `error_code` 가 `None` 이 되고 예외 클래스 선택이 `return_code` 폴백으로 내려간다(`src/kiwoom_client/base.py:129-134`). 이 경우에도 예외는 정상적으로 난다.

## 관련 테스트

- `tests/test_error_hints.py` — `describe_server`, 불일치 힌트(실전/모의 양쪽), 알려진 코드별 힌트, 모르는 코드는 None, 토큰 오류 힌트, 힌트가 붙은 `str(exc)`, 토큰 발급 응답·HTTP 오류 본문에서의 힌트, async 경로.
- `tests/test_errors.py` — `parse_error_code` 와 예외 클래스 매핑, `KiwoomError` 상속 관계.
- `tests/test_error_pickle.py` — 힌트가 붙은 예외의 pickle 왕복.
- 공백: `return_code` 가 문자열로 올 때, 대괄호 안 공백 변형(`[ 8005 :`)에 대한 명시적 테스트는 확인하지 못했다.
