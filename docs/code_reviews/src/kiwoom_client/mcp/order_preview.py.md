# `src/kiwoom_client/mcp/order_preview.py` — 코드 리뷰·데이터 흐름 명세

## 역할

`order_preview` MCP 도구다. 주식 주문(신규 매수/매도·정정·취소)이나 임의의 raw TR 주문 도구 호출을 **보내지 않고** 검증·정규화해 요약을 돌려준다: 호가단위 보정(매수 내림·매도 올림), 필드 채움, 예상 주문금액, 경고, 오류. 연결이 있으면 시세·주문가능수량 조회로 실데이터 검사를 더하고(`orders/checks.py`), 주문 도구가 등록된 서버에서 오류가 없으면 그 주문에만 쓸 수 있는 1회용 `confirm_token` 을 발급한다(`orders/gate.py` → `orders/confirm.py`). 주문 도구가 아니므로 실주문 가드와 관계없이 항상 등록된다(toolset `"order"`).

## 공개 인터페이스

| name | kind | signature | returns | raises |
|---|---|---|---|---|
| `TOOL_NAME` | 상수 | `"order_preview"` | — | — |
| `ACTIONS` | 상수 | `("new", "modify", "cancel")` | — | — |
| `MODIFY_TOOL` / `CANCEL_TOOL` | 상수 | `"order_modify_order"` / `"order_cancel_order"` | — | — |
| `MARKET` | 상수 | `"market"` | — | — |
| `INPUT_SCHEMA` | 상수 | `dict[str, Any]` | 도구 입력 스키마(필수 없음) | — |
| `DESCRIPTION` | 상수 | `str` | 도구 설명(한글) | — |
| `preview_order` | 함수 | `(arguments: dict, *, order_tools_enabled: bool) -> dict` | 신규 주문 미리보기 | `ValueError` |
| `preview_modify` | 함수 | `(arguments, *, order_tools_enabled) -> dict` | 정정 미리보기 | `ValueError` |
| `preview_cancel` | 함수 | `(arguments, *, order_tools_enabled) -> dict` | 취소 미리보기 | `ValueError` |
| `preview_tr` | 함수 | `(arguments, *, order_tools_enabled) -> dict` | raw TR 주문 미리보기 | `ValueError` |
| `preview_any` | 함수 | `(arguments, *, order_tools_enabled) -> dict` | 위 넷 중 하나로 분기 | `ValueError` |
| `resolve_stock` | async 함수 | `(api: Any, arguments: dict) -> dict` | `stk_cd` 가 채워진 인자 | `ValueError` |
| `build_preview` | async 함수 | `(api, arguments, *, order_tools_enabled: bool, gate: OrderGate \| None) -> dict` | 최종 미리보기(+토큰) | `ValueError`, 조회 예외 |
| `order_preview_tool` | 함수 | `(*, order_tools_enabled: bool, gate: OrderGate \| None = None) -> LocalTool` | 도구 정의 | — |

비공개: `_SIDES`, `_STOCK_CODE`, `_MARKET_TRADE_TYPE`, `_positive_int`, `_price`, `_snap`, `_first`, `_is_market`, `_stock_code`, `_exchange`, `_disabled_warning`, `_order_no`, `_guarded_tools`.

반환 dict 공통 키: `sent`(항상 `False`), `summary`, `would_call`, `params`, `price`, `estimated_amount`, `order_tools_enabled`, `warnings`, `build_preview` 이후 `errors`, 선택적으로 `checks`, `confirm_token`, `confirm_expires_in`.

## 데이터 흐름

`order_preview_tool` 의 핸들러(`src/kiwoom_client/mcp/order_preview.py:484-487`) → `build_preview` (`order_preview.py:447-478`):

