# `src/kiwoom_client/domestic/ranking.py` — 코드 리뷰·데이터 흐름 명세

## 역할

키움 REST 리소스 `/api/dostk/rkinfo`(순위정보)의 TR 23개를 메서드 하나씩으로 감싼 얇은 래퍼다(`src/kiwoom_client/domestic/ranking.py:1-20`). 호가잔량, 잔량율·거래량 급증, 등락률(전일대비·예상체결), 거래량(당일·전일), 거래대금, 신용비율, 외인 매매·연속순매매·한도소진, 외국계 창구, 증권사·거래원 순위, 투자자별 매매, 시간외 단일가 등락율, 외국인·기관 매매 상위를 다룬다. 모두 조회 TR 이다.

파사드에서는 `api.ranking` 으로 접근한다(`src/kiwoom_client/_registry.py:124-129`). `ranking.pyi` 스텁은 카탈로그로 만든 것으로 요청 필드(`mrkt_tp`, `sort_tp`, `stex_tp` 등)를 키워드 전용 인자로 펼친다. 런타임은 이 `.py` 의 `**kwargs` 다. MCP 의 "오늘 많이 움직인 종목" 같은 의도 도구가 이 모듈의 ka10027·ka10030·ka10032·ka10023 을 쓴다.

## 공개 인터페이스

| name | kind | signature | returns | raises |
|------|------|-----------|---------|--------|
| `Ranking` | 클래스 | `Ranking(client: ClientProtocol[ResponseT])`, `Generic[ResponseT]` | — | 없음 |
| `Ranking.RESOURCE_URL` | 클래스 속성 | `"/api/dostk/rkinfo"` | — | — |
| TR 메서드 23개(아래 표) | 메서드 | `(self, cont_yn: str = "N", next_key: str = "", **kwargs: Any) -> ResponseT` | sync: 응답 `dict`(`cont-yn`/`next-key` 포함), async: awaitable | 클라이언트가 던지는 것: `KiwoomAPIError` 계열, `httpx.HTTPStatusError`, `httpx` 전송 오류, `KiwoomAuthError`, `validate_params` 사용 시 `KiwoomParamError` |

| 메서드 | api_id | TR 이름(docstring) | 카탈로그 이름(다를 때만) | 줄 |
|--------|--------|--------------------|--------------------------|----|
| `top_order_book_volume` | ka10020 | 호가잔량상위요청 | | `:22-26` |
| `sudden_order_book_increase` | ka10021 | 호가잔량급증요청 | | `:28-32` |
| `sudden_order_ratio_increase` | ka10022 | 잔량율급증요청 | | `:34-38` |
| `sudden_volume_increase` | ka10023 | 거래량급증요청 | | `:40-44` |
| `top_change_rate` | ka10027 | 전일대비등락률상위요청 | | `:46-50` |
| `top_expected_change_rate` | ka10029 | 예상체결등락률상위요청 | | `:52-56` |
| `top_volume_today` | ka10030 | 당일거래량상위요청 | | `:58-62` |
| `top_volume_yesterday` | ka10031 | 전일거래량상위요청 | | `:64-68` |
| `top_trading_value` | ka10032 | 거래대금상위요청 | | `:70-74` |
| `top_credit_ratio` | ka10033 | 신용비율상위요청 | | `:76-80` |
| `top_foreign_trades_by_period` | ka10034 | 외인기간별매매상위요청 | | `:82-86` |
| `top_foreign_consecutive_buy` | ka10035 | 외인연속순매매상위요청 | | `:88-92` |
| `top_foreign_limit_increase` | ka10036 | 외인한도소진율증가상위 | | `:94-98` |
| `top_foreign_broker_trading` | ka10037 | 외국계창구매매상위요청 | | `:100-104` |
| `broker_ranking_by_stock` | ka10038 | 종목별증권사순위요청 | | `:106-110` |
| `top_broker_by_stock` | ka10039 | 증권사별매매상위요청 | | `:112-116` |
| `main_brokers_today` | ka10040 | 당일주요거래원요청 | | `:118-122` |
| `top_net_buying_brokers` | ka10042 | 순매수거래원순위요청 | | `:124-128` |
| `departed_brokers_today` | ka10053 | 당일상위이탈원요청 | | `:130-134` |
| `same_day_net_buying_rank` | ka10062 | 동일순매매순위요청 | | `:136-140` |
| `top_intraday_investor_trading` | ka10065 | 장중투자자별매매상위요청 | | `:142-146` |
| `after_hours_change_rate_rank` | ka10098 | 시간외단일가등락율순위요청 | | `:148-152` |
| `top_foreign_institution_trades` | ka90009 | 외국인기관매매상위요청 | | `:154-158` |

