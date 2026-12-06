# `src/kiwoom_client/_registry.py` — 코드 리뷰·데이터 흐름 명세

## 역할

동기·비동기 파사드(`KiwoomAPI`, `AsyncKiwoomAPI`)가 공유하는 엔드포인트 모듈 레지스트리다. 15개 모듈 속성(`account`, `stock_info`, ... `etf`)을 응답 타입 `ResponseT` 에 대해 제네릭하게 한 번만 정의해, 두 파사드가 어긋나지 않으면서 타입도 정확하게 한다 — 동기에서는 `Account[dict]`, 비동기에서는 `Account[Awaitable[dict]]`(`src/kiwoom_client/_registry.py:1-7`).

호출자:
- 상속: `KiwoomAPI(ModuleRegistry[dict[str, Any]])`(`src/kiwoom_client/__init__.py:133`), `AsyncKiwoomAPI(ModuleRegistry[Awaitable[dict[str, Any]]])`(`src/kiwoom_client/__init__.py:387`).
- `MODULE_NAMES`·`ModuleRegistry` 직접 사용: `src/kiwoom_client/spec/__init__.py:182`, `src/kiwoom_client/spec/__init__.py:207`(가짜 클라이언트를 꽂아 메서드→api_id 색인 생성), `src/kiwoom_client/mcp/tools.py`, `src/kiwoom_client/mcp/toolsets.py`.

## 공개 인터페이스

| name | kind | signature | returns | raises |
|------|------|-----------|---------|--------|
| `MODULE_NAMES` | constant (tuple[str, ...]) | 15개 속성 이름, 파사드 표시 순서 | — | — |
| `ModuleRegistry` | class (`Generic[ResponseT]`) | `ModuleRegistry()` — 생성자 없음 | — | — |
| `ModuleRegistry._client` | 클래스 수준 annotation | `ClientProtocol[ResponseT]` | — | 하위 클래스가 할당해야 함 |
| `ModuleRegistry.describe` | method | `describe(self, target: object) -> str` | TR 도움말 문자열 | `KeyError`(모르는 대상) |
| `ModuleRegistry._init_modules` | method (protected) | `_init_modules(self) -> None` | None | 없음 |
| `account` | property | `-> Account[ResponseT]` | 모듈 인스턴스 | `_init_modules` 전 접근 시 `AttributeError` |
| `stock_info` | property | `-> StockInfo[ResponseT]` | 〃 | 〃 |
| `market` | property | `-> Market[ResponseT]` | 〃 | 〃 |
| `chart` | property | `-> Chart[ResponseT]` | 〃 | 〃 |
| `order` | property | `-> Order[ResponseT]` | 〃 | 〃 |
| `credit_order` | property | `-> CreditOrder[ResponseT]` | 〃 | 〃 |
| `ranking` | property | `-> Ranking[ResponseT]` | 〃 | 〃 |
| `sector` | property | `-> Sector[ResponseT]` | 〃 | 〃 |
| `foreign_institution` | property | `-> ForeignInstitution[ResponseT]` | 〃 | 〃 |
| `short_selling` | property | `-> ShortSelling[ResponseT]` | 〃 | 〃 |
| `slb` | property | `-> SLB[ResponseT]` | 〃 | 〃 |
| `theme` | property | `-> Theme[ResponseT]` | 〃 | 〃 |
| `condition_search` | property | `-> ConditionSearch` (제네릭 아님) | 〃 | 〃 |
| `elw` | property | `-> ELW[ResponseT]` | 〃 | 〃 |
| `etf` | property | `-> ETF[ResponseT]` | 〃 | 〃 |

## 데이터 흐름

1. 파사드 생성자가 `self._client` 에 `BaseClient`(또는 `ValidatingClient` 로 감싼 것)를 넣고 `self._init_modules()` 를 부른다(`src/kiwoom_client/__init__.py:188`, `src/kiwoom_client/__init__.py:199`).
2. `_init_modules`(`src/kiwoom_client/_registry.py:65-80`)는 15개 `_<name>` 슬롯을 `None` 으로 초기화한다.
3. 사용자가 `api.order` 처럼 속성에 처음 접근하면 해당 property(예: `src/kiwoom_client/_registry.py:110-115`)가 `Order(self._client)` 를 만들어 캐시하고 돌려준다. 이후 접근은 같은 인스턴스다(지연 생성).
4. 모듈 메서드(`api.order.buy_order(...)`)는 `self._client.request(url, api_id, kwargs, ...)` 를 부른다 — 실제 네트워크는 `BaseClient.request` 에서 일어난다. 레지스트리 자체는 네트워크·파일·환경변수·로깅을 쓰지 않는다.
5. `describe(target)`(55-63행)는 `kiwoom_client.spec.describe` 에 위임한다(네트워크 없음, 카탈로그 JSON 을 처음 한 번 읽음).

