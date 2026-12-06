# `src/kiwoom_client/domestic/account.py` — 코드 리뷰·데이터 흐름 명세

## 역할

키움 REST 리소스 `/api/dostk/acnt`(계좌)의 TR 33개를 메서드 하나씩으로 감싼 얇은 래퍼다(`src/kiwoom_client/domestic/account.py:1-20`). 실현손익, 미체결·체결, 예수금·추정자산·평가잔고, 주문가능금액·수량, 증거금, 거래내역, 계좌번호, 금현물 잔고·체결 조회를 다룬다. 모든 메서드는 조회 TR 이며 주문을 내지 않는다. 다만 응답에 실계좌의 계좌번호·잔고가 들어 있으므로, 실키로 부르면 실계좌 정보가 돌아온다(기본 `is_mock=False`).

파사드에서는 `api.account` 로 접근한다(`src/kiwoom_client/_registry.py:82-87`). 같은 디렉터리의 `account.pyi` 는 `scripts/build_stubs.py` 가 카탈로그로 만든 스텁으로, 각 메서드의 요청 필드를 키워드 전용 인자(`ord_dt: str = ...` 등)로 펼치고 필수 여부를 docstring 에 적는다. 런타임 동작은 이 `.py` 의 `**kwargs` 가 결정한다.

## 공개 인터페이스

| name | kind | signature | returns | raises |
|------|------|-----------|---------|--------|
| `Account` | 클래스 | `Account(client: ClientProtocol[ResponseT])`, `Generic[ResponseT]` | — | 없음 |
| `Account.RESOURCE_URL` | 클래스 속성 | `"/api/dostk/acnt"` | — | — |
| TR 메서드 33개(아래 표) | 메서드 | `(self, cont_yn: str = "N", next_key: str = "", **kwargs: Any) -> ResponseT` | sync: 응답 `dict`(`cont-yn`/`next-key` 포함), async: 그 dict 를 내는 awaitable | 클라이언트가 던지는 것: `KiwoomAPIError` 계열(`return_code != 0`), `httpx.HTTPStatusError`(재시도 후에도 429/401 등), `httpx` 전송 오류, `KiwoomAuthError`(토큰 발급 실패), `validate_params` 사용 시 `KiwoomParamError` |

메서드 표(줄은 `def` ~ `request` 호출):

| 메서드 | api_id | TR 이름(docstring) | 카탈로그 이름(다를 때만) | 줄 |
|--------|--------|--------------------|--------------------------|----|
| `realized_profit_by_date` | ka10072 | 일자별종목별실현손익요청_일자 | | `:22-26` |
| `realized_profit_by_period` | ka10073 | 일자별종목별실현손익요청_기간 | | `:28-32` |
| `daily_realized_profit` | ka10074 | 일별실현손익요청 | 일자별실현손익요청 | `:34-38` |
| `unfilled_orders` | ka10075 | 미체결요청 | | `:40-44` |
| `filled_orders` | ka10076 | 체결요청 | | `:46-50` |
| `today_realized_profit_detail` | ka10077 | 당일실현손익상세요청 | | `:52-56` |
| `account_return_rate` | ka10085 | 계좌수익률요청 | | `:58-62` |
| `unfilled_split_order_detail` | ka10088 | 미체결 분할주문 상세 | | `:64-68` |
| `today_trading_journal` | ka10170 | 당일매매일지요청 | | `:70-74` |
| `deposit_detail` | kt00001 | 예수금상세현황요청 | | `:76-80` |
| `daily_estimated_deposit` | kt00002 | 일별추정예탁자산현황요청 | | `:82-86` |
| `estimated_asset` | kt00003 | 추정자산조회요청 | | `:88-92` |
| `account_evaluation` | kt00004 | 계좌평가현황요청 | | `:94-98` |
| `filled_position` | kt00005 | 체결잔고요청 | | `:100-104` |
| `order_execution_detail` | kt00007 | 계좌별주문체결내역상세요청 | | `:106-110` |
| `next_day_settlement` | kt00008 | 계좌별익일결제예정내역요청 | | `:112-116` |
| `order_execution_status` | kt00009 | 계좌별주문체결현황요청 | | `:118-122` |
| `withdrawable_amount` | kt00010 | 주문인출가능금액요청 | | `:124-128` |
| `orderable_qty_by_margin` | kt00011 | 증거금율별주문가능수량조회요청 | | `:130-134` |
| `orderable_qty_by_credit` | kt00012 | 신용보증금율별주문가능수량조회요청 | | `:136-140` |
| `margin_detail` | kt00013 | 증거금세부내역조회요청 | | `:142-146` |
| `comprehensive_transaction_history` | kt00015 | 위탁종합거래내역요청 | | `:148-152` |
| `daily_return_detail` | kt00016 | 일별계좌수익률상세현황요청 | | `:154-158` |
| `today_account_status` | kt00017 | 계좌별당일현황요청 | | `:160-164` |
| `evaluation_balance_detail` | kt00018 | 계좌평가잔고내역요청 | | `:166-170` |
| `account_number_inquiry` | ka00001 | 계좌번호조회 | | `:172-176` |
| `daily_balance_return_rate` | ka01690 | 일별잔고수익률 | | `:178-182` |
| `gold_spot_balance` | kt50020 | 금현물 잔고확인 | | `:184-188` |
| `gold_spot_deposit` | kt50021 | 금현물 예수금 | | `:190-194` |
| `gold_spot_order_execution_all` | kt50030 | 금현물 주문체결전체조회 | | `:196-200` |
| `gold_spot_order_execution` | kt50031 | 금현물 주문체결조회 | | `:202-206` |
| `gold_spot_transaction_history` | kt50032 | 금현물 거래내역조회 | | `:208-212` |
| `gold_spot_unfilled_orders` | kt50075 | 금현물 미체결조회 | | `:214-218` |

