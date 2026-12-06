# `src/kiwoom_client/mcp/orders/tools.py` — 코드 리뷰·데이터 흐름 명세

## 역할

고수준 주문 도구 세 개(`place_order`, `modify_order`, `cancel_order`)를 정의한다. 각 도구는 친숙한 인자(종목명 또는 코드, `qty`, `price` 또는 `"market"`)를 받아 `order_preview`가 보여 준 것과 **같은** TR 호출을 만들고, `OrderGate`를 거쳐 전송한다. `KIWOOM_MCP_REQUIRE_CONFIRM` 설정과 상관없이 항상 `confirm_token`을 요구한다(`src/kiwoom_client/mcp/orders/tools.py:1-10`). 이 도구들도 주문 도구이므로, 서버는 실주문 opt-in 가드가 원시 `order_*` 도구를 등록하는 경우에만 함께 등록한다(`src/kiwoom_client/mcp/server.py:281-282`).

## 공개 인터페이스

| name | kind | signature | returns | raises |
|---|---|---|---|---|
| `PLACE_ORDER` | 상수 | `"place_order"` | — | — |
| `MODIFY_ORDER` | 상수 | `"modify_order"` | — | — |
| `CANCEL_ORDER` | 상수 | `"cancel_order"` | — | — |
| `TOOL_NAMES` | 상수 | `frozenset({...3개})` | — | — |
| `build_call` | async 함수 | `(api: Any, tool: str, arguments: dict[str, Any]) -> OrderCall` | 미리보기와 같은 TR 호출 | `KeyError`(모르는 `tool`), `ValueError`(미리보기 검증 실패·종목 해석 실패) |
| `order_tools` | 함수 | `(gate: OrderGate) -> list[LocalTool]` | 게이트에 묶인 도구 3개 | — |
| (핸들러) | async 클로저 | `handler(api, arguments) -> dict[str, Any]` | `{"sent": True, "tool", "params", "response"}` | `OrderRejected`, `build_call`의 예외, 전송 예외 |

## 데이터 흐름

핸들러(`src/kiwoom_client/mcp/orders/tools.py:134-155`) 기준으로 적는다. 안전 검사가 일어나는 순서와 거부·감사 지점은 다음과 같다.

1. **인자 허용 목록**(`:137`): `set(arguments) - allowed`. `allowed`는 도구 스키마의 `properties` 키다(`:132`, `confirm_token` 포함). 미리보기 로직은 TR 필드 이름(`trde_tp`, `ord_uv`, `stk_cd` …)도 읽기 때문에, 여기서 스키마 밖의 인자를 막지 않으면 모델이 TR 필드를 직접 끼워 넣어 주문 모양을 바꿀 수 있다(주석 `:135-136`).
2. **토큰 분리**(`:138`): `pop_token(arguments)`로 `confirm_token`을 떼어 낸다.
3. **거부 1 — 알 수 없는 인자**(`:139-142`): 있으면 `gate.audit_refused(tool, clean, [reason], token_given=...)`로 `rejected` 줄을 남기고 `OrderRejected("주문 거부(전송 안 함): …")`를 던진다.
4. **TR 호출 생성**(`:143-147`): `build_call(api, tool, clean)`. 실패하면(종목 해석 실패, 수량·단가 검증 실패 등 어떤 `Exception`이든) `audit_refused`로 기록한 뒤 **원래 예외를 다시 던진다**(`OrderRejected`로 감싸지 않는다).
   - `build_call`(`:120-125`): `order_preview.resolve_stock(api, {**arguments, "action": _ACTIONS[tool]})`로 종목명을 코드로 바꾼다. 이 해석은 정확하고 유일한 이름만 받는다(ka10099 캐시, `src/kiwoom_client/mcp/order_preview.py:425-444`). 그다음 `preview_any(resolved, order_tools_enabled=True)`로 미리보기 본문을 만들어 `OrderCall(preview["would_call"], preview["params"])`를 돌려준다. 미리보기의 호가 단위 보정과 시장가 변환이 그대로 적용되므로, 같은 인자로 `order_preview`가 발급한 토큰과 정확히 맞는다.
   - 시장 검사(`market_checks`)와 게이트 `problems`는 여기서 부르지 않는다. 게이트 검사는 다음 단계의 `send`가 하고, 시장 검사는 토큰 발급 조건으로 미리보기 시점에 이미 끝났다.