유지하는 상태: 15개 모듈 인스턴스 캐시(`self._account` 등). 모듈 인스턴스는 `_client` 참조 외에 상태가 없다.

## 의존 관계

- import(패키지): `kiwoom_client.base.ClientProtocol`, `ResponseT`(13행); `kiwoom_client.domestic.*` 의 15개 모듈 클래스(14-28행); `describe` 안에서 지연 import 하는 `kiwoom_client.spec`(61행).
- 이 모듈을 import 하는 모듈: `src/kiwoom_client/__init__.py:38`, `src/kiwoom_client/spec/__init__.py:182`, `src/kiwoom_client/spec/__init__.py:207`, `src/kiwoom_client/mcp/tools.py`, `src/kiwoom_client/mcp/toolsets.py`(Grep 확인).
- 순환 주의: `spec/__init__.py` 는 `_registry` 를 함수 안에서 import 하고, `_registry.describe` 도 `spec` 을 함수 안에서 import 한다. 둘 다 지연 import 라 순환 import 오류가 없다.

## 함수·클래스별 상세

### `MODULE_NAMES` — `src/kiwoom_client/_registry.py:31-47`

주석은 "Property name → module class" 라고 하지만 실제로는 이름만 담은 튜플이다. property 정의 순서와 같다. `spec.endpoint_index()` 와 MCP 도구 생성기가 이 순서로 순회하므로 순서가 도구 목록 순서를 정한다.

### `ModuleRegistry` — `src/kiwoom_client/_registry.py:50-189`

- `_client: ClientProtocol[ResponseT]`(53행) — 선언만 있다. 하위 클래스나 `spec` 처럼 외부에서 할당한다.
- `describe(self, target)`(55-63행) — 인스턴스 메서드지만 `self` 를 쓰지 않는다. 동기·비동기 파사드 어디서든 `print(api.describe("ka10001"))` 로 쓰게 하려는 위치다.
- `_init_modules(self)`(65-80행) — 슬롯 15개를 `None` 으로. 타입 annotation 이 여기서 인스턴스 속성으로 선언된다. `ConditionSearch` 만 제네릭 인자가 없다(WebSocket 페이로드만 만들어 sync/async 차이가 없기 때문, 168-172행 docstring).
- 15개 property(82-189행) — 모두 같은 패턴 `if self._x is None: self._x = X(self._client); return self._x`.

## 동시성·오류 처리

- 지연 생성에 락이 없다. 여러 스레드가 처음 접근을 동시에 하면 모듈 인스턴스가 두 번 만들어지고 하나가 버려질 수 있다. 모듈 인스턴스는 상태가 없어 결과는 같다.
- `_init_modules` 를 부르지 않은 채 property 에 접근하면 `self._account` 가 없어 `AttributeError` 가 난다. 패키지 안 사용처(`__init__.py`, `spec/__init__.py`)는 모두 먼저 부른다.
- 이 모듈은 예외를 잡지 않는다. `describe` 는 `spec.resolve` 의 `KeyError` 를 그대로 올린다.

## 리뷰 소견

- [Info] `src/kiwoom_client/_registry.py:30` — 주석 "Property name → module class" 와 달리 `MODULE_NAMES` 는 이름 튜플이다. 이름→클래스 대응은 property 정의에만 있다. 이름을 추가할 때 튜플·`_init_modules`·property 세 곳을 같이 고쳐야 한다. 누락은 `tests/test_spec_catalog.py`(`test_every_rest_method_is_indexed`)와 `tests/test_async.py`(`test_all_modules_are_exposed`) 쪽에서 드러날 가능성이 높다.
- [Info] `src/kiwoom_client/_registry.py:82-189` — 지연 생성에 락이 없다. 위 동시성 절대로 무해하다.

그 밖에는 특이 사항 없음.

## 관련 테스트

- `tests/test_async.py` — `test_all_modules_are_exposed`(비동기 파사드에 15개 모듈이 다 있는지), 모듈 호출이 awaitable 인지.
- `tests/test_modules.py` — 모듈마다 대표 엔드포인트 하나를 `KiwoomAPI` 파사드(레지스트리 property) 경유로 호출해 올바른 URL 로 나가는지 본다(23개 테스트).
- `tests/test_spec_catalog.py` — `endpoint_index` 가 `ModuleRegistry` 에 가짜 클라이언트를 꽂아 모든 REST 메서드를 색인하는지, 양쪽 파사드의 `describe` 가 네트워크 없이 동작하는지.
- `tests/test_stubs.py`, `tests/test_generated_docs.py`, `tests/test_docs_code_blocks.py`, `tests/test_mcp_tools.py` — `MODULE_NAMES` 를 기준으로 생성물(스텁, 문서, MCP 도구)이 맞는지.
- 공백: `_init_modules` 를 부르지 않은 상태의 오류 메시지, 동시 첫 접근은 테스트하지 않는다(실사용 영향 없음).
