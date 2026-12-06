# `src/kiwoom_client/domestic/chart.py` — 코드 리뷰·데이터 흐름 명세

## 역할

키움 REST 리소스 `/api/dostk/chart`(차트)의 TR 21개를 메서드 하나씩으로 감싼 얇은 래퍼다(`src/kiwoom_client/domestic/chart.py:1-20`). 종목 틱·분·일·주·월·년봉, 업종 틱·분·일·주·월·년봉, 투자자·기관 차트, 금현물 차트를 다룬다. 모두 조회 TR 이다.

파사드에서는 `api.chart` 로 접근한다(`src/kiwoom_client/_registry.py:103-108`). `chart.pyi` 는 `scripts/build_stubs.py` 가 카탈로그로 만든 스텁으로, 요청 필드(`stk_cd`, `base_dt`, `upd_stkpc_tp` 등)를 키워드 전용 인자로 펼친다. 런타임은 이 `.py` 의 `**kwargs` 다. OHLCV 로 바꾸는 편의 함수(`to_ohlcv`, `ohlcv_rows`)는 이 모듈이 아니라 `kiwoom_client.parsing` 쪽에 있다.

## 공개 인터페이스

| name | kind | signature | returns | raises |
|------|------|-----------|---------|--------|
| `Chart` | 클래스 | `Chart(client: ClientProtocol[ResponseT])`, `Generic[ResponseT]` | — | 없음 |
| `Chart.RESOURCE_URL` | 클래스 속성 | `"/api/dostk/chart"` | — | — |
| TR 메서드 21개(아래 표) | 메서드 | `(self, cont_yn: str = "N", next_key: str = "", **kwargs: Any) -> ResponseT` | sync: 응답 `dict`(`cont-yn`/`next-key` 포함), async: awaitable | 클라이언트가 던지는 것: `KiwoomAPIError` 계열, `httpx.HTTPStatusError`, `httpx` 전송 오류, `KiwoomAuthError`, `validate_params` 사용 시 `KiwoomParamError` |

| 메서드 | api_id | TR 이름(docstring) | 카탈로그 이름(다를 때만) | 줄 |
|--------|--------|--------------------|--------------------------|----|
| `investor_institution_chart` | ka10060 | 종목별투자자기관별차트요청 | | `:22-26` |
| `intraday_investor_chart` | ka10064 | 시간대별투자자매매차트요청 | 장중투자자별매매차트요청 | `:28-32` |
| `stock_tick_chart` | ka10079 | 주식틱차트요청 | 주식틱차트조회요청 | `:34-38` |
| `stock_minute_chart` | ka10080 | 주식분봉차트요청 | 주식분봉차트조회요청 | `:40-44` |
| `stock_daily_chart` | ka10081 | 주식일봉차트요청 | 주식일봉차트조회요청 | `:46-50` |
| `stock_weekly_chart` | ka10082 | 주식주봉차트요청 | 주식주봉차트조회요청 | `:52-56` |
| `stock_monthly_chart` | ka10083 | 주식월봉차트요청 | 주식월봉차트조회요청 | `:58-62` |
| `stock_yearly_chart` | ka10094 | 주식년봉차트요청 | 주식년봉차트조회요청 | `:64-68` |
| `industry_tick_chart` | ka20004 | 업종틱차트요청 | 업종틱차트조회요청 | `:70-74` |
| `industry_minute_chart` | ka20005 | 업종분봉차트요청 | 업종분봉조회요청 | `:76-80` |
| `industry_daily_chart` | ka20006 | 업종일봉차트요청 | 업종일봉조회요청 | `:82-86` |
| `industry_weekly_chart` | ka20007 | 업종주봉차트요청 | 업종주봉조회요청 | `:88-92` |
| `industry_monthly_chart` | ka20008 | 업종월봉차트요청 | 업종월봉조회요청 | `:94-98` |
| `industry_yearly_chart` | ka20019 | 업종년봉차트요청 | 업종년봉조회요청 | `:100-104` |
| `gold_spot_tick_chart` | ka50079 | 금현물틱차트조회요청 | | `:106-110` |
| `gold_spot_minute_chart` | ka50080 | 금현물분봉차트조회요청 | | `:112-116` |
| `gold_spot_daily_chart` | ka50081 | 금현물일봉차트조회요청 | | `:118-122` |
| `gold_spot_weekly_chart` | ka50082 | 금현물주봉차트조회요청 | | `:124-128` |
| `gold_spot_monthly_chart` | ka50083 | 금현물월봉차트조회요청 | | `:130-134` |
| `gold_spot_intraday_tick_chart` | ka50091 | 금현물당일틱차트조회요청 | | `:136-140` |
| `gold_spot_intraday_minute_chart` | ka50092 | 금현물당일분봉차트조회요청 | | `:142-146` |

## 데이터 흐름

모든 메서드가 같은 경로를 탄다. 다른 것은 api_id 하나다.

