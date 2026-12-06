# `src/kiwoom_client/domestic/foreign_institution.py` — 코드 리뷰·데이터 흐름 명세

## 역할

키움 REST 리소스 `/api/dostk/frgnistt`(외국인/기관)의 TR 4개를 메서드 하나씩으로 감싼 얇은 래퍼다(`src/kiwoom_client/domestic/foreign_institution.py:1-20`). 종목별 외국인 매매동향, 기관 매매, 기관·외국인 연속매매 현황, 금현물 투자자 현황을 다룬다. 모두 조회 TR 이다.

파사드에서는 `api.foreign_institution` 으로 접근한다(`src/kiwoom_client/_registry.py:138-143`). `foreign_institution.pyi` 스텁은 카탈로그로 만든 것으로 요청 필드를 키워드 전용 인자로 펼친다. 런타임은 이 `.py` 의 `**kwargs` 다.

## 공개 인터페이스

| name | kind | signature | returns | raises |
|------|------|-----------|---------|--------|
| `ForeignInstitution` | 클래스 | `ForeignInstitution(client: ClientProtocol[ResponseT])`, `Generic[ResponseT]` | — | 없음 |
| `ForeignInstitution.RESOURCE_URL` | 클래스 속성 | `"/api/dostk/frgnistt"` | — | — |
| TR 메서드 4개(아래 표) | 메서드 | `(self, cont_yn: str = "N", next_key: str = "", **kwargs: Any) -> ResponseT` | sync: 응답 `dict`(`cont-yn`/`next-key` 포함), async: awaitable | 클라이언트가 던지는 것: `KiwoomAPIError` 계열, `httpx.HTTPStatusError`, `httpx` 전송 오류, `KiwoomAuthError`, `validate_params` 사용 시 `KiwoomParamError` |

| 메서드 | api_id | TR 이름(docstring) | 카탈로그 이름(다를 때만) | 줄 |
|--------|--------|--------------------|--------------------------|----|
| `foreign_trading_trend` | ka10008 | 주식외국인종목별매매동향 | | `:22-26` |
| `institutional_stock` | ka10009 | 주식기관요청 | | `:28-32` |
| `consecutive_trading_status` | ka10131 | 기관외국인연속매매현황요청 | | `:34-38` |
| `gold_spot_investor_status` | ka52301 | 금현물투자자현황 | | `:40-44` |

## 데이터 흐름

모든 메서드가 같은 경로를 탄다. 다른 것은 api_id 하나다.

입력: `cont_yn`(기본 `"N"`), `next_key`(기본 `""`), 나머지 키워드 인자 = 요청 본문.

1. `api.foreign_institution` 첫 접근 시 `ModuleRegistry` 가 `ForeignInstitution(self._client)` 를 만들어 캐시한다(`src/kiwoom_client/_registry.py:138-143`). `self._client` 는 `BaseClient`/`AsyncBaseClient` 또는 `ValidatingClient` 래퍼(`src/kiwoom_client/__init__.py:127-130`).
2. 메서드가 `self._client.request(self.RESOURCE_URL, "<api_id>", kwargs, cont_yn, next_key)` 를 돌려준다(예: `src/kiwoom_client/domestic/foreign_institution.py:26`). 본문 가공 없음.
3. (선택) `ValidatingClient.request`(`src/kiwoom_client/spec/validation.py:115-129`)가 카탈로그로 본문 검사.
4. `BaseClient.request`(`src/kiwoom_client/base.py:327-431`): 헤더 구성(`:210-228`), TR별 속도 제한(`:362-363`), `POST /api/dostk/frgnistt`(`:364`), 429·`return_code 5` 백오프 재시도, 401·`return_code 3` 토큰 재발급 1회, 응답 헤더 접기(`:399-402`), `return_code` 검사(`:426`).
5. 출력: sync 는 `dict`, async 는 코루틴(`src/kiwoom_client/base.py:525-616`).

연속조회는 자동이 아니다(`cont_yn="Y", next_key=resp["next-key"]` 로 재호출, 또는 `request_all`). 상태는 `self._client` 참조 하나, 부수효과는 HTTP 요청뿐이다. 데모에서는 카탈로그 채움값으로 답한다(투자자별 흐름 전용 핸들러는 `stock_info` 의 ka10059 쪽에 있다).

## 의존 관계

- import(패키지): `kiwoom_client.base` 의 `ClientProtocol`, `ResponseT`.
- 이 모듈을 import 하는 곳(Grep): `src/kiwoom_client/domestic/__init__.py:9`, `src/kiwoom_client/_registry.py:20`. 그 밖은 레지스트리 경유.

## 함수·클래스별 상세

### `ForeignInstitution` (`:10-20`)

`RESOURCE_URL = "/api/dostk/frgnistt"` (`:17`). `__init__` 은 `self._client = client` 만 한다(`:19-20`).

### TR 메서드 4개 (`:22-44`)

모두 `self._client.request(...)` 한 줄이다. api_id·TR 은 위 표. 첫 위치 인자가 `cont_yn` 이라 본문 필드는 키워드로만 넘긴다.

## 동시성·오류 처리

상태 변경·락이 없다. 예외를 잡거나 바꾸지 않는다. 속도 제한·재시도·토큰 갱신은 클라이언트 몫이다.

## 리뷰 소견

특이 사항 없음. docstring 의 TR 이름 4개가 모두 카탈로그와 같다. 금현물 투자자 현황(ka52301)이 이 모듈에 있는 것은 키움 리소스 URL 기준의 분류이며, URL 일치는 `tests/test_spec_catalog.py:45-52` 가 지킨다.

## 관련 테스트

- `tests/test_modules.py` 의 `TestForeignInstitutionModule`: `foreign_trading_trend`, `gold_spot_investor_status`.
- `tests/test_spec_catalog.py`, `tests/test_stubs.py`: api_id·URL·스텁 일관성.
- 빈틈: ka10009, ka10131 은 직접 호출 테스트가 없고 카탈로그 일괄 검사로만 덮인다.
