# `src/kiwoom_client/mcp/orders/confirm.py` — 코드 리뷰·데이터 흐름 명세

## 역할

`order_preview`가 발급하고 주문 도구가 받는 1회용 확인 토큰(`confirm_token`)을 만들고 검증한다. 토큰은 다음 조건을 모두 만족할 때만 유효하다(모듈 docstring `src/kiwoom_client/mcp/orders/confirm.py:1-15`).

- 이 서버 프로세스가 발급했다(프로세스별 랜덤 비밀키로 HMAC-SHA256을 계산하므로 모델이 지어낼 수 없고, 재시작하면 모든 토큰이 무효가 된다)
- 주문의 도구 이름과 정규화한 파라미터가 정확히 같다
- 만료되지 않았다(기본 120초)
- 아직 쓰지 않았다

토큰에는 만료 시각·nonce·MAC만 들어 있고 주문 내용은 없다.

## 공개 인터페이스

| name | kind | signature | returns | raises |
|---|---|---|---|---|
| `ConfirmError` | 예외 클래스 | `class ConfirmError(ValueError)` | — | — |
| `normalize_params` | 함수 | `(params: Mapping[str, Any]) -> dict[str, str]` | 값을 문자열화·strip하고 빈 값을 뺀 dict | — |
| `canonical` | 함수 | `(tool: str, params: Mapping[str, Any]) -> bytes` | `{"tool","params"}`의 정렬된 compact JSON(UTF-8) | `TypeError`(정규화 후에는 사실상 없음) |
| `ConfirmTokens` | 클래스 | `ConfirmTokens(*, ttl=DEFAULT_CONFIRM_TTL, secret=None, clock=time.time)` | — | `ValueError`(ttl ≤ 0) |
| `ConfirmTokens.ttl` | 속성 | `int` | — | — |
| `ConfirmTokens.issue` | 메서드 | `(tool, params) -> str` | `"{expires}.{nonce}.{mac}"` | — |
| `ConfirmTokens.check` | 메서드 | `(token, tool, params) -> str` | nonce(소진하지 않음) | `ConfirmError`, `ValueError`, `TypeError`(소견 1) |
| `ConfirmTokens.consume` | 메서드 | `(nonce: str, expires_at: float \| None = None) -> None` | — | — |
| `ConfirmTokens.redeem` | 메서드 | `(token, tool, params) -> None` | — | `check`와 같음 |

## 데이터 흐름

### 발급 (`issue`, `src/kiwoom_client/mcp/orders/confirm.py:71-74`)

1. `expires = int(clock()) + ttl`(정수 초).
2. `nonce = secrets.token_hex(8)`(16자 hex).
3. `mac = HMAC-SHA256(secret, f"{expires}.{nonce}." + canonical(tool, params)).hexdigest()`(`:67-69`).
4. `"{expires}.{nonce}.{mac}"`를 돌려준다.

호출 경로: `OrderGate.issue`(`src/kiwoom_client/mcp/orders/gate.py:160-165`)가 `(call.tool, call.body)`로 부른다. `call.body`가 이미 `normalize_params`를 거쳤고, `canonical`이 한 번 더 정규화한다(멱등).

### 검증 (`check`, `:76-111`)

1. 비었거나 문자열이 아니면 → `ConfirmError("confirm_token 이 없습니다 …")`(`:85-89`).
2. `strip()` 후 `.`로 나눠 세 부분이 아니거나 첫 부분이 `isdigit()`가 아니면 → `ConfirmError("형식이 올바르지 않습니다")`(`:90-94`).
3. `expires = int(parts[0])`(`:95`). `isdigit()`는 True인데 `int()`가 거부하는 문자(예: 위첨자 `"²"`)가 있으면 여기서 일반 `ValueError`가 난다.
4. MAC을 `hmac.compare_digest`로 상수 시간 비교한다. 불일치하면 → `ConfirmError("이 주문과 맞지 않습니다 …")`(`:96-101`). 파라미터 변경, 다른 주문의 토큰, 재시작 전 토큰, 만료 시각 변조가 모두 여기서 걸린다(만료 시각도 MAC 입력에 들어 있다).
5. `clock() > expires`이면 → `ConfirmError("만료됐습니다")`(`:102-105`). 경계값 `clock() == expires`는 유효하다.
6. `_prune()`으로 만료된 사용 기록을 정리한다(`:106`).
7. nonce가 `_used`에 있으면 → `ConfirmError("이미 쓴 confirm_token")`(`:107-110`).
8. nonce를 돌려준다. **소진하지 않는다**.

