# `src/kiwoom_client/domestic/etf.py` — 코드 리뷰·데이터 흐름 명세

## 역할

키움 REST 리소스 `/api/dostk/etf`(ETF)의 TR 9개를 메서드 하나씩으로 감싼 얇은 래퍼다(`src/kiwoom_client/domestic/etf.py:1-20`). ETF 수익율, 종목정보, 일별·시간대별 추이, 전체 시세, 시간대별·일자별 체결, 시간대별 NAV, 시간대별 수급을 다룬다. 모두 조회 TR 이다.

파사드에서는 `api.etf` 로 접근한다(`src/kiwoom_client/_registry.py:184-189`). `etf.pyi` 스텁은 카탈로그로 만든 것으로 요청 필드(대부분 `stk_cd`)를 키워드 전용 인자로 펼친다. 런타임은 이 `.py` 의 `**kwargs` 다.

## 공개 인터페이스

| name | kind | signature | returns | raises |
|------|------|-----------|---------|--------|
| `ETF` | 클래스 | `ETF(client: ClientProtocol[ResponseT])`, `Generic[ResponseT]` | — | 없음 |
| `ETF.RESOURCE_URL` | 클래스 속성 | `"/api/dostk/etf"` | — | — |
| TR 메서드 9개(아래 표) | 메서드 | `(self, cont_yn: str = "N", next_key: str = "", **kwargs: Any) -> ResponseT` | sync: 응답 `dict`(`cont-yn`/`next-key` 포함), async: awaitable | 클라이언트가 던지는 것: `KiwoomAPIError` 계열, `httpx.HTTPStatusError`, `httpx` 전송 오류, `KiwoomAuthError`, `validate_params` 사용 시 `KiwoomParamError` |

| 메서드 | api_id | TR 이름(docstring) | 카탈로그 이름(다를 때만) | 줄 |
|--------|--------|--------------------|--------------------------|----|
| `return_rate` | ka40001 | ETF수익률요청 | ETF수익율요청 | `:22-26` |
| `stock_info` | ka40002 | ETF종목정보요청 | | `:28-32` |
| `daily_trend` | ka40003 | ETF일별추이요청 | | `:34-38` |
| `overall_market_price` | ka40004 | ETF전체시세요청 | | `:40-44` |
| `time_segment_trend` | ka40006 | ETF시간대별추이요청 | | `:46-50` |
| `time_segment_execution` | ka40007 | ETF시간대별체결요청 | | `:52-56` |
| `daily_execution` | ka40008 | ETF일자별체결요청 | | `:58-62` |
| `time_nav` | ka40009 | ETF시간대별NAV요청 | ETF시간대별NAV현황 | `:64-68` |
| `time_trend` | ka40010 | ETF시간대별추이요청 | ETF시간대별수급현황 | `:70-74` |

## 데이터 흐름

모든 메서드가 같은 경로를 탄다. 다른 것은 api_id 하나다.

입력: `cont_yn`(기본 `"N"`), `next_key`(기본 `""`), 나머지 키워드 인자 = 요청 본문.

1. `api.etf` 첫 접근 시 `ModuleRegistry` 가 `ETF(self._client)` 를 만들어 캐시한다(`src/kiwoom_client/_registry.py:184-189`). `self._client` 는 `BaseClient`/`AsyncBaseClient` 또는 `ValidatingClient` 래퍼(`src/kiwoom_client/__init__.py:127-130`).
2. 메서드가 `self._client.request(self.RESOURCE_URL, "<api_id>", kwargs, cont_yn, next_key)` 를 돌려준다(예: `src/kiwoom_client/domestic/etf.py:26`). 본문 가공 없음.
3. (선택) `ValidatingClient.request`(`src/kiwoom_client/spec/validation.py:115-129`)가 카탈로그로 본문 검사.
4. `BaseClient.request`(`src/kiwoom_client/base.py:327-431`): 헤더 구성(`:210-228`), TR별 속도 제한(`:362-363`), `POST /api/dostk/etf`(`:364`), 429·`return_code 5` 백오프 재시도, 401·`return_code 3` 토큰 재발급 1회, 응답 헤더 접기(`:399-402`), `return_code` 검사(`:426`).
5. 출력: sync 는 `dict`, async 는 코루틴(`src/kiwoom_client/base.py:525-616`).

