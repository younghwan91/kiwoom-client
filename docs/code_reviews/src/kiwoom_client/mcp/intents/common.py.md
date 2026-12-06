# `src/kiwoom_client/mcp/intents/common.py` — 코드 리뷰·데이터 흐름 명세

## 역할

여러 intent 모듈이 같이 쓰는 작은 도우미 모음이다(`src/kiwoom_client/mcp/intents/common.py:1-2`).

- 한국 시각 기준 오늘 날짜(`YYYYMMDD`)
- 날짜 인자 파싱(`YYYY-MM-DD` 또는 `YYYYMMDD`)
- Kiwoom 연속조회 헤더(`cont-yn`/`next-key`)를 따라 페이지를 모으는 `fetch_rows`

## 공개 인터페이스

| name | kind | signature | returns | raises |
|---|---|---|---|---|
| `KST` | 상수 | `timezone(timedelta(hours=9))` | — | — |
| `MAX_PAGES` | 상수 | `10` | — | — |
| `today_kst` | 함수 | `() -> str` | KST 오늘 `"YYYYMMDD"` | — |
| `date_arg` | 함수 | `(value: Any, name: str = "date") -> str \| None` | `"YYYYMMDD"` 또는 `None` | `ValueError`(형식 불일치) |
| `fetch_rows` | async 함수 | `(method, key, params, *, want: int, max_pages: int = MAX_PAGES) -> tuple[dict, list[dict]]` | `(첫 페이지 응답, 누적 행)` | `method`가 던지는 예외(`KiwoomAPIError`, `httpx.HTTPError` 등) |

## 데이터 흐름

### `fetch_rows` (`src/kiwoom_client/mcp/intents/common.py:39-65`)

입력: API 메서드(`cont_yn`, `next_key`와 TR 파라미터를 kwargs로 받는 코루틴 함수), 목록 키, 파라미터, 원하는 행 수, 최대 페이지 수.

1. `cont_yn="N"`, `next_key=""`로 시작한다(`:55`).
2. 최대 `max_pages`번 반복한다(`:56`).
   - `resp = await method(cont_yn=..., next_key=..., **params)`(`:57`). 클라이언트의 TR별 rate limiter를 거친다.
   - 첫 응답을 `first`로 보관한다(`:58-59`).
   - `resp[key]` 안의 dict 행만 `rows`에 더한다(`:60`). `None`이나 빈 값이면 아무것도 더하지 않는다.
   - `next_key = str(resp.get("next-key") or "")`(`:61`). 클라이언트가 응답 헤더를 본문에 접어 넣는다(`src/kiwoom_client/base.py:395-399`).
   - 행이 `want` 이상이거나, `cont-yn`이 `"Y"`가 아니거나, `next_key`가 비면 멈춘다(`:62-63`).
   - 아니면 `cont_yn="Y"`로 다음 페이지를 요청한다(`:64`).
3. `(first or {}, rows)`를 돌려준다(`:65`). `rows`는 `want`를 넘을 수 있다(마지막 페이지 전체를 더하므로). 잘라 내는 일은 호출자가 한다.

부수 효과: 네트워크 조회 최대 `max_pages`회.

### `date_arg` (`:25-36`)
`None`/공백 → `None`. 정규식 `^(\d{4})-?(\d{2})-?(\d{2})$`(`:17`)에 맞으면 세 그룹을 이어 붙인다. 아니면 인자 이름과 값을 담은 `ValueError`.

### `today_kst` (`:20-22`)
`datetime.now(KST).strftime("%Y%m%d")`. 시스템 시간대와 무관하다.

## 의존 관계

- 가져오는 것: `re`, `datetime`(표준 라이브러리만).
- 가져다 쓰는 곳(grep 확인):
  - `src/kiwoom_client/mcp/intents/chart.py:13` — `date_arg`, `fetch_rows`, `today_kst`
  - `src/kiwoom_client/mcp/intents/flow.py:13` — `date_arg`, `fetch_rows`, `today_kst`
  - `src/kiwoom_client/mcp/intents/orders.py:18` — `date_arg`, `fetch_rows`, `today_kst`
  - `src/kiwoom_client/mcp/intents/movers.py:18` — `fetch_rows`
  - `src/kiwoom_client/mcp/intents/portfolio.py:19` — `fetch_rows`

## 함수·클래스별 상세

### `KST` (`:12`), `MAX_PAGES` (`:15`), `_DATE_ARG` (`:17`)
고정 오프셋 UTC+9(일광절약시간 없음), intent 호출 하나가 따라가는 최대 페이지 수, 날짜 정규식이다.

### `today_kst()` (`:20-22`)
위 "데이터 흐름"을 참고한다.

### `date_arg(value, name)` (`:25-36`)
- 정규식은 형식만 본다. `"2026-13-45"`처럼 달력에 없는 날짜도 `"20261345"`로 통과하고, Kiwoom이 오류를 돌려준다.
- 하이픈은 선택이라 `"2026-1124"` 같은 혼합 형식도 받는다.

### `fetch_rows(...)` (`:39-65`)
위 "데이터 흐름"을 참고한다. `isinstance(row, dict)` 필터로 이상한 행(문자열 등)을 버린다.

## 동시성·오류 처리

- 페이지는 순차적으로 요청한다(이전 페이지의 `next-key`가 필요하므로).
- `method` 예외는 잡지 않고 전파한다. 중간 페이지에서 실패하면 이미 받은 행도 버려진다.
- 상태가 없어 동시 호출에 안전하다.

## 리뷰 소견

1. **[Low] `date_arg`가 달력 유효성을 검사하지 않는다** — `src/kiwoom_client/mcp/intents/common.py:33-36`. 잘못된 날짜는 Kiwoom까지 가서 오류가 되거나, TR에 따라 빈 결과로 돌아올 수 있다. `datetime.strptime(..., "%Y%m%d")`로 한 번 확인하면 에이전트에게 더 명확한 오류를 줄 수 있다.
2. **[Info] 페이지 상한에 걸려 멈춘 경우를 호출자가 알 수 없다** — `src/kiwoom_client/mcp/intents/common.py:56-65`. `max_pages`를 다 쓰고도 `cont-yn=Y`였는지 반환값에 표시가 없다. 포트폴리오처럼 "전부"를 원하는 호출자(`portfolio.py`, `want=10**9`)는 10페이지를 넘는 잔고를 조용히 잘라 낸다. `conditions.py`는 자체 루프로 `more_available`을 노출하는데, 이 공용 함수도 비슷한 신호를 돌려주면 일관성이 생긴다.

## 관련 테스트

- `tests/test_mcp_intent_chart.py` — `test_follows_pages_until_count_and_returns_newest_rows`(연속조회와 `want` 도달 시 멈춤).
- `tests/test_mcp_intent_flow.py` — `test_pages_and_orders_rows`(`cont-yn: Y`, `next-key` 헤더를 따라감).
- `tests/test_mcp_intent_portfolio.py` — `test_get_portfolio_masks_account_and_pages`.
- `tests/test_mcp_intent_orders.py` — `test_another_day_uses_kt00007`(`date_arg`와 오늘 날짜 비교).
- 빈틈: `max_pages` 상한 도달, 중간 페이지 실패, 잘못된 달력 날짜를 직접 다루는 테스트는 찾지 못했다.