### 소진 (`consume`, `:113-115`)

`_used[nonce] = expires_at`(주어지지 않으면 `clock() + ttl`)로 기록한다. 게이트는 모든 검사를 통과한 뒤, 전송 직전에 동기적으로 부른다(`src/kiwoom_client/mcp/orders/gate.py:287-288`). 토큰의 실제 만료(`expires`)보다 기록이 같거나 늦게 지워지므로, 만료 전에 기록이 사라져 재사용되는 일은 없다.

### 상태

- `_secret`: 32바이트 랜덤 값(또는 주입값). 외부에 노출하지 않는다.
- `_used: dict[str, float]`: nonce → 기록 만료 시각. `check`할 때만 정리하므로 크기는 대략 "ttl 동안 소진된 토큰 수"로 제한된다.

## 의존 관계

- 가져오는 것: 표준 라이브러리(`hashlib`, `hmac`, `json`, `secrets`, `time`), `kiwoom_client.mcp.orders.policy.DEFAULT_CONFIRM_TTL`.
- 가져다 쓰는 곳(grep 확인):
  - `src/kiwoom_client/mcp/orders/gate.py:24` — `ConfirmTokens`, `canonical`, `normalize_params`
  - `src/kiwoom_client/mcp/order_preview.py:33` — `normalize_params`
  - `tests/test_mcp_order_confirm.py:13` — `ConfirmError`, `ConfirmTokens`

## 함수·클래스별 상세

### `ConfirmError` (`:30-31`)
`ValueError` 하위 클래스다. 게이트가 `except ValueError`로 잡아 거부 사유로 바꾼다(`gate.py:280-281`). 모든 메시지는 다음 할 일("order_preview 를 다시 부르세요")을 알려 준다.

### `normalize_params(params)` (`:34-42`)
- 값이 `None`이면 `""`, 아니면 `str(value).strip()`. 빈 문자열이면 키를 뺀다. 그래서 "선택 필드 생략"과 `""`가 같은 주문이 된다.
- 키는 `str(key)`.
- 경계: `10`과 `"10"`은 같지만 `10.0`(→`"10.0"`)과 `"10"`은 다르다. `True`는 `"True"`가 된다. 중첩 dict/list는 `str()` 표현이 된다(파이썬 repr 의존).

### `canonical(tool, params)` (`:45-47`)
`json.dumps({"tool", "params": normalize_params(params)}, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()`. 키 순서와 무관한 결정적 바이트열이다. 게이트의 중복 판정 키(`gate.py:222`, `:291`)로도 쓴다.

### `ConfirmTokens.__init__` (`:53-65`)
`ttl <= 0`이면 `ValueError`. `secret`과 `clock`을 주입할 수 있어 테스트가 "다른 프로세스"와 만료를 흉내 낸다.

### `ConfirmTokens._mac` (`:67-69`)
메시지 `f"{expires}.{nonce}.".encode() + canonical(...)`. 구분자 `.`가 있고 `expires`는 숫자만 오므로 경계 모호성이 없다. nonce에 `.`가 있으면 `check`의 `split`이 네 조각을 만들어 형식 오류로 끝난다.

### `issue` / `check` / `consume` / `redeem` (`:71-119`)
위 "데이터 흐름"을 참고한다. `redeem`은 `check` 뒤 바로 `consume`하는 편의 함수이고, 현재 소스에서는 쓰는 곳이 없다(테스트 전용).

