# `src/kiwoom_client/__init__.py` — 코드 리뷰·데이터 흐름 명세

## 역할

패키지 최상위이자 사용자가 가장 먼저 만나는 파사드다. 두 클래스를 정의한다.

- `KiwoomAPI` — 동기 파사드. `BaseClient`(HTTP), `KiwoomAuth`(토큰), 선택적 `ValidatingClient`(요청 필드 검증), `StockCache`(종목 목록 캐시)를 묶고, `_registry.ModuleRegistry` 로 15개 엔드포인트 모듈(`api.account`, `api.order`, ...)을 노출한다.
- `AsyncKiwoomAPI` — 같은 표면의 asyncio 판.

그 밖에 `__version__`(설치 메타데이터에서 읽음)과, 예외·코드 Enum·파싱·틱 산술·WebSocket 등 자주 쓰는 이름의 재수출(`__all__`)을 맡는다.

**실계좌 위험**: 생성자 기본값 `is_mock=False` 는 실서버다(`src/kiwoom_client/__init__.py:172`, `src/kiwoom_client/__init__.py:423`). 키를 넣고 `api.order.*`/`api.credit_order.*` 를 부르면 그대로 실주문이 나간다. 이 파일에는 주문 가드가 없다(가드는 MCP 서버 경로에만 있다 — CLAUDE.md).

호출자: 사용자 코드, CLI(`src/kiwoom_client/cli.py:113`), MCP 서버(`mcp/server.py`, `mcp/doctor.py` — `AsyncKiwoomAPI`, `__version__`), `mcp/cli.py`(`__version__`).

## 공개 인터페이스

### 재수출 (`__all__`, 88-120행)

`AsyncKiwoomAPI`, `Exchange`, `KiwoomAPI`, `KiwoomAPIError`, `KiwoomAuthError`, `KiwoomError`, `KiwoomParamError`, `KiwoomParamWarning`, `KiwoomRateLimitError`, `KiwoomRequestError`, `KiwoomServerMismatchError`, `KiwoomStockNotFoundError`, `KiwoomTokenError`, `KiwoomUnsupportedError`, `KiwoomWebSocket`, `KiwoomWebSocketError`, `OrderType`, `__version__`, `add_ticks`, `extract_records`, `is_on_tick`, `normalize`, `ohlcv_rows`, `round_to_tick`, `round_up_to_tick`, `tick_size`, `ticks_between`, `ticks_in`, `to_dataframe`, `to_number`, `to_ohlcv`.

import 는 되지만 `__all__` 밖인 이름: `AsyncKiwoomAuth`, `KiwoomAuth`, `AsyncBaseClient`, `BaseClient`, `ClientProtocol`, `StockListMarket`, `ValidatingClient`, `resolve_mode`, `resolve_credentials`, `DEFAULT_MARKETS`, `STOCK_LIST_*`, `StockCache`, `pick_stock_code`, `search_stocks`, `ModuleRegistry`, `mask_secret`, `server_label`, `token_state`.

### `KiwoomAPI` (133-384행)

| name | kind | signature | returns | raises |
|------|------|-----------|---------|--------|
| `KiwoomAPI` | class (`ModuleRegistry[dict[str, Any]]`) | `KiwoomAPI(app_key, app_secret, base_url=None, is_mock=False, rate_limit=1.0, rate_burst=2, max_retries=3, retry_backoff=1.1, expiry_margin=60.0, validate_params=False, *, timeout=30.0, token_cache=None)` | — | `ValueError`(`validate_params` 오타) |
| `from_env` | classmethod | `from_env(env_file=None, *, is_mock=None, **kwargs) -> Self` | 클라이언트 | `ValueError`, `FileNotFoundError` |
| `demo` | classmethod | `demo(*, seed: int \| None = None, validate_params=False) -> Self` | 데모 클라이언트 | — |
| `is_demo` | property | `-> bool` | | |
| `demo_backend` | property | `-> DemoBackend \| None` | | |
| `__repr__` | method | `-> str` | 서버·URL·가린 앱키·토큰 상태 | |
| `login` | method | `login() -> dict[str, Any]` | 토큰 응답 | `KiwoomAuthError` |
| `logout` | method | `logout() -> dict[str, Any]` | 폐기 응답 | `RuntimeError`("Not logged in"), `KiwoomAuthError` |
| `close` | method | `close() -> None` | | |
| `__enter__`/`__exit__` | methods | 컨텍스트 매니저(종료 시 `close`) | | |
| `create_websocket` | method | `create_websocket() -> KiwoomWebSocket` | WS 클라이언트(연결 전) | `KiwoomAuthError` |
| `stock_list` | method | `stock_list(markets=DEFAULT_MARKETS, *, refresh=False, cache_ttl=None) -> list[dict]` | ka10099 레코드 | `KiwoomAPIError` 등 |
| `find_stock` | method | `find_stock(query, *, markets=..., limit=10, refresh=False, cache_ttl=None) -> list[dict]` | 순위순 레코드 | 위와 같음 |
| `stock_code` | method | `stock_code(name, *, markets=..., refresh=False, cache_ttl=None) -> str` | 종목코드 | `LookupError` 등 |
| (상속) `describe`, 15개 모듈 property | | `src/kiwoom_client/_registry.py` 참고 | | |

