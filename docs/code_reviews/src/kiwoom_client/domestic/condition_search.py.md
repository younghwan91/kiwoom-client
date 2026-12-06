# `src/kiwoom_client/domestic/condition_search.py` — 코드 리뷰·데이터 흐름 명세

## 역할

조건검색(condition search) 요청 페이로드를 만드는 빌더다. 조건검색은 REST 가 아니라 실시간 데이터와 같은 WebSocket 으로 오가고, `api_id` 대신 `trnm` 으로 구분된다. 이 모듈의 메서드는 요청 dict 만 만들어 돌려주고, 보내는 일은 호출자가 `KiwoomWebSocket.send()` 로 한다(`src/kiwoom_client/domestic/condition_search.py:1-6`).

다른 14개 도메스틱 모듈과 달리 `Generic[ResponseT]` 가 아니고, 클라이언트를 쓰지 않으며, `RESOURCE_URL` 도 없다. 레지스트리에 같은 모양으로 꽂히도록 `client` 인자만 받아 둔다(`:22-27`). sync·async 파사드에서 똑같이 동작한다(`src/kiwoom_client/_registry.py:166-175`). WebSocket TR 이라 `.pyi` 스텁이 없다(`scripts/build_stubs.py` 의 `render_all` 이 `condition_search` 를 뺀다).

trnm ↔ 공식 명세 api_id 대응(`tests/test_spec_catalog.py:19-20`): CNSRLST = ka10171(조건검색 목록조회), CNSRREQ = ka10172(조건검색 요청 일반; `search_type="1"` 이면 실시간 요청 ka10173 에 해당), CNSRCLR = ka10174(조건검색 실시간 해제).

## 공개 인터페이스

| name | kind | signature | returns | raises |
|------|------|-----------|---------|--------|
| `ConditionSearch` | 클래스 | `ConditionSearch(client: Any = None)` | — | 없음 |
| `condition_list` | 메서드 | `condition_list() -> dict[str, Any]` | `{"trnm": "CNSRLST"}` | 없음 |
| `condition_search` | 메서드 | `condition_search(seq: str, search_type: str = "0", stex_tp: str = "K", cont_yn: str = "N", next_key: str = "") -> dict[str, Any]` | `{"trnm": "CNSRREQ", "seq", "search_type", "stex_tp", "cont_yn", "next_key"}` | 없음 |
| `condition_search_realtime` | 메서드 | `condition_search_realtime(seq: str, stex_tp: str = "K", cont_yn: str = "N", next_key: str = "") -> dict[str, Any]` | `search_type="1"` 인 CNSRREQ | 없음 |
| `condition_search_cancel` | 메서드 | `condition_search_cancel(seq: str) -> dict[str, Any]` | `{"trnm": "CNSRCLR", "seq": seq}` | 없음 |

## 데이터 흐름

입력: 메서드 인자(문자열).

1. 메서드가 인자를 그대로 dict 에 넣어 돌려준다. 값 검증·형 변환·네트워크 접근이 없다(`:29-85`).
2. 호출자가 연결된 WebSocket 으로 보낸다.

```
ws = api.create_websocket()
await ws.connect()
ws.on_trnm("CNSRLST", print)
await ws.send(api.condition_search.condition_list())
```

3. `KiwoomWebSocket.send`(`src/kiwoom_client/websocket.py:264-274`)가 `json.dumps` 해서 보낸다. 응답 프레임은 `listen()` 이 `trnm` 별 콜백(`on_trnm`)으로 나눠 준다(`src/kiwoom_client/websocket.py:327-347`). MCP 에서는 `ConditionSearchSession` 이 요청·응답을 짝짓는다(`src/kiwoom_client/mcp/server.py:24`, `src/kiwoom_client/mcp/intents/conditions.py:15`).
4. 데모에서는 같은 페이로드를 `DemoConnection.send` 가 받아 `CNSRLST`/`CNSRREQ`/`CNSRCLR` 응답을 만든다(`src/kiwoom_client/demo/websocket.py:79-87`).

