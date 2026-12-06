# `src/kiwoom_client/demo/websocket.py` — 코드 리뷰·데이터 흐름 명세

## 역할

데모 모드의 가짜 키움 WebSocket 이다. `DemoWebSocket` 은 `KiwoomWebSocket` 을 상속하고, 연결 객체만 소켓 대신 프로세스 안의 `DemoConnection` 으로 바꾼다. 그래서 `subscribe`/`listen`/콜백과 그 위의 MCP 조건검색 세션이 그대로 돈다. 지원하는 프로토콜은 LOGIN, 실시간 등록(REG/REMOVE)과 REAL 푸시, 조건검색 목록(CNSRLST)·요청(CNSRREQ)·해제(CNSRCLR)다. 실시간 체결(0B)은 데모 합성 가격 주변의 작은 랜덤워크이며 실제 틱이 아니다. 모든 프레임에 `"_demo"` 가 붙는다(`src/kiwoom_client/demo/websocket.py:1-9`).

## 공개 인터페이스

| name | kind | signature | returns | raises |
|------|------|-----------|---------|--------|
| `DEMO_WS_URL` | 상수 | `"demo://kiwoom-client.invalid/websocket"` | — | — |
| `TICK_INTERVAL` | 상수 | `0.2`(초) | — | — |
| `CONDITIONS` | 상수 | `(("0","급등주"), ("1","거래량 급증"), ("2","52주 신고가 근접"), ("3","대형 우량주"))` | — | — |
| `DemoConnection` | 클래스 | `DemoConnection(backend: DemoBackend)` | — | — |
| `DemoConnection.send` | async 메서드 | `send(raw: str) -> None` | None | `websockets.ConnectionClosedOK`(닫힌 뒤), `json.JSONDecodeError`(JSON 아님), `AttributeError`(REG/REMOVE 의 `data` 항목이 dict 가 아님) |
| `DemoConnection.recv` | async 메서드 | `recv() -> str` | 다음 프레임 JSON 문자열 | `websockets.ConnectionClosedOK`(닫힘 표식) |
| `DemoConnection.close` | async 메서드 | `close() -> None` | None | 티커 태스크가 예외로 끝났으면 그 예외(소견 3) |
| `DemoConnection.sent` / `.closed` | 속성 | `list[dict]`, `bool` | — | — |
| `DemoWebSocket` | 클래스 | `DemoWebSocket(backend: DemoBackend, reconnect_delay: float = 1.0)` | — | — |
| `DemoWebSocket.connect` | async 메서드 | `connect() -> None` | None | `KiwoomWebSocketError`(LOGIN 응답 이상 — 데모에서는 생기지 않음) |

`subscribe`, `unsubscribe`, `send`, `listen`, `on`, `on_trnm`, `on_message`, `disconnect`, `async with` 는 부모 `KiwoomWebSocket`(`src/kiwoom_client/websocket.py:95-349`)의 것을 그대로 쓴다.

## 데이터 흐름

### 연결과 로그인

1. `KiwoomAPI.create_websocket()` 은 데모 클라이언트면 `DemoBackend.websocket()` 을 돌려준다(`src/kiwoom_client/__init__.py:324-325`, `src/kiwoom_client/demo/backend.py:160-164`).
2. `DemoWebSocket.__init__` (`src/kiwoom_client/demo/websocket.py:230-232`)은 토큰 `"demo-token"`, `ws_url=DEMO_WS_URL` 로 부모를 초기화한다.
3. `connect()` (`:234-236`)는 `websockets.connect` 를 부르지 않고 `self._ws = DemoConnection(self._backend)` 를 세운 뒤 부모의 `_login()`(`src/kiwoom_client/websocket.py:134-162`)을 부른다. `_login` 이 보낸 `{"trnm": "LOGIN", ...}` 에 `DemoConnection.send` 가 성공 프레임을 큐에 넣고(`:75-76`), `_login` 이 `recv()` 로 그것을 읽어 검증한다.

### 네트워크에 아무것도 나가지 않는 이유

