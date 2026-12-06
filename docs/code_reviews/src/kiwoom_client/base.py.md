# `src/kiwoom_client/base.py` — 코드 리뷰·데이터 흐름 명세

## 역할

키움 REST API 의 HTTP 계층이다. 동기 `BaseClient` 와 비동기 `AsyncBaseClient` 가 공통 부모 `_ClientCore` 위에서 다음을 처리한다.

- 서버 URL 결정(실전 `https://api.kiwoom.com` / 모의 `https://mockapi.kiwoom.com` / 사용자 지정).
- 요청 헤더(`api-id`, `cont-yn`, `next-key`, `authorization`) 조립.
- TR(api_id)별 토큰 버킷 rate limit(기본 1 req/s, burst 2).
- HTTP 429·`return_code 5` 백오프 재시도, HTTP 401·`return_code 3` 시 토큰 1회 재발급 후 재시도.
- 응답 헤더의 연속조회 키(`cont-yn`, `next-key`)를 본문에 접어 넣기, `request_all()` 자동 페이지네이션.
- `return_code != 0` 을 `KiwoomAPIError` 계층(오류코드별 하위 클래스 + 힌트)으로 바꾸기.

15개 엔드포인트 모듈이 공유하는 `ClientProtocol`, 응답 타입 변수 `ResponseT`, 예외 클래스 계층과 `api_error_class` 도 여기 있다.

호출자: 파사드(`src/kiwoom_client/__init__.py:183-194`, `src/kiwoom_client/__init__.py:434-444`), 모든 `domestic/*.py` 모듈(`ClientProtocol`, `ResponseT`), `_registry.py`, `spec/validation.py`, `errors.py`, MCP 서버(`mcp/server.py`, `mcp/orders/checks.py`, `mcp/intents/conditions.py` 가 `KiwoomAPIError` 사용).

## 공개 인터페이스

| name | kind | signature | returns | raises |
|------|------|-----------|---------|--------|
| `logger` | module constant | `logging.getLogger("kiwoom_client.base")` | — | — |
| `ResponseT` | TypeVar (covariant) | — | — | — |
| `KiwoomAPIError` | class (`KiwoomError`) | `KiwoomAPIError(code: int, message: str, response: dict \| None = None)` | — | — |
| `KiwoomAPIError.code`/`.message`/`.response`/`.error_code`/`.hint` | attributes | `int`/`str`/`dict \| None`/`int \| None`/`str \| None` | — | — |
| `KiwoomTokenError` | class (`KiwoomAPIError`) | 같음 | — | — |
| `KiwoomServerMismatchError` | class (`KiwoomTokenError`) | 같음 | — | — |
| `KiwoomRateLimitError` | class (`KiwoomAPIError`) | 같음 | — | — |
| `KiwoomRequestError` | class (`KiwoomAPIError`) | 같음 | — | — |
| `KiwoomStockNotFoundError` | class (`KiwoomRequestError`) | 같음 | — | — |
| `KiwoomUnsupportedError` | class (`KiwoomAPIError`) | 같음 | — | — |
| `api_error_class` | function | `api_error_class(return_code: Any, message: Any) -> type[KiwoomAPIError]` | 가장 구체적인 예외 클래스 | 없음 |
| `ClientProtocol` | Protocol (`Generic[ResponseT]`) | `request(resource_url, api_id, body=None, cont_yn="N", next_key="", extra_headers=None) -> ResponseT` | — | — |
| `_ClientCore.PROD_URL`/`MOCK_URL` | class constants | `"https://api.kiwoom.com"`, `"https://mockapi.kiwoom.com"` | — | — |
| `_ClientCore.DEFAULT_RATE_LIMIT`/`DEFAULT_RATE_BURST`/`DEFAULT_TIMEOUT` | class constants | `1.0`, `2`, `30.0` | — | — |
| `_ClientCore.TOKEN_ERROR_STATUSES`/`TOKEN_ERROR_RETURN_CODES` | class constants | `(401,)`, `frozenset({3})` | — | — |
| `access_token` (두 클라이언트 공통) | property (get/set) | `str \| None` | 수동 토큰 | — |
| `BaseClient` | class | `BaseClient(app_key, app_secret, base_url=None, is_mock=False, rate_limit=1.0, rate_burst=2, max_retries=3, retry_backoff=1.1, token_provider=None, *, timeout=30.0)` | — | — |
| `BaseClient.close`/`__enter__`/`__exit__` | methods | — | — | — |
| `BaseClient.request` | method | 위 `ClientProtocol.request` 와 같음 | `dict[str, Any]` | `KiwoomAPIError` 계열, `httpx.HTTPStatusError`, `httpx.TransportError`, `KiwoomAuthError`(토큰 발급 실패), `ValueError`(비 JSON) |
| `BaseClient.request_all` | method | `request_all(resource_url, api_id, body=None, data_key=None, max_pages=100) -> list[dict]` | 페이지 누적 리스트 | `request` 와 같음 |
| `AsyncBaseClient` | class | `BaseClient` 와 같은 시그니처, `token_provider: AsyncTokenProvider` | — | — |
| `AsyncBaseClient.aclose`/`__aenter__`/`__aexit__` | async methods | — | — | — |
| `AsyncBaseClient.request`/`request_all` | async methods | 동기판과 같음 | 동기판과 같음 | 동기판과 같음 |
| `token_provider` (공통) | attribute | `TokenProvider \| None` / `AsyncTokenProvider \| None` | — | — |