1. `resolve_stock(api, arguments)` (`order_preview.py:425-444`): `stk_cd` 가 있거나 `stock` 이 6자리 코드 형식이면 그대로. 종목명이면 `api.stock_code(stock)`(ka10099, 캐시) — `api` 가 없으면 `ValueError`, `LookupError`(없음·모호)는 `ValueError` 로 바꾼다. **이 단계의 요청은 조회뿐이다.**
2. `preview_any` (`order_preview.py:411-422`): `tool` 이 있으면 `preview_tr`, 아니면 `action`(기본 `new`)에 따라 `preview_order`/`preview_modify`/`preview_cancel`. 모두 순수 함수(I/O 없음).
3. `result["errors"] = []`.
4. `api` 가 있으면 `market_checks(api, result)` (`order_preview.py:456-461`): 신규·정정에 대해 ka10001(상하한가·현재가), 매수는 kt00011(증거금율별 주문가능수량), 매도는 kt00018(매도가능수량)을 조회해 `errors`/`warnings`/`checks` 를 채운다(`src/kiwoom_client/mcp/orders/checks.py:149-175`). 취소와 신용·금현물 TR 은 건너뛴다. 모두 조회 TR 이다.
5. `gate` 가 있으면 (`order_preview.py:462-469`):
   - `gate.problems(OrderCall(would_call, params))` 를 `errors` 에 더한다 — 실제 전송 직전과 같은 검사(카탈로그 외 필드, 허용 종목, 수량·금액 한도, 일일 한도).
   - `gate.duplicate_of_recent(call)` 이면 "같은 주문을 N초 전에 보냈다" 경고.
6. 토큰 (`order_preview.py:470-475`): `errors` 가 있으면 토큰을 만들지 않고 경고를 붙인다. 없고 `order_tools_enabled` 이며 `gate` 가 있으면 `gate.issue(call)` → `confirm_token`, `confirm_expires_in`.
7. `gate.audit_preview(result)` (`order_preview.py:476-477`) — 감사 로그에 `preview` 이벤트(토큰 값은 기록하지 않음).
8. 반환 → 서버가 `json.dumps` 전에 계좌번호 마스킹(`src/kiwoom_client/mcp/server.py:240-241`).

### 주문 경로에서의 위치

`order_preview` 는 주문을 보내지 않지만, 확인 토큰의 유일한 발급처이므로 주문 경로의 1단계다. 토큰은 `would_call` 도구 이름과 정규화된 `params` 에 묶인다. 이후 주문 도구(`order_buy_order` 등 raw TR 또는 `place_order` 등)는 `OrderGate.send` 에서 `problems` → 중복 → 토큰 검증 순으로 다시 검사한다. 미리보기의 검사 결과를 신뢰하지 않고 전송 직전에 같은 검사를 반복하는 구조다.

### `preview_order` 세부 (`order_preview.py:179-260`)

1. `side` 가 buy/sell 이 아니면 `ValueError`.
2. `_stock_code`: `stk_cd` 또는 `stock` 을 대문자로, 없으면 `ValueError`, 6자리 영숫자가 아니면 경고만.
3. `qty = _positive_int(ord_qty|qty)` — 쉼표 허용, 0·음수·소수면 `ValueError`.
4. 가격: `ord_uv|price`. `"market"` 이면 가격을 버리고 기본 `trde_tp="3"`. `market` 인데 `trde_tp` 가 가격 없는 유형이 아니면 `ValueError`. 알 수 없는 `trde_tp` 는 경고.
5. `_exchange`: `dmst_stex_tp|exchange`, 기본 KRX, KRX/NXT/SOR 외는 경고.
6. 가격 없는 유형(`NO_PRICE_TRADE_TYPES`)에 가격이 오면 비우고 경고. 가격이 있으면 `_price` → `_snap(side)` 로 호가단위 보정, 바뀌면 경고. 지정가 유형(`LIMIT_PRICE_TRADE_TYPES`)인데 가격이 없으면 `ValueError`.
7. `params = {dmst_stex_tp, stk_cd, ord_qty, ord_uv, trde_tp}`, 예상금액 = 단가×수량(시장가류는 `None`), `summary` 문자열.

### `preview_modify` (`order_preview.py:270-320`)
`order_no` 필수. 수량 필수(`mdfy_qty|qty|ord_qty`). 가격 필수이며 시장가 정정 불가. `side` 가 있으면 안전한 방향으로 보정, 없으면 호가단위가 아닌 가격은 `ValueError`(어느 쪽이 안전한지 모르므로). `params = {dmst_stex_tp, orig_ord_no, stk_cd, mdfy_qty, mdfy_uv}`.

