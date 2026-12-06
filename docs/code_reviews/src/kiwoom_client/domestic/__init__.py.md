# `src/kiwoom_client/domestic/__init__.py` — 코드 리뷰·데이터 흐름 명세

## 역할

국내주식(domestic stock) API 모듈 패키지의 입구다(`src/kiwoom_client/domestic/__init__.py:1`). 엔드포인트 모듈 15개의 클래스를 한곳에서 재수출한다. 14개는 REST TR 을 하나씩 감싼 얇은 래퍼(`Account`, `Chart`, … `Theme`)이고, 1개(`ConditionSearch`)는 WebSocket 조건검색 페이로드를 만드는 빌더다.

패키지 구조의 원칙:

- 모듈 하나 = 키움 REST 리소스 URL 하나(`/api/dostk/acnt`, `/api/dostk/chart`, …). 클래스 속성 `RESOURCE_URL` 에 적는다.
- 메서드 하나 = TR(api_id) 하나. 모든 REST 메서드는 같은 시그니처 `(cont_yn="N", next_key="", **kwargs)` 로 `self._client.request(RESOURCE_URL, api_id, kwargs, cont_yn, next_key)` 한 줄만 부른다.
- 클래스는 `Generic[ResponseT]` 다. 같은 클래스가 sync 파사드에서는 `dict` 를, async 파사드에서는 `Awaitable[dict]` 를 돌려준다(`src/kiwoom_client/_registry.py:1-7`).
- 각 REST 모듈 옆의 `.pyi` 스텁은 `scripts/build_stubs.py` 가 TR 카탈로그(`spec/catalog.json`)로 만든다. 런타임은 `.py` 의 `**kwargs` 그대로이고, 스텁은 요청 필드를 키워드 전용 인자로 펼쳐 IDE·mypy 에 알린다(`src/kiwoom_client/domestic/theme.pyi:1-2`). `condition_search.py` 에는 스텁이 없다(WebSocket 이라 카탈로그 요청 필드 대상이 아니다).

REST 메서드 수: account 33, chart 21, credit_order 4, elw 11, etf 9, foreign_institution 4, market 25, order 8, ranking 23, sector 6, short_selling 1, slb 4, stock_info 31, theme 2 — 합계 182. 이 수는 `tests/test_spec_catalog.py:34-37` 이 고정한다.

## 공개 인터페이스

`__all__` (`src/kiwoom_client/domestic/__init__.py:19-35`, 대문자 이름 먼저 정렬 — ruff RUF022):

| name | kind | 정의 위치 | RESOURCE_URL | 레지스트리 속성 |
|------|------|-----------|--------------|-----------------|
| `ELW` | 클래스 | `src/kiwoom_client/domestic/elw.py:10` | `/api/dostk/elw` | `api.elw` |
| `ETF` | 클래스 | `src/kiwoom_client/domestic/etf.py:10` | `/api/dostk/etf` | `api.etf` |
| `SLB` | 클래스 | `src/kiwoom_client/domestic/slb.py:10` | `/api/dostk/slb` | `api.slb` |
| `Account` | 클래스 | `src/kiwoom_client/domestic/account.py:10` | `/api/dostk/acnt` | `api.account` |
| `Chart` | 클래스 | `src/kiwoom_client/domestic/chart.py:10` | `/api/dostk/chart` | `api.chart` |
| `ConditionSearch` | 클래스 | `src/kiwoom_client/domestic/condition_search.py:13` | 없음(WebSocket) | `api.condition_search` |
| `CreditOrder` | 클래스 | `src/kiwoom_client/domestic/credit_order.py:10` | `/api/dostk/crdordr` | `api.credit_order` |
| `ForeignInstitution` | 클래스 | `src/kiwoom_client/domestic/foreign_institution.py:10` | `/api/dostk/frgnistt` | `api.foreign_institution` |
| `Market` | 클래스 | `src/kiwoom_client/domestic/market.py:10` | `/api/dostk/mrkcond` | `api.market` |
| `Order` | 클래스 | `src/kiwoom_client/domestic/order.py:10` | `/api/dostk/ordr` | `api.order` |
| `Ranking` | 클래스 | `src/kiwoom_client/domestic/ranking.py:10` | `/api/dostk/rkinfo` | `api.ranking` |
| `Sector` | 클래스 | `src/kiwoom_client/domestic/sector.py:10` | `/api/dostk/sect` | `api.sector` |
| `ShortSelling` | 클래스 | `src/kiwoom_client/domestic/short_selling.py:10` | `/api/dostk/shsa` | `api.short_selling` |
| `StockInfo` | 클래스 | `src/kiwoom_client/domestic/stock_info.py:10` | `/api/dostk/stkinfo` | `api.stock_info` |
| `Theme` | 클래스 | `src/kiwoom_client/domestic/theme.py:10` | `/api/dostk/thme` | `api.theme` |