비공개: `_ERROR_CODE_CLASSES`, `_RETURN_CODE_CLASSES`, `_ClientCore`(와 `_build_headers`, `_check_return_code`, `_accumulate`), `KiwoomAPIError._with_hint`, `_current_token`.

## 데이터 흐름

### `BaseClient.request()` 한 번 (`src/kiwoom_client/base.py:327-431`)

입력: `resource_url`(예: `/api/dostk/stkinfo`), `api_id`(예: `ka10001`), `body`(엔드포인트 kwargs dict), `cont_yn`, `next_key`, `extra_headers`.

`attempt` 를 0 부터 `max_retries`(기본 3)까지 돈다. 요청별 플래그 `token_refreshed=False`.

1. **헤더 조립**(358-360행, `_build_headers` 210-228행): 매 시도마다 다시 만든다(토큰이 바뀌었을 수 있으므로). 토큰은 `_current_token()`(321-325행) — `token_provider` 가 있으면 `get_valid_token()`(필요 시 여기서 토큰 발급 네트워크 호출), 없으면 수동 `_access_token`. `extra_headers` 가 마지막에 덮어써서 기본 헤더(`authorization` 포함)도 바꿀 수 있다.
2. **Rate limit**(362-363행): `PerKeyRateLimiter.acquire(api_id)` — 같은 TR 이 몰리면 이 스레드에서 `time.sleep` 으로 기다린다. 재시도도 토큰을 소비한다.
3. **POST**(364행): `json=body or {}`. 전송 오류(`httpx.ConnectError`, `httpx.ReadTimeout` 등)는 재시도 없이 그대로 나간다 — 주문 TR 의 중복 전송을 피하는 결과가 된다.
4. **DEBUG 로그**(365-368행): api_id, 경로, 상태, 시도 번호. 헤더·본문은 남기지 않는다(17-20행 주석: 토큰은 헤더, 계좌번호는 본문에 실림).
5. **HTTP 429**(371-377행): 마지막 시도가 아니면 `retry_backoff * (attempt+1)` 초(1.1, 2.2, 3.3) 자고 재시도.
6. **HTTP 401**(380-389행): `token_provider` 가 있고, 이 요청에서 아직 재발급하지 않았고, 마지막 시도가 아니면 `refresh_token()` 후 즉시 재시도(대기 없음).
7. **상태 확인**(391행): 위에서 걸러지지 않은 4xx/5xx(마지막 시도의 429·401 포함)는 `httpx.HTTPStatusError`.
8. **본문 파싱**(392행): `resp.json()`.
9. **연속조회 헤더 접기**(399-402행): 본문에 `cont-yn`/`next-key` 가 없으면 응답 헤더 값(없으면 `"N"`, `""`)을 본문 dict 에 넣는다. 2026-09-12 에 발견된 "request_all 이 1페이지에서 멈춤" 버그의 수정이다(393-398행 주석). 결과적으로 모든 응답 dict 에 두 키가 추가된다.
10. **`return_code 5`**(405-411행): 키움의 "허용된 요청 개수 초과" 가 HTTP 200 으로 올 때도 429 와 같은 백오프 재시도.
11. **`return_code 3`**(414-423행): 토큰 거부가 HTTP 200 으로 올 때(2026-08-15 실서버 확인, 167-172행 주석) 6번과 같은 조건으로 1회 재발급·재시도.
12. **최종 판정**(425-427행): `_check_return_code(data, base_url)`(230-244행) — `return_code` 가 0 이 아니면 `api_error_class` 로 클래스를 고르고, `error_hint` 로 힌트를 붙여 던진다. 0 이면 dict 를 돌려준다.
13. 루프를 빠져나오면 `RuntimeError`(431행) — 마지막 시도는 항상 반환하거나 던지므로 타입 검사기용 가드다.