### `_prune` (`:121-124`)
`exp < now`인 nonce를 지운다. `check`에서만 부른다.

## 동시성·오류 처리

- 상태 변경(`consume`, `_prune`)은 모두 동기이고 await이 없다. 단일 이벤트 루프에서 `check`→`consume` 사이에 다른 코루틴이 끼어들지 않는 것은 호출자(게이트)의 구조 덕분이다(`gate.py:277-288`, 그 사이에 await 없음). 스레드 안전은 보장하지 않는다.
- 비밀키는 프로세스 메모리에만 있다. 재시작하면 모든 토큰이 무효가 된다(의도된 동작).
- `check`가 던질 수 있는 것: `ConfirmError`(정상 경로), `ValueError`(`int()` 실패, `ValueError` 하위라 게이트가 처리), `TypeError`(비ASCII 문자열을 `compare_digest`에 넘길 때, 아래 소견 1).

## 리뷰 소견

1. **[Low] 비ASCII MAC 조각이 `TypeError`로 빠진다** — `src/kiwoom_client/mcp/orders/confirm.py:96`. `hmac.compare_digest`는 str 인자에 ASCII만 받고, 그 밖의 문자가 있으면 `TypeError`를 던진다. 형식 검사(`:91`)는 첫 조각만 보므로 `"123.abc.가나다"` 같은 토큰이 그대로 들어온다. 게이트는 `except ValueError`만 잡으므로(`src/kiwoom_client/mcp/orders/gate.py:280`) 이 `TypeError`는 `OrderRejected`가 아닌 예외로 전파되고 `rejected` 감사 줄도 남지 않는다. 주문은 나가지 않는다(fail-closed). `mac.isascii()` 검사나 `try/except TypeError → ConfirmError`로 정리할 수 있다.
2. **[Info] `isdigit()`와 `int()`의 불일치** — `src/kiwoom_client/mcp/orders/confirm.py:91-95`. `str.isdigit()`는 `"²"` 같은 문자도 True로 보지만 `int()`는 거부한다. 이때 나는 일반 `ValueError`는 게이트가 잡으므로 실해는 없다. 다만 메시지가 영문 파이썬 오류다. `isdecimal()`이나 `re.fullmatch(r"\d+", ..., re.ASCII)`가 더 정확하다.
3. **[Info] `redeem`은 소스에서 쓰이지 않는다** — `src/kiwoom_client/mcp/orders/confirm.py:117-119`. 게이트는 검사와 소진 사이에 다른 검사를 끼우려고 `check`/`consume`을 따로 부른다. 테스트용 API로 남아 있다.
4. **[Info] 토큰은 호출 경로(`via`)에 묶이지 않는다** — `canonical`은 `(tool, params)`만 묶는다. `place_order`의 미리보기 토큰을 같은 파라미터의 원시 `order_buy_order`에 쓸 수 있다(테스트 `test_preview_token_fits_the_raw_tool_too`가 의도로 고정). 두 경로 모두 같은 게이트를 지나므로 안전성은 같다.

## 관련 테스트

- `tests/test_mcp_order_confirm.py` — 왕복(`test_round_trip`), 토큰에 파라미터가 들어 있지 않음, 정규화(타입·공백·빈 필드), 변경 거부, 1회용, `check`만으로는 소진되지 않음, 만료, 만료 시각 변조 시 MAC 불일치, 다른 프로세스(비밀키) 거부, 누락·형식 오류. 서버 단위로는 토큰 필수, 비전달, `params` 안 토큰, 원시 도구 호환을 다룬다.
- `tests/test_mcp_order_dedupe.py` — `canonical`을 중복 키로 쓰는 정규화 동일 판정.
- 빈틈: 비ASCII 토큰(소견 1), `_prune`이 실제로 기록을 지우는지(장시간 메모리 상한) 직접 검사하는 테스트는 찾지 못했다.