### `AsyncKiwoomAPI` (387-584행)

`KiwoomAPI` 와 같은 표면. 차이: `login`/`logout`/`close`/`create_websocket`/`stock_list`/`find_stock`/`stock_code` 가 `async`, 컨텍스트 매니저가 `__aenter__`/`__aexit__`, 모듈 메서드가 awaitable 을 돌려준다.

### 기타

| name | kind | 비고 |
|------|------|------|
| `__version__` | str | `importlib.metadata.version("kiwoom-client")`, 미설치 소스 트리면 `"0.0.0"`(82-86행) |
| `_with_validation` | private function | `(client, validate_params) -> ClientProtocol` (127-130행) |
| `_SyncT`, `_AsyncT`, `_R` | TypeVar | classmethod 반환 타입용(122-124행) |

## 데이터 흐름

### 생성 (`KiwoomAPI.__init__`, 167-199행)

1. `BaseClient(app_key, app_secret, base_url, is_mock, rate_limit=..., ...)` — URL 결정, httpx 클라이언트, per-TR limiter(183-187행).
2. `_with_validation(base_client, validate_params)` — `resolve_mode` 가 `None` 이면 그대로, `"warn"`/`"error"` 면 `ValidatingClient` 로 감싼다(188행, 127-130행). 엔드포인트 모듈은 이 `self._client` 를 쓴다.
3. `KiwoomAuth(app_key, app_secret, base_client.base_url, expiry_margin, timeout, token_cache)` — 토큰 엔드포인트를 REST 와 같은 서버로(189-192행).
4. `base_client.token_provider = self._auth`(194행) — 이후 모든 요청이 토큰을 자동으로 받고, 만료·거부 시 재발급한다.
5. `_is_mock`, `StockCache()`, `_demo_backend=None`, `_init_modules()`(195-199행).

생성자는 네트워크를 쓰지 않는다. 첫 엔드포인트 호출에서 토큰이 발급된다.

### 엔드포인트 호출 (`api.stock_info.basic_stock_info(stk_cd="005930")`)

1. `_registry` property 가 모듈 인스턴스(`StockInfo(self._client)`)를 지연 생성.
2. 모듈이 `self._client.request("/api/dostk/stkinfo", "ka10001", {"stk_cd": "005930"}, "N", "")`.
3. (`validate_params` 켜짐) `ValidatingClient.request` 가 카탈로그와 대조 — `"error"` 면 `KiwoomParamError` 로 보내기 전에 중단.
4. `BaseClient.request` — 토큰(`KiwoomAuth.get_valid_token`), rate limit, POST, 재시도, `return_code` 검사(`src/kiwoom_client/base.py` 리뷰 참고).
5. 응답 dict(본문 + `cont-yn`/`next-key`).

### `from_env` (201-237행)

`resolve_credentials(env_file, is_mock=is_mock)`(`src/kiwoom_client/_env.py:91-147`) → `KIWOOM_TOKEN_CACHE` 가 있으면 `kwargs.setdefault("token_cache", ...)`(명시 인자가 이김) → `cls(app_key, app_secret, is_mock=..., **kwargs)`. `KIWOOM_IS_MOCK` 미설정이면 실서버 + WARNING.

### `demo` (239-264행)

`cls("demo-app-key", "demo-app-secret", base_url=DEMO_BASE_URL, rate_limit=None, validate_params=...)` 로 만든 뒤 `DemoBackend(seed).attach(api)` 가 `_base_client._client` 와 `_auth._client` 를 in-process 전송(`httpx` transport)으로 바꾼 클라이언트로 교체한다(`src/kiwoom_client/demo/backend.py:166-184`). 키를 읽지 않고 네트워크에 나가지 않는다. 생성 순간 실 URL(`https://demo.kiwoom-client.invalid`)로 httpx 클라이언트가 잠깐 만들어지지만 연결하지 않고 닫힌다.

