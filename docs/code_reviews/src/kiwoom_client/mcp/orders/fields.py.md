# `src/kiwoom_client/mcp/orders/fields.py` — 코드 리뷰·데이터 흐름 명세

## 역할

주문 TR이 받는 요청 필드를 TR 카탈로그(`kiwoom_client.spec`)에서 가져와, 주문 게이트가 카탈로그에 없는 키를 거부할 수 있게 한다. 원시 주문 도구는 자유 형식 `params`를 받는데, 조회와 달리 주문에서는 모델이 프롬프트 인젝션으로 넣은 키(예: `cond_uv`)나 다른 TR의 필드가 전송 내용을 바꿀 수 있기 때문이다(`src/kiwoom_client/mcp/orders/fields.py:1-8`).

## 공개 인터페이스

| name | kind | signature | returns | raises |
|---|---|---|---|---|
| `order_tool_names` | 함수 | `() -> frozenset[str]` | 가드 대상(주문) 원시 도구 이름 집합 | `discover_rest_tools`가 던지는 예외 |
| `unknown_fields` | 함수 | `(tool: str, keys: Iterable[str]) -> list[str] \| None` | 허용되지 않은 키를 정렬한 목록. 카탈로그가 설명하지 않는 도구면 `None` | 위와 같음 |

## 데이터 흐름

1. 첫 호출 때 `_order_fields()`(`src/kiwoom_client/mcp/orders/fields.py:19-32`)가 `discover_rest_tools()`로 REST 도구 명세를 모두 훑는다.
2. `tool.guarded`(모듈이 `order` 또는 `credit_order`, `src/kiwoom_client/mcp/tools.py:20`, `:66`)인 것만 남긴다.
3. 각 도구를 `spec.for_method(module_name, method_name)`으로 TR 명세에 매핑해 `request_fields`의 `id` 집합(`frozenset`)을 저장한다. 매핑이 없으면(`KeyError`) 값을 `None`으로 둔다(`:26-30`).
4. 결과 dict는 `lru_cache(maxsize=1)`로 프로세스 수명 동안 캐시한다.
5. `unknown_fields(tool, keys)`(`:39-48`)는 허용 집합이 `None`이거나 도구가 없으면 `None`, 아니면 `sorted(set(keys) - allowed)`를 돌려준다.

게이트에서의 사용(`src/kiwoom_client/mcp/orders/gate.py:183-190`): 정규화하지 않은 **원시 키**(`call.params`)로 부른다. `None`이면 "TR 카탈로그에 요청 필드가 없는 주문 도구"로, 목록이 비어 있지 않으면 해당 키를 나열해 거부한다. 이 검사는 정책과 무관하게 항상 돈다.

부수 효과: 없음(첫 호출 때 카탈로그 로딩과 도구 탐색이 일어나고, 그 결과를 캐시한다).

## 의존 관계

- 가져오는 것: `kiwoom_client.spec`, `kiwoom_client.mcp.tools.discover_rest_tools`, `functools.lru_cache`.
- 가져다 쓰는 곳(grep 확인):
  - `src/kiwoom_client/mcp/orders/gate.py:25` — `unknown_fields`
  - `tests/test_mcp_order_fields.py:10` — `order_tool_names`, `unknown_fields`
  - `order_tool_names`는 소스 안에서 쓰는 곳이 없고 테스트만 쓴다.

## 함수·클래스별 상세

### `_order_fields()` (`:19-32`)
- 반환: `{tool_name: frozenset(request field ids) | None}`.
- 가드 대상이 아닌 도구는 넣지 않는다. 그래서 조회 도구 이름으로 `unknown_fields`를 부르면 `None`이 나온다. 게이트는 주문 도구에서만 부르므로 문제가 없다.
- 캐시는 지우지 않는다. 런타임에 카탈로그가 바뀌지 않는다는 전제다.

### `order_tool_names()` (`:35-36`)
캐시 dict의 키(카탈로그 매핑이 없는 도구 포함)를 `frozenset`으로 돌려준다.

### `unknown_fields(tool, keys)` (`:39-48`)
- `keys`는 Iterable이다. 게이트는 Mapping(`call.params`)을 넘기므로 키만 순회한다.
- 반환 목록은 정렬돼 있어 오류 메시지가 결정적이다.
- `None`과 빈 목록의 의미가 다르다. 호출자는 `None`을 "거부"로 다뤄야 한다(docstring `:42-43`). 게이트는 그렇게 한다(`gate.py:184-185`).

## 동시성·오류 처리

- `lru_cache`는 스레드 안전하게 값을 계산하지만, 첫 호출이 동시에 일어나면 계산이 두 번 될 수 있다. 결과가 같으므로 문제없다.
- `discover_rest_tools`나 `spec` 로딩이 실패하면 예외가 게이트까지 전파되어 주문이 거부된다(fail-closed).
- 허용 집합에 없는 키는 값이 비어 있어도 거부한다. 원시 키로 검사하기 때문이다(`gate.py:181-182`).

## 리뷰 소견

1. **[Info] 키 이름만 검사하고 값은 검사하지 않는다** — `src/kiwoom_client/mcp/orders/fields.py:48`. 허용 필드의 값이 이상한 경우(예: `trde_tp`에 정의되지 않은 코드)는 이 모듈이 아니라 Kiwoom 서버와 `order_preview`가 다룬다. 설계 범위와 일치한다.
2. **[Info] 플랫 인자도 검사 대상이다** — 서버의 `body_of`는 `split_arguments`로 최상위 플랫 키와 `params`를 합친 본문을 만든다(`src/kiwoom_client/mcp/schema.py:83-94`). `cont_yn`·`next_key` 같은 예약 인자만 빠지고 나머지 최상위 키는 본문에 들어가 이 검사를 받는다. 우회 경로는 보이지 않는다.

특이 사항 없음(위 Info 외).

## 관련 테스트

- `tests/test_mcp_order_fields.py` — `test_every_order_tool_is_described_by_the_catalog`(모든 주문 도구가 카탈로그에 있음, 즉 `None` 경로가 실제로는 생기지 않음), `test_known_and_unknown`, `test_unknown_field_sends_nothing`, `test_catalog_fields_only_are_sent`, `test_credit_order_too`, `test_preview_tool_mode_reports_unknown_fields_and_withholds_token`, `test_schema_is_closed_for_order_tools_only`, `test_lookup_still_forwards_unknown_keys`.
- 빈틈: `KeyError` → `None` 분기는 실제 카탈로그에서는 생기지 않아 직접 다루는 테스트가 없다(게이트 메시지 `gate.py:185`는 테스트되지 않음).
