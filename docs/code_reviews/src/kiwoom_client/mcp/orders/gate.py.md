# `src/kiwoom_client/mcp/orders/gate.py` — 코드 리뷰·데이터 흐름 명세

## 역할

MCP 서버에서 나가는 모든 주문(원시 TR 주문 도구 `order_*`·`credit_order_*`와 고수준 도구 `place_order`·`modify_order`·`cancel_order`)이 전송 직전에 반드시 통과하는 단일 검문소다. 실주문 opt-in 가드(`kiwoom_client.mcp.guard`)가 등록 시점에 주문 도구의 존재 여부를 이미 결정한 뒤에, 이 모듈은 거부 사유를 **더하기만** 한다(`src/kiwoom_client/mcp/orders/gate.py:9`). 하는 일은 다음과 같다.

- TR 카탈로그에 없는 요청 필드 거부(`fields.unknown_fields`)
- 정책 한도: 종목 허용 목록, 1회 수량·금액 한도, 일일 주문 건수
- 동일 주문 중복 전송 차단(시간 창)
- 1회용 확인 토큰(`confirm_token`) 검증과 소진
- 감사 로그(`rejected`/`sent`/`failed`/`preview`) 기록

파이썬에서 `KiwoomAPI`/`AsyncKiwoomAPI`를 직접 부르는 경로에는 적용되지 않는다(패키지 docstring, `src/kiwoom_client/mcp/orders/__init__.py:14`).

## 공개 인터페이스

| name | kind | signature | returns | raises |
|---|---|---|---|---|
| `TOKEN_ARGUMENT` | 상수 | `"confirm_token"` | — | — |
| `with_token_argument` | 함수 | `(schema: dict[str, Any]) -> dict[str, Any]` | `params`를 닫고(`additionalProperties: false`) `confirm_token` 속성을 더한 새 스키마 | — |
| `OrderRejected` | 예외 클래스 | `class OrderRejected(ValueError)` | — | — |
| `OrderCall` | frozen dataclass | `OrderCall(tool: str, params: Mapping[str, Any] = {})` | — | — |
| `OrderCall.body` | property | `-> dict[str, str]` | `normalize_params(self.params)` | — |
| `pop_token` | 함수 | `(arguments: dict[str, Any]) -> tuple[dict[str, Any], str \| None]` | (토큰을 뺀 인자 복사본, 토큰 또는 `None`) | — |
| `Quote` | 타입 별칭 | `Callable[[str], Awaitable[int \| None]]` | — | — |
| `OrderFacts` | frozen dataclass | `OrderFacts(kind: str, stock: str, qty: int \| None, price: int \| None)` | — | — |
| `order_facts` | 함수 | `(call: OrderCall) -> OrderFacts` | 본문에서 읽은 종류·종목·수량·단가 | `OverflowError`/`decimal.InvalidOperation`(소견 2 참고) |
| `OrderGate` | 클래스 | `OrderGate(policy, *, tokens=None, quote=None, now=..., monotonic=time.monotonic, audit=None)` | — | `ValueError`(`ConfirmTokens` 생성 시 ttl ≤ 0) |
| `OrderGate.issue` | 메서드 | `(call: OrderCall) -> dict[str, Any]` | `{"confirm_token": ..., "confirm_expires_in": ttl}` | — |
| `OrderGate.problems` | async 메서드 | `(call: OrderCall) -> list[str]` | 거부 사유 목록(빈 목록 = 통과) | quote 콜러블이 던지는 예외, `order_facts` 예외 |
| `OrderGate.duplicate_of_recent` | 메서드 | `(call: OrderCall) -> float \| None` | 같은 주문을 보낸 지 몇 초 지났는지(창 안일 때만) | — |
| `OrderGate.send` | async 메서드 | `(call, token, *, require_token: bool, sender, via=None) -> Any` | `sender()`의 응답 | `OrderRejected`, `sender`가 던진 예외(재전파) |
| `OrderGate.audit_refused` | 메서드 | `(via, arguments, reasons, *, token_given: bool) -> None` | — | — |
| `OrderGate.audit_preview` | 메서드 | `(preview: Mapping[str, Any]) -> None` | — | — |
| `OrderGate.send_tr` | async 메서드 | `(tool, arguments, dispatch, *, body_of) -> Any` | `dispatch(clean)`의 응답 | `OrderRejected`, `body_of`·`dispatch`가 던진 예외 |
| `OrderGate.policy` / `.audit` / `.tokens` / `.sent_today` | 인스턴스 속성 | — | — | — |

