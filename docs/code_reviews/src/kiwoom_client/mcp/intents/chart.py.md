# `src/kiwoom_client/mcp/intents/chart.py` — 코드 리뷰·데이터 흐름 명세

## 역할

`get_chart` intent 도구를 제공한다. 종목 하나의 OHLCV 봉과 짧은 요약을 한 번에 돌려준다(`src/kiwoom_client/mcp/intents/chart.py:1-6`). 일·주·월·분봉(ka10081/ka10082/ka10083/ka10080)을 연속조회로 `count`개까지 모으고, `kiwoom_client.to_ohlcv`와 같은 필드 규칙(`kiwoom_client.parsing.ohlcv_rows`)으로 파싱한다.

## 공개 인터페이스

| name | kind | signature | returns | raises |
|---|---|---|---|---|
| `PERIODS` | 상수 | `dict[str, tuple[method, source, key]]` | — | — |
| `MINUTE_INTERVALS` | 상수 | `(1, 3, 5, 10, 15, 30, 45, 60)` | — | — |
| `DEFAULT_COUNT` | 상수 | `60` | — | — |
| `MAX_COUNT` | 상수 | `500` | — | — |
| `summarize` | 함수 | `(rows: list[dict]) -> dict` | 요약(순수) | `KeyError`(행에 `date`/`datetime`이 없을 때) |
| `get_chart` | async 함수 | `(api, stock, *, period="day", interval=None, count=None, adjusted=True, end_date=None) -> dict` | `{"stock", "period", ["interval_minutes"], "adjusted", "source", "summary", "rows"}` | `ValueError`(period·interval·count·end_date), `StockNotFound`/`AmbiguousStock`, `ohlcv_rows`의 `KeyError`/`ValueError`, 조회 예외 |
| `chart_tools` | 등록 팩토리 | `(_context) -> list[LocalTool]` | 도구 1개 | — |

## 데이터 흐름

`get_chart(...)` (`src/kiwoom_client/mcp/intents/chart.py:65-105`):

1. `period`를 소문자·strip하고 `PERIODS`에 없으면 `ValueError`(`:75-77`).
2. `want = row_count(count, default=60, maximum=500)`(`:78`).
3. `resolved = await resolve_stock(api, stock)`(`:79`).
4. 파라미터(`:81`): `stk_cd`, `upd_stkpc_tp`(수정주가 `"1"`/`"0"`).
5. `base_dt = date_arg(end_date, "end_date")`(`:82`).
6. 분봉(`:84-93`): `interval`이 비면 1분, 아니면 `int(interval)`. `MINUTE_INTERVALS`에 없으면 `ValueError`. `tic_scope`를 넣고, `base_dt`는 주어졌을 때만 넣는다. 응답에 `interval_minutes`를 넣는다.
   그 밖(`:94-95`): `base_dt`를 넣는다(없으면 `today_kst()`).
7. `method = getattr(api.chart, method_name)` → `fetch_rows(method, key, params, want=want)`(`:98-99`). 최대 10페이지.
8. 시각이 없는 레코드(`dt`나 `cntr_tm`이 빈 것)를 버린다(`:100-101`). 끝에 붙는 빈 레코드가 시각 폭을 섞어 `ohlcv_rows`의 `ValueError`를 일으키는 것을 막는다.
9. `rows = ohlcv_rows(records)[-want:]`(`:102`). `ohlcv_rows`는 오래된 순으로 정렬하므로(`src/kiwoom_client/parsing.py:380-381`) 마지막 `want`개, 즉 최신 봉들을 남긴다.
10. `summary = summarize(rows)`. 출력에 `summary`와 `rows`를 담는다.

`summarize(rows)` (`:39-62`): 행이 없으면 `{"rows": 0}`. 시간 키는 첫 행 기준 `date` 또는 `datetime`. `None`이 아닌 종가·고가·저가·거래량 목록을 만들어 `first`/`last`(시각), `last_close`, `period_return_pct`(첫 종가가 0이 아닐 때 `(last/first - 1) * 100`, 소수 둘째 자리), `high`, `low`, `avg_volume`(반올림), `sma5`, `sma20`(데이터가 부족하면 `None`)을 계산한다.

부수 효과: 이름 해석(ka10099, 첫 회), 차트 TR 최대 10회.

## 의존 관계

