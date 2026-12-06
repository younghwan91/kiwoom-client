# `src/kiwoom_client/domestic/credit_order.py` — 코드 리뷰·데이터 흐름 명세

## 역할

키움 REST 리소스 `/api/dostk/crdordr`(신용주문)의 TR 4개(kt10006~kt10009)를 메서드 하나씩으로 감싼 얇은 래퍼다(`src/kiwoom_client/domestic/credit_order.py:1-20`). 신용 매수·매도·정정·취소다.

**이 모듈은 실제 신용주문을 낸다.** 기본 `is_mock=False` 클라이언트에 실키를 넣고 부르면 그대로 실주문(신용 융자·대주 포함)이 나간다. 라이브러리에는 막는 장치가 없고, 가드는 MCP 경로(`KIWOOM_MCP_ALLOW_LIVE_ORDERS` opt-in)와 레포의 에이전트 훅(`.claude/hooks/live_order_guard.py`)에만 있다. 데모 클라이언트에서는 네 TR 모두 "데모 모드는 … 주문을 지원하지 않습니다 — 아무것도 전송하지 않았습니다" 로 거절된다(`src/kiwoom_client/demo/backend.py:68-72`, `:226-229`).

파사드에서는 `api.credit_order` 로 접근한다(`src/kiwoom_client/_registry.py:117-122`). `credit_order.pyi` 스텁은 요청 필드(`dmst_stex_tp`, `stk_cd`, `ord_qty`, `ord_uv`, `trde_tp`, `crd_deal_tp`, `crd_loan_dt` 등)를 키워드 전용 인자로 펼친다.

## 공개 인터페이스

| name | kind | signature | returns | raises |
|------|------|-----------|---------|--------|
| `CreditOrder` | 클래스 | `CreditOrder(client: ClientProtocol[ResponseT])`, `Generic[ResponseT]` | — | 없음 |
| `CreditOrder.RESOURCE_URL` | 클래스 속성 | `"/api/dostk/crdordr"` | — | — |
| TR 메서드 4개(아래 표) | 메서드 | `(self, cont_yn: str = "N", next_key: str = "", **kwargs: Any) -> ResponseT` | sync: 응답 `dict`, async: awaitable | 클라이언트가 던지는 것: `KiwoomAPIError` 계열, `httpx.HTTPStatusError`, `httpx` 전송 오류, `KiwoomAuthError`, `validate_params` 사용 시 `KiwoomParamError` |

| 메서드 | api_id | TR 이름(docstring) | 카탈로그 이름(다를 때만) | 줄 |
|--------|--------|--------------------|--------------------------|----|
| `margin_buy_order` | kt10006 | 신용매수주문 | 신용 매수주문 | `:22-26` |
| `margin_sell_order` | kt10007 | 신용매도주문 | 신용 매도주문 | `:28-32` |
| `margin_modify_order` | kt10008 | 신용정정주문 | 신용 정정주문 | `:34-38` |
| `margin_cancel_order` | kt10009 | 신용취소주문 | 신용 취소주문 | `:40-44` |

## 데이터 흐름

입력: `cont_yn`/`next_key`(주문에는 의미 없음), 나머지 키워드 인자 = 주문 본문.

1. `api.credit_order` 첫 접근 시 `ModuleRegistry` 가 `CreditOrder(self._client)` 를 만들어 캐시한다(`src/kiwoom_client/_registry.py:117-122`).
2. 메서드가 `self._client.request(self.RESOURCE_URL, "<api_id>", kwargs, cont_yn, next_key)` 를 돌려준다(예: `src/kiwoom_client/domestic/credit_order.py:26`). 검사·변환 없음.
3. (선택) `ValidatingClient.request`(`src/kiwoom_client/spec/validation.py:115-129`)가 카탈로그로 검사. `"error"` 모드면 문제 시 보내지 않는다.
4. `BaseClient.request`(`src/kiwoom_client/base.py:327-431`): 헤더 구성(`:210-228`), TR별 속도 제한, `POST /api/dostk/crdordr`(`:364`), 429·`return_code 5` 백오프 재시도, 401·`return_code 3` 토큰 재발급 1회, 응답 헤더 접기(`:399-402`), `return_code` 검사(`:426`).
5. 출력: sync 는 `dict`, async 는 코루틴(`src/kiwoom_client/base.py:525-616`).

부수효과: 실서버에서는 실제 신용주문 접수. 상태는 `self._client` 참조 하나뿐이다.

## 의존 관계

- import(패키지): `kiwoom_client.base` 의 `ClientProtocol`, `ResponseT`.
- 이 모듈을 import 하는 곳(Grep): `src/kiwoom_client/domestic/__init__.py:6`, `src/kiwoom_client/_registry.py:17`. MCP 주문 도구는 레지스트리 경유로 쓰고 그 앞에 가드를 둔다.

## 함수·클래스별 상세

### `CreditOrder` (`:10-20`)

`RESOURCE_URL = "/api/dostk/crdordr"` (`:17`). `__init__` 은 `self._client = client` 만 한다(`:19-20`).

### TR 메서드 4개 (`:22-44`)

모두 `self._client.request(...)` 한 줄이다. api_id·TR 은 위 표. 첫 위치 인자가 `cont_yn` 이라 본문 필드는 키워드로만 넘긴다.

## 동시성·오류 처리

상태·락이 없다. 중복 호출은 중복 주문이다(중복 방지는 MCP 경로에만 있다). 전송 타임아웃은 재시도되지 않고 올라오므로, 주문 접수 여부는 호출자가 조회로 확인해야 한다. 예외를 잡거나 바꾸지 않는다.

## 리뷰 소견

1. [Info] `src/kiwoom_client/domestic/credit_order.py:10-15` — 라이브러리 수준 실주문 가드가 없다(레포 방침). 클래스 docstring 에 "실서버에서는 실제 신용주문" 경고를 두면 이 파일만 읽는 독자에게 위험이 드러난다.
2. [Info] `src/kiwoom_client/domestic/credit_order.py:25`, `:31`, `:37`, `:43` — docstring 이름이 카탈로그와 띄어쓰기만 다르다.
3. [Info] 에이전트 훅의 주문 정규식(`.claude/hooks/live_order_guard.py:25-29`)은 `margin_(buy|sell|modify|cancel)_order`, `kt1000[0-9]`, `/api/dostk/crdordr` 로 이 파일을 알아본다. 메서드 이름을 바꾸면 훅과 어긋나므로 이름을 바꿀 때 훅도 함께 확인해야 한다(`order.py.md` 소견 4 참고).

그 밖에 특이 사항 없음.

## 관련 테스트

- `tests/test_modules.py` 의 `TestCreditOrderModule.test_margin_buy_order`: `/api/dostk/crdordr` 로 나가는지(목).
- `tests/test_demo_paper.py::test_refusals_change_nothing`: 데모에서 `margin_buy_order` 가 거절되고 상태가 그대로인지.
- `tests/test_live_order_guard_hook.py`: 훅이 `/api/dostk/crdordr` 명령을 막는지.
- `tests/test_spec_catalog.py`, `tests/test_stubs.py`: api_id·URL·스텁 일관성.
- 빈틈: 매도·정정·취소(kt10007~kt10009)의 직접 호출 테스트는 없다. 한 줄 위임이라 카탈로그 일괄 검사로 충분하다.
