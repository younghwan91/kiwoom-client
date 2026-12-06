# `src/kiwoom_client/websocket.py` — 코드 리뷰·데이터 흐름 명세

## 역할

키움 실시간 시세·조건검색용 WebSocket 클라이언트다. 프로토콜은 프레임의 `trnm` 필드로 구분한다(`src/kiwoom_client/websocket.py:1-16`).

| `trnm` | 방향 | 의미 |
|--------|------|------|
| `LOGIN` | 송신 → 응답 | 연결 직후 접근 토큰 전송, 서버가 같은 `trnm` 과 `return_code` 로 답 |
| `PING` | 서버 → 클라이언트 | 그대로 되돌려 보내야 연결 유지 |
| `REG` / `REMOVE` | 송신 | 실시간 항목 등록·해제 |
| `REAL` | 서버 푸시 | `data` 리스트, 항목마다 `type`(`"0B"` 등) |
| `CNSRLST` / `CNSRREQ` / `CNSRCLR` | 송수신 | 조건검색 |

docstring 은 "아직 실계좌로 검증하지 않았다" 고 적는다(14-15행). CLAUDE.md 도 REAL 프레임 항목 필드명(`item`/`values`)이 장중 실서버로만 판정된다고 미확정으로 둔다.

호출자: 파사드 `create_websocket()`(`src/kiwoom_client/__init__.py:318-326`, `src/kiwoom_client/__init__.py:534-542`), MCP 조건검색 세션(`mcp/condition_search_session.py`), MCP 서버(`mcp/server.py`), 데모(`demo/websocket.py` 가 상속), `errors.py`(예외 재수출).

## 공개 인터페이스

| name | kind | signature | returns | raises |
|------|------|-----------|---------|--------|
| `Callback` | type alias | `Callable[[dict[str, Any]], Any \| Awaitable[Any]]` | — | — |
| `REALTIME_TYPES` | constant dict | 19개 실시간 타입 코드 → 한글 이름 | — | — |
| `KiwoomWebSocketError` | class (`KiwoomError`) | — | — | — |
| `KiwoomWebSocket` | class | `KiwoomWebSocket(access_token: str, is_mock: bool = False, ws_url: str \| None = None, reconnect_delay: float = 1.0)` | — | — |
| `PROD_WS_URL` / `MOCK_WS_URL` | class constants | `wss://api.kiwoom.com:10000/api/dostk/websocket`, `wss://mockapi.kiwoom.com:10000/api/dostk/websocket` | — | — |
| `access_token`, `ws_url`, `reconnect_delay` | attributes | 공개, 바꿀 수 있음 | — | — |
| `__repr__` | method | `-> str` | URL·연결 여부·구독 수·토큰 `set`/`none` | — |
| `connect` | async method | `connect() -> None` | None | `KiwoomWebSocketError`, `OSError`, `websockets.InvalidURI`/`InvalidHandshake` 등 |
| `disconnect` | async method | `disconnect() -> None` | None | — |
| `__aenter__`/`__aexit__` | async methods | 진입 시 `connect`, 종료 시 `disconnect` | self / None | `connect` 와 같음 |
| `on` | method | `on(data_type: str, callback: Callback, *, named: bool = False) -> None` | None | — |
| `on_trnm` | method | `on_trnm(trnm: str, callback: Callback) -> None` | None | — |
| `on_message` | method | `on_message(callback: Callback) -> None` | None | — |
| `subscribe` | async method | `subscribe(types, items, grp_no="1", refresh="1") -> None` | None | `RuntimeError`(미연결), `websockets.ConnectionClosed` |
| `unsubscribe` | async method | `unsubscribe(types, items, grp_no="1", refresh="1") -> None` | None | 위와 같음 |
| `send` | async method | `send(payload: dict) -> None` | None | `RuntimeError`(미연결), `ConnectionClosed` |
| `listen` | async method | `listen() -> None` | `disconnect()` 또는 재접속 포기 시 반환 | `RuntimeError`(미연결), 재구독 중 `ConnectionClosed`, 비 dict 프레임의 `AttributeError` |

비공개: `logger`(`kiwoom_client.websocket`), `_with_named_values`, `_login`, `_registration`, `_reconnect`, `_dispatch`, `_invoke`, `_ws`, `_callbacks`, `_trnm_callbacks`, `_message_callbacks`, `_subscriptions`, `_running`.

## 데이터 흐름

### 연결 (`connect` → `_login`, 124-162행)