- 부모에서 소켓을 여는 곳은 `connect()`(`src/kiwoom_client/websocket.py:130`)와 `_reconnect()`(`:312`)의 `websockets.connect` 두 곳뿐이다. `DemoWebSocket` 은 둘 다 덮어쓴다: `connect` 는 `DemoConnection` 을 만들고, `_reconnect` 는 `False` 를 돌려 재접속 자체를 하지 않는다(`src/kiwoom_client/demo/websocket.py:238-239`).
- `DEMO_WS_URL` 의 `demo://` 스킴과 `.invalid` 도메인은 실수로 `websockets.connect` 에 넘어가도 연결될 수 없는 주소다.
- `DemoConnection` 은 `asyncio.Queue` 와 메모리만 쓴다. 테스트 전체가 `no_network` 픽스처 아래에서 돈다(`tests/test_demo_websocket.py:14`).

### 보내기 (`DemoConnection.send`, `:69-87`)

`raw` 를 JSON 으로 읽어 `self.sent` 에 쌓고 `trnm` 으로 분기한다.

| trnm | 처리 |
|------|------|
| `LOGIN` | `return_code 0` 응답 |
| `REG` / `REMOVE` | `_registration` |
| `CNSRLST` | `CONDITIONS` 를 `[[seq, name], ...]` 로 응답 |
| `CNSRREQ` | `_condition_search` |
| `CNSRCLR` | `seq` 와 `return_code 0` 응답 |
| 그 밖(`PING` 포함) | 무시(응답 없음) |

응답은 모두 `_reply` (`:107-108`)가 `"_demo"` 를 붙여 `ensure_ascii=False` JSON 문자열로 큐에 넣는다.

### 등록과 실시간 푸시

1. `_registration` (`:110-124`): REG 이고 `refresh == "0"` 이면 같은 그룹의 기존 등록을 지운다. `data[].type[] × data[].item[]` 조합을 `(grp, type, item)` 으로 `_registered` 집합에 더하거나(REG) 뺀다(REMOVE). 응답을 큐에 넣고, 등록이 하나라도 있고 티커가 없으면 `_tick_forever` 태스크를 띄운다.
2. `_tick_forever` (`:126-132`): 닫힐 때까지 0.2초마다 `(type, item)` 쌍(그룹 무시, 정렬)마다 `_real_item` 을 만들어, 하나라도 있으면 `{"trnm": "REAL", "data": [...]}` 프레임으로 넣는다.
3. `_real_item` (`:134-149`): 아이템 코드를 정규화해 유니버스 종목을 찾는다(없으면 None, 프레임에서 빠짐). 0B·0A 면 `_trade` 값을 쓰고, 카탈로그에 그 실시간 타입이 있으면 `values` 의 나머지 FID 를 백엔드의 `_guess` 로 채운다. 결과는 `{"type", "name", "item", "values"}` — 부모의 `on(..., named=True)` 가 FID 를 한글 이름으로 바꿀 수 있는 모양이다.
4. `_trade` (`:151-181`): 종목별 마지막 가격(처음엔 오늘 종가)에서 `{-1, 0, 0, +1}` 틱 중 하나를 골라 움직이되 종가 ±2% 밖이면 제자리에 둔다. 체결량은 ±1~300, 누적거래량은 오늘 거래량에서 시작해 늘어난다. FID: 20 체결시간(실제 KST 시계), 10 현재가, 11 전일대비, 12 등락율, 27 매도호가(+1틱), 28 매수호가, 15 체결량(부호=매수/매도), 13 누적거래량, 14 누적거래대금(백만원), 16 시가, 17 고가, 18 저가, 25 전일대비기호, 290 장구분 "2", 9081 거래소 "1".

### 받기와 닫기

- `recv` (`:89-93`): 큐에서 하나를 꺼낸다. `None` 표식이면 `ConnectionClosedOK` 를 던진다. 부모 `listen()` 은 이를 받으면 `_running` 이 거짓이거나 `_reconnect()` 가 `False` 이므로 루프를 끝낸다(`src/kiwoom_client/websocket.py:291-294`).
- `close` (`:95-103`): 한 번만 동작한다. `closed = True`, 티커 취소 후 끝날 때까지 기다리고, 큐에 `None` 을 넣어 기다리는 `recv` 를 깨운다. 닫힌 뒤 `send` 는 `ConnectionClosedOK`(`:70-71`).

### 조건검색