## 데이터 흐름

모든 메서드가 같은 경로를 탄다. 메서드마다 다른 것은 api_id 문자열 하나다.

입력: `cont_yn`(연속조회 여부, 기본 `"N"`), `next_key`(연속조회 키, 기본 `""`), 그 밖의 키워드 인자 전부(`**kwargs`) = 요청 본문 필드(예: `qry_tp="1"`, `dmst_stex_tp="KRX"`).

1. 인스턴스 생성: `api.account` 를 처음 읽을 때 `ModuleRegistry` 가 `Account(self._client)` 를 만들어 캐시한다(`src/kiwoom_client/_registry.py:82-87`). `self._client` 는 `BaseClient`/`AsyncBaseClient`, 또는 `validate_params` 가 켜졌으면 그것을 감싼 `ValidatingClient` 다(`src/kiwoom_client/__init__.py:127-130`).
2. 메서드 호출: `self._client.request(self.RESOURCE_URL, "<api_id>", kwargs, cont_yn, next_key)`(예: `src/kiwoom_client/domestic/account.py:26`). `kwargs` dict 가 그대로 본문이 된다. 이 모듈은 값 변환·기본값·필수 필드 검사를 하지 않는다.
3. (선택) 검증: `ValidatingClient.request`(`src/kiwoom_client/spec/validation.py:115-129`)가 카탈로그로 본문을 검사해 경고하거나 `KiwoomParamError` 를 던지고, 통과하면 그대로 넘긴다.
4. 전송: `BaseClient.request`(`src/kiwoom_client/base.py:327-431`)가 헤더(`Content-Type`, `api-id`, `cont-yn`, `next-key`, `authorization: Bearer <token>`)를 만들고(`:210-228`), TR별 토큰 버킷으로 속도를 제한하고(`:362-363`), `POST <base_url>/api/dostk/acnt` 에 `json=body or {}` 를 보낸다(`:364`). HTTP 429 와 `return_code 5` 는 백오프 재시도, HTTP 401 과 `return_code 3` 은 토큰 재발급 후 한 번 재시도한다(`:370-423`).
5. 응답 가공: JSON 본문에 응답 헤더의 `cont-yn`/`next-key` 를 접어 넣고(`:399-402`), `return_code != 0` 이면 `KiwoomAPIError` 계열을 던진다(`:426`, `:231-244`).
6. 출력: sync 파사드에서는 `dict[str, Any]`. async 파사드에서는 `AsyncBaseClient.request`(`src/kiwoom_client/base.py:525-616`)가 만든 코루틴이 그대로 반환되므로 `await` 해야 한다. 메서드 자체는 `async def` 가 아니다.

연속조회: 이 모듈은 자동 페이징을 하지 않는다. 응답의 `cont-yn` 이 `"Y"` 면 호출자가 `cont_yn="Y", next_key=resp["next-key"]` 로 같은 메서드를 다시 부른다. 자동 페이징이 필요하면 `api._base_client.request_all(RESOURCE_URL, api_id, body, data_key=...)`(`src/kiwoom_client/base.py:433-464`)을 쓴다.

상태: 인스턴스는 `self._client` 참조 하나만 가진다. 부수효과는 클라이언트를 통한 HTTP 요청과(첫 호출이면) 토큰 발급뿐이다. 데모 클라이언트에서는 같은 요청이 `DemoBackend.handle` 로 가며, 이 모듈의 ka00001·kt00001·kt00011·kt00018·ka10075·ka10076·kt00007 은 데모 전용 핸들러가, 나머지는 카탈로그 기반 채움값이 답한다(`src/kiwoom_client/demo/backend.py:127-152`).

## 의존 관계

