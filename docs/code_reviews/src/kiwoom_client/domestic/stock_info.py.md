# `src/kiwoom_client/domestic/stock_info.py` — 코드 리뷰·데이터 흐름 명세

## 역할

키움 REST 리소스 `/api/dostk/stkinfo`(종목정보)의 TR 31개를 메서드 하나씩으로 감싼 얇은 래퍼다(`src/kiwoom_client/domestic/stock_info.py:1-20`). 주식 기본정보, 거래원, 체결정보, 신용매매 동향, 일별 거래상세, 신고저가·상하한가·고저가 근접·가격 급등락, 거래량 갱신, 매물대, 고저 PER, 시가대비 등락률, 거래원 매물대·순간거래량, VI 발동 종목, 당일·전일 체결, 투자자·기관별 매매, 관심종목 정보, 종목·업종·회원사 리스트, 프로그램 순매수 상위·종목별 현황, 실시간 조회순위, 신용융자 가능종목·문의를 다룬다. 모두 조회 TR 이다.

이 모듈은 패키지에서 가장 많이 쓰이는 모듈이다. ka10001(기본정보)은 시세 조회의 기본 경로이고, ka10099(종목정보 리스트)는 종목명 → 코드 해석 캐시(`stocks.py` 의 `StockCache`, 파사드의 `stock_list`/`find_stock`)의 원천이다.

파사드에서는 `api.stock_info` 로 접근한다(`src/kiwoom_client/_registry.py:89-94`). `stock_info.pyi` 스텁은 카탈로그로 만든 것으로 요청 필드를 키워드 전용 인자로 펼친다. 런타임은 이 `.py` 의 `**kwargs` 다.

## 공개 인터페이스

| name | kind | signature | returns | raises |
|------|------|-----------|---------|--------|
| `StockInfo` | 클래스 | `StockInfo(client: ClientProtocol[ResponseT])`, `Generic[ResponseT]` | — | 없음 |
| `StockInfo.RESOURCE_URL` | 클래스 속성 | `"/api/dostk/stkinfo"` | — | — |
| TR 메서드 31개(아래 표) | 메서드 | `(self, cont_yn: str = "N", next_key: str = "", **kwargs: Any) -> ResponseT` | sync: 응답 `dict`(`cont-yn`/`next-key` 포함), async: awaitable | 클라이언트가 던지는 것: `KiwoomAPIError` 계열(모르는 종목이면 `KiwoomStockNotFoundError`), `httpx.HTTPStatusError`, `httpx` 전송 오류, `KiwoomAuthError`, `validate_params` 사용 시 `KiwoomParamError` |

