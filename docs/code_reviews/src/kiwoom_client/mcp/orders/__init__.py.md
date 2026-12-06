# `src/kiwoom_client/mcp/orders/__init__.py` — 코드 리뷰·데이터 흐름 명세

## 역할

MCP 서버의 서버 강제 주문 안전 패키지를 소개하는 docstring만 있는 패키지 초기화 파일이다(`src/kiwoom_client/mcp/orders/__init__.py:1-16`). 코드나 재수출(re-export)은 없다. docstring이 밝히는 계층 구조는 다음과 같다.

- 실주문 opt-in 가드(`kiwoom_client.mcp.guard`)가 주문 도구의 **존재 여부**를 정한다.
- 이 패키지의 모든 것은 가드 **뒤**에서 남은 도구에 검사를 더하기만 한다.
  - `.policy` — `KIWOOM_MCP_*` 환경변수 설정. `mcp`를 import하지 않으므로 CLI가 싸게 검증할 수 있다
  - `.confirm` — 정확한 주문 파라미터에 묶인 1회용 만료 확인 토큰
  - `.gate` — 모든 주문이 전송 직전에 지나는 단일 검문소
- 가드와 마찬가지로 파이썬에서 `KiwoomAPI`/`AsyncKiwoomAPI`를 직접 쓰는 경로에는 적용되지 않는다(`:14-15`).

## 공개 인터페이스

| name | kind | signature | returns | raises |
|---|---|---|---|---|
| (없음) | — | — | — | — |

패키지 수준 심볼이 없다. 사용자는 하위 모듈을 직접 import한다(예: `from kiwoom_client.mcp.orders.gate import OrderGate`).

## 데이터 흐름

import해도 부수 효과가 없다(하위 모듈을 import하지 않는다). 그래서 `from kiwoom_client.mcp.orders.policy import ...`는 `gate`나 `tools`(→ `mcp` 패키지)를 끌어오지 않는다. 이것이 policy docstring의 "no `mcp` import" 약속이 성립하는 전제다.

패키지 전체의 주문 데이터 흐름(요약):

1. `order_preview` → `orders.checks.market_checks`(조회 검사) → `OrderGate.problems`(정책·필드 검사) → 오류가 없으면 `OrderGate.issue`(토큰 발급) → `OrderGate.audit_preview`.
2. 원시 TR 도구 → `OrderGate.send_tr` → `pop_token` → `OrderGate.send`.
3. 고수준 도구(`orders.tools`) → 인자 허용 목록 → `build_call` → `OrderGate.send(require_token=True)`.
4. `OrderGate.send`: 필드 → 허용 종목 → 수량 → 금액 → 일일 건수 → 중복 → 토큰 → (거부면 `rejected` 감사와 `OrderRejected`) → 소진·카운트 → 전송 → `sent`/`failed` 감사.

자세한 내용은 같은 디렉터리의 `gate.py.md`, `tools.py.md`를 참고한다.

## 의존 관계

- 가져오는 것: 없음.
- 하위 모듈을 가져다 쓰는 곳(grep 확인): `src/kiwoom_client/mcp/server.py:39-42`, `src/kiwoom_client/mcp/cli.py:38`, `src/kiwoom_client/mcp/order_preview.py:32-34`, 그리고 `tests/test_mcp_order_*.py` 등.

## 함수·클래스별 상세

해당 없음(docstring만 있음).

## 동시성·오류 처리

해당 없음.

## 리뷰 소견

1. **[Info] docstring의 하위 모듈 목록이 일부만 담고 있다** — `src/kiwoom_client/mcp/orders/__init__.py:7-12`. `policy`/`confirm`/`gate` 세 개만 소개하고, 같은 패키지의 `audit`(감사 로그), `checks`(실시간 조회 검사), `fields`(요청 필드 허용 목록), `tools`(고수준 주문 도구)는 빠져 있다. 동작에는 영향이 없지만, 패키지 입구 문서로서는 일곱 모듈 전체를 한 줄씩 소개하는 편이 낫다.

## 관련 테스트

이 파일 자체를 대상으로 하는 테스트는 없다(코드가 없다). 하위 모듈 테스트는 각 모듈 문서를 참고한다.
