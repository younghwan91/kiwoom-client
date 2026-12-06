# `src/kiwoom_client/stocks.py` — 코드 리뷰·데이터 흐름 명세

## 역할

종목정보 리스트(ka10099) 위에 얹은 종목명 ↔ 종목코드 검색이다. `api.find_stock("삼성전자")` 는 코스피·코스닥 목록을 한 번 받아(`request_all` 페이지네이션) 클라이언트에 캐시하고 로컬에서 찾는다. 결과는 ka10099 원 레코드(`code`, `name`, `marketName`, `state`, `nxtEnable`, ...)다(`src/kiwoom_client/stocks.py:1-16`). 이 모듈은 네트워크를 직접 쓰지 않는다 — 가져오기는 파사드가 하고, 이 모듈은 순위 매기기·정확 일치 판정·캐시 보관만 한다.

호출자: `KiwoomAPI`/`AsyncKiwoomAPI` 의 `stock_list`·`find_stock`·`stock_code`(`src/kiwoom_client/__init__.py:330-384`, `src/kiwoom_client/__init__.py:546-584`). 이를 통해 CLI(`kiwoom find`, 종목명 → 코드 해석)와 MCP 인텐트(`mcp/intents/resolve.py` 등)가 쓴다.

## 공개 인터페이스

| name | kind | signature | returns | raises |
|------|------|-----------|---------|--------|
| `DEFAULT_MARKETS` | constant | `(StockListMarket.KOSPI, StockListMarket.KOSDAQ)` | — | — |
| `STOCK_LIST_URL` | constant | `"/api/dostk/stkinfo"` | — | — |
| `STOCK_LIST_API_ID` | constant | `"ka10099"` | — | — |
| `STOCK_LIST_KEY` | constant | `"list"` | — | — |
| `search_stocks` | function | `search_stocks(records: Iterable[Mapping[str, Any]], query: str, limit: int \| None = 10) -> list[dict[str, Any]]` | 순위순 레코드 사본 | 없음 |
| `pick_stock_code` | function | `pick_stock_code(records: Iterable[Mapping[str, Any]], name: str) -> str` | 종목코드 | `LookupError`(없음·여럿) |
| `StockCache` | class | `StockCache()` | — | — |
| `StockCache.stale` | method | `stale(markets, refresh=False, cache_ttl=None) -> list[str]` | 다시 받아야 할 시장 코드 | 없음 |
| `StockCache.store` | method | `store(market: str, records: Iterable[Mapping]) -> None` | None | 없음 |
| `StockCache.records` | method | `records(markets) -> list[dict[str, Any]]` | 코드 기준 중복 제거된 레코드 | 없음 |
| `StockCache.clear` | method | `clear() -> None` | None | 없음 |

`__all__`(`src/kiwoom_client/stocks.py:26`)은 `DEFAULT_MARKETS`, `StockCache`, `pick_stock_code`, `search_stocks` 네 개다. `STOCK_LIST_*` 상수는 `__all__` 밖이지만 `__init__.py` 가 import 한다. 비공개: `_fold`.

## 데이터 흐름

### 파사드 경로 (`KiwoomAPI.find_stock`)

1. `stock_list(markets, refresh, cache_ttl)` 가 `StockCache.stale(...)` 로 받을 시장을 고른다(`src/kiwoom_client/__init__.py:344`).
2. 고른 시장마다 `BaseClient.request_all("/api/dostk/stkinfo", "ka10099", {"mrkt_tp": market}, data_key="list")` — 실제 네트워크(`src/kiwoom_client/__init__.py:345-347`).
3. `StockCache.store(market, records)` — dict 사본으로 저장하고 받은 시각(monotonic)을 남긴다.
4. `StockCache.records(markets)` — 요청한 시장 순서대로 합치고 코드 중복을 첫 것 기준으로 제거한다.
5. `search_stocks(records, query, limit)` 또는 `pick_stock_code(records, name)`.

### `search_stocks` 순위 (`src/kiwoom_client/stocks.py:41-83`)

1. `needle = _fold(query)` — 모든 공백 제거 + `casefold()`(60행). 비면 `[]`.
2. 레코드마다(64-80행):
   - `code` 는 `strip()` 만, 이름은 `_fold`.
   - 순위: 0 코드 완전 일치 → 1 이름 완전 일치 → 2 이름 접두 → 3 코드 접두 → 4 이름 부분 문자열. 해당 없으면 제외. 코드 부분 문자열(접두 아님)은 매치하지 않는다.
   - `(rank, len(name), code, dict(record))` 튜플로 담는다(사본).
3. `(rank, 이름 길이, code)` 로 정렬(81행) — 같은 순위면 짧은 이름, 그다음 코드 순.
4. `limit` 개 자르기(None 이면 전부).

### `pick_stock_code` (`src/kiwoom_client/stocks.py:86-105`)

1. `search_stocks(..., limit=None)` 로 후보 전부.
2. 이름이 `_fold` 기준 정확히 같은 것만, 없으면 코드가 정확히 같은 것만(94-95행).
3. 정확히 하나면 코드 반환. 없으면 상위 5개를 "비슷한 종목" 으로 담은 `LookupError`, 여럿이면 `이름(코드, 시장)` 목록을 담은 `LookupError`.