| 메서드 | api_id | TR 이름(docstring) | 카탈로그 이름(다를 때만) | 줄 |
|--------|--------|--------------------|--------------------------|----|
| `basic_stock_info` | ka10001 | 종목기본정보요청 | 주식기본정보요청 | `:22-26` |
| `stock_trading_agent` | ka10002 | 종목거래원요청 | 주식거래원요청 | `:28-32` |
| `execution_info` | ka10003 | 체결정보요청 | | `:34-38` |
| `credit_trading_trend` | ka10013 | 신용매매동향요청 | | `:40-44` |
| `daily_transaction_detail` | ka10015 | 일별거래상세요청 | | `:46-50` |
| `new_high_low` | ka10016 | 신고저가요청 | | `:52-56` |
| `upper_lower_limit` | ka10017 | 상하한가요청 | | `:58-62` |
| `near_high_low` | ka10018 | 고저근접요청 | 고저가근접요청 | `:64-68` |
| `rapid_price_change` | ka10019 | 급등락요청 | 가격급등락요청 | `:70-74` |
| `trading_volume_update` | ka10024 | 거래량갱신요청 | | `:76-80` |
| `volume_concentration` | ka10025 | 매물대집중요청 | | `:82-86` |
| `high_low_per` | ka10026 | 고저PER요청 | | `:88-92` |
| `change_rate_vs_opening` | ka10028 | 시가대비등락률요청 | | `:94-98` |
| `trading_agent_supply_demand` | ka10043 | 거래원매물대분석요청 | | `:100-104` |
| `trading_agent_instant_volume` | ka10052 | 거래원순간거래량요청 | | `:106-110` |
| `vi_triggered_stocks` | ka10054 | 변동성완화장치발동종목요청 | | `:112-116` |
| `today_vs_yesterday_volume` | ka10055 | 당일전일체결량요청 | | `:118-122` |
| `daily_trading_by_investor` | ka10058 | 투자자별일별매매종목요청 | | `:124-128` |
| `investor_institution_by_stock` | ka10059 | 투자자기관별종목별요청 | 종목별투자자기관별요청 | `:130-134` |
| `investor_institution_aggregate` | ka10061 | 종목별투자자기관별합계요청 | | `:136-140` |
| `today_vs_yesterday_execution` | ka10084 | 당일전일체결요청 | | `:142-146` |
| `watchlist_stock_info` | ka10095 | 관심종목정보요청 | 지정종목 정보요청 | `:148-152` |
| `stock_info_list` | ka10099 | 종목정보 리스트 | | `:154-158` |
| `stock_info_inquiry` | ka10100 | 종목정보 조회 | | `:160-164` |
| `industry_code_list` | ka10101 | 업종코드 리스트 | | `:166-170` |
| `member_company_list` | ka10102 | 회원사 리스트 | | `:172-176` |
| `program_buy_top50` | ka90003 | 프로그램순매수상위50요청 | | `:178-182` |
| `program_trading_by_stock` | ka90004 | 종목별프로그램매매현황요청 | | `:184-188` |
| `realtime_stock_inquiry_rank` | ka00198 | 실시간종목조회순위 | | `:190-194` |
| `margin_loan_available_stocks` | kt20016 | 신용융자 가능종목요청 | | `:196-200` |
| `margin_loan_inquiry` | kt20017 | 신용융자 가능문의 | | `:202-206` |

## 데이터 흐름

모든 메서드가 같은 경로를 탄다. 다른 것은 api_id 하나다.

입력: `cont_yn`(기본 `"N"`), `next_key`(기본 `""`), 나머지 키워드 인자 = 요청 본문(예: `stk_cd="005930"`, ka10099 는 `mrkt_tp="0"`, ka10095 는 `stk_cd="005930|000660"`).

1. `api.stock_info` 첫 접근 시 `ModuleRegistry` 가 `StockInfo(self._client)` 를 만들어 캐시한다(`src/kiwoom_client/_registry.py:89-94`). `self._client` 는 `BaseClient`/`AsyncBaseClient` 또는 `ValidatingClient` 래퍼(`src/kiwoom_client/__init__.py:127-130`).
2. 메서드가 `self._client.request(self.RESOURCE_URL, "<api_id>", kwargs, cont_yn, next_key)` 를 돌려준다(예: `src/kiwoom_client/domestic/stock_info.py:26`). 본문 가공 없음.
3. (선택) `ValidatingClient.request`(`src/kiwoom_client/spec/validation.py:115-129`)가 카탈로그로 본문 검사.
4. `BaseClient.request`(`src/kiwoom_client/base.py:327-431`): 헤더 구성(`:210-228`), TR별 속도 제한(`:362-363`), `POST /api/dostk/stkinfo`(`:364`), 429·`return_code 5` 백오프 재시도, 401·`return_code 3` 토큰 재발급 1회, 응답 헤더 접기(`:399-402`), `return_code` 검사(`:426`). 모르는 종목코드는 키움이 `[1902:종목정보가 없습니다]` 류로 답하고, 클라이언트가 이를 `KiwoomStockNotFoundError` 로 분류한다.
5. 출력: sync 는 `dict`, async 는 코루틴(`src/kiwoom_client/base.py:525-616`).

