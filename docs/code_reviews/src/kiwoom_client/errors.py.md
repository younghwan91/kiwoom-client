# `src/kiwoom_client/errors.py` — 코드 리뷰·데이터 흐름 명세

## 역할

kiwoom-client 가 일부러 던지는 모든 예외를 한곳에서 재수출하는 공개 창구다. 예외 클래스는 각자 정의된 모듈(`_errors`, `auth`, `base`, `spec.validation`, `websocket`)에 있고, 이 파일은 import 와 `__all__` 만 갖는다. 모듈 docstring 이 계층 전체를 트리로 보여 준다(`src/kiwoom_client/errors.py:1-27`).

```
KiwoomError
├── KiwoomAuthError              토큰 발급·폐기 실패 (/oauth2/*)
├── KiwoomWebSocketError         WebSocket 로그인·프로토콜 실패
├── KiwoomParamError             요청 필드 불일치 (validate_params="error", 보내기 전)
└── KiwoomAPIError               return_code != 0
    ├── KiwoomTokenError         토큰 거부 (return_code 3; 8003/8005/8010/8103)
    │   └── KiwoomServerMismatchError  모의/실전 키·토큰 불일치 (8030/8031)
    ├── KiwoomRateLimitError     호출 한도 초과 (return_code 5; 1700-1702)
    ├── KiwoomRequestError       잘못된 요청 파라미터·헤더 (15xx, 1687)
    │   └── KiwoomStockNotFoundError  종목코드 없음 (1901-1903)
    └── KiwoomUnsupportedError   모의투자·법인 미지원 API (8104/8200)
```

docstring 의 약속: 하위 클래스는 이미 던지던 `KiwoomAPIError` 를 **좁히기만** 하므로 기존 `except KiwoomAPIError` 가 그대로 잡는다. 재시도 후에도 남은 HTTP 실패(429, 재발급 후 401)는 여전히 `httpx.HTTPStatusError` 로 나간다.

호출자: `src/kiwoom_client/__init__.py:42-52`(재수출을 다시 최상위로). 사용자 코드의 `from kiwoom_client.errors import ...`.

## 공개 인터페이스

| name | kind | 정의 위치 | 비고 |
|------|------|----------|------|
| `KiwoomError` | class | `src/kiwoom_client/_errors.py:13` | 뿌리 |
| `KiwoomAuthError` | class | `src/kiwoom_client/auth.py:23` | `error_code`, `hint` |
| `KiwoomWebSocketError` | class | `src/kiwoom_client/websocket.py:78` | — |
| `KiwoomParamError` | class (`KiwoomError`, `ValueError`) | `src/kiwoom_client/spec/validation.py:31` | `api_id`, `problems` |
| `KiwoomParamWarning` | class (`UserWarning`) | `src/kiwoom_client/spec/validation.py:45` | `KiwoomError` 가 아님 |
| `KiwoomAPIError` | class | `src/kiwoom_client/base.py:27` | `code`, `message`, `response`, `error_code`, `hint` |
| `KiwoomTokenError` | class | `src/kiwoom_client/base.py:69` | — |
| `KiwoomServerMismatchError` | class | `src/kiwoom_client/base.py:77` | — |
| `KiwoomRateLimitError` | class | `src/kiwoom_client/base.py:83` | — |
| `KiwoomRequestError` | class | `src/kiwoom_client/base.py:89` | — |
| `KiwoomStockNotFoundError` | class | `src/kiwoom_client/base.py:95` | — |
| `KiwoomUnsupportedError` | class | `src/kiwoom_client/base.py:99` | — |
| `api_error_class` | function | `src/kiwoom_client/base.py:123` | `(return_code, message) -> type[KiwoomAPIError]` |
| `parse_error_code` | function | `src/kiwoom_client/_errors.py:27` | `(message) -> int \| None` |

`__all__`(`src/kiwoom_client/errors.py:46-61`)에 위 14개 이름이 알파벳순으로 있다.

## 데이터 흐름

