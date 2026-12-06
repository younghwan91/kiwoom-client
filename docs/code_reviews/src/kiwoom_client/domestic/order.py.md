# `src/kiwoom_client/domestic/order.py` — 코드 리뷰·데이터 흐름 명세

## 역할

키움 REST 리소스 `/api/dostk/ordr`(주문)의 TR 8개를 메서드 하나씩으로 감싼 얇은 래퍼다(`src/kiwoom_client/domestic/order.py:1-20`). 주식 매수·매도·정정·취소(kt10000~kt10003)와 금현물 매수·매도·정정·취소(kt50000~kt50003)다.

**이 모듈은 실제 주문을 낸다.** 클라이언트 기본값이 `is_mock=False`(실서버)이므로, 실키로 만든 `KiwoomAPI` 에서 이 메서드를 부르면 그대로 실주문이 나간다. 라이브러리 안에는 주문을 막는 장치가 없다. 실주문 가드(`KIWOOM_MCP_ALLOW_LIVE_ORDERS` opt-in, 미리보기·확인·중복 방지·한도)는 MCP 서버 경로에만 있고(`src/kiwoom_client/mcp/resources.py:75`, `src/kiwoom_client/mcp/order_preview.py:175`), 파이썬 직접 호출은 막지 않는다. 데모 클라이언트(`KiwoomAPI.demo()`)에서는 kt10000~kt10003 이 메모리 안 모의 체결이 되고, 금현물 주문은 거절된다(`src/kiwoom_client/demo/backend.py:68-72`, `:226-229`).

파사드에서는 `api.order` 로 접근한다(`src/kiwoom_client/_registry.py:110-115`). `order.pyi` 스텁은 요청 필드(`dmst_stex_tp`, `stk_cd`, `ord_qty`, `ord_uv`, `trde_tp`, `cond_uv` 등)를 키워드 전용 인자로 펼친다.

## 공개 인터페이스

| name | kind | signature | returns | raises |
|------|------|-----------|---------|--------|
| `Order` | 클래스 | `Order(client: ClientProtocol[ResponseT])`, `Generic[ResponseT]` | — | 없음 |
| `Order.RESOURCE_URL` | 클래스 속성 | `"/api/dostk/ordr"` | — | — |
| TR 메서드 8개(아래 표) | 메서드 | `(self, cont_yn: str = "N", next_key: str = "", **kwargs: Any) -> ResponseT` | sync: 응답 `dict`(주문번호 `ord_no` 등), async: awaitable | 클라이언트가 던지는 것: `KiwoomAPIError` 계열(주문 거절 포함), `httpx.HTTPStatusError`, `httpx` 전송 오류, `KiwoomAuthError`, `validate_params` 사용 시 `KiwoomParamError` |

| 메서드 | api_id | TR 이름(docstring) | 카탈로그 이름(다를 때만) | 줄 |
|--------|--------|--------------------|--------------------------|----|
| `buy_order` | kt10000 | 주식매수주문 | 주식 매수주문 | `:22-26` |
| `sell_order` | kt10001 | 주식매도주문 | 주식 매도주문 | `:28-32` |
| `modify_order` | kt10002 | 주식정정주문 | 주식 정정주문 | `:34-38` |
| `cancel_order` | kt10003 | 주식취소주문 | 주식 취소주문 | `:40-44` |
| `gold_spot_buy_order` | kt50000 | 금현물 매수주문 | | `:46-50` |
| `gold_spot_sell_order` | kt50001 | 금현물 매도주문 | | `:52-56` |
| `gold_spot_modify_order` | kt50002 | 금현물 정정주문 | | `:58-62` |
| `gold_spot_cancel_order` | kt50003 | 금현물 취소주문 | | `:64-68` |

## 데이터 흐름

입력: `cont_yn`/`next_key`(주문 TR 에서는 의미가 없지만 공통 시그니처라 있다), 나머지 키워드 인자 = 주문 본문(예: `dmst_stex_tp="KRX", stk_cd="005930", ord_qty="1", ord_uv="70000", trde_tp="0"`).

1. `api.order` 첫 접근 시 `ModuleRegistry` 가 `Order(self._client)` 를 만들어 캐시한다(`src/kiwoom_client/_registry.py:110-115`).
2. 메서드가 `self._client.request(self.RESOURCE_URL, "<api_id>", kwargs, cont_yn, next_key)` 를 돌려준다(예: `src/kiwoom_client/domestic/order.py:26`). 수량·가격·호가단위·매매구분 검사를 하지 않는다.
3. (선택) `validate_params` 가 켜졌으면 `ValidatingClient.request`(`src/kiwoom_client/spec/validation.py:115-129`)가 카탈로그 기준(필수 필드·길이 등)으로 검사한다. `"error"` 모드면 문제가 있을 때 **아무것도 보내지 않고** `KiwoomParamError` 를 던진다.
4. `BaseClient.request`(`src/kiwoom_client/base.py:327-431`): 헤더 구성, TR별 속도 제한, `POST /api/dostk/ordr`, 응답 헤더 접기, `return_code` 검사. 재시도 규칙(HTTP 429·`return_code 5` 백오프, HTTP 401·`return_code 3` 토큰 재발급 후 1회)은 조회 TR 과 같다.
5. 출력: sync 는 `dict`(성공 시 `ord_no` 등), async 는 코루틴.

부수효과: 실서버에서는 실제 주문 접수. 모의투자 서버(`is_mock=True`)에서는 모의 주문, 데모에서는 메모리 장부 변경(`src/kiwoom_client/demo/paper.py:177-301`).