연속조회는 자동이 아니다(`cont_yn="Y", next_key=resp["next-key"]` 로 재호출, 또는 `request_all`). 상태는 `self._client` 참조 하나, 부수효과는 HTTP 요청뿐이다. 데모에서는 ka10001·ka10095·ka10099·ka10059 를 전용 핸들러가(`src/kiwoom_client/demo/backend.py:376-453`, `:573-612`), 나머지를 카탈로그 채움값이 답한다.

## 의존 관계

- import(패키지): `kiwoom_client.base` 의 `ClientProtocol`, `ResponseT`.
- 이 모듈을 import 하는 곳(Grep): `src/kiwoom_client/domestic/__init__.py:16`, `src/kiwoom_client/_registry.py:27`. 그 밖은 레지스트리 경유다(파사드의 종목 검색, MCP 시세·조회 의도 도구, CLI).

## 함수·클래스별 상세

### `StockInfo` (`:10-20`)

`RESOURCE_URL = "/api/dostk/stkinfo"` (`:17`). `__init__` 은 `self._client = client` 만 한다(`:19-20`).

### TR 메서드 31개 (`:22-206`)

모두 `self._client.request(...)` 한 줄이다. api_id·TR 은 위 표. 첫 위치 인자가 `cont_yn` 이므로 `api.stock_info.basic_stock_info("005930")` 은 `"005930"` 을 `cont-yn` 헤더에 넣고 본문을 비운 채 보낸다. 반드시 `basic_stock_info(stk_cd="005930")` 처럼 키워드로 넘긴다. 가장 자주 쓰이는 메서드라 이 실수가 가장 나기 쉬운 곳이다.

## 동시성·오류 처리

상태 변경·락이 없다. 예외를 잡거나 바꾸지 않는다. 속도 제한·재시도·토큰 갱신은 클라이언트 몫이다.

## 리뷰 소견

1. [Info] `src/kiwoom_client/domestic/stock_info.py:25`, `:31`, `:67`, `:73`, `:133`, `:151` — docstring 이름 6개가 카탈로그와 다르다(위 표). 대부분 표기 차이다. ka10059 는 "투자자기관별종목별요청" 대 "종목별투자자기관별요청" 으로 어순이 바뀌었고, ka10095 는 "관심종목정보요청" 대 "지정종목 정보요청" 이다. 스텁 docstring 에는 두 이름이 함께 나온다.
2. [Info] `src/kiwoom_client/domestic/stock_info.py:22-26` — 위치 인자 함정(위 "함수·클래스별 상세"). 공통 시그니처 설계에서 오는 것으로 모든 모듈에 해당하지만, 종목코드 하나만 받는 이 모듈의 메서드에서 특히 실수하기 쉽다. 스텁은 요청 필드를 키워드 전용(`*` 뒤)으로 선언하므로 mypy·IDE 를 쓰는 사용자는 경고를 받는다.

그 밖에 특이 사항 없음.

## 관련 테스트

- `tests/test_modules.py` 의 `TestStockInfoModule`: `basic_stock_info`, `realtime_stock_inquiry_rank`, `margin_loan_available_stocks`.
- `tests/test_async.py`: async 파사드에서 `basic_stock_info` 가 awaitable.
- `tests/test_validate_params.py`: `validate_params` 경고·오류 모드.
- `tests/test_token_cache.py`, `tests/test_token_refresh.py`: 이 모듈 호출을 매개로 토큰 캐시·재발급 검증.
- `tests/test_stocks.py`: ka10099 기반 종목 캐시.
- `tests/test_demo_backend.py`, `tests/test_demo_entry.py`: 데모에서 기본정보·관심종목·리스트.
- `tests/test_spec_catalog.py`, `tests/test_stubs.py`: api_id·URL·스텁 일관성.
- 빈틈: 31개 중 3개만 직접 호출 테스트가 있다(다른 테스트가 ka10001·ka10099 를 간접으로 많이 쓴다). 나머지는 카탈로그 일괄 검사로 덮인다.