### `preview_cancel` (`order_preview.py:323-352`)
`order_no` 필수. 수량이 없거나 `"all"`/`"0"` 이면 `cncl_qty="0"`(잔량 전부). `params = {dmst_stex_tp, orig_ord_no, stk_cd, cncl_qty}`.

### `preview_tr` (`order_preview.py:361-408`)
`tool` 이 가드 대상 TR 도구(`_guarded_tools`, order·credit_order 전부)여야 한다. `params` 는 `normalize_params` 로 정규화만 하고 재작성하지 않는다. 카탈로그의 필수 필드가 없으면 `ValueError`. 가격 없는 `trde_tp` 에 단가가 있으면 금액을 계산하지 않고 경고(전송 시 금액 한도는 상한가로 검사됨을 안내).

## 의존 관계

- import: `mcp.types`, `kiwoom_client.spec`, `kiwoom_client.tick_size`(`round_to_tick`, `tick_size`), `.codes`, `.local_tools.LocalTool`, `.orders.checks.market_checks`, `.orders.confirm.normalize_params`, `.orders.gate`(`OrderCall`, `OrderGate`), `.tools.discover_rest_tools`.
- 이 모듈을 import 하는 곳: `src/kiwoom_client/mcp/server.py:38`(`order_preview_tool`), `src/kiwoom_client/mcp/orders/tools.py:19`(`EXCHANGES`, `preview_any`, `resolve_stock` — 고수준 주문 도구가 같은 정규화를 재사용).

## 함수·클래스별 상세

- `_positive_int` (`order_preview.py:114-121`): `Decimal(str(value).strip().replace(",", ""))`, 양의 정수만.
- `_price` (`order_preview.py:124-131`): 양수 `Decimal`.
- `_snap` (`order_preview.py:134-140`): `round_to_tick` 은 항상 내림이므로 매도는 내림값이 원가와 다르면 한 틱 올린다. 밴드 경계를 넘는 올림은 `tick_size(down)` 기준으로 계산하며 결과가 다음 밴드의 유효 호가가 되는지는 테스트(`test_sell_round_up_crosses_band_edge_to_a_valid_tick`)가 확인한다.
- `_first` (`order_preview.py:143-148`): `None`/`""` 가 아닌 첫 값. `0` 은 값으로 취급한다.
- `_is_market` (`order_preview.py:151-152`): 문자열 `"market"`(대소문자·공백 무시).
- `_stock_code` / `_exchange` (`order_preview.py:155-168`): 형식 문제는 경고로.
- `_disabled_warning` (`order_preview.py:171-176`): 주문 도구가 없을 때 이유(읽기 전용 또는 opt-in 없음)를 경고로.
- `_order_no` (`order_preview.py:263-267`): `order_no|orig_ord_no` 필수.
- `_guarded_tools` (`order_preview.py:355-358`): `lru_cache(1)` — 모든 가드 대상 TR 도구(서버의 실제 등록 여부와 무관).
- `order_preview_tool` (`order_preview.py:481-502`): `read_only_hint=True`, `idempotent_hint=False`(토큰을 매번 새로 발급), `open_world_hint=True`, toolset `"order"`.

## 동시성·오류 처리

- 순수 함수의 오류는 모두 `ValueError` 로, 서버가 `is_error` 결과로 돌린다.
- `build_preview` 는 `gate` 의 토큰 저장소·중복 창을 읽고 쓴다. 토큰 발급은 동기 호출이라 경합 문제는 없다.
- `market_checks` 의 조회 실패는 그쪽에서 경고로 바뀐다("검사 안 됨", 통과로 취급하지 않음).

## 리뷰 소견

