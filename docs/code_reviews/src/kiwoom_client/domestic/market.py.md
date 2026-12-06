# `src/kiwoom_client/domestic/market.py` — 코드 리뷰·데이터 흐름 명세

## 역할

키움 REST 리소스 `/api/dostk/mrkcond`(시세)의 TR 25개를 메서드 하나씩으로 감싼 얇은 래퍼다(`src/kiwoom_client/domestic/market.py:1-20`). 호가, 일·주·월·시분 시세, 시세표성정보, 신주인수권 시세, 기관 매매, 체결강도, 투자자별 매매, 증권사별 매매동향, 일별 주가, 시간외 단일가, 프로그램매매 추이, 금현물 시세·호가를 다룬다. 모두 조회 TR 이다.

파사드에서는 `api.market` 으로 접근한다(`src/kiwoom_client/_registry.py:96-101`). `market.pyi` 스텁은 카탈로그로 만든 것으로 요청 필드를 키워드 전용 인자로 펼친다. 런타임은 이 `.py` 의 `**kwargs` 다. 이름이 같은 `kiwoom_client.demo.market.Market`(데모 합성 시장)과는 무관한 클래스다.

## 공개 인터페이스

| name | kind | signature | returns | raises |
|------|------|-----------|---------|--------|
| `Market` | 클래스 | `Market(client: ClientProtocol[ResponseT])`, `Generic[ResponseT]` | — | 없음 |
| `Market.RESOURCE_URL` | 클래스 속성 | `"/api/dostk/mrkcond"` | — | — |
| TR 메서드 25개(아래 표) | 메서드 | `(self, cont_yn: str = "N", next_key: str = "", **kwargs: Any) -> ResponseT` | sync: 응답 `dict`(`cont-yn`/`next-key` 포함), async: awaitable | 클라이언트가 던지는 것: `KiwoomAPIError` 계열, `httpx.HTTPStatusError`, `httpx` 전송 오류, `KiwoomAuthError`, `validate_params` 사용 시 `KiwoomParamError` |

| 메서드 | api_id | TR 이름(docstring) | 카탈로그 이름(다를 때만) | 줄 |
|--------|--------|--------------------|--------------------------|----|
| `stock_quote` | ka10004 | 주식호가요청 | | `:22-26` |
| `stock_daily_weekly_monthly` | ka10005 | 주식일주월시분요청 | | `:28-32` |
| `stock_minute_price` | ka10006 | 주식시분요청 | | `:34-38` |
| `order_book_info` | ka10007 | 시세표성정보요청 | | `:40-44` |
| `rights_issue_price` | ka10011 | 신주인수권전체시세요청 | | `:46-50` |
| `daily_institutional_trading` | ka10044 | 일별기관매매종목요청 | | `:52-56` |
| `institutional_trading_trend` | ka10045 | 종목별기관매매추이요청 | | `:58-62` |
| `hourly_execution_strength` | ka10046 | 체결강도추이시간별요청 | | `:64-68` |
| `daily_execution_strength` | ka10047 | 체결강도추이일별요청 | | `:70-74` |
| `intraday_investor_trading` | ka10063 | 장중투자자별매매요청 | | `:76-80` |
| `after_hours_investor_trading` | ka10066 | 장마감후투자자별매매요청 | | `:82-86` |
| `broker_stock_trading_trend` | ka10078 | 증권사별종목매매동향요청 | | `:88-92` |
| `daily_stock_price` | ka10086 | 일자별주가요청 | 일별주가요청 | `:94-98` |
| `after_hours_single_price` | ka10087 | 시간외단일가요청 | | `:100-104` |
| `program_trading_by_time` | ka90005 | 프로그램매매추이요청 시간대별 | | `:106-110` |
| `program_arbitrage_balance` | ka90006 | 프로그램매매차익잔고추이요청 | | `:112-116` |
| `cumulative_program_trading` | ka90007 | 프로그램매매누적추이요청 | | `:118-122` |
| `program_trading_by_stock_time` | ka90008 | 종목시간별프로그램매매추이요청 | | `:124-128` |
| `program_trading_by_date` | ka90010 | 프로그램매매추이요청 일자별 | | `:130-134` |
| `program_trading_by_stock_day` | ka90013 | 종목일별프로그램매매추이요청 | | `:136-140` |
| `gold_spot_execution_trend` | ka50010 | 금현물체결추이 | | `:142-146` |
| `gold_spot_daily_trend` | ka50012 | 금현물일별추이 | | `:148-152` |
| `gold_spot_expected_execution` | ka50087 | 금현물예상체결 | | `:154-158` |
| `gold_spot_price_info` | ka50100 | 금현물 시세정보 | | `:160-164` |
| `gold_spot_order_book` | ka50101 | 금현물 호가 | | `:166-170` |

