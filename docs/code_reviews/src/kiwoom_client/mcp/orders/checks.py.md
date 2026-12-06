# `src/kiwoom_client/mcp/orders/checks.py` — 코드 리뷰·데이터 흐름 명세

## 역할

`order_preview`가 서버 연결이 있을 때 실시간 데이터로 주문을 미리 점검하는 조회 전용 검사 모음이다(`src/kiwoom_client/mcp/orders/checks.py:1-19`). 주문 TR은 하나도 부르지 않는다.

- 상한가·하한가(ka10001 `upl_pric`/`lst_pric`, 시장가 추정용 `cur_prc`): 지정가가 밴드 밖이면 오류, 밴드 끝에서 `NEAR_LIMIT_PCT`(2%) 안이면 경고
- 매수 주문가능수량(kt00011): 계좌 적용 증거금률(`aplc_rt`)의 가능 수량을 넘으면 오류, 현금만으로 가능한 수량(`min_ord_alowq`)을 넘으면 경고(미수 발생 가능)
- 매도 가능수량(kt00018 `trde_able_qty`): 넘으면 오류

오류가 있으면 미리보기가 확인 토큰을 발급하지 않는다. 조회 실패나 응답 이상은 **경고**가 되며, "검사하지 못함"으로 보고할 뿐 "통과"로 보고하지 않는다. 또 이 모듈은 게이트가 시장가 주문의 금액 한도를 계산할 때 쓰는 상한가 조회 함수 `upper_limit_quote`를 제공한다.

## 공개 인터페이스

| name | kind | signature | returns | raises |
|---|---|---|---|---|
| `NEAR_LIMIT_PCT` | 상수 | `Decimal("2")` | — | — |
| `CheckResult` | dataclass | `CheckResult(errors: list[str] = [], warnings: list[str] = [], facts: dict[str, Any] = {})` | — | — |
| `upper_limit_quote` | 함수 | `(api: Any) -> Callable[[str], Awaitable[int \| None]]` | 종목코드 → 상한가(원) 또는 `None`을 돌려주는 비동기 함수 | 반환 함수는 `KiwoomAPIError`/`httpx.HTTPError`만 `None`으로 바꾸고 그 밖의 예외는 전파 |
| `market_checks` | async 함수 | `(api: Any, preview: dict[str, Any]) -> CheckResult` | 오류·경고·사실 | `KeyError`(`preview`에 `would_call`/`params`/`stk_cd`가 없을 때), `decimal.InvalidOperation`/`ValueError`(단가·수량 파싱), 조회 메서드의 예상 밖 예외 |

## 데이터 흐름

### `market_checks(api, preview)` (`src/kiwoom_client/mcp/orders/checks.py:149-175`)

입력: `build_preview`가 만든 미리보기 dict(`would_call`, `params`). 호출 위치: `src/kiwoom_client/mcp/order_preview.py:456-461`(서버 연결이 있을 때만, 즉 `api is not None`).

1. `tool = preview["would_call"]`. 신규(`order_buy_order`/`order_sell_order`)도 정정(`order_modify_order`)도 아니면 빈 결과를 돌려준다(`:153-154`). 취소와 원시 TR 미리보기의 신용·금현물 주문은 조회하지 않는다.
2. `qty = int(ord_qty or mdfy_qty or 0)`, `limit_price = int(Decimal(ord_uv or mdfy_uv))`(단가가 없으면 `None`, `:155-158`).
3. `_quote`로 ka10001을 조회한다(`:160`). 실패하면 경고를 붙이고 `None`.
4. 시세와 지정가가 모두 있으면 `_price_band`로 밴드를 검사한다(`:161-162`).
5. 정정이면 여기서 끝난다(`:163-164`). 정정은 수량 검사를 하지 않는다.
6. 매수: 기준 가격은 `limit_price`, 없으면 `upper_limit`, 그것도 없으면 `current_price`(`:166-168`)다. 시장가 매수는 상한가 기준으로 수량을 따지므로 보수적이다. 기준이 없으면 경고(`:171-172`), 있으면 `_buyable`(`:170`).
7. 매도: `_sellable(api, stk_cd, qty, params.get("dmst_stex_tp") or "KRX", out)`(`:173-174`).

출력: `CheckResult`. 호출자가 `errors`를 미리보기 `errors`에 넣고, `warnings`를 덧붙이고, `facts`를 `checks`로 노출한다(`order_preview.py:458-461`). 그 뒤 게이트 검사가 오류를 더하고, 오류가 하나라도 있으면 토큰을 발급하지 않는다(`order_preview.py:470-475`).

### `upper_limit_quote(api)` (`:136-146`)