- `_condition_search` (`:183-209`): 모르는 `seq` 면 `return_code 1` 응답. 아니면 `_matches` 종목마다 키움 조건검색 행 모양(9001 `A`+코드, 302 종목명, 10 현재가 9자리, 25 기호, 11 전일대비 10자리 부호, 12 등락율, 13 거래량 12자리, 16/17/18 시고저)으로 만들어 `cont_yn: "N"` 으로 응답한다.
- `_matches` (`:211-224`): ETF 를 뺀 종목 중 seq 0 등락률 상위 5, 1 거래량 증가율 상위 5, 2 250일 최고가 대비 근접 상위 5, 그 밖(3) 시가총액 상위 6.

### 상태

`DemoConnection` 은 `_inbox`(무제한 큐), `_registered`, `_ticker`, `_prices`/`_volumes`(종목별 랜덤워크 상태), `_rng`(시드 `kiwoom-client-demo:<seed>:ticks`), `sent`, `closed` 를 가진다. 연결마다 새로 만들어지므로 랜덤워크는 연결마다 처음부터 다시 시작한다. 백엔드의 계좌·주문은 읽지도 바꾸지도 않는다.

## 의존 관계

- import(패키지): `kiwoom_client.spec`(`get`), `kiwoom_client.demo.backend`(`DEMO_KEY`, `DEMO_NOTICE`, `directed`, `rate`, `sign_code`, `signed`; 타입 검사 전용 `DemoBackend`), `kiwoom_client.demo.market`(`BY_CODE`, `KST`, `UNIVERSE`, `DemoStock`), `kiwoom_client.tick_size.add_ticks`, `kiwoom_client.websocket.KiwoomWebSocket`.
- 백엔드의 비공개 메서드 `_quote`(`:144`), `_guess`(`:147`)를 직접 부른다.
- 외부: `websockets`(예외 클래스만), 표준 `asyncio`, `contextlib`, `json`, `random`, `datetime`.
- 이 모듈을 import 하는 곳(Grep): `src/kiwoom_client/demo/__init__.py:23`, `src/kiwoom_client/demo/backend.py:162`(지연 import). 테스트: `tests/test_demo_websocket.py`.

## 함수·클래스별 상세

### `DemoConnection.__init__` (`:55-65`)

백엔드를 붙잡고 큐·집합·상태를 만든다. `asyncio.Queue()` 는 3.10 이상에서 생성 시 루프에 묶이지 않는다(`requires-python >= 3.10`). 실제로는 `connect()` 안, 즉 실행 중인 루프에서 만들어진다.

### `send` (`:69-87`), `recv` (`:89-93`), `close` (`:95-103`), `_reply` (`:107-108`)

위 "보내기", "받기와 닫기" 참고.

### `_registration` (`:110-124`)

`message["trnm"]` 를 대괄호로 읽지만 이미 `send` 에서 REG/REMOVE 로 분기된 뒤라 항상 있다. `grp_no` 기본 "1", `refresh` 기본 "1". `asyncio.get_running_loop()` 는 `send` 가 코루틴이므로 항상 성공한다.

### `_tick_forever` (`:126-132`), `_real_item` (`:134-149`), `_trade` (`:151-181`)

위 "등록과 실시간 푸시" 참고. `_real_item` 은 카탈로그에 없는 타입이면 `name` 에 타입 코드를 그대로 쓴다.

### `_condition_search` (`:183-209`), `_matches` (`:211-224`)

위 "조건검색" 참고.

### `DemoWebSocket` (`:227-239`)

- `__init__`: 부모 초기화 + 백엔드 보관.
- `connect`: 위 "연결과 로그인". `# type: ignore[assignment]` 는 `DemoConnection` 이 `ClientConnection` 의 구조적 부분집합(`send`/`recv`/`close`)일 뿐이라서다.
- `_reconnect`: 항상 `False`. 데모 연결은 요청받았을 때만 닫히므로 다시 붙을 일이 없다.

## 동시성·오류 처리

- 단일 이벤트 루프 안에서만 쓰인다. 티커 태스크와 `send` 가 `_registered` 를 번갈아 바꾸지만, `_tick_forever` 는 `await asyncio.sleep` 사이에 집합을 한 번에 복사(`sorted({...})`)하므로 반복 중 변경 오류가 없다.
- 백엔드의 `_quote`/`market` 은 락 없이 읽는다. 이 값들은 순수 함수 캐시에서 오고 계좌 상태와 무관하므로 REST 쪽 락과 경쟁하지 않는다.
- 티커 안의 예외는 잡지 않는다(소견 3). 프레임 파싱 오류는 부모 `listen()` 이 경고 로그로 넘긴다(`src/kiwoom_client/websocket.py:296-300`).

