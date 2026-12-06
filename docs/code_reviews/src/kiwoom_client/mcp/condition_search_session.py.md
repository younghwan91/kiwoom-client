# `src/kiwoom_client/mcp/condition_search_session.py` — 코드 리뷰·데이터 흐름 명세

## 역할

WebSocket 기반 조건검색(`CNSRLST`/`CNSRREQ`/`CNSRCLR`)을 MCP 의 요청-응답 모델에 맞추는 어댑터다. 서버 프로세스 전역에 `KiwoomWebSocket` 하나를 지연 연결로 유지하고, 요청 프레임을 보낸 뒤 같은 `trnm`(+`seq`)을 가진 응답 프레임을 one-shot future 로 기다린다(타임아웃 15초). 같은 연결로 `watch` intent 도구의 짧은 실시간 구독(`realtime`)도 처리한다. 설계 문서 "condition_search (WebSocket, 4개 도구)" 절의 구현이다. 주문 경로와는 무관하다.

## 공개 인터페이스

| name | kind | signature | returns | raises |
|---|---|---|---|---|
| `RESPONSE_TIMEOUT` | 상수 | `float = 15.0` | — | — |
| `ConditionSearchTimeout` | 예외 클래스 | `Exception` 하위 | — | — |
| `ConditionSearchSession` | 클래스 | `__init__(self, connect: Callable[[], Awaitable[KiwoomWebSocket]])` | — | — |
| `ConditionSearchSession.request` | async 메서드 | `(payload: dict[str, Any], *, expect_reply: bool = True)` | 응답 프레임 `dict` 또는 `None`(`expect_reply=False`) | `ConditionSearchTimeout`, `KeyError`(`payload["trnm"]` 없음), 연결·전송 예외 |
| `ConditionSearchSession.realtime` | async context manager | `(types: Sequence[str], items: Sequence[str], *, grp_no: str = "9")` | `AsyncIterator[asyncio.Queue[dict]]` | 연결·구독 예외 |
| `ConditionSearchSession.close` | async 메서드 | `() -> None` | — | `disconnect()` 예외 |

비공개: `_ensure_connected`, `_ensure_dispatcher`, `_ensure_realtime_dispatcher`, 인스턴스 상태 `_connect`, `_ws`, `_listen_task`, `_pending`, `_dispatched_trnms`, `_realtime_types`, `_watchers`, `_realtime_lock`.

## 데이터 흐름

### 상태 (`src/kiwoom_client/mcp/condition_search_session.py:38-46`)

- `_ws`: 연결된 `KiwoomWebSocket`(최초 호출 전 `None`).
- `_listen_task`: `ws.listen()` 을 돌리는 백그라운드 태스크.
- `_pending`: `(trnm, seq)` → 응답을 기다리는 future.
- `_dispatched_trnms` / `_realtime_types`: 콜백을 이미 등록한 trnm·실시간 타입(`KiwoomWebSocket` 에 `off()` 가 없어 1회만 등록).
- `_watchers`: 실시간 항목을 받을 큐 집합.
- `_realtime_lock`: 동시 실시간 감시를 1개로 제한.

### `request` (`condition_search_session.py:74-104`)

1. `_ensure_connected()` (`condition_search_session.py:48-52`): `_ws` 가 없으면 `connect()` 를 await 하고 `asyncio.create_task(ws.listen())` 로 수신 루프를 띄운다. `server._connect_condition_search` 는 `api.create_websocket()` → `ws.connect()`(토큰 로그인 포함)다.
2. `trnm = payload["trnm"]`.
3. `expect_reply=False`(CNSRCLR)면 `ws.send(payload)` 후 `None` (`condition_search_session.py:86-88`).
4. `_ensure_dispatcher(ws, trnm)` — trnm 당 한 번 `ws.on_trnm(trnm, _dispatch)` 등록. `_dispatch` 는 응답의 `seq` 로 `(trnm, seq)` 를 먼저, 없으면 `(trnm, None)` 을 `_pending` 에서 꺼내 결과를 넣는다(`condition_search_session.py:64-70`).
5. future 를 만들어 `_pending[(trnm, seq)]` 에 **보내기 전에** 등록하고(`condition_search_session.py:93-95`) `ws.send(payload)`.
6. `asyncio.wait_for(future, 15.0)`. 타임아웃이면 `_pending` 에서 키를 지우고 `ConditionSearchTimeout`(한글 메시지)을 던진다.