1. `websockets.connect(ws_url)`(130행). URL 은 `ws_url` 인자 > `is_mock` 에 따른 상수(103-106행).
2. INFO 로그 "WebSocket connected to {url}"(131행).
3. `_login`: `{"trnm": "LOGIN", "token": access_token}` 송신(136행).
4. 첫 프레임을 받는다(141행). 연결이 닫히면 close 코드를 담은 `KiwoomWebSocketError`("짧은 간격의 재접속이었다면 잠시 후 다시")(142-150행) — 실서버에서 빠른 재접속 시 code 1000 으로 닫히는 것이 관찰됐다는 주석.
5. JSON 이 아니면 `KiwoomWebSocketError`(152-155행). `trnm` 이 `LOGIN` 이 아니면 `KiwoomWebSocketError`(157-158행) — 핸드셰이크가 바뀐 것으로 보고 추측하지 않는다. `return_code != 0` 이면 `return_msg` 로 `KiwoomWebSocketError`(159-161행).
6. INFO "WebSocket login succeeded"(162행).

### 구독 (`subscribe`/`unsubscribe`, 213-262행)

- `_registration(trnm, types, items, grp_no, refresh)`(246-262행): `{"trnm", "grp_no", "refresh", "data": [{"item": [...], "type": [...]}]}`. 스칼라는 리스트로 감싼다.
- `subscribe`: `REG` 송신 후 `_subscriptions` 에 페이로드를 추가하고 INFO 로그(228-231행). 송신이 실패하면 추가하지 않는다.
- `unsubscribe`: `REMOVE` 송신 후, 같은 인자로 만든 `REG` 페이로드와 **정확히 같은** 항목만 `_subscriptions` 에서 지운다(241-244행).

### 수신 루프 (`listen`, 278-302행)

1. 미연결이면 `RuntimeError`. `_running=True`.
2. `recv()`. `ConnectionClosed` 면: `_running` 이 False(사용자가 `disconnect`)거나 `_reconnect()` 가 False 면 루프 종료, 아니면 계속(289-294행).
3. JSON 파싱 실패는 WARNING 후 다음 프레임(296-300행).
4. `_dispatch(data)`(302행).

### 디스패치 (`_dispatch`, 327-347행)

1. `PING` 이면 같은 dict 를 `send` 로 되돌려 보내고 끝(331-336행). 실패(`RuntimeError`, `ConnectionClosed`)는 WARNING. **PING 은 `on_message` 콜백에도 가지 않는다.**
2. `on_message` 콜백 전부(338행).
3. `REAL` 이면 `data` 리스트의 dict 항목마다 `type` 에 등록된 콜백(340-344행).
4. 그 밖 `trnm` 이 있으면 `on_trnm` 콜백(346-347행).

### 콜백 실행 (`_invoke`, 349-362행)

등록 순서대로 호출하고 반환값이 awaitable 이면 await. `CancelledError` 는 다시 던지고, 그 밖 예외는 `logger.exception` 후 다음 콜백으로.

### 재접속 (`_reconnect`, 304-325행)

1. WARNING "connection lost".
2. `_running` 인 동안: `reconnect_delay` 초 대기 → (그사이 `disconnect` 됐으면 종료) → `websockets.connect` + `_login`(**생성 때 받은 같은 `access_token`**). `OSError`, `websockets.WebSocketException`, `KiwoomWebSocketError` 면 `logger.exception` 후 다시 대기.
3. 성공하면 `_subscriptions` 의 페이로드를 순서대로 다시 보내고 INFO 로그, True.
4. `_running` 이 False 가 되면 False.

### `named=True` 콜백 (`_with_named_values`, 62-75행)

`on(..., named=True)` 이면 콜백을 감싼다. 항목의 `values` 가 dict 면 `spec.label(type, values)` 로 FID 키(`"10"`)를 한글 필드명(`"현재가"`)으로 바꾼 **사본**을 넘긴다. 카탈로그에 없는 타입(`KeyError`)은 FID 키 그대로. 다른 콜백은 원본을 받는다. 첫 사용 때 `kiwoom_client.spec` 을 import 하고 카탈로그 JSON 을 읽는다.

### 상태와 부수효과

- 상태: 연결 객체 `_ws`, 콜백 dict 셋, 구독 페이로드 리스트, `_running`.
- 네트워크: `wss://...:10000` 연결, LOGIN 에 토큰 전송.
- 로깅: INFO(연결·로그인·구독·해제·재접속 완료), WARNING(연결 끊김, 해석 불가 프레임 원문, PING 응답 실패), ERROR(재접속 실패·콜백 예외, traceback 포함). 토큰은 로그에 남기지 않는다. 해석 불가 프레임은 원문을 `%r` 로 남긴다.
- 시간: `asyncio.sleep(reconnect_delay)`.
- 파일·환경변수: 없음(`named=True` 시 패키지 내 카탈로그 리소스 읽기).

## 의존 관계