`OrderGate(quote=upper_limit_quote(api))`로 주입된다(`src/kiwoom_client/mcp/server.py:139-142`). 게이트가 시장가 계열 신규·정정 주문의 금액 한도를 검사할 때 `quote(stk_cd)`를 부르고, 반환 함수는 ka10001의 `upl_pric`(정수, 0이면 `None`)을 돌려준다. `None`이면 게이트는 금액 한도가 있는 주문을 거부한다(`src/kiwoom_client/mcp/orders/gate.py:238-245`).

### 부수 효과

모두 조회 TR 호출이다(ka10001, kt00011, kt00018). 각 호출은 클라이언트의 TR별 rate limiter를 거친다. 상태는 없다.

## 의존 관계

- 가져오는 것: `httpx`, `kiwoom_client.base.KiwoomAPIError`, `kiwoom_client.mcp.intents.normalize.price`(`to_price`).
- 가져다 쓰는 곳(grep 확인):
  - `src/kiwoom_client/mcp/order_preview.py:32` — `market_checks`
  - `src/kiwoom_client/mcp/server.py:39` — `upper_limit_quote`
- 레이어 주의: 주문 안전 패키지가 `intents.normalize`에 의존한다. 이 import는 `intents` 패키지의 `__init__`을 실행하므로 모든 intent 모듈이 등록된다. 순환 import는 없지만 의존 방향이 안전 계층 → 편의 계층이다(소견 5).

## 함수·클래스별 상세

### `NEAR_LIMIT_PCT` (`:34`), `_NEW` (`:36`), `_MODIFY` (`:37`)
근접 경고 기준(2%)과 검사 대상 도구 이름이다. 원시 TR 이름 중 `order_*`의 일반 주식 주문만 다룬다.

### `CheckResult` (`:40-44`)
가변 dataclass이고 리스트·dict는 `default_factory`로 인스턴스마다 새로 만든다.

### `_int(value)` (`:47-49`)
`normalize.price`(부호 제거, 쉼표·`%` 허용)로 읽어 `int()`한다. 소수는 버린다. 숫자가 아니면 `None`.

### `_quote(api, stk_cd, out)` (`:52-64`)
- `api.stock_info.basic_stock_info(stk_cd=...)`. `KiwoomAPIError`/`httpx.HTTPError`면 경고를 남기고 `None`.
- `upper_limit`/`lower_limit`/`current_price`를 정수로 읽어 `None`이 아닌 값만 `facts`에 넣는다.

### `_price_band(price, quote, out)` (`:67-80`)
- 상한가나 하한가가 0 또는 `None`이면 경고 후 반환한다(`:69-71`).
- 밴드 밖이면 오류(`:72-75`).
- 밴드 안이면 `(upper - price) * 100 <= upper * 2`(상한가의 2% 안)와 `(price - lower) * 100 <= lower * 2`(하한가의 2% 안)를 각각 경고한다(`:76-80`). 비교는 `Decimal`로 한다.

### `_buyable(api, stk_cd, price, qty, out)` (`:83-111`)
- kt00011 `orderable_qty_by_margin(stk_cd, uv=str(price))`. 실패하면 경고.
- `rate = _int(aplc_rt)`. rate가 있으면 `profa_{rate}ord_alowq`를 가능 수량으로 쓰고, 없거나 0이면 `min_ord_alowq`(현금)로 대신한다(`:89-93`). 둘 다 없으면 경고.
- `facts`: `orderable_qty`, `orderable_qty_cash_only`, `orderable_cash`(`ord_alowa`).
- 판정(`:103-111`): `qty > allowed`면 오류. 아니고 `qty > cash_only`면 미수 경고. 아니고 `qty * 100 >= allowed * 90`(90% 이상)이면 근접 경고. `allowed == 0`이고 `qty == 0`이면 근접 경고가 나오지만, 미리보기가 수량 0을 이미 거부하므로 실제로는 생기지 않는다.

### `_sellable(api, stk_cd, qty, exchange, out)` (`:114-133`)
- kt00018 `evaluation_balance_detail(qry_tp="1", dmst_stex_tp=exchange)`. **첫 페이지만** 본다.
- 행의 `stk_cd`에서 앞의 `"A"`를 떼고 비교한다(`:121`).
- 보유 행이 없을 때(`:122-129`): 행이 있고 연속조회 표시(`cont-yn`/`cont_yn`)가 `Y`가 아니면 "보유하지 않음" **오류**. 행이 아예 없거나 다음 페이지가 있으면 **경고**다. 연속조회 헤더는 클라이언트가 응답 본문에 접어 넣는다(`src/kiwoom_client/base.py:395-399`).
- 보유 행이 있으면 `trde_able_qty` 합을 `sellable_qty`로 두고, 넘으면 오류.