### `realtime` (`condition_search_session.py:119-142`)

1. `_realtime_lock` 획득(한 번에 한 감시).
2. 연결 확보, 요청된 타입마다 `ws.on(data_type, _dispatch)` 1회 등록 — `_dispatch` 는 현재 `_watchers` 의 모든 큐에 `put_nowait`.
3. 새 큐를 `_watchers` 에 넣고 `ws.subscribe(types, items, grp_no, refresh="1")` 후 큐를 yield.
4. 블록 종료 시 큐 제거, `ws.unsubscribe(...)` (예외 무시, `contextlib.suppress(Exception)`).

### `close` (`condition_search_session.py:144-148`)
수신 태스크 취소 후 `ws.disconnect()`. `run_server` 의 `finally` 에서 호출된다(`src/kiwoom_client/mcp/server.py:438`).

부수 효과: 네트워크(WebSocket 연결·송신·구독). 파일·env·로깅 없음(로깅은 `KiwoomWebSocket` 쪽).

## 의존 관계

- import: `kiwoom_client.websocket.KiwoomWebSocket`(타입·API), 표준 `asyncio`, `contextlib`.
- 이 모듈을 import 하는 곳: `src/kiwoom_client/mcp/server.py:27-30`. 세션 객체는 `intent_tools(session)` 를 통해 `src/kiwoom_client/mcp/intents/conditions.py`(`session.request`)와 `src/kiwoom_client/mcp/intents/watch.py:156`(`session.realtime`)으로 전달된다.

## 함수·클래스별 상세

### `ConditionSearchTimeout` (`condition_search_session.py:25-26`)
`server.on_call_tool` 이 잡아 `is_error` 결과로 돌리는 예외 중 하나(`src/kiwoom_client/mcp/server.py:234`).

### `ConditionSearchSession.__init__` (`condition_search_session.py:38-46`)
상태 초기화만 한다. `asyncio.Lock()` 을 생성자에서 만든다 — Python 3.10+ 에서는 루프에 늦게 바인딩되므로 `run_server` 가 `asyncio.run` 전에 세션을 만들어도 문제없다.

### `_ensure_connected` (`condition_search_session.py:48-52`)
지연 연결. 잠금이 없다(아래 소견 1).

### `_ensure_dispatcher` (`condition_search_session.py:54-72`)
trnm 별 콜백 1회 등록. `seq` 가 일치하는 대기자가 없으면 seq 없는 대기자에게 준다. 일치하는 대기자가 없는 프레임(예: 실시간 조건검색의 후속 프레임)은 버려진다.

### `request` (`condition_search_session.py:74-104`)
위 흐름 참고. 반환 타입은 `dict | None`.

### `_ensure_realtime_dispatcher` (`condition_search_session.py:106-117`)
타입별 1회 `ws.on` 등록. 활성 감시가 없으면 항목은 버려진다.

### `realtime` (`condition_search_session.py:119-142`)
`refresh="1"` 로 기존 등록을 유지한 채 추가하고, 종료 시 같은 인자로 해제한다. 큐는 무제한(`asyncio.Queue()`).

### `close` (`condition_search_session.py:144-148`)
취소한 태스크를 await 하지 않는다. `_ws`/`_listen_task` 를 `None` 으로 되돌리지 않으므로 닫은 뒤 재사용은 고려하지 않은 설계다(프로세스 종료 직전에만 호출).

## 동시성·오류 처리

- MCP SDK 는 `tools/call` 을 동시에 처리하므로 이 객체의 메서드도 동시에 실행될 수 있다.
- `KiwoomWebSocket.listen()` 은 연결이 끊기면 무한 재시도로 재연결한다(`src/kiwoom_client/websocket.py:304-325`). 재연결 중 보낸 요청은 끊긴 소켓에 `send` 하다 예외가 나거나 응답 없이 15초 뒤 타임아웃된다.
- `realtime` 은 잠금으로 직렬화되어 한 감시의 REMOVE 가 다른 감시를 지우지 않는다.