## 데이터 흐름

### 1. 생성 (`src/kiwoom_client/mcp/orders/gate.py:138-158`)

- 서버는 프로세스당 하나의 게이트를 만든다: `OrderGate(order_policy or OrderPolicy(), quote=upper_limit_quote(api) if api else None)` (`src/kiwoom_client/mcp/server.py:139-142`). `_local_tools`도 인자가 없으면 `OrderGate(OrderPolicy())`를 만든다(`src/kiwoom_client/mcp/server.py:279`).
- `audit`가 주어지지 않고 `policy.audit_log`가 있으면 `AuditLog(policy.audit_log)`를 만든다(`:149-151`). 맨 `OrderPolicy()`는 `audit_log=None`이라 로그를 쓰지 않는다.
- `tokens`가 없으면 `ConfirmTokens(ttl=policy.confirm_ttl)`(프로세스별 랜덤 비밀키)를 만든다(`:152`).
- 상태: `_day`(KST 오늘 날짜), `sent_today`(일일 전송 카운터), `_recent: dict[bytes, float]`(정규화한 주문 → 전송 시각의 monotonic 값).

### 2. 미리보기 경로 (`order_preview` → 게이트, 전송 없음)

`build_preview`(`src/kiwoom_client/mcp/order_preview.py:447`)가 게이트를 다음 순서로 쓴다.

1. `gate.problems(call)` 결과를 `errors`에 더한다(`order_preview.py:464`). 필드·허용 목록·수량·금액·일일 한도 검사가 전송 경로와 똑같이 돈다.
2. `gate.duplicate_of_recent(call)`가 값을 돌려주면 경고만 붙인다(`order_preview.py:465-469`).
3. 오류가 없고 주문 도구가 켜져 있으면 `gate.issue(call)`로 토큰을 붙인다(`order_preview.py:474-475`). 토큰은 `(call.tool, call.body)`에 HMAC으로 묶인다(`gate.py:160-165`).
4. `gate.audit_preview(result)`로 `preview` 줄을 남긴다. 토큰 값은 기록하지 않고 `token_issued` 불리언만 남긴다(`gate.py:314-326`).

### 3. 원시 TR 주문 도구 경로 (`send_tr`)

서버의 `call_catalog_tool`이 `spec.guarded`인 도구를 `gate.send_tr(name, arguments, dispatch, body_of=split_arguments(...)[0])`로 넘긴다(`src/kiwoom_client/mcp/server.py:194-201`). 디스커버리 모드의 `call_tool`도 같은 함수를 거친다.

1. `pop_token(arguments)`가 최상위 또는 `params` 안의 `confirm_token`을 뽑아 인자에서 지운다(`gate.py:338`, `:72-83`). 토큰은 Kiwoom으로 전송되지 않는다.
2. `body_of(clean)`로 요청 본문을 만들어 `OrderCall(tool, body)`를 만든다(`:339`). `split_arguments`는 `params`가 dict가 아니면 `ValueError`를 던지고, 이 예외는 감사 기록 없이 전파된다(소견 4).
3. `send(call, token, require_token=policy.require_confirm, sender=lambda: dispatch(clean), via=tool)`(`:340-346`). 실제로 전송되는 것은 `clean` 원본(정규화 전 값)이다.

### 4. 고수준 도구 경로

`orders/tools.py`의 핸들러가 `build_call`로 `OrderCall`을 만든 뒤 `gate.send(call, token, require_token=True, sender=..., via=tool)`을 부른다(`src/kiwoom_client/mcp/orders/tools.py:153`). 인자 검증 실패나 `build_call` 실패처럼 `OrderCall`을 만들기 전의 거부는 `gate.audit_refused`로 기록한다(`orders/tools.py:141`, `:146`).

### 5. `send()` 안전 검사 순서 (`gate.py:254-298`)

순서가 중요하므로 그대로 적는다.

