# `src/kiwoom_client/mcp/tools.py` — 코드 리뷰·데이터 흐름 명세

## 역할

REST 엔드포인트 모듈의 public 메서드를 리플렉션으로 훑어 MCP 도구 스펙(`RestToolSpec`)을 만든다. 엔드포인트별 매핑을 손으로 유지하지 않는다는 설계(설계 문서 "리플렉션 기반 자동 생성")의 구현이다. **어떤 도구가 주문 도구(guarded)인지 정하는 유일한 근거**(`GUARDED_MODULES = {"order", "credit_order"}`)가 여기 있으며, 실주문 가드(`server.py`)·annotations·`order_preview` 의 TR 모드·게이트의 필드 검사가 모두 이 플래그를 따른다.

## 공개 인터페이스

| name | kind | signature | returns | raises |
|---|---|---|---|---|
| `GUARDED_MODULES` | 상수 | `frozenset[str]` | `{"order", "credit_order"}` | — |
| `RestToolSpec` | frozen dataclass | `(module_name: str, method_name: str, tool_name: str, description: str, guarded: bool)` | — | — |
| `discover_rest_tools` | 함수 | `() -> list[RestToolSpec]` | 모든 REST 도구 스펙(condition_search 제외) | 모듈 초기화 예외 |

비공개: `_SKIP_MODULES`(`{"condition_search"}`), `_LIVE_ORDER_WARNING`.

## 데이터 흐름

`discover_rest_tools` (`src/kiwoom_client/mcp/tools.py:48-81`):

1. `ModuleRegistry()` 를 만들고 `_client` 에 `object()` 를 넣은 뒤 `_init_modules()` 로 15개 모듈 인스턴스를 만든다(`tools.py:54-56`). 모듈 `__init__` 은 클라이언트를 저장만 하므로 네트워크·키가 필요 없다.
2. `MODULE_NAMES` 순서로 순회하며 `condition_search` 는 건너뛴다(`tools.py:59-61`).
3. 모듈 객체의 바운드 메서드(`inspect.ismethod`) 중 `_` 로 시작하지 않는 것마다(`tools.py:63-65`):
   - `guarded = module_name in GUARDED_MODULES`.
   - 설명 = `rest_tool_description(module, method, inspect.getdoc(method) or "")`(`src/kiwoom_client/mcp/schema.py:122`).
   - guarded 면 설명 끝에 실계좌 경고(`_LIVE_ORDER_WARNING`, `tools.py:30-34`)를 붙인다. 서버가 모의/실전인지 모르는 시점이라 무조건 붙인다.
   - `tool_name = f"{module}_{method}"`.
4. `list[RestToolSpec]` 반환. `inspect.getmembers` 가 이름순으로 돌려주므로 모듈 안에서는 알파벳순이다.

호출처와 횟수: `server.build_server`(`src/kiwoom_client/mcp/server.py:144`), `server.run_server` 의 제외 개수 로그(`src/kiwoom_client/mcp/server.py:415`), `order_preview._guarded_tools`(`lru_cache`), `orders/fields.py`, 문서 생성 스크립트. 결과를 캐시하지 않으므로 호출마다 레지스트리를 새로 만든다.

부수 효과: 없음(모듈 인스턴스 생성만).

## 의존 관계

- import: `kiwoom_client._registry`(`MODULE_NAMES`, `ModuleRegistry`), `.schema.rest_tool_description`.
- 이 모듈을 import 하는 곳: `src/kiwoom_client/mcp/server.py:46`, `src/kiwoom_client/mcp/annotations.py:18`(`RestToolSpec`), `src/kiwoom_client/mcp/order_preview.py:35`, `src/kiwoom_client/mcp/orders/fields.py:16`, `scripts/gen_docs.py`, `scripts/make_social.py:24`.

## 함수·클래스별 상세

### `GUARDED_MODULES` (`tools.py:20`)
가드 대상 판정은 모듈 단위다. order 모듈의 8개(주식 매수/매도/정정/취소, 금현물 4종)와 credit_order 모듈 전부.

### `_SKIP_MODULES` (`tools.py:24`)
condition_search 는 WebSocket payload 만 만들므로 REST 도구로 노출하지 않고 `server._CONDITION_SEARCH_SPECS` 로 따로 정의한다.

### `_LIVE_ORDER_WARNING` (`tools.py:30-34`)
"실계좌 주문 도구, opt-in 가드가 설정된 상태, 되돌릴 수 없는 주문" 경고. 모의투자 서버에서도 붙는다(주석에 이유 명시).

### `RestToolSpec` (`tools.py:37-45`)
REST·condition_search·문서 생성이 공유하는 불변 스펙.

### `discover_rest_tools` (`tools.py:48-81`)
위 흐름 참고.

## 동시성·오류 처리

동기·순수(전역 상태 변경 없음). 모듈 초기화가 실패하면 예외가 그대로 전파되어 서버가 기동하지 못한다.

## 리뷰 소견

1. [Info] `src/kiwoom_client/mcp/tools.py:55-56` — `ModuleRegistry` 의 비공개 속성 `_client` 와 비공개 메서드 `_init_modules` 에 직접 기대고 `type: ignore` 로 타입 검사를 피한다. 레지스트리 내부가 바뀌면 여기서 깨진다. 테스트(`tests/test_mcp_tools.py` `test_covers_every_public_method`)가 회귀를 잡는다.
2. [Info] `src/kiwoom_client/mcp/tools.py:63-65` — public 바운드 메서드는 모두 도구가 된다. 엔드포인트 모듈에 엔드포인트가 아닌 public 헬퍼가 추가되면 도구로 노출되고, 그 모듈이 order/credit_order 면 주문 도구(guarded)로 분류된다. guarded 쪽으로 기우는 방향이라 안전하지만, 모듈에 public 메서드를 추가할 때 의식해야 하는 제약이다.
3. [Info] `src/kiwoom_client/mcp/tools.py:48` — 결과를 캐시하지 않아 기동 중 여러 번(최소 `build_server`, `run_server` 로그, `orders/fields`) 레지스트리와 카탈로그 설명을 다시 만든다. 기동 1회 비용이라 성능 문제는 아니다.

주문 안전 관점: guarded 판정이 모듈 이름 집합 하나로 결정되고 다른 모든 안전 장치가 이 플래그를 공유하므로, 판정 불일치가 생길 여지가 없다. 특이 사항 없음.

## 관련 테스트

- `tests/test_mcp_tools.py` — 모든 public 메서드 포함, condition_search 제외, 이름 규칙, docstring 기반 설명, order/credit_order guarded, `GUARDED_MODULES` 값, 반환 타입.
- `tests/test_mcp_server.py` `test_tool_count_matches_discovery_when_allowed`, `tests/test_mcp_schema.py` `test_guard_warning_still_ends_order_descriptions`, `tests/test_mcp_annotations.py`, `tests/test_generated_docs.py`.
- 공백: 특이 사항 없음.