- import(패키지): `_errors.KiwoomError`(31행), 지연 `kiwoom_client.spec`(64행). 외부: `websockets`, `websockets.asyncio.client.ClientConnection`(타입).
- 이 모듈을 import 하는 모듈: `src/kiwoom_client/__init__.py:80`, `src/kiwoom_client/errors.py:44`, `src/kiwoom_client/demo/websocket.py`, `src/kiwoom_client/mcp/condition_search_session.py`, `src/kiwoom_client/mcp/server.py`(Grep 확인).

## 함수·클래스별 상세

- `REALTIME_TYPES` (39-59행): `00` 주문체결, `04` 잔고, `0A`-`0J`, `0U`, `0g`, `0m`, `0s`, `0u`, `0w`, `1h`. 모듈 안에서는 쓰지 않는 참조용 표다.
- `_with_named_values(callback)` (62-75행): 위 참고. 반환 함수는 동기 함수지만 원 콜백의 반환값(awaitable 포함)을 그대로 돌려줘 `_invoke` 가 await 한다.
- `KiwoomWebSocketError` (78-79행): 본문 없음.
- `__init__` (95-114행): 연결하지 않는다.
- `__repr__` (116-122행): 토큰은 `set`/`none` 만.
- `connect`/`_login`/`disconnect`/`__aenter__`/`__aexit__` (124-177행): 위 참고. `disconnect` 는 두 번 불러도 안전하다(`_ws` 가 None 이면 아무것도 안 함).
- `on`/`on_trnm`/`on_message` (181-209행): 콜백 등록. 해제 API 는 없다.
- `subscribe`/`unsubscribe`/`_registration`/`send` (213-274행): 위 참고.
- `listen`/`_reconnect`/`_dispatch`/`_invoke` (278-362행): 위 참고.

## 동시성·오류 처리

- asyncio 단일 루프 전제. 락이 없다. `listen()` 을 도는 태스크와 `subscribe()` 를 부르는 태스크가 동시에 있을 수 있는데, `websockets` 의 `send` 는 코루틴 간 동시 호출을 허용한다.
- 콜백은 수신 루프 안에서 **순차** 실행된다. 느린 콜백은 다음 `recv()`·PING 응답을 늦춘다 — 서버가 PING 응답을 못 받으면 연결을 끊는다(1-12행 docstring).
- `disconnect()` 는 `_running=False` 후 `close()` 해서, 대기 중인 `recv()` 가 `ConnectionClosed` 로 깨어나 루프가 끝난다.
- 잡는 예외: `ConnectionClosed`(로그인 응답·수신 루프·PING), `TypeError`/`ValueError`(JSON), `OSError`/`WebSocketException`/`KiwoomWebSocketError`(재접속), 콜백의 `Exception`.
- 던지는 예외: `KiwoomWebSocketError`(로그인), `RuntimeError`(미연결), `CancelledError`(콜백에서 전파).

## 리뷰 소견