연속조회는 자동이 아니다(`cont_yn="Y", next_key=resp["next-key"]` 로 재호출, 또는 `request_all`). 상태는 `self._client` 참조 하나, 부수효과는 HTTP 요청뿐이다. 데모에서는 카탈로그 채움값으로 답한다.

## 의존 관계

- import(패키지): `kiwoom_client.base` 의 `ClientProtocol`, `ResponseT`.
- 이 모듈을 import 하는 곳(Grep): `src/kiwoom_client/domestic/__init__.py:8`, `src/kiwoom_client/_registry.py:19`. 그 밖은 레지스트리 경유.

## 함수·클래스별 상세

### `ETF` (`:10-20`)

`RESOURCE_URL = "/api/dostk/etf"` (`:17`). `__init__` 은 `self._client = client` 만 한다(`:19-20`).

### TR 메서드 9개 (`:22-74`)

모두 `self._client.request(...)` 한 줄이다. api_id·TR 은 위 표. 첫 위치 인자가 `cont_yn` 이라 본문 필드는 키워드로만 넘긴다.

## 동시성·오류 처리

상태 변경·락이 없다. 예외를 잡거나 바꾸지 않는다. 속도 제한·재시도·토큰 갱신은 클라이언트 몫이다.

## 리뷰 소견

1. [Low] `src/kiwoom_client/domestic/etf.py:70-74` — `time_trend`(ka40010)의 docstring 이 "ETF시간대별추이요청 (ETF Time Trend)" 인데, 이 이름은 `time_segment_trend`(ka40006, `:49`)와 똑같다. 카탈로그상 ka40010 은 "ETF시간대별수급현황" 이다. `help(api.etf.time_trend)` 나 IDE 툴팁만 보는 사용자는 두 메서드가 같은 TR 이라고 오해하기 쉽다. 생성된 스텁(`src/kiwoom_client/domestic/etf.pyi:176-178`)에는 첫 줄 "ETF시간대별추이요청" 과 둘째 줄 "ETF시간대별수급현황" 이 함께 나와 모순으로 보인다. 메서드 이름 `time_trend` 도 내용(수급)과 맞지 않지만 공개 API 라 바꾸기 어렵다. docstring 을 "ETF시간대별수급현황 (ETF Time-Slot Supply/Demand)" 으로 고치고 스텁을 다시 만들면 된다.
2. [Info] `src/kiwoom_client/domestic/etf.py:67` — ka40009 docstring "ETF시간대별NAV요청" 과 카탈로그 "ETF시간대별NAV현황", `:25` ka40001 "수익률" 과 "수익율" 이 다르다. 같은 TR 을 가리키는 표기 차이다.
3. [Info] `src/kiwoom_client/domestic/etf.py:28-32` — 메서드 이름 `stock_info` 가 파사드의 `api.stock_info` 모듈과 같다. `api.etf.stock_info(...)`(ka40002)와 `api.stock_info.*` 는 다른 것이다.

그 밖에 특이 사항 없음.

## 관련 테스트

- `tests/test_modules.py` 의 `TestETFModule.test_return_rate`: `/api/dostk/etf` 로 나가는지(목).
- `tests/test_spec_catalog.py`, `tests/test_stubs.py`: api_id·URL·스텁 일관성.
- 빈틈: 9개 중 1개만 직접 호출 테스트가 있다. docstring 과 카탈로그 TR 이름이 어긋나는 것(소견 1)을 잡는 검사는 없다. `scripts/build_stubs.py` 가 두 이름을 모두 알고 있으므로, 스텁 생성 시 크게 다르면 경고하게 할 수 있다.