1. **`problems(call)`** (`:273` → `:172-212`). 내부 순서는 다음과 같다.
   1. **요청 필드 허용 목록**: `unknown_fields(call.tool, call.params)`(`:183`). 정규화한 본문이 아니라 **원시 키**로 검사한다. 값이 빈 미지의 키도 실제로 전송되기 때문이다(`:181-182` 주석). `None`(카탈로그에 없는 주문 도구)이면 거부 사유 하나(`:184-185`), 목록이 비어 있지 않으면 키 목록을 담은 사유(`:186-190`).
   2. **종목 허용 목록**: `policy.allowed_stocks`가 설정돼 있고 `facts.stock`(대문자화한 `stk_cd`)이 없으면 거부(`:191-194`). 정정·취소에도 적용된다.
   3. **수량 한도**(신규·정정만): 수량을 못 읽으면 거부(`:196-197`). `max_order_qty` 초과면 거부(`:198-202`).
   4. **금액 한도**(신규·정정, 수량을 읽었을 때만): `_amount_problems`(`:203-204`, `:235-252`). 단가가 없으면(시장가 계열 `trde_tp` 또는 0 이하 단가) `self._quote(stock)`로 상한가를 받아 보수적으로 추정한다. 이 호출은 **네트워크 await**(ka10001)다. 상한가를 못 얻으면 거부한다(fail-closed, `:241-245`).
   5. **일일 건수**: `_roll_day()` 뒤 `sent_today >= daily_order_limit`이면 거부(`:205-211`).
2. **중복 검사**: `_duplicate_problem(call)`(`:274-276`, `:225-233`). `duplicate_window` 초 안에 같은 `canonical(tool, body)`를 보낸 적이 있으면 거부 사유를 더한다.
3. **토큰 검사**: 앞 단계 사유가 하나도 없고, 토큰이 주어졌거나 필수일 때만 `tokens.check(token or "", tool, body)`를 부른다(`:277-281`). 실패(`ConfirmError`, 즉 `ValueError`)하면 사유에 메시지를 더한다. 토큰이 주어졌으면 필수가 아니어도 **항상** 검사한다(`:267-268` docstring). 다른 사유로 이미 거부되는 주문은 토큰을 검사하지도, 소진하지도 않는다.
4. **거부 지점**: 사유가 하나라도 있으면 `_audit("rejected", call, via, reasons=found, token_given=...)`를 기록한 뒤 `OrderRejected("주문 거부(전송 안 함): ...")`를 던진다(`:284-286`). 이 경우 `sender`는 호출되지 않는다.
5. **커밋 단계**(동기): 토큰 소진 `tokens.consume(nonce)`(`:287-288`) → `_roll_day()` → `sent_today += 1`(`:289-290`) → `_recent[canonical] = monotonic()`(`:291`). 응답과 무관하게 Kiwoom에 닿는 시도는 모두 센다.
6. **전송**: `await sender()`(`:293`). `Exception`이면 `failed` 줄(예외 타입과 메시지)을 남기고 다시 던진다(`:294-296`). 성공하면 `sent` 줄(`summarize_response`로 `return_code`/`return_msg`/`ord_no`/`base_orig_ord_no`만)을 남기고 응답을 돌려준다(`:297-298`).

### 6. 감사 기록 위치 요약

| 이벤트 | 기록 위치 | 내용 |
|---|---|---|
| `preview` | `audit_preview` `:314-326` | `via="order_preview"`, `tool`, `params`, `errors`, `warnings` 개수, `token_issued` |
| `rejected`(TR 호출 생성 전) | `audit_refused` `:305-312` | `via`, 토큰을 뺀 `arguments`, `reasons`, `token_given` |
| `rejected`(게이트) | `send` `:285` → `_audit` `:300-303` | `via`, `tool`, `params`(원시), `reasons`, `token_given` |
| `failed` | `send` `:295` | `error="Type: msg"` |
| `sent` | `send` `:297` | `result`(Kiwoom 판정 필드만) |

`AuditLog.record`가 `mask_accounts`로 계좌번호 필드를 가리고, `None` 값은 뺀다(`src/kiwoom_client/mcp/orders/audit.py:52`).

### 부수 효과

- 파일 I/O(감사 로그, `AuditLog`를 거쳐 동기 쓰기)
- 네트워크: 시장가 계열 주문에 금액 한도가 있을 때 `quote` 조회(ka10001). 실제 주문 전송은 `sender`/`dispatch`가 한다.
- 메모리 상태: `sent_today`, `_day`, `_recent`, `tokens._used`

## 의존 관계