각 클래스의 시그니처·반환·예외는 해당 모듈 리뷰 문서에 있다. 이 파일은 함수를 정의하지 않는다.

## 데이터 흐름

1. `import kiwoom_client.domestic`(또는 그 하위 모듈 import)이 이 파일을 실행하고, 15개 하위 모듈을 차례로 불러온다(`:3-17`). 하위 모듈들은 `kiwoom_client.base` 의 `ClientProtocol`, `ResponseT` 만 import 하므로 가볍다.
2. 이름을 `__all__` 로 내보낸다.
3. 부수효과는 import 뿐이다. 상태·네트워크·파일 접근이 없다.

실제 요청 흐름(모든 REST 모듈 공통)은 각 모듈 문서의 "데이터 흐름" 에 있다. 요약: `api.<module>` 첫 접근 시 `ModuleRegistry` 가 인스턴스를 만들고(`src/kiwoom_client/_registry.py:82-189`), 메서드가 `ClientProtocol.request` 를 부르면 `BaseClient`/`AsyncBaseClient` 가 헤더·속도 제한·재시도·연속조회 헤더 접기·`return_code` 검사를 한다(`src/kiwoom_client/base.py:327-431`, `:525-616`).

## 의존 관계

- import: 같은 패키지의 15개 모듈.
- 이 패키지 수준 이름(`from kiwoom_client.domestic import X`)을 쓰는 곳은 Grep 으로 찾지 못했다. 호출자는 모두 하위 모듈을 직접 import 한다: `src/kiwoom_client/_registry.py:14-28`, `src/kiwoom_client/mcp/server.py:24`, `src/kiwoom_client/mcp/intents/conditions.py:15`(이 둘은 `ConditionSearch`), `scripts/gen_docs.py:36`, `scripts/make_hero.py:29`, `scripts/build_stubs.py`(레지스트리 경유). 하위 모듈 import 도 이 `__init__` 을 먼저 실행하므로 15개 모듈은 항상 함께 올라온다.

## 함수·클래스별 상세

정의된 함수·클래스가 없다. 재수출 목록은 위 표와 같다.

## 동시성·오류 처리

해당 없음.

## 리뷰 소견

1. [Info] `src/kiwoom_client/domestic/__init__.py:19-35` — `__all__` 이 `_registry.MODULE_NAMES`(`src/kiwoom_client/_registry.py:31-47`)와 별도로 관리된다. 새 모듈을 더할 때 세 곳(`__init__`, `_registry` import·속성, `MODULE_NAMES`)을 함께 고쳐야 한다. `tests/test_async.py` 의 `TestAsyncKiwoomAPI.test_all_modules_are_exposed` 가 `MODULE_NAMES` 와 파사드 속성의 어긋남을 잡지만, 이 `__all__` 누락은 잡지 못한다.
2. [Info] mypy 는 같은 디렉터리에 `.py` 와 `.pyi` 가 함께 있으면 `.pyi` 를 우선한다. 따라서 14개 REST 모듈의 `.py` 본문은 mypy 검사 대상이 아니다. 본문이 한 줄짜리라 위험은 작고, `tests/test_stubs.py` 가 스텁이 최신인지(`test_stubs_are_up_to_date`)와 런타임 시그니처와 호환되는지(`test_stub_matches_runtime_signature`)를 확인해 그 빈자리를 메운다.

그 밖에 특이 사항 없음.

## 관련 테스트

- `tests/test_modules.py`: 모듈별 대표 메서드 호출(pytest-httpx 목).
- `tests/test_spec_catalog.py`: REST 메서드 182개 색인, api_id 카탈로그 존재, 모듈 `RESOURCE_URL` 과 카탈로그 URL 일치, 모든 메서드가 REST TR 을 가리키는지.
- `tests/test_stubs.py`: 스텁 최신성·시그니처 호환.
- `tests/test_async.py` 의 `TestAsyncKiwoomAPI.test_all_modules_are_exposed`, `TestAsyncKiwoomAPI.test_module_call_is_awaitable`: async 파사드 노출과 awaitable 반환.
