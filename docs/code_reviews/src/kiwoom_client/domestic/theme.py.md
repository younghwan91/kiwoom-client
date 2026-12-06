# `src/kiwoom_client/domestic/theme.py` — 코드 리뷰·데이터 흐름 명세

## 역할

키움 REST 리소스 `/api/dostk/thme`(테마)의 TR 2개를 메서드 하나씩으로 감싼 얇은 래퍼다(`src/kiwoom_client/domestic/theme.py:1-20`). 테마그룹 목록과 테마 구성종목을 조회한다.

파사드에서는 `api.theme` 로 접근한다(`src/kiwoom_client/_registry.py:159-164`). `theme.pyi` 스텁은 `scripts/build_stubs.py` 가 카탈로그로 만든 것으로, 예를 들어 `theme_component_stocks` 에 `date_tp`, `thema_grp_cd`(필수), `stex_tp`(필수)를 키워드 전용 인자로 펼친다(`src/kiwoom_client/domestic/theme.pyi:18-37`). 런타임은 이 `.py` 의 `**kwargs` 다.

## 공개 인터페이스

| name | kind | signature | returns | raises |
|------|------|-----------|---------|--------|
| `Theme` | 클래스 | `Theme(client: ClientProtocol[ResponseT])`, `Generic[ResponseT]` | — | 없음 |
| `Theme.RESOURCE_URL` | 클래스 속성 | `"/api/dostk/thme"` | — | — |
| TR 메서드 2개(아래 표) | 메서드 | `(self, cont_yn: str = "N", next_key: str = "", **kwargs: Any) -> ResponseT` | sync: 응답 `dict`(`cont-yn`/`next-key` 포함), async: awaitable | 클라이언트가 던지는 것: `KiwoomAPIError` 계열, `httpx.HTTPStatusError`, `httpx` 전송 오류, `KiwoomAuthError`, `validate_params` 사용 시 `KiwoomParamError` |

| 메서드 | api_id | TR 이름(docstring) | 카탈로그 이름(다를 때만) | 줄 |
|--------|--------|--------------------|--------------------------|----|
| `theme_group_list` | ka90001 | 테마그룹별요청 | | `:22-26` |
| `theme_component_stocks` | ka90002 | 테마구성종목요청 | | `:28-32` |

## 데이터 흐름

모든 메서드가 같은 경로를 탄다. 다른 것은 api_id 하나다.

입력: `cont_yn`(기본 `"N"`), `next_key`(기본 `""`), 나머지 키워드 인자 = 요청 본문.

1. `api.theme` 첫 접근 시 `ModuleRegistry` 가 `Theme(self._client)` 를 만들어 캐시한다(`src/kiwoom_client/_registry.py:159-164`). `self._client` 는 `BaseClient`/`AsyncBaseClient` 또는 `ValidatingClient` 래퍼(`src/kiwoom_client/__init__.py:127-130`).
2. 메서드가 `self._client.request(self.RESOURCE_URL, "<api_id>", kwargs, cont_yn, next_key)` 를 돌려준다(예: `src/kiwoom_client/domestic/theme.py:26`). 본문 가공 없음.
3. (선택) `ValidatingClient.request`(`src/kiwoom_client/spec/validation.py:115-129`)가 카탈로그로 본문 검사.
4. `BaseClient.request`(`src/kiwoom_client/base.py:327-431`): 헤더 구성(`:210-228`), TR별 속도 제한(`:362-363`), `POST /api/dostk/thme`(`:364`), 429·`return_code 5` 백오프 재시도, 401·`return_code 3` 토큰 재발급 1회, 응답 헤더 접기(`:399-402`), `return_code` 검사(`:426`).
5. 출력: sync 는 `dict`, async 는 코루틴(`src/kiwoom_client/base.py:525-616`).

연속조회는 자동이 아니다(`cont_yn="Y", next_key=resp["next-key"]` 로 재호출, 또는 `request_all`). 상태는 `self._client` 참조 하나, 부수효과는 HTTP 요청뿐이다. 데모에서는 카탈로그 채움값으로 답한다.

## 의존 관계

- import(패키지): `kiwoom_client.base` 의 `ClientProtocol`, `ResponseT`.
- 이 모듈을 import 하는 곳(Grep): `src/kiwoom_client/domestic/__init__.py:17`, `src/kiwoom_client/_registry.py:28`. 그 밖은 레지스트리 경유.

## 함수·클래스별 상세

### `Theme` (`:10-20`)

`RESOURCE_URL = "/api/dostk/thme"` (`:17`). `__init__` 은 `self._client = client` 만 한다(`:19-20`).

### TR 메서드 2개 (`:22-32`)

모두 `self._client.request(...)` 한 줄이다. api_id·TR 은 위 표. 첫 위치 인자가 `cont_yn` 이라 본문 필드는 키워드로만 넘긴다.

## 동시성·오류 처리

상태 변경·락이 없다. 예외를 잡거나 바꾸지 않는다. 속도 제한·재시도·토큰 갱신은 클라이언트 몫이다.

## 리뷰 소견

특이 사항 없음. docstring 의 TR 이름 2개가 카탈로그와 같다.

## 관련 테스트

- `tests/test_modules.py` 의 `TestThemeModule.test_theme_group_list`.
- `tests/test_spec_catalog.py`, `tests/test_stubs.py`: api_id·URL·스텁 일관성.
- 빈틈: ka90002 는 직접 호출 테스트가 없고 카탈로그 일괄 검사로 덮인다.