## 리뷰 소견

1. [Medium] `src/kiwoom_client/mcp/condition_search_session.py:48-52` — `_ensure_connected` 에 잠금이 없다. 첫 연결 전에 condition_search 호출 두 건(또는 condition_search 와 `watch`)이 동시에 오면 둘 다 `_ws is None` 을 보고 `connect()` 를 각각 await 한다. 결과적으로 WebSocket 두 개와 `listen` 태스크 두 개가 생기고, 먼저 할당된 연결(ws1)은 `_ws` 가 덮어써져 닫히지 않은 채 남는다(`close()` 는 마지막 것만 닫는다). 더 나쁜 점은 `_dispatched_trnms`(`condition_search_session.py:60-62`)가 연결과 무관하게 trnm 만 기억한다는 것이다. 먼저 끝난 호출이 ws1 에 `CNSRLST` 콜백을 등록하면 그 trnm 은 "등록됨" 으로 표시되고, 이후 모든 호출은 ws2(`_ws`)를 쓰면서 콜백을 다시 등록하지 않는다. ws2 로 도착한 응답은 디스패치되지 않아 그 trnm 의 요청이 프로세스가 끝날 때까지 매번 15초 타임아웃된다(`_realtime_types` 도 같은 구조라 `watch` 가 ws1 에 등록한 타입은 ws2 에서 항목이 전달되지 않는다). 에이전트가 도구를 병렬로 부르는 일은 흔하므로 재현 가능성이 낮지 않다. 같은 앱키로 WebSocket 로그인이 두 번 일어나는 것도 공유 키 환경에서 바람직하지 않다. `asyncio.Lock` 으로 연결 생성을 감싸면 해결된다.
2. [Low] `src/kiwoom_client/mcp/condition_search_session.py:92-95` — `_pending` 키가 `(trnm, seq)` 라 같은 키의 동시 요청(예: `condition_list` 두 번, 또는 같은 seq 의 `condition_search` 와 `condition_search_realtime`)은 두 번째가 첫 번째 future 를 덮어쓴다. 첫 번째는 응답을 받지 못하고 15초 뒤 타임아웃된다. 또한 타임아웃 시 `self._pending.pop(key, None)`(`condition_search_session.py:101`)은 future 동일성 확인 없이 지우므로, 그 사이 같은 키로 등록된 새 요청의 future 를 지울 수 있다.
3. [Low] `src/kiwoom_client/mcp/condition_search_session.py:97` — `ws.send(payload)` 가 예외를 던지면(재연결 중 등) 이미 등록한 future 가 `_pending` 에 남는다. 다음 같은 키 요청이 덮어쓰므로 누수는 키당 1개로 한정되지만, 그 사이 도착한 늦은 응답이 엉뚱한 호출에 전달될 수 있다.
4. [Low] `src/kiwoom_client/mcp/condition_search_session.py:51` — `listen()` 태스크가 `ConnectionClosed` 외의 예외로 끝나면 아무도 결과를 확인하지 않는다("Task exception was never retrieved" 경고만). `_ws` 는 그대로 남아 이후 요청이 모두 15초 타임아웃으로 실패하고 복구 경로가 없다.
5. [Info] `src/kiwoom_client/mcp/condition_search_session.py:134` — 실시간 큐가 무제한이다. `watch` 도구가 짧은 기간만 쓰므로 실제 위험은 낮다.

## 관련 테스트

- `tests/test_mcp_condition_search_session.py` — 응답 매칭(condition_list), seq 매칭, 연결 재사용, `expect_reply=False`, 타임아웃.
- `tests/test_mcp_intent_conditions.py`, `tests/test_mcp_intent_watch.py`, `tests/test_demo_websocket.py`, `tests/test_mcp_demo.py` — 세션을 통한 intent 도구·데모 WebSocket.
- 공백: 동시 첫 연결(소견 1), 같은 키 동시 요청(소견 2), 전송 실패 후 `_pending` 정리(소견 3), 수신 태스크 사망(소견 4)을 다루는 테스트가 없다. `realtime` 의 잠금 직렬화도 직접 검사하지 않는다.