### `request_all()` (`src/kiwoom_client/base.py:433-464`)

1. `cont_yn="N"`, `next_key=""` 로 시작해 최대 `max_pages`(100)번 `request()`.
2. `_accumulate(resp, all_items, data_key)`(246-264행): `data_key` 가 응답에 있고 리스트면 원소를 이어 붙이고, **그 밖에는 응답 dict 전체를 한 원소로** 붙인다. 다음 페이지는 `cont_yn`/`cont-yn` 이 `"Y"` 이고 `next_key`/`next-key` 가 비지 않을 때만 `("Y", next_key)`.
3. 누적 리스트를 돌려준다. `max_pages` 에 도달하면 조용히 멈춘다.

### `AsyncBaseClient`

`request`(525-615행)와 `request_all`(617-641행)은 동기판과 같은 흐름이고 `time.sleep` → `asyncio.sleep`, 토큰·rate limit 호출이 `await` 다.

### 상태와 부수효과

- 상태: `app_key`, `app_secret`, `base_url`, `_access_token`(수동 모드), `_max_retries`, `_retry_backoff`, `_client`(httpx), `_rate_limiter`, `token_provider`.
- 네트워크: `base_url` 로 POST. 토큰 발급은 `token_provider` 쪽에서.
- 시간: 백오프 `time.sleep`/`asyncio.sleep`, rate limiter 의 `time.monotonic`.
- 로깅: `kiwoom_client.base` DEBUG(경로·상태·재시도·`return_code`). 헤더·본문·토큰은 없음.
- 파일·환경변수: 없음.

## 의존 관계

- import(패키지): `_errors.KiwoomError`/`error_hint`/`parse_error_code`(12행), `_redact.mask_secret`/`server_label`/`token_state`(13행), `auth.AsyncTokenProvider`/`TokenProvider`(14행), `rate_limiter.AsyncPerKeyRateLimiter`/`PerKeyRateLimiter`(15행). 외부: `httpx`.
- 이 모듈을 import 하는 모듈: `__init__.py:40`, `_registry.py:13`, `errors.py:33`, `spec/validation.py:17`, `domestic/*.py` 15개, `mcp/server.py`, `mcp/orders/checks.py`, `mcp/intents/conditions.py`(Grep 확인).

## 함수·클래스별 상세

### 예외 계층 — 27-102행

- `KiwoomAPIError.__init__`(43-51행): `str(exc)` 는 `"[code] message"`. `error_code` 는 `message` 에서 뽑는다. `hint` 는 처음엔 None.
- `__reduce__`(53-59행): 기본 pickle 이 `cls(*args)`(args 는 포맷된 문자열 하나)로 복원하려다 실패하는 것을 막고, 생성자 인자 `(code, message, response)` 로 만든 뒤 `__dict__` 와 `args`(힌트 포함 문자열)를 복원한다. 멀티프로세싱·Celery 에서 예외 전달을 위한 것.
- `_with_hint(hint)`(61-66행): 힌트가 있으면 `hint` 를 세팅하고 `args` 를 `"...\n  힌트: ..."` 로 바꿔 `self` 를 반환한다. `message` 는 원문 그대로 둔다.
- 하위 클래스(69-102행)는 본문이 없다. 클래스 선택만 다르다.

### `_ERROR_CODE_CLASSES` / `_RETURN_CODE_CLASSES` / `api_error_class` — 105-134행

