# `src/kiwoom_client/mcp/intents/watch.py` — 코드 리뷰·데이터 흐름 명세

## 역할

`watch` intent 도구를 제공한다. 실시간 주식체결(타입 `0B`)을 몇 초 동안 모아 종목별 요약을 돌려준다(`src/kiwoom_client/mcp/intents/watch.py:1-11`). MCP 도구는 한 번만 답하므로, 서버가 공유하는 WebSocket 세션에 종목들의 `0B`를 등록하고, 최대 `MAX_SECONDS`(60)초 동안 체결을 모은 뒤 등록을 해제하고 종목마다 요약 하나를 돌려준다. `until`(`{"stock": "005930", "above": 72000}` 또는 `below`)을 주면 체결가가 그 가격을 넘는 즉시 돌아온다.

사용하는 0B 필드: `10` 현재가(부호 = 방향), `12` 등락율, `13` 누적거래량, `15` 거래량(+ 매수체결, − 매도체결), `20` 체결시간.

## 공개 인터페이스

| name | kind | signature | returns | raises |
|---|---|---|---|---|
| `REALTIME_TYPE` | 상수 | `"0B"` | — | — |
| `DEFAULT_SECONDS` / `MAX_SECONDS` / `MAX_STOCKS` | 상수 | `10` / `60` / `10` | — | — |
| `WATCH_GROUP` | 상수 | `"9"` | — | — |
| `NO_TICKS` | 상수 | 체결 없음 안내 문구 | — | — |
| `TickStats` | 클래스 | `TickStats(code: str, name: str \| None)` | — | — |
| `TickStats.add` | 메서드 | `(values: dict) -> float \| None` | 체결가(없으면 `None`) | — |
| `TickStats.as_dict` | 메서드 | `() -> dict` | 요약 | — |
| `watch` | async 함수 | `(api, session, stocks, *, seconds=None, until=None) -> dict` | `{"source", "seconds_requested", "elapsed_seconds", "until", "triggered", "stocks"}` | `ValueError`, 종목 해석 예외, 세션 예외 |
| `watch_tools` | 등록 팩토리 | `(context: IntentContext) -> list[LocalTool]` | 도구 1개 | — |

## 데이터 흐름

`watch(api, session, stocks, seconds, until)` (`src/kiwoom_client/mcp/intents/watch.py:136-189`):

1. `session`이 `None`이면 `ValueError`(`:139-140`).
2. `parse_stock_list(stocks)`. 비면 `ValueError`, 10개를 넘으면 `ValueError`(`:141-145`).
3. 질의마다 **순차로** `resolve_stock`(`:146`). 같은 코드는 `stats` dict에서 하나로 합쳐진다(`:147-148`).
4. `_condition(api, until, codes)`(`:149`, `:112-133`): `until`이 비면 `None`. dict가 아니면 `ValueError`. `above`/`below` 중 정확히 하나만 있어야 하고, 양수 가격이어야 한다. `stock`을 생략하면 감시 종목이 하나일 때만 허용하고, 주어지면 해석해서 감시 목록에 있어야 한다. 결과는 `(code, direction, level)`.
5. `window = _seconds(seconds)`(`:150`, `:102-109`): 비면 10초, 숫자가 아니면 `ValueError`, `[1, 60]`으로 자른다.
6. `deadline = loop.time() + window`(`:152-154`). **세션 잠금을 기다리기 전에** 정한다.
7. `async with session.realtime(["0B"], codes, grp_no="9") as queue`(`:156`). 세션은 `_realtime_lock`으로 감시를 한 번에 하나만 허용하고, 구독(`REG`, `refresh="1"`) 후 큐를 내준다. 블록을 나가면 큐를 떼고 구독을 해제한다(`src/kiwoom_client/mcp/condition_search_session.py:119-142`).
8. 루프(`:157-180`): 남은 시간이 없으면 끝. `asyncio.wait_for(queue.get(), remaining)`. 시간이 다 되면 끝. 항목의 `item`을 `stock_code`로 바꿔 감시 종목이 아니거나 `values`가 dict가 아니면 건너뛴다. `stats[code].add(values)`. 조건 종목의 체결가가 `above`면 `>= level`, `below`면 `<= level`일 때 `triggered`를 만들고 루프를 끝낸다.
9. 출력(`:181-189`): 실제 경과 초, `until` 요약, `triggered`, 입력 순서의 종목별 `as_dict()`.

`TickStats.add(values)` (`:53-75`): 체결가(`10`, 부호 제거)가 없으면 `None`. 있으면 틱 수, 첫·마지막·고·저가를 갱신하고, `15`(체결량)의 절댓값을 거래량에 더하며 부호로 매수·매도 체결량을 나눈다. `13`·`12`·`20`이 있으면 누적거래량·등락율·체결시간을 갱신한다.

부수 효과: WebSocket 실시간 등록과 해제(`REG`/`REMOVE`). 세션 연결이 없으면 연결한다.

## 의존 관계