### `login`/`logout` (285-305행)

- `login()`: `self._auth.issue_token()`(디스크 캐시를 보지 않고 항상 새 발급) 후 `_base_client.access_token` 에도 복사. `token_provider` 가 있으므로 이 수동 토큰은 실제 요청에 쓰이지 않고 `repr` 등에만 반영된다.
- `logout()`: 메모리 토큰이 없으면 `RuntimeError`. 있으면 `revoke_token(token)` → `access_token=None`. **같은 앱키로 도는 다른 프로세스·데몬의 토큰을 무효화할 수 있다**(CLAUDE.md).

### `create_websocket` (318-326행)

데모면 `DemoWebSocket`, 아니면 `KiwoomWebSocket(self._auth.get_valid_token(), self._is_mock)` — 생성 시점 토큰 문자열을 복사해 넘긴다.

### 종목 검색 (330-384행)

`stock_list` 가 `StockCache.stale` 로 받을 시장을 고르고 `_base_client.request_all(ka10099, {"mrkt_tp": market}, data_key="list")` — **검증 층을 거치지 않는다**(`_client` 가 아니라 `_base_client`). `find_stock`/`stock_code` 는 그 결과로 `search_stocks`/`pick_stock_code`.

### 비동기판

`AsyncKiwoomAPI` 는 위 흐름을 `AsyncBaseClient`, `AsyncKiwoomAuth`, `await` 로 그대로 옮긴다(418-584행).

### 부수효과 요약

- 네트워크: 엔드포인트 호출, 토큰 발급·폐기, ka10099 목록.
- 파일: `from_env(env_file)`, 선택 `token_cache`.
- 환경변수: `from_env` 만.
- 로깅: `from_env` 의 `KIWOOM_IS_MOCK` 경고, 하위 모듈의 DEBUG.
- import 시: `importlib.metadata.version` 조회, 하위 모듈 전부 로드(`demo` 는 지연 import).

## 의존 관계

- import(패키지): `_env.resolve_credentials`(36행), `_redact`(37행), `_registry.ModuleRegistry`(38행), `auth`(39행), `base`(40행), `codes`(41행), `errors`(42-52행), `parsing`(53-60행), `spec.validation`(61행), `stocks`(62-70행), `tick_size`(71-79행), `websocket`(80행), 지연 `demo`(258행, 481행).
- 이 모듈을 import 하는 모듈: `cli.py`(113행, 지연), `mcp/server.py`, `mcp/doctor.py`, `mcp/cli.py`(Grep 확인). 하위 모듈은 순환을 피하려고 최상위를 import 하지 않는다(`_registry.describe` 는 `kiwoom_client.spec` 만 지연 import).

## 함수·클래스별 상세

- `_with_validation` (127-130행): 위 2단계. `resolve_mode` 가 잘못된 값에 `ValueError` 를 내므로 생성자도 같은 예외를 낸다.
- `KiwoomAPI.__repr__` (276-283행): 서버 라벨, `base_url`, 앱키 끝 4자(16자 이상일 때), 토큰 `set`/`none`. 시크릿은 아예 넣지 않는다.
- `KiwoomAPI.close` (307-310행): REST 와 토큰 httpx 클라이언트를 닫는다. 토큰 폐기는 하지 않는다. 데모 클라이언트도 같다.
- `is_demo`/`demo_backend` (266-274행): `_demo_backend` 가 있는지/무엇인지.
- `stock_list`/`find_stock`/`stock_code` (330-384행): 위 흐름. 각 docstring 이 순위 규칙과 `LookupError` 를 설명한다.
- `AsyncKiwoomAPI.close` (523-526행): `async` 라 `with` 가 아닌 `async with` 로만 쓸 수 있다.

## 동시성·오류 처리

- 동기 파사드는 하위 객체(`httpx.Client`, rate limiter, `KiwoomAuth` 락)가 스레드 안전해 여러 스레드에서 공유할 수 있다. `StockCache` 와 모듈 지연 생성만 락이 없다(중복 작업만 생김).
- 비동기 파사드는 한 이벤트 루프 전용이다(`asyncio.Lock`, `httpx.AsyncClient`).
- 이 파일은 예외를 잡지 않는다. 직접 던지는 것은 `logout()` 의 `RuntimeError` 뿐이다.

## 리뷰 소견