| 조건 | 클래스 |
|------|--------|
| 오류코드 8003, 8005, 8010, 8103 | `KiwoomTokenError` |
| 8030, 8031 | `KiwoomServerMismatchError` |
| 1700, 1701, 1702 | `KiwoomRateLimitError` |
| 1501, 1504, 1505, 1511-1517, 1687 | `KiwoomRequestError` |
| 1901, 1902, 1903 | `KiwoomStockNotFoundError` |
| 8104, 8200 | `KiwoomUnsupportedError` |
| (오류코드 없음/미등록) `return_code` 3 | `KiwoomTokenError` |
| `return_code` 5 | `KiwoomRateLimitError` |
| 그 밖 | `KiwoomAPIError` |

메시지의 4자리 코드가 `return_code` 보다 우선한다. `return_code` 는 `int` 일 때만 본다.

### `ClientProtocol` — 137-149행

엔드포인트 모듈이 실제로 쓰는 `request()` 한 메서드만 정의한다. `BaseClient`, `AsyncBaseClient`, `ValidatingClient`, `spec._Recorder` 가 이 모양을 따른다.

### `_ClientCore` — 152-264행

- 생성자(174-191행): `base_url` 이 참이면 끝 `/` 제거 후 사용, 아니면 `is_mock` 으로 고른다. **`base_url` 을 주면 `is_mock` 은 무시된다.**
- `__repr__`(193-200행): `server=`, `base_url`, 가린 앱키, 시크릿 `****`, 토큰 `set`/`none`.
- `_build_headers`(210-228행), `_check_return_code`(230-244행), `_accumulate`(246-264행) — 위 흐름 참고. `_check_return_code` 는 `return_code` 가 없으면 0 으로 본다.

### `BaseClient` — 267-464행 / `AsyncBaseClient` — 467-641행

- 생성자: `httpx.Client(base_url, timeout)` / `httpx.AsyncClient`, `rate_limit` 이 None 이 아니면 `PerKeyRateLimiter(rate_limit, rate_burst)` / `AsyncPerKeyRateLimiter`.
- `close()`/`aclose()` 는 HTTP 클라이언트만 닫는다(토큰 제공자는 닫지 않음 — 파사드가 따로 닫는다, `src/kiwoom_client/__init__.py:307-310`).
- `request`, `request_all` — 위 흐름 참고.

## 동시성·오류 처리

- 동기 `BaseClient` 는 `httpx.Client`(스레드 안전)와 스레드 안전한 rate limiter·토큰 제공자를 쓰므로 여러 스레드에서 공유할 수 있다. `token_refreshed` 는 지역 변수라 요청별이다.
- 비동기판은 한 이벤트 루프 안에서 공유한다. `AsyncPerKeyRateLimiter` 가 같은 TR 을 직렬화하고 다른 TR 은 동시에 진행한다.
- 재시도 대상: HTTP 429, `return_code 5`(백오프), HTTP 401·`return_code 3`(요청당 1회 재발급). 재시도하지 않는 것: 전송 오류, 5xx, 그 밖의 `return_code`.
- `max_retries` 는 재시도 총 횟수이자 재발급 허용 조건(`attempt < self._max_retries`)이기도 하다 — `max_retries=0` 이면 토큰 재발급도 하지 않는다.
- 밖으로 나가는 예외: `KiwoomAPIError` 계열, `httpx.HTTPStatusError`(429/401 재시도 소진, 그 밖 4xx/5xx), `httpx.TransportError`, 토큰 제공자의 `KiwoomAuthError`, `resp.json()` 의 `ValueError`, 본문이 dict 가 아닐 때 `TypeError`/`AttributeError`.
- 이 모듈이 잡는 예외는 없다(조건 분기로만 재시도).

## 리뷰 소견