- 가져오는 것: `kiwoom_client.mcp.codes.NO_PRICE_TRADE_TYPES`, `.audit.AuditLog`·`summarize_response`, `.confirm.ConfirmTokens`·`canonical`·`normalize_params`, `.fields.unknown_fields`, `.policy.OrderPolicy`.
- 가져다 쓰는 곳(grep 확인):
  - `src/kiwoom_client/mcp/server.py:40` — `OrderGate`, `with_token_argument`
  - `src/kiwoom_client/mcp/order_preview.py:34` — `OrderCall`, `OrderGate`
  - `src/kiwoom_client/mcp/orders/tools.py:20-26` — `TOKEN_ARGUMENT`, `OrderCall`, `OrderGate`, `OrderRejected`, `pop_token`
  - 테스트: `tests/test_mcp_order_dedupe.py:8`, `tests/test_mcp_order_limits.py:11`

## 함수·클래스별 상세

### `TOKEN_ARGUMENT` (`:29`)
도구 인자 이름 `"confirm_token"`. 스키마·`pop_token`·`issue`·`audit_preview`가 같이 쓴다.

### `with_token_argument(schema)` (`:32-53`)
- 원시 주문 TR 도구의 입력 스키마를 받아 `properties`를 복사한다. `params`가 dict이고 `properties`가 있으면 `additionalProperties: False`를 붙이고 설명 끝에 " — 목록에 없는 필드는 거부"를 더한다(`:40-45`).
- `confirm_token` 문자열 속성을 최상위에 더한다(`:46-52`). `required`에는 넣지 않는다. 필수 여부는 정책(`require_confirm`)이 실행 시점에 정한다.
- 원본 `schema`는 바꾸지 않고(`dict(...)` 복사, `{**schema, ...}`) 새 dict를 돌려준다.
- 경계: `params`에 `properties`가 없거나 비어 있으면 닫지 않는다. 이때도 게이트의 필드 검사는 그대로 돈다.
- 호출처: `src/kiwoom_client/mcp/server.py:175`.

### `OrderRejected` (`:56-57`)
`ValueError` 하위 클래스다. 메시지는 항상 `"주문 거부(전송 안 함): "`로 시작한다. 서버의 일반 예외 처리가 도구 오류로 바꾼다.

### `OrderCall` (`:60-69`)
- `tool`: TR 도구 이름(예: `order_buy_order`). `params`: 원시 요청 본문.
- `body`: 확인 토큰·중복 판정에 쓰는 정규화 본문(문자열화, strip, 빈 값 제거). 매번 새로 계산한다.
- frozen이지만 `params`의 Mapping 자체는 불변이 아니다. 호출자(`send_tr`의 `body_of` 결과, `build_call`의 preview params)가 이후에 바꾸지 않는다는 전제다.

### `pop_token(arguments)` (`:72-83`)
- 얕은 복사본에서 최상위 `confirm_token`을 pop한다. `params`가 dict이고 그 안에도 토큰이 있으면 `params`도 복사해 지운다. 최상위 값이 `None`/`""`가 아니면 최상위가 이긴다(`:81`).
- 반환 토큰은 `str(token)`이다. `None`/`""`는 `None`으로 본다.
- 경계: `params`가 dict가 아니면(예: 문자열) 손대지 않는다. 그 뒤의 `split_arguments`가 `ValueError`를 낸다.

### `Quote` (`:88`)
상한가(원)를 돌려주는 비동기 콜러블 타입이다. 실제 구현은 `orders/checks.py`의 `upper_limit_quote`다.

### `_KST` (`:90`)
UTC+9 고정 오프셋이다. 일일 한도의 날짜 경계로 쓴다.

### `OrderFacts` (`:93-100`)
`kind`는 `"new"|"modify"|"cancel"|"other"`, `stock`은 대문자 종목코드(없으면 `""`), `qty`·`price`는 정수 또는 `None`이다.

### `_int(value)` (`:103-108`)
- `str(value).strip().replace(",", "")`를 `Decimal`로 바꾼다. 실패(`InvalidOperation`)하면 `None`.
- 정수값일 때만 `int`로 돌려주고 소수(예: `"10.5"`)는 `None`이다.
- `"NaN"`은 `NaN == NaN`이 False라 `None`이 된다. `"Infinity"`는 정수 판정을 통과한 뒤 `int(Decimal("Infinity"))`에서 `OverflowError`가 난다. `"sNaN"`은 `to_integral_value()`에서 `InvalidOperation`이 나는데, 이 호출은 `try` 밖이다(소견 2).
- `"1e3"` 같은 지수 표기는 1000으로 읽는다.