## 의존 관계

- import(패키지): `kiwoom_client.base` 의 `ClientProtocol`, `ResponseT`.
- 이 모듈을 import 하는 곳(Grep): `src/kiwoom_client/domestic/__init__.py:11`, `src/kiwoom_client/_registry.py:22`. MCP 주문 도구는 레지스트리 경유로 쓰며 그 앞에 가드를 둔다. 레포의 `.claude/hooks/live_order_guard.py` 는 에이전트 Bash 명령에서 이 메서드 이름(`api.order.*`)을 찾아 실키와 함께 쓰는 명령을 막는다(`tests/test_live_order_guard_hook.py`).

## 함수·클래스별 상세

### `Order` (`:10-20`)

`RESOURCE_URL = "/api/dostk/ordr"` (`:17`). `__init__` 은 `self._client = client` 만 한다(`:19-20`).

### TR 메서드 8개 (`:22-68`)

모두 `self._client.request(...)` 한 줄이다. api_id·TR 은 위 표.

경계 사례:

- 첫 위치 인자가 `cont_yn` 이다. `api.order.buy_order("005930")` 처럼 위치 인자로 종목을 넘기면 본문이 비어 나가고 서버가 거절한다(주문이 잘못 나가지는 않는다).
- 문자열 대신 정수(`ord_qty=10`)를 넘기면 JSON 숫자로 나간다. 키움 명세는 문자열 필드다. 받아들여지는지는 서버 몫이다.

## 동시성·오류 처리

- 상태·락이 없다. 같은 주문을 두 번 부르면 두 번 나간다. 중복 방지는 MCP 경로(`order_dedupe`)에만 있다.
- 재시도 위험: `BaseClient.request` 는 HTTP 429 와 `return_code 5`(요청 수 초과)에서 같은 본문을 다시 보낸다. 이 두 응답은 서버가 요청을 처리하지 않았다는 뜻이라 일반적으로 이중 주문이 되지 않는다. 그러나 전송 중 타임아웃(`httpx.ReadTimeout`)은 재시도하지 않고 그대로 올라오므로, 주문이 접수됐는지 모르는 상태가 호출자에게 남는다. 호출자는 미체결·체결 조회(`api.account.unfilled_orders` 등)로 확인해야 한다.
- 예외를 잡거나 바꾸지 않는다.

## 리뷰 소견

1. [Info] `src/kiwoom_client/domestic/order.py:22-68` — 라이브러리 수준의 실주문 가드가 없다. 레포의 방침(CLAUDE.md "실계좌 위험")대로 가드는 MCP 경로와 에이전트 훅에 있고, 파이썬 API 는 사용자가 명시적으로 부르는 것을 그대로 보낸다. 이 파일만 보면 위험이 드러나지 않으므로, 클래스 docstring 에 "실서버에서는 실주문" 경고를 한 줄 두면 독자에게 도움이 된다(동작 변경 없이).
2. [Info] `src/kiwoom_client/domestic/order.py:25`, `:31`, `:37`, `:43` — docstring 이름이 카탈로그와 띄어쓰기만 다르다("주식매수주문" ↔ "주식 매수주문").
3. [Info] `cont_yn`/`next_key` 는 주문 TR 에 쓰이지 않는다. 공통 시그니처를 유지하기 위한 것이며 해는 없다.
4. [Low] 에이전트 훅 `.claude/hooks/live_order_guard.py:25-29` 은 이 파일의 메서드 이름 패턴 `(gold_spot_|margin_)?(buy|sell|modify|cancel)_order`, api_id `kt1000[0-9]`, URL `/api/dostk/(crd)?ordr` 로 주문 명령을 알아본다. 금현물 api_id(`kt5000x`)는 패턴에 없어서 메서드 이름이나 URL 이 명령에 드러나지 않으면(예: URL 을 변수로 두고 `request(url, "kt50000", ...)`) 잡히지 않는다. 또 이 파일에서 메서드 이름을 바꾸거나 다른 이름 규칙의 주문 메서드를 더하면 훅이 조용히 약해진다. 이름과 훅을 묶는 테스트(예: `spec.endpoint_index()` 에서 `/api/dostk/ordr`·`/api/dostk/crdordr` 메서드를 모두 뽑아 훅 정규식에 걸리는지 확인)가 있으면 어긋남을 막을 수 있다.

그 밖에 특이 사항 없음.

## 관련 테스트

- `tests/test_modules.py` 의 `TestOrderModule`: `buy_order`, `gold_spot_buy_order` 가 `/api/dostk/ordr` 로 나가는지(목).
- `tests/test_demo_paper.py`, `tests/test_demo_entry.py`: 데모에서 매수·매도·정정·취소의 모의 체결과 거절.
- `tests/test_live_order_guard_hook.py`: 에이전트 훅이 `api.order.*` 실행 명령을 막는지.
- `tests/test_mcp_live_order_regression.py`, `tests/test_mcp_order_*.py`, `tests/test_mcp_guard.py`: MCP 주문 가드(이 모듈 위에 얹힌 층).
- `tests/test_stubs.py`, `tests/test_reference_docs.py`, `tests/test_spec_catalog.py`: 스텁·문서·카탈로그 일관성.
- 빈틈: 금현물 정정·취소(kt50002, kt50003)는 직접 호출 테스트가 없다. 한 줄 위임이라 카탈로그 일괄 검사로 충분하다.