- import(패키지): `kiwoom_client.base` 의 `ClientProtocol`, `ResponseT`. 외부: `typing.Any`, `Generic`.
- 이 모듈을 import 하는 곳(Grep): `src/kiwoom_client/domestic/__init__.py:3`, `src/kiwoom_client/_registry.py:14`. 그 밖의 코드(MCP 도구, `spec.endpoint_index`, `scripts/build_stubs.py`)는 레지스트리 속성 `api.account` 를 통해 쓴다. `spec.endpoint_index`(`src/kiwoom_client/spec/__init__.py:174-201`)는 각 메서드를 기록용 가짜 클라이언트로 한 번씩 불러 `(모듈, 메서드) → api_id` 색인을 만들고, MCP 도구·문서 생성·스텁 생성이 이 색인을 쓴다.

## 함수·클래스별 상세

### `Account` (`:10-20`)

- `RESOURCE_URL = "/api/dostk/acnt"` (`:17`).
- `__init__(client)` (`:19-20`): `self._client = client`. 검증 없음.

### TR 메서드 33개 (`:22-218`)

모두 같은 모양이다. 매개변수: `cont_yn`, `next_key`(위치 인자로도 받는다), `**kwargs`(본문). 본문 한 줄로 `self._client.request(...)` 를 돌려준다. docstring 첫 줄은 `"<한글 TR 이름> (<영문 설명>)"` 이며, `scripts/build_stubs.py` 가 이 줄을 스텁 docstring 의 요약으로 재사용한다. 각 메서드의 api_id·TR 은 위 표와 같다.

경계 사례:

- 첫 위치 인자가 `cont_yn` 이다. `api.account.deposit_detail("3")` 처럼 본문 값을 위치 인자로 넘기면 `"3"` 이 `cont-yn` 헤더로 가고 본문은 비어 나간다. 본문 필드는 반드시 키워드로 넘겨야 한다.
- 본문 필드 이름이 `cont_yn`/`next_key` 와 같으면 헤더 인자로 빨려 들어간다. 카탈로그에서 그런 요청 필드를 가진 TR 은 ka10172(조건검색, WebSocket)뿐이라 REST 에서는 충돌이 없다.

## 동시성·오류 처리

- 이 모듈에는 상태 변경·락이 없다. 인스턴스를 여러 스레드·태스크가 공유해도 안전하며, 동시성은 아래 클라이언트가 결정한다(sync 는 `PerKeyRateLimiter`, async 는 `AsyncPerKeyRateLimiter`).
- 예외를 잡거나 바꾸지 않는다. 모든 오류는 클라이언트에서 그대로 올라온다.

## 리뷰 소견

1. [Info] `src/kiwoom_client/domestic/account.py:37` — ka10074 의 docstring 이름 "일별실현손익요청" 이 카탈로그 "일자별실현손익요청" 과 다르다. 스텁(`account.pyi`)에는 두 이름이 함께 나와 독자가 헷갈릴 수 있다. 기능 영향은 없다.
2. [Info] `src/kiwoom_client/domestic/account.py:184-218` — 금현물(kt500xx) 조회 TR 이 주식 계좌 모듈에 같이 있다. 키움 리소스 URL(`/api/dostk/acnt`)을 기준으로 모듈을 나눈 결과로, 카탈로그 URL 일치는 `tests/test_spec_catalog.py:45-52` 가 지킨다.
3. [Info] 실키로 이 모듈을 부르면 실계좌의 계좌번호·잔고가 응답에 그대로 담긴다. 라이브러리는 마스킹하지 않는다(마스킹은 MCP 경로의 기능이다). 로그·이슈에 응답을 붙일 때 주의가 필요하다.

그 밖에 특이 사항 없음.

## 관련 테스트

- `tests/test_modules.py` 의 `TestAccountModule`: `deposit_detail`, `account_number_inquiry`, `gold_spot_balance` 가 `/api/dostk/acnt` 로 나가는지.
- `tests/test_spec_catalog.py`: 모든 메서드의 api_id 가 카탈로그에 있고 URL 이 일치하며 REST TR 인지.
- `tests/test_stubs.py`: `account.pyi` 최신성과 런타임 시그니처 호환.
- `tests/test_demo_backend.py`, `tests/test_demo_paper.py`: 데모 백엔드 위에서 잔고·미체결·예수금 조회.
- 빈틈: 33개 중 3개만 직접 호출을 확인한다. 나머지는 `endpoint_index` 기반의 일괄 검사(api_id·URL)로만 덮인다. 한 줄짜리 위임이라 실질 위험은 api_id 를 잘못 적는 것이다. 카탈로그 검사는 없는 api_id, 다른 리소스 URL 의 api_id, 중복 api_id 는 잡지만, 같은 URL 안에서 두 메서드의 api_id 가 뒤바뀐 경우나 메서드 이름과 다른 TR 을 가리키는 경우는 잡지 못한다.
