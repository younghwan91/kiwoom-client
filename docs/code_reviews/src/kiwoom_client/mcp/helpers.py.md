# `src/kiwoom_client/mcp/helpers.py` — 코드 리뷰·데이터 흐름 명세

## 역할

초기 편의 도구 3종(`stock_search`, `stock_snapshot`, `account_summary`)의 옛 위치를 유지하는 호환 모듈이다. 구현은 `kiwoom_client.mcp.intents.lookup` 으로 옮겨졌고, 이 모듈은 재export 와 `helper_tools()` 만 제공한다. 서버는 이 모듈을 쓰지 않는다(서버는 `intents.intent_tools` 로 등록).

## 공개 인터페이스

| name | kind | signature | returns | raises |
|---|---|---|---|---|
| `DEFAULT_MARKETS` | 재export 상수 | `intents.lookup.DEFAULT_MARKETS` | — | — |
| `account_summary` | 재export | `intents.lookup.account_summary` | — | — |
| `stock_search` | 재export | `intents.lookup.stock_search` | — | — |
| `stock_snapshot` | 재export | `intents.lookup.stock_snapshot` | — | — |
| `helper_tools` | 함수 | `() -> list[LocalTool]` | `lookup_tools(IntentContext())` | — |

`__all__`(`src/kiwoom_client/mcp/helpers.py:19-25`)은 위 5개. `lookup_tools`, `IntentContext`, `LocalTool` 은 import 되지만 export 목록에는 없다.

## 데이터 흐름

`helper_tools()` (`helpers.py:28-30`) → `lookup_tools(IntentContext())` — 세션 없는 기본 컨텍스트로 lookup intent 도구 목록을 만든다. 재export 함수들의 동작·네트워크 부수 효과(종목 리스트·기본정보·잔고 조회)는 `intents/lookup.py` 에 있다. 이 모듈 자체는 부수 효과가 없다.

## 의존 관계

- import: `kiwoom_client.mcp.intents.lookup`(`DEFAULT_MARKETS`, `account_summary`, `lookup_tools`, `stock_search`, `stock_snapshot`), `kiwoom_client.mcp.intents.registry.IntentContext`, `kiwoom_client.mcp.local_tools.LocalTool`.
- 이 모듈을 import 하는 곳: 패키지 소스에는 없다. `tests/test_mcp_helpers.py` 가 쓴다.

## 함수·클래스별 상세

### `helper_tools` (`helpers.py:28-30`)
docstring 은 "세 개의 원래 편의 도구" 라고 하지만 실제로는 `lookup_tools` 가 돌려주는 목록 그대로다. `lookup_tools` 가 도구를 더 돌려주게 되면 이 함수도 따라 늘어난다.

## 동시성·오류 처리

해당 없음.

## 리뷰 소견

1. [Info] `src/kiwoom_client/mcp/helpers.py:29-30` — "three original" 이라는 docstring 이 `lookup_tools` 의 반환 개수에 묶여 있지 않다. 개수가 달라지면 설명이 어긋난다.

특이 사항 없음. 주문 경로와 무관(조회 전용 도구).

## 관련 테스트

- `tests/test_mcp_helpers.py` — REST 도구와 이름 충돌 없음, 전부 읽기 전용, toolset 준수, 종목 검색 순위·캐시, 코드·공백 처리, 연속조회, 빈 질의 오류, 스냅샷 정규화, 계좌 요약이 조회만 보냄.
- 공백: 특이 사항 없음.