### `upper_limit_quote(api)` (`:136-146`)
위 "데이터 흐름"을 참고한다. `_int(...) or None`이라 상한가 0은 `None`이 된다.

### `market_checks(api, preview)` (`:149-175`)
위 "데이터 흐름"을 참고한다.

## 동시성·오류 처리

- 조회는 순차적이다(시세 → 가능수량/잔고). 상태가 없어 동시 호출에 안전하다.
- 잡는 예외는 `KiwoomAPIError`와 `httpx.HTTPError`(타임아웃 포함)뿐이다. 응답이 dict가 아니어서 생기는 `AttributeError` 같은 다른 예외는 미리보기 호출을 실패시킨다(fail-closed: 토큰이 나가지 않는다).
- "검사 실패 = 경고" 원칙 덕분에 조회 장애가 주문을 막지는 않는다. 대신 미리보기 `warnings`에 "검사하지 못했습니다"가 남아 사용자가 판단할 수 있다. 최종 전송 단계의 게이트는 이 시장 검사를 **다시 하지 않는다**. 토큰이 파라미터에 묶여 있으므로 미리보기 시점의 검사 결과가 곧 전송 조건이다.

## 리뷰 소견

1. **[Low] 보유 종목이 하나도 없는 계좌의 매도는 오류가 아니라 경고가 된다** — `src/kiwoom_client/mcp/orders/checks.py:122-128`. `rows`가 비면 `if rows and ...`가 거짓이라 "잔고 첫 페이지에 없어 검사하지 못했다"는 경고로 끝나고, 미리보기는 토큰을 발급한다. 응답 형태가 바뀌었을 가능성에 대한 보수적 처리로 볼 수 있지만, 응답이 정상(`return_code` 0)이고 목록 키가 빈 리스트로 왔다면 "보유 없음"이 맞는 판정이다. 결국 Kiwoom이 주문을 거절하므로 실해는 작다.
2. **[Low] 매도 검사는 잔고 첫 페이지만 본다** — `src/kiwoom_client/mcp/orders/checks.py:116`. 보유 종목이 많아 대상 종목이 2페이지 이후에 있으면 경고만 남는다(오류도, 통과도 아님). 의도된 동작이고 메시지가 정확하다.
3. **[Info] SOR 매도의 잔고 조회** — `src/kiwoom_client/mcp/orders/checks.py:174`. 매도 주문의 `dmst_stex_tp`가 `"SOR"`이면 kt00018에도 `"SOR"`을 넘긴다. kt00018이 이 값을 받지 않으면 조회 실패 경고로 끝난다. 실서버 동작은 이 저장소에서 확인할 수 없다.
4. **[Info] 원시 TR 미리보기의 신용·금현물 주문은 시장 검사를 하지 않는다** — `src/kiwoom_client/mcp/orders/checks.py:153-154`. `_NEW`/`_MODIFY`에 일반 `order_*`만 있다. 이 경우 미리보기에 밴드·가능수량 경고가 없다. 게이트의 정책 한도는 그대로 적용된다.
5. **[Info] 안전 계층이 intent 계층에 의존한다** — `src/kiwoom_client/mcp/orders/checks.py:31`. `normalize.price` 하나를 쓰려고 `kiwoom_client.mcp.intents` 패키지 전체(모든 intent 모듈 등록)를 import한다. 동작에는 문제가 없지만, 숫자 파서를 공용 모듈(예: `kiwoom_client.parsing`)로 옮기면 의존 방향이 깔끔해진다.

## 관련 테스트

- `tests/test_mcp_order_checks.py` — 밴드(`test_inside_band_issues_a_token`, `test_outside_band_is_an_error_without_token`, `test_near_a_limit_is_a_warning`, `test_modify_is_checked_against_the_band`, `test_cancel_makes_no_lookup`), 매수 가능수량(`test_more_than_orderable_is_an_error`, `test_margin_beyond_cash_is_a_warning`, `test_market_buy_is_sized_at_the_upper_limit`, `test_unknown_rate_falls_back_to_cash_only`), 매도(`test_within_holdings`, `test_more_than_sellable_is_an_error`, `test_not_held_is_an_error`), 조회 실패(`test_failed_lookups_are_warnings_not_passes`), 연결 없음(`test_without_connection_no_lookup_happens`).
- `tests/test_mcp_order_limits.py` — `test_market_order_amount_is_bounded_at_the_upper_limit`, `test_market_order_without_a_quote_is_refused_when_amount_is_limited`가 `upper_limit_quote` 경로를 서버 단위로 다룬다.
- 빈틈: 잔고 연속조회(`cont-yn=Y`) 분기, 빈 잔고 분기(소견 1), 하한가 근접 경고, 수량 90% 근접 경고를 직접 고정하는 테스트는 찾지 못했다.