## 데이터 흐름

모든 메서드가 같은 경로를 탄다. 다른 것은 api_id 하나다.

입력: `cont_yn`(기본 `"N"`), `next_key`(기본 `""`), 나머지 키워드 인자 = 요청 본문(예: `mrkt_tp="000"`, `sort_tp="1"`, `stex_tp="1"`).

1. `api.ranking` 첫 접근 시 `ModuleRegistry` 가 `Ranking(self._client)` 를 만들어 캐시한다(`src/kiwoom_client/_registry.py:124-129`). `self._client` 는 `BaseClient`/`AsyncBaseClient` 또는 `ValidatingClient` 래퍼(`src/kiwoom_client/__init__.py:127-130`).
2. 메서드가 `self._client.request(self.RESOURCE_URL, "<api_id>", kwargs, cont_yn, next_key)` 를 돌려준다(예: `src/kiwoom_client/domestic/ranking.py:26`). 본문 가공 없음.
3. (선택) `ValidatingClient.request`(`src/kiwoom_client/spec/validation.py:115-129`)가 카탈로그로 본문 검사.
4. `BaseClient.request`(`src/kiwoom_client/base.py:327-431`): 헤더 구성(`:210-228`), TR별 속도 제한(`:362-363`), `POST /api/dostk/rkinfo`(`:364`), 429·`return_code 5` 백오프 재시도, 401·`return_code 3` 토큰 재발급 1회, 응답 헤더 접기(`:399-402`), `return_code` 검사(`:426`).
5. 출력: sync 는 `dict`, async 는 코루틴(`src/kiwoom_client/base.py:525-616`).

연속조회는 자동이 아니다(`cont_yn="Y", next_key=resp["next-key"]` 로 재호출, 또는 `request_all`). 상태는 `self._client` 참조 하나, 부수효과는 HTTP 요청뿐이다. 데모에서는 ka10023·ka10027·ka10030·ka10032 를 전용 핸들러가 정렬·필터해 답하고(`src/kiwoom_client/demo/backend.py:508-569`), 나머지는 카탈로그 채움값으로 답한다.

## 의존 관계

- import(패키지): `kiwoom_client.base` 의 `ClientProtocol`, `ResponseT`.
- 이 모듈을 import 하는 곳(Grep): `src/kiwoom_client/domestic/__init__.py:12`, `src/kiwoom_client/_registry.py:23`. 그 밖은 레지스트리 경유다. MCP 순위 의도 도구는 메서드 이름 문자열(`top_volume_today`, `top_change_rate` 등)과 api_id 로 이 모듈을 가리킨다(`src/kiwoom_client/mcp/intents/movers.py:6-10`, `:50-76`). 메서드 이름을 바꾸면 그쪽도 함께 바꿔야 한다.

## 함수·클래스별 상세

### `Ranking` (`:10-20`)

`RESOURCE_URL = "/api/dostk/rkinfo"` (`:17`). `__init__` 은 `self._client = client` 만 한다(`:19-20`).

### TR 메서드 23개 (`:22-158`)

모두 `self._client.request(...)` 한 줄이다. api_id·TR 은 위 표. 첫 위치 인자가 `cont_yn` 이라 본문 필드는 키워드로만 넘긴다.

## 동시성·오류 처리

상태 변경·락이 없다. 예외를 잡거나 바꾸지 않는다. 속도 제한(TR 마다 별도 버킷)·재시도·토큰 갱신은 클라이언트 몫이다. 순위 TR 여러 개를 동시에 부르면 TR 이 달라 버킷이 따로라 서로 막지 않는다.

## 리뷰 소견

1. [Info] `src/kiwoom_client/domestic/ranking.py:103` — ka10037 의 영문 설명 "(Top Foreign Holding Broker Trading)" 은 TR 내용(외국계 창구 매매 상위)과 어긋난다. 메서드 이름 `top_foreign_broker_trading` 과 한글 이름은 맞다. 문서 표기 문제다.

그 밖에 특이 사항 없음. docstring 의 한글 TR 이름 23개는 모두 카탈로그와 같다.

## 관련 테스트

- `tests/test_modules.py` 의 `TestRankingModule.test_top_volume_today`.
- `tests/test_spec_catalog.py`, `tests/test_stubs.py`, `tests/test_docs_request_fields.py`: api_id·URL·스텁·문서 요청 필드 일관성.
- `tests/test_demo_backend.py::test_rankings_are_sorted_and_filtered_by_market`, `tests/test_mcp_intent_movers.py`: 데모 순위 정렬과 MCP 순위 의도 도구.
- 빈틈: 23개 중 1개만 직접 호출 테스트가 있다. 나머지는 카탈로그 일괄 검사로 덮인다.