### `StockCache` (`src/kiwoom_client/stocks.py:108-154`)

- 상태: `_records: dict[시장코드, list[dict]]`, `_fetched_at: dict[시장코드, monotonic 초]`.
- `stale`(115-133행): 각 시장을 `str(market)` 로 키를 만들고, `refresh` 이거나 받은 적 없거나 `cache_ttl` 이 지났으면 목록에 넣는다.
- `store`(135-137행): `Mapping` 인 것만 dict 사본으로 저장.
- `records`(139-150행), `clear`(152-154행).

부수효과: 시간(`time.monotonic`). 네트워크·파일·환경변수·로깅 없음.

## 의존 관계

- import(패키지): `kiwoom_client.codes.StockListMarket`(24행). 표준 `time`, `collections.abc`, `typing`.
- 이 모듈을 import 하는 모듈: `src/kiwoom_client/__init__.py:62-70`(Grep 확인). MCP 쪽은 파사드 메서드를 통해 쓴다.

## 함수·클래스별 상세

### `_fold(text)` — 36-38행

`str(text)` 후 `split()` 으로 모든 공백 문자(탭·전각 공백 포함)를 없애고 `casefold()`. `None` 이름은 `"none"` 이 된다.

### `search_stocks` — 41-83행

위 흐름. 입력 레코드를 바꾸지 않고 사본을 돌려준다(`test_returns_copies`). `code` 의 대소문자도 `casefold` 로 비교한다.

### `pick_stock_code` — 86-105행

`hits` 가 이미 `search_stocks` 를 거쳤으므로 정확 일치 후보는 순위 0·1 레코드다. 이름 일치가 코드 일치보다 우선한다 — 종목명이 다른 종목의 코드와 같을 일은 사실상 없다.

### `StockCache` — 108-154행

락이 없다. 파사드 인스턴스마다 하나씩 있다(`src/kiwoom_client/__init__.py:196`).

## 동시성·오류 처리

- `StockCache` 는 스레드·태스크 동기화가 없다. 동시에 두 `find_stock` 이 처음 불리면 같은 시장을 두 번 받는다(결과는 같고 ka10099 호출만 늘어 rate limit 을 더 소비). dict 대입은 원자적이라 데이터가 깨지지는 않는다.
- 던지는 예외: `pick_stock_code` 의 `LookupError` 뿐. CLI 가 이를 잡아 종료 코드 1로 바꾼다(`src/kiwoom_client/cli.py:343`).

## 리뷰 소견

- [Low] `src/kiwoom_client/stocks.py:124`, `src/kiwoom_client/stocks.py:143` — `markets` 를 `Sequence[StockListMarket | str]` 로 받으면서 문자열 자체를 거르지 않는다. `api.stock_list("10")` 이나 `api.find_stock("x", markets=StockListMarket.KOSDAQ)` 처럼 리스트 대신 값 하나를 넘기면 `"10"` 이 `"1"`, `"0"` 으로 순회돼 ka10099 를 `mrkt_tp="1"`(정의되지 않은 코드)과 `"0"`(코스피)로 부른다. 코스닥을 찾으려던 호출이 조용히 코스피를 검색하게 된다. `isinstance(markets, str)` 이면 `(markets,)` 로 감싸는 한 줄로 막을 수 있다. 타입 힌트상 `str` 도 `Sequence[str]` 라 mypy 가 잡지 못한다.
- [Info] `src/kiwoom_client/stocks.py:143-149` — 코드가 빈 레코드들은 `""` 하나로 묶여 첫 것만 남는다. ka10099 레코드에는 항상 코드가 있으므로 실영향은 없다.
- [Info] `src/kiwoom_client/stocks.py:108-154` — 캐시에 락이 없어 동시 첫 조회 시 중복 다운로드가 생길 수 있다. 정확성 문제는 아니다.
- [Info] `src/kiwoom_client/stocks.py:31-33` — `STOCK_LIST_*` 가 `__all__` 밖이다. `__init__.py` 가 이름으로 import 하므로 동작에는 영향이 없다.

## 관련 테스트

- `tests/test_stocks.py` — 순위(정확 이름 우선, 접두 후 부분 문자열·짧은 이름 우선, 대소문자·공백 무시, 코드 정확·접두, `limit`, 빈 질의), 사본 반환, `pick_stock_code`(정확, 코드 통과, 없을 때 후보 안내, 중복 이름), `StockCache`(`stale` 의 refresh·TTL, 코드 중복 제거, `clear`), 파사드 `find_stock` 과 캐시, `markets=[StockListMarket.KOSDAQ]` 인자, `stock_code` 미발견, 비동기.
- `tests/test_cli.py` — `kiwoom find`, 이름으로 `quote` 할 때 ka10099 경유 해석.
- 공백: `markets` 에 문자열·Enum 멤버 하나를 넘기는 경우, 동시 첫 조회에 대한 테스트는 없다.