## 리뷰 소견

1. [Low] `src/kiwoom_client/demo/websocket.py:123-124`, `:127-132` — 티커는 등록이 처음 생길 때 한 번 시작되고, REMOVE 로 등록이 모두 사라져도 멈추지 않는다. 연결을 닫을 때까지 0.2초마다 깨어나 빈 집합을 돈다. 프레임은 보내지 않으므로 동작은 맞고(`tests/test_demo_websocket.py:28-32` 가 확인), 낭비는 작다. `_registered` 가 비면 티커를 취소하면 깔끔하다.
2. [Low] `src/kiwoom_client/demo/websocket.py:57`, `:108` — `_inbox` 는 크기 제한이 없다. 등록만 하고 `listen()`/`recv()` 를 부르지 않으면 REAL 프레임이 초당 5개씩 쌓여 메모리가 계속 는다. 실제 `websockets` 연결은 `max_queue` 로 역압이 걸리는 것과 다르다. MCP 조건검색 세션처럼 항상 읽는 소비자에게는 문제가 없다.
3. [Low] `src/kiwoom_client/demo/websocket.py:99-102`, `:126-132` — `_tick_forever` 에 예외 처리가 없다. 티커 안에서 예외가 나면(예: 카탈로그·호가 계산 오류) 푸시가 조용히 멈추고, 그 예외는 `close()` 의 `await self._ticker` 에서 다시 올라온다. `suppress` 가 `CancelledError` 만 삼키므로 `disconnect()`/`async with` 종료가 엉뚱한 예외로 실패한다. 현재 코드 경로에서 예외가 날 곳은 찾지 못했으므로 잠재적 문제다.
4. [Info] `src/kiwoom_client/demo/websocket.py:144`, `:147` — 백엔드의 비공개 메서드 `_quote`, `_guess` 를 직접 부른다. 같은 패키지 안이라 허용되는 결합이지만, 백엔드에서 이 이름을 바꾸면 여기가 깨진다.
5. [Info] `src/kiwoom_client/demo/websocket.py:84-85`, `:183-209` — `search_type="1"`(조건검색+실시간)을 보내도 첫 결과만 돌려주고 이후 편입·이탈 실시간 프레임은 보내지 않는다. `cont_yn`/`next_key` 도 무시한다. 주문체결(00)·잔고(04) 같은 계좌 실시간 타입은 아이템이 종목코드가 아니라 `_real_item` 에서 None 이 되어 프레임이 나오지 않는다. 모의 주문이 체결돼도 실시간 통보는 없다.
6. [Info] `src/kiwoom_client/demo/websocket.py:199-200` — 보합 종목의 등락률 FID 12 는 `"0.00"` 이고, 그 밖은 부호 포함 0채움 13자리(`+000000001.23`)다. 전일대비(11)는 보합이어도 10자리 0채움이라 서식이 일관되지 않다. 파서(`to_number`)는 둘 다 읽는다.
7. [Info] `src/kiwoom_client/demo/websocket.py:166` — 체결시간 FID 20 은 실제 시계라, 장 밖 시간이나 주말에도 "지금" 체결된 것처럼 보인다. 시세 날짜(`market.session`)와 기준이 다르다.

## 관련 테스트

- `tests/test_demo_websocket.py`: 로그인·구독·0B 수신(가격이 종가 ±2% 안, `named=True` 한글 키), REMOVE 뒤 푸시 중단, 조건검색 목록·요청 행 모양과 `_demo` 표식, MCP `ConditionSearchSession` 이 데모 소켓에서 요청·실시간을 받는 경로.
- `tests/test_demo_entry.py::test_async_demo_client_and_websocket`: `AsyncKiwoomAPI.demo().create_websocket()` 경로.
- `tests/test_mcp_demo.py`: MCP 데모 서버의 조건검색·감시 도구.
- 빈틈: `refresh="0"` 의 그룹 교체, 모르는 `seq` 의 `return_code 1`, `CNSRCLR` 응답, 닫힌 뒤 `send` 의 `ConnectionClosedOK`, 티커 예외 경로(소견 3)를 직접 확인하는 테스트가 없다.