- 가져오는 것: `asyncio`, `normalize`(`date`, `num`, `pct`, `price`, `stock_code`), `quotes.parse_stock_list`, `registry`, `resolve.resolve_stock`.
- 가져다 쓰는 곳(grep 확인): `src/kiwoom_client/mcp/intents/__init__.py:23`(등록), `tests/test_mcp_intent_watch.py:16`(`TickStats`).
- 세션: `src/kiwoom_client/mcp/condition_search_session.py`의 `realtime()`.

## 함수·클래스별 상세

### `TickStats` (`:35-99`)
- `__init__`(`:38-51`): 모든 누적값을 초기화한다.
- `add`(`:53-75`): 위를 참고한다. 체결량이 float면 `int()`로 자른다.
- `as_dict`(`:77-99`): 틱이 없으면 `{"code", "name", "ticks": 0, "note": NO_TICKS}`. 있으면 가격·고저·`move_pct`(첫 체결 대비 마지막 체결, 소수 둘째 자리)·거래량들·누적거래량·등락율·마지막 시각.

### `_seconds(value)` (`:102-109`)
`float()` 변환 실패는 한국어 `ValueError`다. `nan`은 `min`/`max` 비교 특성상 1.0이 되고, `inf`는 60이 된다.

### `_condition(api, until, codes)` (`:112-133`)
위를 참고한다. `until.stock`을 해석할 때 네트워크 조회가 생길 수 있다(이름일 때).

### `watch(...)` (`:136-189`)
위를 참고한다.

### `watch_tools(context)` (`:192-242`)
`context.session`을 핸들러에 묶는다. toolset `market`. `stocks`(최대 10, 필수), `seconds`(1~60, 기본 10), `until`(object: `stock`, `above`, `below`).

## 동시성·오류 처리

- 세션의 `_realtime_lock` 때문에 동시 `watch` 호출은 직렬화된다. 한 호출의 해제가 다른 호출의 체결을 끊지 않게 하려는 설계다(`condition_search_session.py:127-128` docstring).
- 큐는 크기 제한이 없다. 60초 × 10종목의 체결은 메모리에 문제가 되지 않는다.
- 블록을 나갈 때 해제 실패는 세션이 무시한다(`contextlib.suppress(Exception)`). 그래서 등록이 서버에 남을 수 있다. 같은 그룹 `9`와 `refresh="1"`로 다음 감시가 다시 등록한다.
- 루프 중 예외(예: 취소)가 나도 `async with`가 해제를 보장한다.

## 리뷰 소견

1. **[Low] 마감 시각을 잠금 대기 전에 정해, 기다린 호출은 감시 시간을 잃는다** — `src/kiwoom_client/mcp/intents/watch.py:152-156`. 두 번째 `watch`가 첫 번째의 잠금 해제를 기다리는 동안에도 `deadline`이 흐른다. 첫 감시가 60초면 두 번째는 들어가자마자 `remaining <= 0`으로 끝나고, 종목마다 "체결이 없었습니다 — 장 시간이 아니거나 …"라는 **틀린 이유**를 돌려준다. 구독 왕복 시간도 창에서 빠진다. `deadline`을 `async with` 안에서 정하면 해결된다.
2. **[Low] REAL 프레임 필드 이름(`item`/`values`)이 아직 실서버로 확인되지 않았다** — `src/kiwoom_client/mcp/intents/watch.py:165-168`. 저장소 CLAUDE.md와 README의 "검증 상태"가 이 필드명을 미확정으로 적는다. 이름이 다르면 모든 항목이 `continue`로 버려지고, 결과는 소견 1과 같은 "체결이 없었습니다" 안내가 된다. 즉 실패가 "장외 시간"으로 보인다. 받은 항목 수와 버린 항목 수를 응답에 넣으면(예: `frames_received`) 두 경우를 구분할 수 있다.
3. **[Info] `until` 조건은 시작 시점에 이미 만족해도 첫 체결에서 바로 걸린다** — `src/kiwoom_client/mcp/intents/watch.py:170-180`. "넘으면 알려 줘"를 "교차"가 아닌 "이상/이하"로 해석한다. 설명("이 가격 이상·이하 체결이 나오면 즉시 반환")과 일치한다.
4. **[Info] 감시 그룹 번호가 고정돼 있다** — `WATCH_GROUP = "9"`(`:30`). 다른 실시간 등록과 그룹이 겹치지 않는다는 전제다. 세션 기본값도 `"9"`다.

## 관련 테스트

- `tests/test_mcp_intent_watch.py` — `test_tick_stats`, `test_collects_until_the_window_ends_and_unregisters`(해제 확인), `test_until_returns_as_soon_as_the_price_crosses`, `test_no_trades_says_so`, `test_bad_arguments`, `test_without_a_session_it_refuses`.
- `tests/test_mcp_live_order_regression.py`, `tests/test_mcp_demo.py` — 세션 없는 서버에서 거부, 데모 세션.
- 빈틈: 잠금 대기 중 창 소진(소견 1), 필드명 불일치 프레임(소견 2)을 다루는 테스트는 찾지 못했다. 소견 2는 장중 실서버로만 최종 판정된다.
