# `src/kiwoom_client/domestic/elw.py` — 코드 리뷰·데이터 흐름 명세

## 역할

키움 REST 리소스 `/api/dostk/elw`(ELW)의 TR 11개를 메서드 하나씩으로 감싼 얇은 래퍼다(`src/kiwoom_client/domestic/elw.py:1-20`). 민감도 지표, 급등락, 거래원별 순매수, LP 보유 추이, 괴리율, 조건검색(REST), 등락율·잔량 순위, 근접율, 종목 상세를 다룬다. 모두 조회 TR 이다.

파사드에서는 `api.elw` 로 접근한다(`src/kiwoom_client/_registry.py:177-182`). `elw.pyi` 스텁은 `scripts/build_stubs.py` 가 카탈로그로 만들며 요청 필드를 키워드 전용 인자로 펼친다. 런타임은 이 `.py` 의 `**kwargs` 다.

## 공개 인터페이스

| name | kind | signature | returns | raises |
|------|------|-----------|---------|--------|
| `ELW` | 클래스 | `ELW(client: ClientProtocol[ResponseT])`, `Generic[ResponseT]` | — | 없음 |
| `ELW.RESOURCE_URL` | 클래스 속성 | `"/api/dostk/elw"` | — | — |
| TR 메서드 11개(아래 표) | 메서드 | `(self, cont_yn: str = "N", next_key: str = "", **kwargs: Any) -> ResponseT` | sync: 응답 `dict`(`cont-yn`/`next-key` 포함), async: awaitable | 클라이언트가 던지는 것: `KiwoomAPIError` 계열, `httpx.HTTPStatusError`, `httpx` 전송 오류, `KiwoomAuthError`, `validate_params` 사용 시 `KiwoomParamError` |

| 메서드 | api_id | TR 이름(docstring) | 카탈로그 이름(다를 때만) | 줄 |
|--------|--------|--------------------|--------------------------|----|
| `daily_sensitivity_indicator` | ka10048 | ELW일별민감도지표요청 | | `:22-26` |
| `sensitivity_indicator` | ka10050 | ELW민감도지표요청 | | `:28-32` |
| `price_spike` | ka30001 | ELW급등락요청 | ELW가격급등락요청 | `:34-38` |
| `top_net_buying_by_broker` | ka30002 | ELW회원사별순매수상위요청 | 거래원별ELW순매매상위요청 | `:40-44` |
| `lp_daily_holding_trend` | ka30003 | ELW LP일별보유추이요청 | ELWLP보유일별추이요청 | `:46-50` |
| `premium_rate` | ka30004 | ELW괴리율요청 | | `:52-56` |
| `condition_search` | ka30005 | ELW조건검색요청 | | `:58-62` |
| `change_rate_ranking` | ka30009 | ELW등락율순위요청 | | `:64-68` |
| `order_volume_ranking` | ka30010 | ELW호가잔량순위요청 | ELW잔량순위요청 | `:70-74` |
| `proximity_rate` | ka30011 | ELW근접율요청 | | `:76-80` |
| `detailed_stock_info` | ka30012 | ELW종목상세정보요청 | | `:82-86` |

## 데이터 흐름

모든 메서드가 같은 경로를 탄다. 다른 것은 api_id 하나다.

입력: `cont_yn`(기본 `"N"`), `next_key`(기본 `""`), 나머지 키워드 인자 = 요청 본문.