### `order_facts(call)` (`:111-132`)
- 도구 이름 접미사로 종류를 가른다: `_buy_order`/`_sell_order` → new(`ord_qty`, `ord_uv`), `_modify_order` → modify(`mdfy_qty`, `mdfy_uv`), `_cancel_order` → cancel(`cncl_qty`, 단가 없음), 그 밖 → other. 가드 대상 모듈(`order`, `credit_order`)의 메서드(`buy_order`, `gold_spot_*`, `margin_*` …)는 모두 이 네 접미사 중 하나로 끝난다.
- 신규 주문의 `trde_tp`가 `NO_PRICE_TRADE_TYPES`(시장가·최유리·최우선 등, `src/kiwoom_client/mcp/codes.py:61-63`)이면 `ord_uv`를 무시하고 `price=None`으로 둔다(`:122-125`). 그래서 작은 `ord_uv`나 0으로 금액 한도를 피할 수 없다.
- 0 이하 단가는 `None`(`:131`)이라 상한가 추정으로 넘어간다.

### `OrderGate.__init__` (`:138-158`)
`now`(KST datetime)와 `monotonic`은 주입할 수 있어 테스트가 날짜 경계와 중복 창을 조작한다. `_day`는 생성 시점 날짜로 시작한다.

### `OrderGate.issue(call)` (`:160-165`)
토큰을 `(call.tool, call.body)`로 발급하고 `confirm_expires_in`(초)을 함께 돌려준다. 검사는 하지 않는다. 검사는 호출자(`build_preview`)가 먼저 `problems`로 한다.

### `OrderGate._roll_day()` (`:167-170`)
KST 날짜가 바뀌면 `sent_today`를 0으로 되돌린다. `problems`(일일 한도가 있을 때만)와 `send`(항상)가 부른다.

### `OrderGate.problems(call)` (`:172-212`)
위 "데이터 흐름 5-1"을 참고한다. 미리보기와 전송 모두에서 쓰며, 설정하지 않은 한도는 아무것도 검사하지 않는다. 필드 검사는 정책과 무관하게 항상 돈다. `kind == "other"`이거나 `"cancel"`이면 수량·금액 검사를 건너뛴다. 취소는 허용 목록과 일일 건수만 본다.

### `OrderGate.duplicate_of_recent(call)` (`:214-223`)
- `duplicate_window <= 0`이면 `None`(끔)이다.
- 창을 지난 항목을 `_recent`에서 지운 뒤(`:220-221`) 같은 정규화 주문의 경과 초를 돌려준다.
- 창이 0이면 정리 루프가 돌지 않는데, `send`는 여전히 `_recent`에 항목을 넣는다(소견 5).

### `OrderGate._duplicate_problem(call)` (`:225-233`)
경과 초를 담은 한국어 거부 사유를 만든다. 창 안이면 새로 받은 토큰이 있어도 거부한다(테스트 `test_second_preview_and_token_cannot_resend_the_same_order`).

### `OrderGate._amount_problems(facts, limit)` (`:235-252`)
- `assert facts.qty is not None`. 호출자가 보장한다.
- 단가가 없으면 `self._quote`(없으면 `None`)로 상한가를 구하고 근거를 `"상한가"`로 표시한다. `None`이면 "금액 한도를 검사할 수 없습니다"로 거부한다.
- `amount = price * qty > limit`이면 거부한다. 한도와 같은 금액은 허용한다(`test_at_the_limit_is_allowed`).

### `OrderGate.send(...)` (`:254-298`)
위 "데이터 흐름 5"를 참고한다. `via`는 감사 로그의 `via` 필드이며, 없으면 `call.tool`을 쓴다.

### `OrderGate._audit(event, call, via, **fields)` (`:300-303`)
`audit`가 있을 때만 `record(event, via=..., tool=..., params=dict(call.params), **fields)`를 부른다. `params`는 원시 본문이다(미지의 키 포함, 계좌번호는 `AuditLog`가 가림).