- [Low] `src/kiwoom_client/base.py:380-385`, `src/kiwoom_client/base.py:414-419` — 토큰 재발급 조건에 `attempt < self._max_retries` 가 들어 있어 `max_retries=0` 이면 만료 토큰 자동 복구가 꺼진다. 생성자 docstring 은 `max_retries` 를 "Automatic retries on HTTP 429 / return_code 5" 로만 설명한다(282행, `src/kiwoom_client/__init__.py:150`). rate-limit 재시도를 끄려고 0 을 준 사용자가 토큰 만료 시 `KiwoomTokenError` 를 받게 된다. 문서에 적거나 재발급 1회를 `max_retries` 와 분리하는 편이 낫다.
- [Low] `src/kiwoom_client/base.py:253-258` — `data_key` 를 지정했는데 응답에 그 키가 없으면 응답 dict 전체를 레코드로 붙인다. 마지막 빈 페이지에서 키움이 리스트 키를 빼고 보내면 `request_all` 결과에 성격이 다른 dict(`return_code`, `cont-yn` 등)가 섞인다. `data_key` 가 있으면 "키 없음 = 레코드 없음" 으로 보는 편이 호출자 기대(`list[record]`)에 맞다. 실서버가 이렇게 보내는지는 이 리뷰에서 확인하지 못했다.
- [Low] `src/kiwoom_client/base.py:457-464` — `max_pages` 에 걸려 멈춰도 경고가 없다. 연속조회가 남았는데 잘린 결과를 완전한 결과로 오해할 수 있다(예: `stock_list` 의 ka10099). DEBUG/WARNING 로그 한 줄이면 진단이 쉬워진다.
- [Low] `src/kiwoom_client/base.py:392` — 2xx 비 JSON 본문(점검 안내 HTML 등)은 `json.JSONDecodeError` 로 나가 `KiwoomError` 계층 밖이다. 본문이 JSON 배열이면 399행의 `data["cont-yn"] = ...` 에서 `TypeError` 가 난다.
- [Info] `src/kiwoom_client/base.py:364` — 재시도가 POST 를 다시 보낸다. 429/`return_code 5`/401/`return_code 3` 은 서버가 요청을 처리하지 않았다는 신호라 주문 TR 에서도 중복 주문 위험은 낮다. 전송 오류는 재시도하지 않아 "서버는 받았는데 응답이 끊긴" 경우의 중복 주문을 피한다. 의도된 설계로 보이며, 이 판단을 주석으로 남겨 두면 후속 변경(예: 타임아웃 재시도 추가)에서 실수를 막을 수 있다.
- [Info] `src/kiwoom_client/base.py:226-227` — `extra_headers` 가 `authorization`·`api-id` 까지 덮어쓸 수 있다. 패키지 안에서 `extra_headers` 를 실제 값으로 넘기는 곳은 없고, `ValidatingClient` 가 그대로 전달만 한다(`src/kiwoom_client/spec/validation.py:130`, Grep 확인). 사용자용 탈출구다.
- [Info] `src/kiwoom_client/base.py:399-402` — 모든 응답에 `cont-yn`/`next-key` 키가 추가된다. `spec/responses.py` 의 TypedDict 에는 이 키가 없지만 `total=False` 라 타입 문제는 없다. `to_dataframe` 등에서 열로 섞이지는 않는다(레코드 리스트만 쓰므로).

## 관련 테스트

- `tests/test_base.py` — URL 결정(실전/모의/사용자 지정), `access_token` property, 헤더 조립(토큰 유무), 컨텍스트 매니저, 성공·API 오류, 429 재시도, 본문·응답 헤더 기반 페이지네이션.
- `tests/test_token_refresh.py` — 401/`return_code 3` 재발급 1회, 제공자 없을 때 즉시 오류, 다른 오류코드는 재발급 안 함, 429 재시도 사이 토큰 갱신.
- `tests/test_errors.py` — 오류코드→클래스 매핑, `return_code` 폴백, `max_retries=0` 에서 429 가 `httpx.HTTPStatusError` 로 나오는지, async 도 같은 클래스.
- `tests/test_error_hints.py`, `tests/test_error_pickle.py` — 힌트와 pickle 왕복.
- `tests/test_async.py` — 비동기 성공·오류·429·401·페이지네이션·다른 TR 동시 진행.
- `tests/test_rate_limiter.py` — 기본 per-key limiter 와 `rate_limit=None`.
- `tests/test_timeout_logging.py` — 타임아웃 전달, DEBUG 로그에 비밀이 없고 기본 레벨에서 조용함.
- `tests/test_repr.py` — `repr` 마스킹.
- 공백: `max_pages` 도달, `data_key` 누락 페이지, 비 JSON 2xx 본문, `max_retries=0` 에서 토큰 만료(재발급 안 됨), 5xx 응답 처리에 대한 테스트는 확인하지 못했다.