- [Medium] `src/kiwoom_client/websocket.py:304-316` — 재접속은 생성 때 받은 `self.access_token` 으로만 다시 로그인한다. 토큰이 만료된 뒤 연결이 끊기면 `_login` 이 매번 `KiwoomWebSocketError` 로 실패하고, 이 예외를 잡아 `reconnect_delay`(기본 1초)마다 무한 재시도하며 `logger.exception` 으로 traceback 을 계속 남긴다. `listen()` 은 끝나지 않으므로 호출자는 실시간 데이터가 끊긴 것을 알기 어렵다. 파사드(`src/kiwoom_client/__init__.py:326`)가 토큰 문자열만 넘기는 구조라 갱신 경로가 없다. 토큰 공급 함수(예: `token_provider: Callable[[], Awaitable[str]]`)를 받거나, 로그인 실패를 일정 횟수 넘으면 예외로 끝내는 상한을 두면 해결된다. 장중 상시 수신 데몬에서 현실적인 시나리오다.
- [Medium] `src/kiwoom_client/websocket.py:307-316` — 재시도 간격이 고정이고 횟수 상한이 없다. 서버 장애·네트워크 단절이 길면 초당 1회 접속 시도와 ERROR 로그가 무한히 이어진다. docstring(142-149행 주석)이 말하듯 키움은 짧은 간격 재접속을 1000 코드로 끊기도 하므로, 고정 1초 재시도는 그 상황을 스스로 반복할 수 있다. 지수 백오프와 상한이 필요하다.
- [Low] `src/kiwoom_client/websocket.py:312-316`, `src/kiwoom_client/websocket.py:130-132` — 연결은 됐는데 로그인이 실패하면 열린 연결을 닫지 않고 버린다. `_reconnect` 에서는 다음 시도가 `self._ws` 를 덮어써 실패한 연결이 정리되지 않고, `connect()`(→ `__aenter__`)에서는 예외가 나도 `self._ws` 가 열린 채 남는다(`__aexit__` 는 `__aenter__` 가 실패하면 불리지 않음). 위 무한 재시도와 겹치면 소켓이 쌓인다. 실패 시 `await self._ws.close()` 가 필요하다.
- [Low] `src/kiwoom_client/websocket.py:318-320` — 재구독 중 `send` 가 `ConnectionClosed` 를 내면 `_reconnect` 밖으로, 다시 `listen` 의 `except` 블록 안에서 던져져 `listen()` 이 예외로 끝난다(291-294행). 재접속 직후 다시 끊기는 상황에서 수신기가 조용히 재시도하는 대신 죽는다. 동작이 다른 실패 경로(무한 재시도)와 일관되지 않다.
- [Low] `src/kiwoom_client/websocket.py:153-158`, `src/kiwoom_client/websocket.py:297-302` — JSON 이 dict 가 아니면(배열·문자열) `_login` 의 `data.get`, `_dispatch` 의 `data.get` 에서 `AttributeError` 가 난다. `listen()` 에서는 수신 루프가 예외로 끝난다. "해석 불가 프레임은 건너뛴다"(298-300행)는 의도와 어긋난다. `isinstance(data, dict)` 검사 한 줄이면 된다.
- [Low] `src/kiwoom_client/websocket.py:241-243` — `unsubscribe` 는 등록 때와 **완전히 같은** 페이로드만 재구독 목록에서 지운다. 여러 종목을 한 번에 등록하고 일부만 해제하면, 서버에는 해제됐지만 재접속 때 전체가 다시 등록된다. 같은 구독을 두 번 하면 목록에 두 번 들어가 재접속 때 두 번 보낸다.
- [Info] `src/kiwoom_client/websocket.py:207-209`, `src/kiwoom_client/websocket.py:331-336` — `on_message` docstring 은 "every decoded frame" 이지만 PING 은 전달하지 않는다. 테스트(`test_ping_does_not_reach_type_callbacks`)는 타입 콜백 쪽만 확인한다.
- [Info] `src/kiwoom_client/websocket.py:14-15` 와 `src/kiwoom_client/websocket.py:143-145` — 모듈 docstring 은 "실계좌로 검증 안 됨", 주석은 "api.kiwoom.com 에서 관찰됨" 이라 검증 상태 서술이 엇갈린다. `tests/test_websocket.py` 에 `test_login_response_shape_matches_live_server` 도 있다. 부분 검증 상태를 한 문장으로 정리하면 좋다.
- [Info] `src/kiwoom_client/websocket.py:29`, `src/kiwoom_client/websocket.py:108` — 타입은 새 asyncio 구현의 `ClientConnection` 이지만 의존성 하한은 `websockets>=13.0`(`pyproject.toml`)이다. 기억으로는 `websockets.connect` 가 새 구현을 가리키게 된 것은 14.0 부터라, 13.x 에서는 레거시 프로토콜 객체가 들어온다(같은 `send`/`recv`/`close` 를 가져 동작은 같다). 이 리뷰에서 릴리스 노트를 확인하지는 않았다.

## 관련 테스트

- `tests/test_websocket.py` — LOGIN 핸드셰이크, 로그인 거부, PING 그대로 응답(맨 PING 프레임 포함)·타입 콜백 미전달, REG 페이로드 형식, 스칼라·리스트 인자, REMOVE, 미연결 구독 오류, 타입별 디스패치, `named=True`(한글 필드명, 모르는 타입 통과, async 콜백), 미등록 타입 무시, 콜백 오류에도 루프 유지, async 콜백 await, `on_message`, 조건검색 페이로드·`on_trnm`, 재접속 후 재로그인·재구독, `disconnect` 로 종료, URL 상수, 핸드셰이크 중 서버 종료·비 JSON 응답의 명확한 오류, 실서버 응답 모양.
- `tests/test_websocket_edges.py` — LOGIN 대신 다른 프레임, 컨텍스트 매니저, 두 번 `disconnect`, 연결 전 `listen`, 해석 불가 프레임 건너뜀, REAL 의 비 dict 항목·`data` 누락, 재로그인 실패 후 재시도·구독 복원, 재접속 대기 중 `disconnect`, 연결 없는 PING, 콜백의 `CancelledError` 전파, 다른 콜백 예외 격리.
- `tests/test_repr.py` — `repr` 에 토큰 없음.
- `tests/test_spec_catalog.py` — 실시간 FID 라벨.
- `tests/test_mcp_condition_search_session.py`, `tests/test_mcp_intent_conditions.py`, `tests/test_mcp_intent_watch.py`, `tests/test_demo_websocket.py` — 상위 사용처.
- `tests/integration_ws_smoke.py` — 실서버 스모크(수동 실행, pytest 미수집).
- 공백: 토큰 만료 후 재접속(영구 실패), 재시도 상한, 실패한 연결 정리, 재구독 중 끊김, 비 dict JSON 프레임, 부분 해제 후 재구독에 대한 테스트는 없다.