### `OrderGate.audit_refused(...)` (`:305-312`)
`OrderCall`을 만들기 전의 거부(알 수 없는 고수준 인자, 종목 해석 실패 등)를 기록한다. 호출자는 토큰을 뺀 인자를 넘겨야 한다. 현재 호출처는 `orders/tools.py:141`, `:146` 두 곳이고 둘 다 `pop_token` 뒤의 `clean`을 넘긴다.

### `OrderGate.audit_preview(preview)` (`:314-326`)
`errors`가 비면 `None`이 되어 줄에서 빠진다. `warnings`는 개수만 남긴다. 토큰 값은 남기지 않는다.

### `OrderGate.send_tr(...)` (`:328-346`)
위 "데이터 흐름 3"을 참고한다. `require_token`은 정책의 `require_confirm`(실서버 기본 True, 모의 기본 False)을 따른다.

## 동시성·오류 처리

- **단일 이벤트 루프 전제의 원자 구간**: `problems` 안에서 유일한 await은 금액 한도의 `quote` 조회(`:239`)이고, 일일 한도 검사(`:205-211`)는 그 await **뒤**에 있다. 그 지점부터 `send`의 중복 검사, 토큰 `check`(`:279`), `consume`(`:288`), `sent_today += 1`(`:290`), `_recent` 기록(`:291`)까지는 await이 없다. 그래서 같은 루프에서 동시에 들어온 두 요청이 같은 토큰을 두 번 쓰거나, 일일 한도를 넘기거나, 중복 창을 빠져나갈 수 없다. 나중에 이 구간에 await을 끼워 넣으면(예: 비동기 감사 쓰기, 일일 검사를 quote 앞으로 옮기기) 이 성질이 깨진다. 이 불변식을 주석으로 못박아 두는 것이 좋다.
- 다중 스레드나 다중 프로세스에서는 보호하지 않는다. 카운터와 토큰 사용 기록은 프로세스 메모리에만 있어 재시작하면 초기화된다. docstring이 "this server process"로 범위를 밝혀 두었다.
- `sender`의 `Exception`은 `failed`로 기록한 뒤 다시 던진다. `asyncio.CancelledError`(BaseException)는 잡지 않는다(소견 1).
- 거부는 모두 `OrderRejected`(`ValueError`)다. 다만 `order_facts`/`_int`의 특수 Decimal 입력, `quote` 콜러블이 던지는 예상 밖 예외, 비ASCII 토큰의 `TypeError`(`confirm.py` 소견)는 `OrderRejected`가 아닌 예외로 빠져나가고 `rejected` 감사 줄도 남지 않는다. 그래도 `sender` 호출 전이므로 fail-closed다.
- 감사 쓰기 실패(`OSError`)는 `AuditLog.record`가 삼키므로 주문을 막거나 바꾸지 않는다.

## 리뷰 소견

