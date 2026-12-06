# `src/kiwoom_client/mcp/intents/conditions.py` — 코드 리뷰·데이터 흐름 명세

## 역할

`condition_search_run` intent 도구를 제공한다. 영웅문4에 저장한 조건검색식을 이름이나 번호로 한 번 실행한다(`src/kiwoom_client/mcp/intents/conditions.py:1-8`). 원시 조건검색 도구는 호출 두 번과 사용자가 보지 못하는 `seq`가 필요하다. 이 도구는 목록 조회(CNSRLST, ka10171)로 조건식을 고르고, 일반 조회(CNSRREQ, ka10172, `search_type=0`)를 `cont_yn`/`next_key`를 따라 `count` 행까지 실행해, 코드·이름·가격을 숫자로 돌려준다. 실시간 등록은 하지 않는다. 전송은 서버가 공유하는 WebSocket 세션으로 한다.

## 공개 인터페이스

| name | kind | signature | returns | raises |
|---|---|---|---|---|
| `SOURCE` | 상수 | `"ka10172 조건검색 요청 일반 (CNSRREQ)"` | — | — |
| `DEFAULT_COUNT` / `MAX_COUNT` / `MAX_PAGES` | 상수 | `50` / `300` / `10` | — | — |
| `ROW_FIELDS` | 상수 | `dict[str, tuple[str, Any]]` | — | — |
| `parse_condition_list` | 함수 | `(reply: dict) -> list[dict[str, str]]` | `[{"seq", "name"}]` | — |
| `pick_condition` | 함수 | `(conditions: list[dict], query: Any) -> dict[str, str]` | 고른 조건식 | `ValueError` |
| `condition_search_run` | async 함수 | `(session, name_or_seq, *, count=None) -> dict` | `{"condition", "source", "count", "more_available", "rows"}` | `ValueError`, `KiwoomAPIError`, `ConditionSearchTimeout`, 세션 예외 |
| `condition_tools` | 등록 팩토리 | `(context: IntentContext) -> list[LocalTool]` | 도구 1개 | — |

## 데이터 흐름

`condition_search_run(session, name_or_seq, count)` (`src/kiwoom_client/mcp/intents/conditions.py:93-125`):

1. `session`이 `None`이면 `ValueError("이 서버에는 WebSocket 세션이 없어 …")`(`:96-97`).
2. `want = row_count(count, default=50, maximum=300)`(`:98`).
3. `ConditionSearch()` 빌더로 CNSRLST 페이로드를 만들어 `session.request`로 보내고, `_check`로 응답을 검증한 뒤 `parse_condition_list`(`:99-102`).
4. `pick_condition(conditions, name_or_seq)`(`:103`).
5. 최대 10페이지 루프(`:105-118`): `condition_search(seq, search_type="0", stex_tp="K", cont_yn, next_key)` 페이로드 → 요청 → `_check` → `data`의 dict 행을 `pick(r, ROW_FIELDS)`로 바꿔 누적 → `next_key = reply["next_key"]`, `more = cont_yn == "Y" and next_key`. `want`개를 채웠거나 `more`가 아니면 멈춘다.
6. 출력(`:119-125`): `count = min(len(rows), want)`, `more_available = more or len(rows) > want`, `rows[:want]`.

`ROW_FIELDS`(`:27-37`, ka10172 FID): `code`(`9001`, `stock_code`), `name`(`302`), `price`(`10`, 방향 부호 제거), `change`(`11`), `change_pct`(`12`), `volume`(`13`), `open`/`high`/`low`(`16`/`17`/`18`).

부수 효과: WebSocket 메시지 송수신(CNSRLST 1회, CNSRREQ 최대 10회). 세션 연결이 없으면 `session.request`가 연결한다(`src/kiwoom_client/mcp/condition_search_session.py:74-104`).

## 의존 관계

- 가져오는 것: `kiwoom_client.base.KiwoomAPIError`, `kiwoom_client.domestic.condition_search.ConditionSearch`(페이로드 빌더), `limits`, `normalize`(`num`, `pct`, `pick`, `price`, `stock_code`, `text`), `registry`.
- 가져다 쓰는 곳(grep 확인): `src/kiwoom_client/mcp/intents/__init__.py:15`(등록), `tests/test_mcp_intent_conditions.py:13`(`ROW_FIELDS`, `parse_condition_list`, `pick_condition`).

## 함수·클래스별 상세

### `_fold(value)` (`:40-41`)
공백 제거와 `casefold`. `resolve._fold`와 같은 구현이 중복돼 있다.

### `parse_condition_list(reply)` (`:44-56`)
`data` 항목이 dict(`seq`, `name`)든 리스트(`[seq, name]`)든 받는다. 형식이 다르거나 `seq`가 비면 건너뛴다. 값은 strip한 문자열이다.