5. **TR 메서드 매핑**(`:148`): `_TR_METHODS[call.tool]` → `(module, method)`. `preview_any`가 이 세 액션에 대해 돌려주는 `would_call`은 `order_buy_order`/`order_sell_order`/`order_modify_order`/`order_cancel_order` 중 하나다.
6. **게이트 전송**(`:150-153`): `gate.send(call, token, require_token=True, sender=sender, via=tool)`. 게이트 안의 순서(필드 허용 목록 → 종목 허용 목록 → 수량·금액 한도 → 일일 건수 → 중복 → 토큰 검사 → 거부면 `rejected` 감사 후 `OrderRejected` → 소진·카운트 → 전송 → `sent`/`failed` 감사)는 `docs/code_reviews/src/kiwoom_client/mcp/orders/gate.py.md`의 "데이터 흐름 5"와 같다. 감사 줄의 `via`는 고수준 도구 이름이다.
7. **전송**(`:150-151`): `getattr(getattr(api, "order"), method)(**call.params)`. 즉 `AsyncKiwoomAPI.order.buy_order(...)` 등을 미리보기 `params` 그대로 부른다.
8. **반환**(`:154-155`): `{"sent": True, "tool": call.tool, "params": dict(call.params), "response": response}`. 응답의 계좌번호 마스킹은 서버의 응답 공통 처리가 맡는다.

부수 효과: 종목명 해석 조회(ka10099, 캐시), 게이트를 통한 실제 주문 TR 호출(kt10000~kt10003), 감사 로그 쓰기.

### 도구 스키마 (`:52-103`)

| 도구 | 필수 | 선택 | 특이 |
|---|---|---|---|
| `place_order` | `stock`, `side`(buy/sell), `qty`, `price`(숫자 또는 `'market'`), `confirm_token` | `dmst_stex_tp`(KRX/NXT/SOR …, 기본 KRX) | `additionalProperties: false` |
| `modify_order` | `order_no`, `stock`, `qty`, `price`, `confirm_token` | `side`(호가 보정 방향), `dmst_stex_tp` | 위와 같음 |
| `cancel_order` | `order_no`, `stock`, `confirm_token` | `qty`(기본 `"all"`), `dmst_stex_tp` | 위와 같음 |

어노테이션(`:162-168`): `read_only_hint=False`, `destructive_hint=True`, `idempotent_hint=False`, `open_world_hint=True`, toolset은 `"order"`. 설명에는 실계좌 경고 `_WARNING`(`:41-45`)이 붙는다.

## 의존 관계

- 가져오는 것: `mcp.types`, `kiwoom_client.mcp.local_tools.LocalTool`, `kiwoom_client.mcp.order_preview`(`EXCHANGES`, `preview_any`, `resolve_stock`), `kiwoom_client.mcp.orders.gate`(`TOKEN_ARGUMENT`, `OrderCall`, `OrderGate`, `OrderRejected`, `pop_token`).
- 가져다 쓰는 곳(grep 확인):
  - `src/kiwoom_client/mcp/server.py:42` — `order_tools`(등록은 `:281-282`, `allow_live_orders`일 때만)
  - 테스트: `tests/test_mcp_live_order_regression.py:24`, `tests/test_mcp_order_confirm.py:15`, `tests/test_mcp_demo.py:11`(`TOOL_NAMES`)

## 함수·클래스별 상세

### 상수 (`:28-50`, `:105-117`)
- `_TR_METHODS`: TR 도구 이름 → `AsyncKiwoomAPI`의 `(module, method)`. 일반 주식 주문 네 개만 있다. 신용·금현물은 고수준 도구로 노출하지 않는다.
- `_TOKEN`, `_STOCK`, `_EXCHANGE`, `_ORDER_NO`: 공용 스키마 조각. `_EXCHANGE`의 enum은 `order_preview.EXCHANGES`에서 온다.
- `_ACTIONS`: 도구 → 미리보기 `action`(`new`/`modify`/`cancel`).
- `_DESCRIPTIONS`, `_TITLES`: 모든 설명에 실계좌 경고를 붙이고, 제목에 "(확인 토큰 필요)"를 단다.

### `build_call(api, tool, arguments)` (`:120-125`)
위 "데이터 흐름 4"를 참고한다. `arguments`에 `action`을 덮어쓰므로 호출자가 다른 `action`을 넣어도 무시된다(고수준 핸들러는 1단계에서 이미 막는다). `api`가 `None`이고 종목명이 오면 `resolve_stock`이 "서버 연결이 필요합니다" `ValueError`를 낸다.

### `order_tools(gate)` (`:128-173`)
`make(tool)`이 도구마다 핸들러 클로저를 만들어 `LocalTool`을 돌려준다. 세 도구 모두 같은 `gate` 인스턴스를 공유한다. 그래서 일일 건수·중복 창·토큰 사용 기록이 원시 TR 도구와 합쳐서 계산된다.

### 핸들러 (`:134-155`)
위 "데이터 흐름"을 참고한다. `sender`는 `call`을 클로저로 잡는다. `call`은 frozen dataclass이지만 `params`는 미리보기가 만든 dict 그대로라, 이론적으로는 전송 전에 바뀔 수 있다. 실제로 바꾸는 코드는 없다.