## 데이터 흐름

모든 메서드가 같은 경로를 탄다. 다른 것은 api_id 하나다.

입력: `cont_yn`(기본 `"N"`), `next_key`(기본 `""`), 나머지 키워드 인자 = 요청 본문(예: `stk_cd="005930"`).

1. `api.market` 첫 접근 시 `ModuleRegistry` 가 `Market(self._client)` 를 만들어 캐시한다(`src/kiwoom_client/_registry.py:96-101`). `self._client` 는 `BaseClient`/`AsyncBaseClient` 또는 `ValidatingClient` 래퍼(`src/kiwoom_client/__init__.py:127-130`).
2. 메서드가 `self._client.request(self.RESOURCE_URL, "<api_id>", kwargs, cont_yn, next_key)` 를 돌려준다(예: `src/kiwoom_client/domestic/market.py:26`). 본문 가공 없음.
3. (선택) `ValidatingClient.request`(`src/kiwoom_client/spec/validation.py:115-129`)가 카탈로그로 본문 검사.
4. `BaseClient.request`(`src/kiwoom_client/base.py:327-431`): 헤더 구성(`:210-228`), TR별 속도 제한(`:362-363`), `POST /api/dostk/mrkcond`(`:364`), 429·`return_code 5` 백오프 재시도, 401·`return_code 3` 토큰 재발급 1회, 응답 헤더 접기(`:399-402`), `return_code` 검사(`:426`).
5. 출력: sync 는 `dict`, async 는 코루틴(`src/kiwoom_client/base.py:525-616`).

연속조회는 자동이 아니다(`cont_yn="Y", next_key=resp["next-key"]` 로 재호출, 또는 `request_all`). 상태는 `self._client` 참조 하나, 부수효과는 HTTP 요청뿐이다. 데모에서는 이 모듈의 TR 에 전용 핸들러가 없어 카탈로그 채움값으로 답한다(호가 필드는 `_guess` 가 현재가로 채운다, `src/kiwoom_client/demo/backend.py:303-304`).

## 의존 관계

- import(패키지): `kiwoom_client.base` 의 `ClientProtocol`, `ResponseT`.
- 이 모듈을 import 하는 곳(Grep): `src/kiwoom_client/domestic/__init__.py:10`, `src/kiwoom_client/_registry.py:21`. 그 밖은 레지스트리 경유.

## 함수·클래스별 상세

### `Market` (`:10-20`)

`RESOURCE_URL = "/api/dostk/mrkcond"` (`:17`). `__init__` 은 `self._client = client` 만 한다(`:19-20`).

### TR 메서드 25개 (`:22-170`)

모두 `self._client.request(...)` 한 줄이다. api_id·TR 은 위 표. 첫 위치 인자가 `cont_yn` 이라 본문 필드는 키워드로만 넘긴다(`api.market.stock_quote("005930")` 은 본문이 비어 나간다).

## 동시성·오류 처리

상태 변경·락이 없다. 예외를 잡거나 바꾸지 않는다. 속도 제한·재시도·토큰 갱신은 클라이언트 몫이다.

## 리뷰 소견

1. [Info] `src/kiwoom_client/domestic/market.py:97` — ka10086 docstring "일자별주가요청" 이 카탈로그 "일별주가요청" 과 다르다. 같은 TR 을 가리키는 표기 차이다.
2. [Info] `src/kiwoom_client/domestic/market.py:10` — 클래스 이름 `Market` 이 `kiwoom_client.demo.market.Market` 과 같다. 둘이 같은 파일에서 import 되는 곳은 없어(Grep) 실제 충돌은 없지만, 검색·리뷰 때 헷갈릴 수 있다.

그 밖에 특이 사항 없음.

## 관련 테스트

- `tests/test_modules.py` 의 `TestMarketModule`: `stock_quote`, `gold_spot_price_info`.
- `tests/test_spec_catalog.py`, `tests/test_stubs.py`: api_id·URL·스텁 일관성.
- `tests/test_demo_backend.py::test_every_rest_tr_answers_with_catalog_fields`: 데모 채움값이 카탈로그 필드를 갖추는지.
- 빈틈: 25개 중 2개만 직접 호출 테스트가 있다. 나머지는 카탈로그 일괄 검사로 덮인다.
