# `src/kiwoom_client/mcp/intents/movers.py` — 코드 리뷰·데이터 흐름 명세

## 역할

`market_movers` intent 도구를 제공한다. 오늘 거래량·상승률·하락률·거래대금·거래량 급증 상위 종목을 순위 TR 하나로 읽기 쉽게 돌려준다(`src/kiwoom_client/mcp/intents/movers.py:1-11`). 요청 코드는 Kiwoom 명세에서 채워 두었다(KRX, 관리종목 제외, 따로 적지 않으면 가격·거래량 하한 없음).

| kind | TR | 정렬·조건 |
|---|---|---|
| `volume` | ka10030 당일거래량상위 | `sort_tp=1`(거래량) |
| `gainers` | ka10027 전일대비등락률상위 | `sort_tp=1`(상승률) |
| `losers` | ka10027 | `sort_tp=3`(하락률) |
| `value` | ka10032 거래대금상위 | — |
| `volume_spike` | ka10023 거래량급증 | `sort_tp=2`(급증률), `trde_qty_tp=10`(1만주 이상) |

## 공개 인터페이스

| name | kind | signature | returns | raises |
|---|---|---|---|---|
| `MARKETS` | 상수 | `{"all": "000", "kospi": "001", "kosdaq": "101"}` | — | — |
| `Kind` | frozen dataclass | `Kind(method, source, key, params, fields)` | — | — |
| `KINDS` | 상수 | `dict[str, Kind]`(5개) | — | — |
| `DEFAULT_COUNT` / `MAX_COUNT` | 상수 | `20` / `100` | — | — |
| `market_movers` | async 함수 | `(api, kind="volume", market="all", count=None) -> dict` | `{"kind", "market", "source", "count", "rows"}` | `ValueError`, 조회 예외 |
| `mover_tools` | 등록 팩토리 | `(_context) -> list[LocalTool]` | 도구 1개 | — |

## 데이터 흐름

`market_movers(api, kind, market, count)` (`src/kiwoom_client/mcp/intents/movers.py:120-135`):

1. `kind`·`market`을 소문자·strip하고 각 표에 없으면 `ValueError`(`:123-128`).
2. `want = row_count(count, default=20, maximum=100)`(`:129`).
3. `method = getattr(api.ranking, spec.method)`, `params = {"mrkt_tp": MARKETS[market], **spec.params}`(`:130-132`).
4. `fetch_rows(method, spec.key, params, want=want, max_pages=3)`(`:133`). 최대 3페이지.
5. 앞에서부터 `want`개에 1부터 `rank`를 매기고 `pick(r, spec.fields)`를 합친다(`:134`).
6. `{"kind", "market", "source", "count", "rows"}`를 돌려준다(`:135`).

공통 출력 필드 `_COMMON`(`:30-36`): `code`(`stock_code`), `name`, `price`(방향 부호 제거), `change`(부호 유지), `change_pct`. 종류별 추가 필드는 `KINDS`의 `fields`(예: 거래량 `volume`, 전일비 `volume_vs_prev_day_pct`, 회전율 `turnover_pct`, 거래대금 `trade_value_million_krw`, 체결강도 `strength_pct`, 전일 순위 `prev_day_rank`, 급증량·급증률).

부수 효과: 순위 TR 최대 3회.

## 의존 관계

- 가져오는 것: `dataclasses`, `common.fetch_rows`, `limits`, `normalize`(`num`, `pct`, `pick`, `price`, `stock_code`, `text`), `registry`.
- 가져다 쓰는 곳(grep 확인): `src/kiwoom_client/mcp/intents/__init__.py:18`(등록), `tests/test_mcp_intent_movers.py:10`(`KINDS`, `MARKETS`).

## 함수·클래스별 상세

### `MARKETS` (`:25`), `_KRX` (`:28`), `_COMMON` (`:30-36`)
시장 인자 → 순위 TR `mrkt_tp`, 거래소 구분 `stex_tp=1`(KRX), 공통 필드다.

### `Kind` (`:39-45`), `KINDS` (`:48-114`)
frozen dataclass지만 `params`·`fields`는 가변 dict다. `market_movers`는 이 dict를 새 dict로 펼쳐 쓰므로(`{**spec.params}`) 원본을 바꾸지 않는다.

`KINDS`의 요청 코드(요약):
- `volume`: `mang_stk_incls=1`, `crd_tp=0`, `trde_qty_tp=0`, `pric_tp=0`, `trde_prica_tp=0`, `mrkt_open_tp=0`.
- `gainers`/`losers`: `trde_qty_cnd=0000`, `stk_cnd=1`, `crd_cnd=0`, `updown_incls=1`, `pric_cnd=0`, `trde_prica_cnd=0`.
- `value`: `mang_stk_incls=0`.
- `volume_spike`: `tm_tp=2`, `trde_qty_tp=10`, `stk_cnd=1`, `pric_tp=0`.

### `market_movers(...)` (`:120-135`)
위를 참고한다. `rank`는 응답 순서상의 위치이며, Kiwoom의 `now_rank` 필드가 아니다.

### `mover_tools(_context)` (`:138-167`)
toolset `ranking`. `kind`·`market`은 enum, `count`는 `count_schema(20, 100)`이다. 필수 인자가 없다.

## 동시성·오류 처리

상태가 없다. 인자 오류는 `ValueError`, 조회 오류는 전파된다.

## 리뷰 소견

1. **[Info] "관리종목 제외"를 뜻하는 코드값이 TR마다 다르다** — `src/kiwoom_client/mcp/intents/movers.py:54`(ka10030 `mang_stk_incls="1"`)와 `:89`(ka10032 `mang_stk_incls="0"`). Kiwoom 문서에서 두 TR의 같은 필드 코드 의미가 반대로 정의돼 있는 것으로 알려져 있어, 의도대로라면 둘 다 "관리종목 미포함"이다. 저장소의 카탈로그(`src/kiwoom_client/spec/catalog.json`)에는 필드 이름("관리종목포함")만 있고 코드값 설명이 없어, 이 저장소 안에서는 확인할 수 없다. 의미가 다른 같은 필드에 주석을 달아 두면 이후 수정자가 "통일"하는 실수를 막을 수 있다.
2. **[Info] 순위는 응답 순서 기반이다** — `src/kiwoom_client/mcp/intents/movers.py:134`. 응답이 이미 정렬돼 있다는 전제다. `value` 종류에는 Kiwoom의 `now_rank`가 있지만 쓰지 않는다.
3. **[Info] 거래소가 KRX로 고정돼 있다** — `_KRX`(`:28`). NXT 순위는 이 도구로 볼 수 없다. 설명("KRX, 관리종목 제외 기준")과 일치한다.

특이 사항 없음(위 Info 외).

## 관련 테스트

- `tests/test_mcp_intent_movers.py` — `test_request_codes_cover_every_required_field`(모든 필수 요청 필드를 채움, 카탈로그 대조), `test_gainers_on_kosdaq`, `test_losers_sort_by_fall`, `test_other_kinds_call_their_tr`, `test_bad_arguments`.
- 빈틈: 코드값의 의미(소견 1)는 실서버로만 판정되며 단위 테스트로 검증할 수 없다.