출력: 순수 dict. 상태: `self._client`(쓰이지 않음). 부수효과 없음.

## 의존 관계

- import: `typing.Any` 만. 패키지 내부 import 없음.
- 이 모듈을 import 하는 곳(Grep): `src/kiwoom_client/domestic/__init__.py:5`, `src/kiwoom_client/_registry.py:16`, `src/kiwoom_client/mcp/server.py:24`, `src/kiwoom_client/mcp/intents/conditions.py:15`, `scripts/gen_docs.py:36`, `scripts/make_hero.py:29`. 테스트: `tests/test_websocket.py:372`, `tests/test_demo_websocket.py:11`.

## 함수·클래스별 상세

### `ConditionSearch.__init__(client=None)` (`:26-27`)

`self._client = client`. 어디서도 읽지 않는다. docstring 이 "Unused — kept so the module lines up with the REST modules" 라고 밝힌다(`:22-23`).

### `condition_list()` (`:29-35`)

`{"trnm": "CNSRLST"}`. docstring: 다른 호출 전에 반드시 먼저 불러야 하며, 돌아오는 `seq` 값을 다른 호출이 쓴다.

### `condition_search(seq, search_type="0", stex_tp="K", cont_yn="N", next_key="")` (`:37-61`)

`search_type` "0" 조건검색, "1" 조건검색+실시간. `stex_tp` "K" 는 KRX. `cont_yn`/`next_key` 는 REST 와 달리 헤더가 아니라 본문 필드로 들어간다(카탈로그 ka10172 의 요청 필드).

### `condition_search_realtime(seq, stex_tp="K", cont_yn="N", next_key="")` (`:63-77`)

`condition_search(seq, search_type="1", ...)` 를 부른다. 결과는 조건에 종목이 들어오고 나갈 때마다 계속 온다.

### `condition_search_cancel(seq)` (`:79-85`)

`{"trnm": "CNSRCLR", "seq": seq}`. 실시간 조건검색 해제.

## 동시성·오류 처리

상태가 없어 동시성 문제가 없다. 예외를 던지지 않는다. 잘못된 `seq`·`search_type` 은 서버가 `return_code != 0` 프레임으로 답하고, 그것을 해석하는 일은 WebSocket 소비자 몫이다.

## 리뷰 소견

1. [Info] `src/kiwoom_client/domestic/condition_search.py:37-61` — `seq`, `search_type`, `stex_tp` 를 검사하지 않는다. `search_type="2"` 나 정수 `seq` 도 그대로 나간다(`json.dumps` 는 정수를 숫자로 보낸다). 키움이 문자열을 기대하는 필드라, 정수를 넘기면 서버가 거부할 수 있다. 타입 힌트(`str`)가 유일한 방어선이다.
2. [Info] `src/kiwoom_client/domestic/condition_search.py:26-27` — `client` 를 받지만 쓰지 않는다. 레지스트리 일관성을 위한 의도된 설계로 docstring 에 밝혀져 있다.

그 밖에 특이 사항 없음.

## 관련 테스트

- `tests/test_modules.py` 의 `TestConditionSearchModule.test_condition_list`: 파사드 경유 페이로드.
- `tests/test_websocket.py:371-385`: 네 메서드의 페이로드 모양(`search_type`, `CNSRCLR`).
- `tests/test_demo_websocket.py`: 데모 소켓에서 목록·검색 응답, MCP 세션 경로.
- `tests/test_spec_catalog.py:58-62`: trnm 에 대응하는 api_id 가 WebSocket TR 로 카탈로그에 있는지.
- `tests/test_mcp_condition_search_session.py`, `tests/test_mcp_intent_conditions.py`: MCP 조건검색 세션·의도 도구.
- 빈틈: 특이 사항 없음(순수 빌더라 페이로드 모양 테스트로 충분하다).