- 가져오는 것: `statistics.fmean`, `common`(`date_arg`, `fetch_rows`, `today_kst`), `limits`(`count_schema`, `row_count`), `registry`, `resolve`(`resolve_stock`, `stock_schema`), `kiwoom_client.parsing.ohlcv_rows`.
- 가져다 쓰는 곳(grep 확인): `src/kiwoom_client/mcp/intents/__init__.py:14`(등록), `tests/test_mcp_intent_chart.py:10`(`summarize`).

## 함수·클래스별 상세

### `PERIODS` (`:21-26`)
period → (`api.chart`의 메서드 이름, 출처 라벨, 응답 목록 키). 메서드 `stock_daily_chart` 등은 `src/kiwoom_client/domestic/chart.py`에 있다.

### `_mean(values, last)` (`:35-36`)
마지막 `last`개의 평균(소수 둘째 자리). 개수가 모자라면 `None`.

### `summarize(rows)` (`:39-62`)
순수 함수다. `period_return_pct`는 `closes[0]`(첫 번째 **유효** 종가)을 쓰므로, 첫 행 종가가 `None`이면 `first` 시각과 수익률 기준점이 다른 행일 수 있다.

### `get_chart(...)` (`:65-105`)
위를 참고한다. 분봉에서 `end_date`를 주면 그 날짜의 `base_dt`로 조회한다.

### `_bool(value, default)` (`:108-113`)
`None` → default. 문자열은 `"false"`, `"0"`, `"no"`, `"n"`, `""`일 때만 False이고, 그 밖의 문자열은 모두 True다. 그 밖의 타입은 `bool(value)`.

### `chart_tools(_context)` (`:116-168`)
`get_chart` 도구 하나. toolset `chart`, `stock` 필수. `interval`은 정수 enum, `adjusted`는 불리언(기본 True), `end_date`는 문자열이다.

## 동시성·오류 처리

- 상태가 없다. 페이지는 순차로 요청한다.
- 인자 오류는 `ValueError`이고 도구 오류가 된다(테스트 `test_bad_arguments_are_tool_errors`).
- `ohlcv_rows`가 시각·가격 필드를 찾지 못하면 `KeyError`, 시각 폭이 섞이면 `ValueError`다. 8단계의 필터가 후자의 흔한 원인(빈 꼬리 레코드)을 막는다.

## 리뷰 소견

1. **[Low] `interval`의 float·비숫자 처리** — `src/kiwoom_client/mcp/intents/chart.py:85`. `int(1.5)`는 1로 조용히 내려가고, `int("5분")`은 영문 `ValueError`, `int(True)`는 1이다. 스키마는 정수 enum이라 실제로는 드물다. `row_count`류처럼 문자열 정수만 받고 나머지는 한국어 메시지로 거부하면 일관된다.
2. **[Low] `adjusted`의 문자열 해석이 관대하다** — `src/kiwoom_client/mcp/intents/chart.py:110-112`. `"off"`나 `"f"`도 True(수정주가 적용)가 된다. 같은 저장소의 `rebalance._bool`(`src/kiwoom_client/mcp/intents/rebalance.py:292-295`)은 반대로 참 목록만 True로 본다. 두 해석이 다르다. 공용 `parse_bool`(`kiwoom_client._env`)이나 하나의 도우미로 맞추는 편이 낫다. 기본값이 True이고 조회라 영향은 작다.
3. **[Info] 페이지 상한(10)과 `count` 상한(500)의 관계** — 일봉 한 페이지가 수백 개를 담아 실제로 상한에 걸릴 일은 드물다. 분봉에서 긴 기간을 원하면 10페이지에서 멈추고, 응답에 그 사실이 표시되지 않는다(`common.fetch_rows` 소견 참고).

## 관련 테스트

- `tests/test_mcp_intent_chart.py` — `ohlcv_rows` 규칙(`test_daily_rows_oldest_first_without_signs`, `test_minute_rows_use_datetime`, `test_matches_to_ohlcv`, `test_not_a_chart`), 요약(`test_values`, `test_short_series_has_no_sma20`), 연속조회와 최신 행(`test_follows_pages_until_count_and_returns_newest_rows`), 분봉 이름 해석(`test_minute_chart_by_name`), 주·월봉 TR(`test_week_and_month_use_their_trs`), 잘못된 인자(`test_bad_arguments_are_tool_errors`).
- 빈틈: `adjusted` 문자열 입력, 분봉 `end_date`, 시각 없는 꼬리 레코드 필터를 직접 고정하는 테스트는 이름으로 확인하지 못했다.