런타임 로직이 없다. import 시점에 다섯 모듈을 로드하고(31-44행) 이름을 다시 내보낸다. 부수효과: 이 모듈 import 가 `base`(→ `auth`, `rate_limiter`, httpx), `spec.validation`(→ `spec` 패키지; 카탈로그 JSON 은 함수 호출 전까지 읽지 않음), `websocket`(→ websockets 라이브러리)을 함께 로드한다. 네트워크·파일·환경변수·로깅은 없다.

## 의존 관계

- import(패키지): `_errors.KiwoomError`/`parse_error_code`(31행), `auth.KiwoomAuthError`(32행), `base` 의 예외 7종과 `api_error_class`(33-42행), `spec.validation.KiwoomParamError`/`KiwoomParamWarning`(43행), `websocket.KiwoomWebSocketError`(44행).
- 이 모듈을 import 하는 모듈: `src/kiwoom_client/__init__.py:42`(Grep 확인).

## 함수·클래스별 상세

정의가 없다. 줄 구성:

- 1-27행: docstring(계층 트리, 하위 호환 설명, 키움 오류코드 출처 URL).
- 29행: `from __future__ import annotations`.
- 31-44행: 재수출 import.
- 46-61행: `__all__`.

## 동시성·오류 처리

해당 없음. import 순서상 `base` → `auth` 가 먼저 로드되고, `spec.validation` 이 `base` 를 import 하므로 순환은 없다(`base` 는 `spec` 을 import 하지 않음).

## 리뷰 소견

- [Info] `src/kiwoom_client/errors.py:13` — 트리의 `KiwoomRequestError ... (15xx, 1687)` 는 15xx 전체처럼 읽히지만, 실제 매핑은 1501, 1504, 1505, 1511-1517 만이다(`src/kiwoom_client/base.py:109-112`). 그 밖의 15xx 는 일반 `KiwoomAPIError` 로 나온다. 문서가 범위를 조금 넓게 말한다.
- [Info] `src/kiwoom_client/errors.py:10` — 트리의 `KiwoomTokenError` 설명에 8010 이 있고 실제 매핑(`src/kiwoom_client/base.py:106`)에도 있다. 그런데 8010 의 힌트는 "토큰 발급 IP 와 요청 IP 가 다름"(`src/kiwoom_client/_errors.py:80-84`)이라 자동 재발급으로 해결되지 않는 경우다. `return_code` 가 3 이면 재발급·재시도를 한 번 시도한 뒤 `KiwoomTokenError` 가 난다. 동작은 맞고 분류만 참고용이다.
- [Info] `KiwoomParamWarning` 은 `UserWarning` 하위라 `KiwoomError` 트리 밖이다. 트리 그림에 없지만 `__all__` 에는 있다. 경고 클래스라 맞는 위치다.
- [Info] `src/kiwoom_client/errors.py:23-24` — "HTTP failures that survive the built-in retries (429, 401 after a refresh) still surface as `httpx.HTTPStatusError`". 전송 오류(`httpx.TransportError`)와 비 JSON 본문의 `ValueError` 도 계층 밖으로 나간다(`src/kiwoom_client/base.py:364`, `src/kiwoom_client/base.py:392`). docstring 에 함께 적어 두면 "`except KiwoomError` 면 다 잡힌다" 는 오해를 줄인다.

## 관련 테스트

- `tests/test_errors.py` — 모든 클래스가 `KiwoomError`·`KiwoomAPIError` 하위인지, 오류코드별 클래스, `parse_error_code`, `max_retries=0` 의 429 → `httpx.HTTPStatusError`, async 동일성.
- `tests/test_error_hints.py` — 힌트 문자열.
- `tests/test_error_pickle.py` — 모든 API 오류 클래스·`KiwoomParamError`·그 밖 오류의 pickle·copy 왕복(`test_every_api_error_class_is_covered`).
- `tests/test_validate_params.py` — `KiwoomParamError`/`KiwoomParamWarning`.
- `tests/test_troubleshooting_doc.py` — 문서의 오류 설명과 코드가 맞는지.
- 공백: 이 모듈 자체의 `__all__` 과 docstring 트리가 일치하는지 자동 확인하는 테스트는 확인하지 못했다.