1. `api.elw` 첫 접근 시 `ModuleRegistry` 가 `ELW(self._client)` 를 만들어 캐시한다(`src/kiwoom_client/_registry.py:177-182`). `self._client` 는 `BaseClient`/`AsyncBaseClient` 또는 `ValidatingClient` 래퍼(`src/kiwoom_client/__init__.py:127-130`).
2. 메서드가 `self._client.request(self.RESOURCE_URL, "<api_id>", kwargs, cont_yn, next_key)` 를 돌려준다(예: `src/kiwoom_client/domestic/elw.py:26`). 본문 가공 없음.
3. (선택) `ValidatingClient.request`(`src/kiwoom_client/spec/validation.py:115-129`)가 카탈로그로 본문 검사.
4. `BaseClient.request`(`src/kiwoom_client/base.py:327-431`): 헤더(`api-id`, `cont-yn`, `next-key`, `authorization`) 구성(`:210-228`), TR별 속도 제한(`:362-363`), `POST /api/dostk/elw`(`:364`), 429·`return_code 5` 백오프 재시도, 401·`return_code 3` 토큰 재발급 1회, 응답 헤더 `cont-yn`/`next-key` 를 본문에 접기(`:399-402`), `return_code` 검사(`:426`).
5. 출력: sync 는 `dict`, async 는 `AsyncBaseClient.request`(`src/kiwoom_client/base.py:525-616`)의 코루틴.

연속조회는 자동이 아니다. 응답 `cont-yn == "Y"` 면 `cont_yn="Y", next_key=resp["next-key"]` 로 다시 부르거나 `api._base_client.request_all(...)`(`src/kiwoom_client/base.py:433-464`)을 쓴다. 상태는 `self._client` 참조 하나, 부수효과는 HTTP 요청뿐이다. 데모에서는 전용 핸들러가 없어 카탈로그 채움값으로 답한다(`src/kiwoom_client/demo/backend.py:313-335`).

## 의존 관계

- import(패키지): `kiwoom_client.base` 의 `ClientProtocol`, `ResponseT`.
- 이 모듈을 import 하는 곳(Grep): `src/kiwoom_client/domestic/__init__.py:7`, `src/kiwoom_client/_registry.py:18`. MCP 도구·`spec.endpoint_index`·스텁 생성기는 레지스트리 경유로 쓴다.

## 함수·클래스별 상세

### `ELW` (`:10-20`)

`RESOURCE_URL = "/api/dostk/elw"` (`:17`). `__init__` 은 `self._client = client` 만 한다(`:19-20`).

### TR 메서드 11개 (`:22-86`)

모두 `self._client.request(...)` 한 줄이다. api_id·TR 은 위 표. 첫 위치 인자가 `cont_yn` 이라 본문 필드는 키워드로만 넘긴다.

## 동시성·오류 처리

상태 변경·락이 없다. 예외를 잡거나 바꾸지 않는다. 속도 제한·재시도·토큰 갱신은 클라이언트 몫이다.

## 리뷰 소견

1. [Info] `src/kiwoom_client/domestic/elw.py:58-62` — 메서드 이름 `condition_search`(ka30005, REST 의 ELW 조건검색)가 파사드의 `api.condition_search`(WebSocket 조건검색 모듈)와 같다. `api.elw.condition_search(...)` 와 `api.condition_search.condition_search(...)` 는 전혀 다른 것이라 처음 보는 사용자가 헷갈릴 수 있다. 이름을 바꾸면 공개 API 가 깨지므로 docstring 에 구분을 적는 정도가 알맞다.
2. [Info] `src/kiwoom_client/domestic/elw.py:37`, `:43`, `:49`, `:73` — docstring 이름 4개가 카탈로그와 다르다(위 표). ka30002 는 "회원사별 순매수" 대 "거래원별 순매매" 로 표현이 다르지만 같은 TR 이다. 스텁에는 두 이름이 함께 나온다.

그 밖에 특이 사항 없음.

## 관련 테스트

- `tests/test_modules.py` 의 `TestELWModule.test_daily_sensitivity`: `/api/dostk/elw` 로 나가는지(목).
- `tests/test_spec_catalog.py`, `tests/test_stubs.py`: api_id·URL·스텁 일관성.
- `tests/test_demo_backend.py::test_every_rest_tr_answers_with_catalog_fields`: 데모가 ELW TR 에 카탈로그 필드를 갖춰 답하는지.
- 빈틈: 11개 중 1개만 직접 호출 테스트가 있다. 나머지는 카탈로그 일괄 검사(없는 api_id·다른 URL·중복)로만 덮인다.