### `pick_condition(conditions, query)` (`:59-81`)
- 빈 질의 → `ValueError`. 저장된 조건식이 없음 → `ValueError`(영웅문4에서 만들라는 안내).
- 우선순위: 정확한 `seq` → 접힌 이름 완전 일치 → 접힌 이름 부분 일치. 단계마다 하나면 선택하고, 여럿이면 최대 10개를 나열한 `ValueError`, 없으면 다음 단계로 간다.
- 모두 실패하면 저장된 조건식 최대 20개를 나열한 `ValueError`.

### `_check(reply, trnm)` (`:84-90`)
- `None`이면 `ValueError`(응답 없음).
- `return_code`(기본 0)를 문자열로 바꿔 `"0"`이나 `""`가 아니면 `KiwoomAPIError(int(num(code) or -1), return_msg or trnm, reply)`. `num`이 실패하면 코드 -1이다.

### `condition_search_run(...)` (`:93-125`)
위 "데이터 흐름"을 참고한다.

### `condition_tools(context)` (`:128-156`)
`context.session`을 핸들러 클로저에 묶는다. toolset `condition_search`, `name_or_seq` 필수.

## 동시성·오류 처리

- 공유 세션의 `request`는 `(trnm, seq)` 키 하나에 future 하나를 둔다(`src/kiwoom_client/mcp/condition_search_session.py:89-94`). 요청 직렬화 잠금은 없다(잠금은 실시간 등록용 `_realtime_lock`뿐, `condition_search_session.py:46`). 아래 소견 1을 참고한다.
- 응답 대기 시간 초과는 세션이 `ConditionSearchTimeout`으로 알린다.
- 페이지 중간에 실패하면 이미 받은 행은 버리고 예외를 전파한다.

## 리뷰 소견

1. **[Low] 이 도구를 동시에 두 번 부르면 앞의 호출이 시간 초과로 실패할 수 있다** — `src/kiwoom_client/mcp/intents/conditions.py:101`, `:112`. 두 호출 모두 먼저 CNSRLST를 보내는데, 이 페이로드에는 `seq`가 없어 세션 키가 `("CNSRLST", None)`으로 같다. 뒤 호출이 `_pending[key]`를 덮어쓰면(`src/kiwoom_client/mcp/condition_search_session.py:93-94`) 첫 응답이 뒤 호출의 future를 채우고, 앞 호출의 future는 끝내 채워지지 않아 15초 뒤 `ConditionSearchTimeout`이 난다. 같은 `seq`의 CNSRREQ도 마찬가지다. 조회 도구라 데이터 위험은 없고 재시도로 풀리지만, 에이전트가 병렬 도구 호출을 하면 생길 수 있다. 세션 `request`에 trnm별 잠금을 두는 것이 근본 해결이다(세션 모듈 소관).
2. **[Info] `return_code`가 숫자 0이 아닌 float(`0.0`)로 오면 오류로 본다** — `src/kiwoom_client/mcp/intents/conditions.py:88`. `str(0.0)`은 `"0.0"`이라 비교에서 걸리고, `int(num(...) or -1)`이 -1이 된다. Kiwoom WebSocket 응답은 정수나 문자열 0을 쓰므로 실제로는 생기지 않는다.
3. **[Info] `_fold` 중복** — `src/kiwoom_client/mcp/intents/conditions.py:40-41`과 `src/kiwoom_client/mcp/intents/resolve.py:55-56`이 같다. 공용 도우미로 합칠 수 있다.
4. **[Info] 거래소 구분이 KRX(`stex_tp="K"`)로 고정돼 있다** — `src/kiwoom_client/mcp/intents/conditions.py:110`. 도구 인자로 바꿀 수 없다. 설명과 일치하는 의도된 단순화로 보인다.

## 관련 테스트

- `tests/test_mcp_intent_conditions.py` — `test_row_fields_come_from_the_ka10172_spec`(FID가 카탈로그와 일치), `test_parse_both_list_shapes`, `test_pick_condition`, `test_runs_by_name_and_follows_pages`(두 번째 요청이 `cont_yn=Y`, `next_key=k2`), `test_count_stops_paging`, `test_ambiguous_name_is_an_error`, `test_without_a_session_it_refuses`.
- `tests/test_mcp_live_order_regression.py`, `tests/test_mcp_demo.py` — 세션 없는 서버에서 "WebSocket" 오류로 거부됨, 데모 세션 경로.
- 빈틈: `_check`의 비정상 `return_code` 분기, 10페이지 상한 도달 시 `more_available`을 고정하는 테스트는 찾지 못했다.