1. **[Medium] 취소(cancellation)된 전송은 감사 로그에 남지 않는다** — `src/kiwoom_client/mcp/orders/gate.py:292-297`. `except Exception`은 `asyncio.CancelledError`를 잡지 않는다. MCP 요청이 취소되거나 세션이 끊겨 `await sender()` 도중 태스크가 취소되면, 카운터·중복 기록·토큰 소진(`:287-291`)은 이미 반영됐고 주문은 Kiwoom에 도달했을 수도 있는데 `sent`/`failed` 줄이 없다. 실주문 추적에서 가장 중요한 사건이 빠지는 셈이다. `except BaseException`(또는 `CancelledError`를 따로 잡아 `failed`/`cancelled` 기록 후 재전파)으로 남기는 편이 맞다.
2. **[Low] 특수 Decimal 수량·단가가 `OrderRejected` 대신 예상 밖 예외로 빠진다** — `src/kiwoom_client/mcp/orders/gate.py:103-108`. 원시 TR 도구에 `ord_qty="Infinity"`를 넣으면 `int(Decimal("Infinity"))`가 `OverflowError`, `"sNaN"`은 `try` 밖의 `to_integral_value()`가 `InvalidOperation`을 던진다. 둘 다 `problems()`에서 전파되어 주문은 나가지 않지만(fail-closed), `rejected` 감사 줄이 없고 오류 메시지가 사용자 친화적이지 않다. `number.is_finite()` 검사를 더하고 비교·변환까지 `try` 안에 넣으면 해결된다.
3. **[Low] `quote` 콜러블의 예상 밖 예외도 감사 없이 전파된다** — `src/kiwoom_client/mcp/orders/gate.py:239`. `upper_limit_quote`는 `KiwoomAPIError`/`httpx.HTTPError`만 `None`으로 바꾼다(`src/kiwoom_client/mcp/orders/checks.py:140-143`). 그 밖의 예외(응답 파싱 오류 등)는 `send()`에서 그대로 빠져 `rejected` 줄이 남지 않는다. 역시 fail-closed다.
4. **[Low] `send_tr`에서 본문 생성 실패가 감사되지 않는다** — `src/kiwoom_client/mcp/orders/gate.py:339`. `body_of`(`split_arguments`)는 `params`가 객체가 아니면 `ValueError`를 던지고(`src/kiwoom_client/mcp/schema.py:89-91`), 이 예외는 `send` 밖에서 나므로 감사 기록이 없다. 고수준 도구는 같은 상황(`build_call` 실패)을 `audit_refused`로 남기므로(`src/kiwoom_client/mcp/orders/tools.py:143-147`) 경로 간 감사 일관성이 어긋난다.
5. **[Low] `duplicate_window=0`이면 `_recent`가 프로세스 수명 동안 계속 커진다** — `src/kiwoom_client/mcp/orders/gate.py:217-218`, `:291`. 창이 0이면 `duplicate_of_recent`가 정리 전에 반환하는데, `send`는 항상 `_recent`에 기록한다. 주문 수가 작아 실질 영향은 미미하다. 창이 0일 때 기록을 건너뛰면 된다.
6. **[Info] 원시 경로는 정규화 전 값을 그대로 전송한다** — `src/kiwoom_client/mcp/orders/gate.py:339-344`. 토큰과 중복 판정은 `normalize_params`(strip, 빈 값 제거, 문자열화)한 본문으로 하지만, 전송은 `clean` 원본으로 한다. 예를 들어 `" 10 "`과 `"10"`은 같은 토큰으로 통과하고 공백이 붙은 값이 나간다. 의미가 같은 값이라 안전 문제는 아니지만, "토큰이 묶은 것 = 전송되는 것"의 정확한 의미는 "정규화 후 동일"이다.
7. **[Info] 실패한 전송도 중복 창·일일 건수에 들어간다** — `src/kiwoom_client/mcp/orders/gate.py:289-291`. 네트워크 오류 직후 같은 주문을 재시도하면 창 안에서는 중복으로 거부된다. 타임아웃된 주문이 실제로는 접수됐을 수 있으므로 의도된 보수적 설계로 보인다(주석 `:290`).

## 관련 테스트

- `tests/test_mcp_order_limits.py` — `order_facts`(가격 없는 `trde_tp`, 0 이하 단가), 수량·금액 한도, 시장가 상한가 추정, 견적 실패 시 거부, 디스커버리 경로, 취소의 허용 목록, 일일 건수(거부는 세지 않음, 날짜 변경 시 초기화), 미리보기의 토큰 보류.
- `tests/test_mcp_order_dedupe.py` — 창 안 중복 거부, 정규화 동일 판정, 창 0, 거부된 주문은 기억하지 않음, 새 토큰으로도 재전송 불가, 미리보기는 전송으로 세지 않음.
- `tests/test_mcp_order_confirm.py` — 토큰 필수·전달 안 됨·`params` 안 토큰 처리, 파라미터 변경 거부, 디스커버리 `call_tool`, 신용주문, 느슨한 정책에서도 주어진 토큰은 검사.
- `tests/test_mcp_order_fields.py` — 미지의 필드 거부, 신용주문, 닫힌 스키마(`with_token_argument`).
- `tests/test_mcp_order_audit.py` — `preview`/`sent`/`rejected`/`failed` 줄, 고수준 도구의 `via`, 계좌번호 마스킹, 쓰기 실패 시에도 주문 진행.
- `tests/test_mcp_order_safety_regression.py` — 모든 차단 조건 × 모든 경로(직접·`call_tool`·`place_order`)에서 주문 엔드포인트 요청 0건, 그리고 양성 대조.
- 빈틈: `CancelledError` 중 감사(소견 1), `"Infinity"`/`"sNaN"` 수량(소견 2), `send_tr`의 `params` 비객체 감사(소견 4), 동시 요청에서 원자성 회귀 테스트(같은 토큰으로 `asyncio.gather` 두 번), `duplicate_window=0`에서 `_recent` 크기를 직접 다루는 테스트는 찾지 못했다.