1. [Low] `src/kiwoom_client/mcp/order_preview.py:7`, `src/kiwoom_client/mcp/order_preview.py:105` — 모듈 docstring 의 "The only request it may make is a stock lookup (ka10099)" 와 에이전트에게 보이는 `DESCRIPTION` 의 "종목명이면 종목 조회만" 이 현재 동작과 다르다. 연결이 있으면 `market_checks` 가 ka10001·kt00011·kt00018 을 조회하고(`order_preview.py:456-457`), 게이트는 시장가 금액 한도 검사에서 ka10001 을 더 부를 수 있다. 모두 조회 TR 이라 안전성 문제는 아니지만 설명이 실제보다 좁다.
2. [Low] `src/kiwoom_client/mcp/order_preview.py:239-245` — 신규 주문 `params` 가 `dmst_stex_tp, stk_cd, ord_qty, ord_uv, trde_tp` 로 고정돼 `cond_uv`(조건단가)를 실을 방법이 없다. 그런데 `trde_tp="28"`(스톱지정가, `src/kiwoom_client/codes.py:106-107` 에 "`cond_uv` 에 조건단가" 로 문서화)은 `LIMIT_PRICE_TRADE_TYPES` 에 있어 경고 없이 받아들여진다. kt10000 카탈로그에는 `cond_uv` 요청 필드가 있다. 이 미리보기를 그대로 쓰는 `place_order` 경로에서는 조건단가 없는 스톱지정가가 나간다. 키움이 거부할지 어떻게 처리할지는 이 코드만으로 확인할 수 없으므로, `trde_tp="28"` 은 `action=new` 에서 거부하거나 raw `tool` 모드로 안내하는 편이 안전하다.
3. [Low] `src/kiwoom_client/mcp/order_preview.py:116-119`, `src/kiwoom_client/mcp/order_preview.py:126-129` — `"NaN"` 은 `Decimal` 파싱을 통과하고, 이어지는 `<=` 비교에서 `decimal.InvalidOperation` 이 난다. 이 예외는 `try` 밖이고 `ValueError` 하위가 아니라서 서버의 `is_error` 변환(`src/kiwoom_client/mcp/server.py:234`)을 거치지 않고 JSON-RPC 오류가 된다. `"Infinity"` 는 `_positive_int` 에서 `int()` 의 `OverflowError` 로 끝난다. 주문이 나가지는 않으므로 안전성 영향은 없다.
4. [Info] `src/kiwoom_client/mcp/order_preview.py:222-228` — 1원 미만 단가(예: `0.5`) 매수는 `_snap` 이 0 으로 내리고 `tick_size(0)` 이 영어 메시지 `"price must be positive"` 의 `ValueError` 를 낸다. 거부는 맞지만 메시지가 다른 한글 오류와 어울리지 않는다. 정정에서 `side` 가 없을 때도 같다(`order_preview.py:294-296`).
5. [Info] `src/kiwoom_client/mcp/order_preview.py:494-499` — `read_only_hint=True` 이지만 핸들러는 감사 로그 파일에 쓰고(`order_preview.py:477`) 토큰 저장소 상태를 바꾼다. 외부(키움) 상태를 바꾸지 않는다는 의미에서는 맞는 힌트다.

## 관련 테스트

- `tests/test_mcp_order_preview.py` — 지정가 매수 통과, 매수 내림·매도 올림, 밴드 경계 올림, 시장가 가격 제거, 지정가 가격 누락 거부, 수량·side 오류, 경고, 주문 도구 미등록 안내, opt-in 없이도 등록, 네트워크 없음, 잘못된 입력의 도구 오류화, toolset 준수.
- `tests/test_mcp_order_confirm.py` — 토큰 발급·바인딩, 정정·취소 미리보기, raw TR 모드.
- `tests/test_mcp_order_checks.py`, `tests/test_mcp_order_limits.py`, `tests/test_mcp_order_dedupe.py`, `tests/test_mcp_order_fields.py`, `tests/test_mcp_order_audit.py` — 미리보기의 검사·한도·중복 경고·필드·감사.
- `tests/test_mcp_read_only.py` `test_preview_names_read_only_as_a_reason`, `tests/test_mcp_live_order_regression.py` `test_order_preview_says_orders_are_off`.
- 공백: `trde_tp="28"`(소견 2), `NaN`/`Infinity` 입력(소견 3), 1원 미만 단가(소견 4)를 다루는 테스트가 없다.