- [Medium] `src/kiwoom_client/__init__.py:318-326`, `src/kiwoom_client/__init__.py:534-542` — `create_websocket()` 은 그 순간의 토큰 **문자열**을 `KiwoomWebSocket` 에 넘긴다. WebSocket 은 끊기면 저장된 그 토큰으로 재로그인하므로(`src/kiwoom_client/websocket.py:304-325`), 토큰 만료(키움 토큰 수명) 이후의 재접속은 영원히 실패하고 재시도만 반복한다. 장중 내내 도는 실시간 수신기에서 현실적인 경로다. 파사드가 토큰 제공 함수(`self._auth.get_valid_token`)를 WebSocket 에 넘겨 재접속 때마다 새 토큰을 받게 하면 해결된다. 자세한 근거는 `websocket.py` 리뷰 참고.
- [Low] `src/kiwoom_client/__init__.py:298-305`, `src/kiwoom_client/__init__.py:514-521` — `logout()` docstring 이 "Revoke the current access token." 한 줄이다. 같은 앱키를 쓰는 다른 프로세스(특히 `token_cache` 공유 시 같은 토큰)를 끊을 수 있다는 경고가 없다. CLAUDE.md 가 실제 사고 위험으로 적어 둔 동작이라 docstring 에도 있으면 좋다. 또 폐기 실패가 HTTP 200 + `return_code != 0` 으로 오면 예외 없이 성공처럼 보인다(`auth.py` 리뷰의 Medium 소견).
- [Low] `src/kiwoom_client/__init__.py:302`, `src/kiwoom_client/__init__.py:518` — "Not logged in" 이 `RuntimeError` 라 `except KiwoomError` 로 잡히지 않는다. 다른 라이브러리 오류가 모두 `KiwoomError` 계층인 것과 다르다.
- [Info] `src/kiwoom_client/__init__.py:285-296` — `login()` 이 디스크 토큰 캐시를 무시하고 항상 새로 발급한다. 이어서 `_base_client.access_token` 에 쓰는 값은 `token_provider` 가 있어 요청에 쓰이지 않는다(호환용). 문서상 `login()` 은 선택이라 큰 문제는 아니다.
- [Info] `src/kiwoom_client/__init__.py:344-347` — `stock_list` 는 `_base_client.request_all` 을 직접 불러 `validate_params` 검증을 거치지 않는다. 라이브러리가 만든 고정 요청이라 의도된 생략으로 보인다.
- [Info] `src/kiwoom_client/__init__.py:41` — `StockListMarket` 은 import 하지만 `__all__` 에 없다. `Exchange`·`OrderType` 은 있다. `from kiwoom_client import *` 에서만 차이가 난다.
- [Info] `src/kiwoom_client/__init__.py:172`, `src/kiwoom_client/__init__.py:423` — 기본값 실서버. 의도된 설계(생성자·`from_env`·MCP 가 같은 기본값, CLAUDE.md)이고 docstring 에도 `is_mock` 설명이 있다. 다만 `KiwoomAPI` 생성자 docstring 에는 "기본은 실서버" 라는 경고가 `from_env` 만큼 눈에 띄게 적혀 있지 않다.

## 관련 테스트

- `tests/test_token_refresh.py` — 파사드 `login` 이 provider 를 연결하고 토큰을 재사용, 만료 토큰 복구, 첫 요청 자동 로그인, `__version__` 이 설치 메타데이터와 일치·하드코딩 아님.
- `tests/test_async.py` — 비동기 로그인/로그아웃, 토큰 없이 로그아웃하면 오류, 15개 모듈 노출, 모듈 호출 awaitable.
- `tests/test_env.py`, `tests/test_token_cache.py` — `from_env` 우선순위, `KIWOOM_TOKEN_CACHE`, 명시 인자 우선.
- `tests/test_validate_params.py` — 기본 무검증, `"error"` 는 보내기 전 오류, `"warn"` 은 경고 후 전송, 비동기.
- `tests/test_stocks.py` — `find_stock`/`stock_code`/`stock_list` 캐시와 `markets`.
- `tests/test_demo_entry.py`, `tests/test_demo_backend.py` — `demo()` 가 오프라인으로 동작, 실 클라이언트는 `is_demo` False, `seed` 전달, 비동기 데모와 WebSocket, `repr` 의 `server='demo'`.
- `tests/test_repr.py` — 파사드 `repr` 마스킹, 실서버 기본값 표시.
- `tests/test_timeout_logging.py` — `timeout` 이 REST·토큰 양쪽으로 전달, `from_env` 가 전달.
- `tests/test_modules.py` — 모듈별 대표 엔드포인트.
- 공백: `create_websocket` 후 토큰 만료·재접속, `logout()` 의 `return_code != 0` 응답에 대한 테스트는 없다.