입력: `cont_yn`(기본 `"N"`), `next_key`(기본 `""`), 나머지 키워드 인자 전부 = 요청 본문(예: `stk_cd="005930"`, `base_dt="20261127"`, `upd_stkpc_tp="1"`).

1. `api.chart` 첫 접근 시 `ModuleRegistry` 가 `Chart(self._client)` 를 만들어 캐시한다(`src/kiwoom_client/_registry.py:103-108`). `self._client` 는 `BaseClient`/`AsyncBaseClient` 또는 `ValidatingClient` 래퍼다(`src/kiwoom_client/__init__.py:127-130`).
2. 메서드가 `self._client.request(self.RESOURCE_URL, "<api_id>", kwargs, cont_yn, next_key)` 를 돌려준다(예: `src/kiwoom_client/domestic/chart.py:50`). 본문 가공 없음.
3. (선택) `ValidatingClient.request`(`src/kiwoom_client/spec/validation.py:115-129`)가 카탈로그로 본문 검사.
4. `BaseClient.request`(`src/kiwoom_client/base.py:327-431`): 헤더 구성(`:210-228`), TR별 속도 제한(`:362-363`), `POST /api/dostk/chart`(`:364`), 429·`return_code 5` 백오프 재시도, 401·`return_code 3` 토큰 재발급 1회, 응답 헤더 `cont-yn`/`next-key` 를 본문에 접기(`:399-402`), `return_code` 검사(`:426`).
5. 출력: sync 는 `dict`, async 는 `AsyncBaseClient.request`(`src/kiwoom_client/base.py:525-616`)의 코루틴.

연속조회: 차트 TR 은 한 번에 수백 행씩 오고 `cont-yn: "Y"` 로 이어지는 경우가 많다. 이 모듈은 자동 페이징을 하지 않는다. 호출자가 `cont_yn="Y", next_key=resp["next-key"]` 로 다시 부르거나, `api._base_client.request_all("/api/dostk/chart", "ka10081", body, data_key="stk_dt_pole_chart_qry")`(`src/kiwoom_client/base.py:433-464`)을 쓴다. 데모 백엔드도 이 연속조회를 흉내 낸다(일봉 300행, 분봉 900행 단위, `src/kiwoom_client/demo/backend.py:62-64`).

상태: `self._client` 참조 하나. 부수효과는 클라이언트를 통한 HTTP 요청뿐이다. 데모에서는 ka10080~ka10083·ka10094 를 전용 핸들러가, 나머지를 카탈로그 채움값이 답한다.

## 의존 관계

- import(패키지): `kiwoom_client.base` 의 `ClientProtocol`, `ResponseT`.
- 이 모듈을 import 하는 곳(Grep): `src/kiwoom_client/domestic/__init__.py:4`, `src/kiwoom_client/_registry.py:15`. MCP 차트 의도 도구, `spec.endpoint_index`, 스텁 생성기는 레지스트리 경유로 쓴다.

## 함수·클래스별 상세

### `Chart` (`:10-20`)

`RESOURCE_URL = "/api/dostk/chart"` (`:17`). `__init__` 은 `self._client = client` 만 한다(`:19-20`).

### TR 메서드 21개 (`:22-146`)

모두 `self._client.request(...)` 한 줄을 돌려준다. api_id·TR 은 위 표. docstring 첫 줄은 스텁 요약으로 재사용된다.

경계 사례: 첫 위치 인자가 `cont_yn` 이므로 본문 필드는 반드시 키워드로 넘긴다(`api.chart.stock_daily_chart("005930")` 은 `"005930"` 을 `cont-yn` 헤더에 넣는다).

## 동시성·오류 처리

상태 변경·락이 없다. 예외를 잡거나 바꾸지 않는다. 속도 제한·재시도·토큰 갱신은 모두 클라이언트 몫이다.

## 리뷰 소견

1. [Info] `src/kiwoom_client/domestic/chart.py:31`, `:37-67`, `:73-103` — docstring 의 TR 이름 13개가 카탈로그와 다르다(위 표). 대부분 "차트요청" ↔ "차트조회요청"/"조회요청" 같은 표기 차이다. ka10064 는 "시간대별투자자매매차트요청" 대 "장중투자자별매매차트요청" 으로 이름이 다르지만 같은 TR 을 가리킨다. 스텁 docstring 에는 두 이름이 함께 나온다. 기능 영향은 없다.

그 밖에 특이 사항 없음.

## 관련 테스트

- `tests/test_modules.py` 의 `TestChartModule`: `stock_daily_chart`, `gold_spot_daily_chart`.
- `tests/test_async.py`, `tests/test_response_types.py`, `tests/test_docs_request_fields.py`: 차트 메서드 호출과 응답 타입·문서 예제.
- `tests/test_demo_backend.py`: 데모 일봉 600행 연속조회, 분봉 커버리지.
- `tests/test_spec_catalog.py`, `tests/test_stubs.py`: api_id·URL·스텁 일관성.
- 빈틈: 업종·투자자 차트(ka20004~ka20019, ka10060, ka10064)는 직접 호출 테스트가 없고 카탈로그 일괄 검사로만 덮인다.
