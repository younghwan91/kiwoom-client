# `src/kiwoom_client/mcp/toolsets.py` — 코드 리뷰·데이터 흐름 명세

## 역할

노출할 엔드포인트 모듈을 줄이는 toolset 필터다. `KIWOOM_MCP_TOOLSETS=market,chart,account`(또는 `--toolsets`)를 해석해 모듈 이름 집합을 돌린다. 미설정·빈 값·`all` 은 전체(`None`). 필터는 도구를 제거만 하며, 실주문 가드 뒤에 적용되므로 `order` 를 적어도 가드가 뺀 주문 도구가 돌아오지 않는다.

## 공개 인터페이스

| name | kind | signature | returns | raises |
|---|---|---|---|---|
| `ENV_VAR` | 상수 | `"KIWOOM_MCP_TOOLSETS"` | — | — |
| `TOOLSET_NAMES` | 상수 | `tuple[str, ...] = MODULE_NAMES` | 15개 모듈 이름(파사드 순서) | — |
| `parse_toolsets` | 함수 | `(value: str \| None) -> frozenset[str] \| None` | 이름 집합 또는 `None`(전체) | `ValueError`(알 수 없는 이름) |
| `toolsets_from_env` | 함수 | `(env: Mapping[str, str] \| None = None) -> frozenset[str] \| None` | env 해석 | `ValueError` |

## 데이터 흐름

1. 해석: `parse_toolsets` (`src/kiwoom_client/mcp/toolsets.py:26-44`) — 쉼표로 나눠 `strip().lower()`, 빈 조각 무시. 결과가 비었거나 `{"all"}` 이면 `None`. `TOOLSET_NAMES` 에 없는 이름이 있으면 정렬된 목록과 가능한 값을 담은 `ValueError`.
2. CLI: `--toolsets` 는 `cli._toolsets_arg` 가 `"all"` 을 전체 집합으로 바꿔 env 보다 우선하게 하고, 없으면 `toolsets_from_env()` (`src/kiwoom_client/mcp/cli.py:317-325`).
3. 서버: `build_server` 가 가드 이후의 TR·condition_search 스펙을 `spec.module_name in toolsets` 로 거르고(`src/kiwoom_client/mcp/server.py:147-148`), 로컬 도구를 `tool.toolset in toolsets` 로 거른다(`src/kiwoom_client/mcp/server.py:150-154`). 메타 도구(toolset `"discovery"`)는 필터 대상이 아니다.
4. 필터에서 빠진 도구는 목록·검색·`call_tool`·`kiwoom://tools` 어디에도 없다.

주문 안전 관점: 필터 적용 순서가 가드 → toolset 이라 `order`/`credit_order` 를 지정해도 opt-in 없이 실전에서 주문 도구가 생기지 않는다(`tests/test_mcp_toolsets.py` `test_naming_order_cannot_bypass_the_live_order_guard`).

부수 효과: env 읽기뿐.

## 의존 관계

- import: `kiwoom_client._registry.MODULE_NAMES`.
- 이 모듈을 import 하는 곳: `src/kiwoom_client/mcp/cli.py:41-42`, `src/kiwoom_client/mcp/doctor.py:33-34`.

## 함수·클래스별 상세

### `TOOLSET_NAMES` (`toolsets.py:23`)
`MODULE_NAMES` 그대로이므로 `condition_search` 도 toolset 이다.

### `parse_toolsets` (`toolsets.py:26-44`)
`"all"` 이 다른 이름과 섞이면(예: `"all,market"`) `"all"` 이 알 수 없는 이름으로 거부된다.

### `toolsets_from_env` (`toolsets.py:47-50`)
`parse_toolsets(source.get(ENV_VAR))`.

## 동시성·오류 처리

순수 함수. 오류는 `ValueError` 하나(CLI 에서 종료 1 또는 argparse 오류).

## 리뷰 소견

1. [Info] `src/kiwoom_client/mcp/toolsets.py:37-38` — `"all,market"` 처럼 `all` 을 다른 이름과 함께 쓰면 오류가 난다. 메시지가 가능한 값을 보여 주므로 사용자 혼동은 작다.
2. [Info] 로컬 도구의 toolset(예: `order_preview` → `"order"`)은 각 도구 정의가 정하며, `TOOLSET_NAMES` 에 없는 이름을 쓰면 toolset 필터를 켰을 때 그 도구가 항상 빠진다. 현재 로컬 도구는 모듈 이름을 쓰며 `tests/test_mcp_smart_mode.py` 가 toolset 별 노출을 확인한다.

특이 사항 없음.

## 관련 테스트

- `tests/test_mcp_toolsets.py` — 미설정·all, 공백·대소문자, 알 수 없는 이름, 모든 모듈이 toolset, env, 기본 전체, 필터, condition_search toolset, 가드 우회 불가, opt-in 시 order toolset, 빠진 도구의 목록·호출 불가.
- `tests/test_mcp_cli.py`(플래그·env 우선순위), `tests/test_mcp_smart_mode.py`(로컬 도구 필터), `tests/test_mcp_discovery.py` `test_toolset_filter_applies_to_call_tool`, `tests/test_mcp_live_order_regression.py`.
- 공백: 특이 사항 없음.