## 동시성·오류 처리

- 핸들러의 상태는 모두 게이트에 있다. 게이트의 원자 구간 분석(검사→소진→카운트 사이에 await 없음)이 이 경로에도 그대로 적용된다. `build_call`의 종목 해석 await은 게이트 진입 **전**이라 원자성에 영향이 없다.
- 오류 경로는 세 가지다. 알 수 없는 인자는 `OrderRejected`와 감사, `build_call` 실패는 원래 예외와 감사, 게이트 거부는 `OrderRejected`와 감사(게이트가 기록)다. 전송 예외는 게이트가 `failed`로 기록하고 다시 던진다.
- `_TR_METHODS[call.tool]`(`:148`)은 `try` 밖에 있다. `preview_any`가 예상 밖의 `would_call`을 돌려주면 `KeyError`가 감사 없이 전파된다. 현재 `preview_order`/`preview_modify`/`preview_cancel`은 이 네 도구만 돌려주므로(`src/kiwoom_client/mcp/order_preview.py:40`, `:46-47`) 실제로는 생기지 않는다.

## 리뷰 소견

1. **[Info] 모든 고수준 도구 호출이 토큰을 요구한다** — `src/kiwoom_client/mcp/orders/tools.py:153`의 `require_token=True` 하드코딩이 정책 완화(`KIWOOM_MCP_REQUIRE_CONFIRM=false`)를 무시한다. 설계 의도와 일치한다(docstring `:6`). `tests/test_mcp_order_confirm.py`의 `test_place_order_by_name`이 느슨한 정책(`LAX`)에서도 토큰 없는 `place_order`가 거부됨을 고정한다. 가드를 약하게 하는 경로는 보이지 않는다.
2. **[Info] `build_call` 실패는 원래 예외 타입으로 전파된다** — `src/kiwoom_client/mcp/orders/tools.py:143-147`. 감사 줄은 남지만 MCP 클라이언트가 받는 오류 메시지에는 `"주문 거부(전송 안 함)"` 접두가 붙지 않는다. 일관성을 원하면 `OrderRejected`로 감싸 `from exc`로 연결할 수 있다.
3. **[Info] `_TR_METHODS` 조회가 감사 범위 밖이다** — `src/kiwoom_client/mcp/orders/tools.py:148`. 위 "동시성·오류 처리"에서 적은 대로 현재 코드로는 도달할 수 없다. 미리보기 쪽에 새 `would_call`을 더할 때 함께 고쳐야 한다는 결합이 있다.
4. **[Info] 응답 전체를 돌려준다** — `src/kiwoom_client/mcp/orders/tools.py:155`. 감사 로그는 Kiwoom 판정 필드만 남기지만, 도구 응답은 Kiwoom 응답 전체를 담는다. 계좌번호 마스킹은 서버 공통 처리(`KIWOOM_MCP_MASK_ACCOUNTS`, 기본 켜짐)에 의존한다.

특이 사항 없음(위 Info 외). 이 모듈은 거부를 더하기만 하고 우회 경로를 만들지 않는다.

## 관련 테스트

- `tests/test_mcp_order_confirm.py` — 등록 조건(`test_registered_only_with_the_opt_in`), 종목명 주문(`test_place_order_by_name`), 원시 도구와의 토큰 호환(`test_preview_token_fits_the_raw_tool_too`), 인자 변경 거부(`test_changed_argument_is_refused`), 전량 취소(`test_cancel_all`), 정정(`test_modify`, `test_modify_off_tick_needs_a_side`).
- `tests/test_mcp_order_audit.py` — `test_high_level_tool_is_logged_with_its_own_name`, `test_high_level_refusals_before_the_checks_are_logged`(스키마 밖 인자 `trde_tp`와 주문을 만들 수 없는 `qty=-1` 두 경우를 parametrize, 토큰 값이 로그에 남지 않음도 확인).
- `tests/test_mcp_order_limits.py` — `test_place_order_cannot_get_past_the_allowlist`.
- `tests/test_mcp_order_safety_regression.py` — 모든 차단 조건에서 `place_order` 경로가 주문 엔드포인트에 요청 0건, 그리고 양성 대조.
- `tests/test_mcp_live_order_regression.py` — opt-in이 없으면 고수준 주문 도구가 목록·검색·호출 어디에도 나타나지 않음.
- `tests/test_mcp_demo.py` — 데모 서버에서의 노출 여부.
- 빈틈: `stk_cd`·`ord_uv`처럼 `trde_tp` 외의 TR 필드 주입, `build_call` 실패 시 MCP 오류 메시지 형식(소견 2)을 고정하는 테스트는 찾지 못했다.
