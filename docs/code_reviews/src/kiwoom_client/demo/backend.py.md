# `src/kiwoom_client/demo/backend.py` — 코드 리뷰·데이터 흐름 명세

## 역할

프로세스 안에서 도는 가짜 키움 REST 서버다. `httpx.MockTransport` 의 핸들러로 붙어, 실서버가 받는 것과 같은 HTTP 요청(`POST /oauth2/token`, `POST /oauth2/revoke`, `POST /api/dostk/...` + `api-id` 헤더)에 응답한다. 그 위의 클라이언트 코드(토큰 관리, 페이징, 파싱, MCP 도구)는 바뀌지 않는다(`src/kiwoom_client/demo/backend.py:1-14`).

응답은 세 갈래로 만든다.

1. 의도 도구·CLI 가 쓰는 TR 24개는 전용 핸들러가 일관된 합성값을 만든다(시세는 `market.py`, 계좌·주문은 `paper.py`).
2. 그 밖의 REST TR 은 TR 카탈로그(`kiwoom_client.spec`)의 응답 필드 모양대로 그럴듯한 채움값을 만든다(`_generic`).
3. 주문 TR 중 현금 주문(kt10000~kt10003)만 모의 체결하고, 신용(kt10006~kt10009)·금현물(kt50000~kt50003) 주문은 거절한다.

모든 응답에는 `"_demo": "가상 데이터 — 실제 시세·계좌가 아닙니다"` 가 붙는다(`src/kiwoom_client/demo/backend.py:213`).

## 공개 인터페이스

| name | kind | signature | returns | raises |
|------|------|-----------|---------|--------|
| `DEMO_KEY` | 상수 | `"_demo"` | — | — |
| `DEMO_NOTICE` | 상수 | `"가상 데이터 — 실제 시세·계좌가 아닙니다"` | — | — |
| `DEMO_BASE_URL` | 상수 | `"https://demo.kiwoom-client.invalid"` | — | — |
| `OK_MSG`, `ORDER_MSG` | 상수 | 정상·주문접수 `return_msg` | — | — |
| `CHART_PAGE`, `MINUTE_PAGE` | 상수 | `300`, `900` (페이지당 행 수) | — | — |
| `ORDER_API_IDS` | 상수 | `frozenset` 12개 | — | — |
| `Handler` | 타입 별칭 | `Callable[[dict, str], tuple[dict, str]]` | — | — |
| `signed` | 함수 | `signed(value: float) -> str` | `"+1200"`/`"-1200"`/`"0"` | 없음 |
| `directed` | 함수 | `directed(price: int, change: float) -> str` | 방향 부호가 붙은 가격 | 없음 |
| `rate` | 함수 | `rate(value: float) -> str` | `"+1.23"`/`"0.00"` | 없음 |
| `sign_code` | 함수 | `sign_code(change: float) -> str` | `"2"`/`"3"`/`"5"` | 없음 |
| `DemoRefusal` | 예외 | `Exception` 하위 | — | — |
| `DemoBackend` | 클래스 | `DemoBackend(seed: int \| None = None, today: Any = None)` | — | — |
| `DemoBackend.transport` | 메서드 | `transport() -> httpx.MockTransport` | 이 백엔드에 묶인 트랜스포트 | 없음 |
| `DemoBackend.websocket` | 메서드 | `websocket() -> Any` | `DemoWebSocket` | 없음 |
| `DemoBackend.attach` | 메서드 | `attach(api: Any) -> Any` | 같은 `api` | `AttributeError`(`_base_client`/`_auth` 가 없는 객체) |
| `DemoBackend.handle` | 메서드 | `handle(request: httpx.Request) -> httpx.Response` | 항상 HTTP 200 응답 | `json.JSONDecodeError`(본문이 JSON 이 아님), 핸들러의 예상 밖 `ValueError` 등(아래 소견) |
| `DemoBackend.market` / `.account` / `.book` / `.requests` | 속성 | `Market`, `PaperAccount`, `PaperBook`, `list[str]` | — | — |

## 데이터 흐름

### 진입: 클라이언트를 백엔드에 연결

1. `KiwoomAPI.demo()`/`AsyncKiwoomAPI.demo()`(`src/kiwoom_client/__init__.py:240-264`, `:470-487`)가 `"demo-app-key"`, `base_url=DEMO_BASE_URL`, `rate_limit=None` 으로 클라이언트를 만들고 `DemoBackend(seed=seed).attach(api)` 를 부른다.
2. `attach` (`src/kiwoom_client/demo/backend.py:174-184`)는 `api._base_client._client` 와 `api._auth._client` 두 개의 httpx 클라이언트를 같은 종류(sync/async)·같은 `base_url`·같은 `timeout` 에 `transport=self.transport()` 를 넣은 새 클라이언트로 바꾼다. 이전 sync 클라이언트는 닫고, async 클라이언트는 한 번도 연결을 연 적이 없어 그냥 버린다(`:180-182`). 마지막에 `api._demo_backend = self` 를 세운다(`:183`). 이 표식이 `is_demo`, `create_websocket()` 분기(`src/kiwoom_client/__init__.py:324-325`), MCP 서버의 주문 도구 등록 판단(`src/kiwoom_client/mcp/server.py:469-470`)에 쓰인다. 표식은 교체가 끝난 뒤에만 세워지므로 교체 도중 예외가 나면 `is_demo` 는 거짓으로 남는다.

### 네트워크에 아무것도 나가지 않는 이유

- 패키지에서 HTTP 를 보내는 곳은 `BaseClient`/`AsyncBaseClient` 의 `self._client.post`(`src/kiwoom_client/base.py:364`, `:553`)와 `KiwoomAuth` 의 `self._client.post`(`src/kiwoom_client/auth.py:289`, `:315`, `:402`, `:422`)뿐이다(Grep 로 `httpx.Client(`/`AsyncClient(` 생성 지점이 이 네 곳뿐임을 확인). `attach` 가 이 두 `_client` 를 모두 `MockTransport` 클라이언트로 바꾸므로 요청은 `handle` 로 들어가고, httpx 는 소켓을 열지 않는다.
- `DEMO_BASE_URL` 의 `.invalid` TLD 는 RFC 6761 상 DNS 로 풀리지 않는다(`:55-57`). 트랜스포트가 교체되지 않은 경로가 있더라도 이름 해석에서 실패한다는 2중 방어다.
- WebSocket 은 `create_websocket()` 이 `_demo_backend.websocket()` 을 돌려주어 `DemoWebSocket`(소켓 없음)으로 간다.
- 응답 토큰은 `"demo-token-not-a-real-kiwoom-token"` 이고(`:194`), 키는 `"demo-app-key"` 라 실키를 읽지 않는다.

### 요청 처리 (`handle`, `src/kiwoom_client/demo/backend.py:186-208`)

1. 경로와 본문을 읽는다. 본문은 JSON 으로 파싱하고 비어 있으면 `{}`(`:187-188`).
2. `/oauth2/token`: 지금(KST)+1일을 `expires_dt` 로 하는 가짜 토큰 응답(`:189-197`). `/oauth2/revoke`: 정상 응답(`:198-199`). 따라서 데모 클라이언트의 `logout()` 은 안전하다.
3. 그 밖의 경로는 경로를 보지 않고 `api-id` 헤더로만 분기한다. `cont-yn` 헤더가 `"Y"` 일 때만 `next-key` 를 읽는다(`:200-203`).
4. `self._lock`(threading.Lock) 안에서 `self.requests` 에 api_id 를 쌓고 `_dispatch` 를 부른다(`:204-206`). 계좌·주문 상태 변경은 이 락으로 직렬화된다.
5. 응답 헤더에 `api-id`, `cont-yn`(`more` 가 있으면 `"Y"`), `next-key` 를 넣어 `_json` 으로 HTTP 200 을 만든다(`:207-208`). 실서버처럼 연속조회 정보는 헤더로 나가고, `BaseClient.request` 가 이를 본문에 접어 넣는다(`src/kiwoom_client/base.py:399-402`).

### 분기 (`_dispatch`, `src/kiwoom_client/demo/backend.py:215-238`)

1. 전용 핸들러가 있으면 실행한다. `DemoRefusal`/`OrderRefused` 는 `return_code: 2` 응답으로 바꾼다(`:220-223`). 성공하면 `_shape` 로 카탈로그 키에 맞추고 `return_code: 0` 과 `OK_MSG` 또는 `ORDER_MSG` 를 붙인다(`:224-225`).
2. 핸들러가 없는 주문 TR(신용·금현물)은 "아무것도 전송하지 않았습니다" 로 거절한다(`:226-229`).
3. 카탈로그에 없는 api_id 는 `[1504:...]` 코드를 넣어 거절한다(`:230-235`). 이 코드는 클라이언트 쪽 오류 분류(`KiwoomRequestError`)와 힌트에 쓰인다.
4. WebSocket TR(`transport != "rest"`)은 거절한다(`:236-237`).
5. 나머지 REST TR 은 `_generic` 응답(`:238`).

`return_code` 가 0 이 아니면 `BaseClient._check_return_code`(`src/kiwoom_client/base.py:231-244`)가 `KiwoomAPIError` 계열 예외를 던진다. 즉 데모 거절은 실서버 거절과 같은 예외 경로를 탄다.

### 카탈로그 맞춤 (`_shape`/`_fill_row`/`_guess`/`_generic`)

- `_shape`(`:246-268`)는 카탈로그 최상위 필드 순서대로, 카탈로그 키만 남긴다. 핸들러가 준 값은 그대로 쓰고, 빠진 값은 `_guess` 로 채운다. 리스트 필드는 행마다 `_fill_row` 로 자식 필드를 맞춘다. 카탈로그에 없는 키는 버려진다.
- `_guess`(`:280-311`)는 필드 이름(한글)과 id 로 값을 추정한다. 순서: 리스트→`[]`, 시세 키(`_quote` 결과)에 있으면 그 값, 종목코드·종목명·계좌번호, 일자(최근 영업일 i+1 번째), 시간(`"153000"`), 율·률(등락이면 부호 있는 rate), 가격(현재가), 수량, 금액, 구분·코드류(`""`), 기본 `""`. 해시(`zlib.crc32`)로 값을 정하므로 같은 입력이면 같은 출력이다.
- `_generic`(`:313-335`)은 핸들러 없는 TR 전체를 만든다. 리스트 자식에 "종목" 이 들어간 필드가 있으면 유니버스 앞 10종목, 없으면 요청 종목(없으면 삼성전자) 10행.

### 상태

- `self.market`: `Market(seed, today)`(`:122`). 순수 함수 캐시 위에 있어 사실상 읽기 전용이다.
- `self.account`/`self.book`: `PaperAccount`/`PaperBook`(`:123-124`). 백엔드 수명 동안 살아 있어, 같은 백엔드를 공유한 sync·async 클라이언트가 같은 잔고를 본다.
- `self.requests`: 받은 api_id 목록(`:125`, `:205`). 테스트가 호출 여부를 확인하는 데 쓴다(`tests/test_demo_backend.py:202`).

### 모의 주문이 상태를 바꾸는 방식

- 신규(`_new_order`, `:737-752`): 종목 확인 → `trde_tp` 가 `"0"`(보통 지정가)이면 `_check_limit_price` 로 단가 존재·상하한가·호가단위 검사 → `self.book.place(...)` 에 현재가(`market.price`)와 지금 시각 도장(`_stamp`)·거래소(`_exchange`)를 넘긴다. 체결·예약은 `PaperBook.place` 가 한다(`src/kiwoom_client/demo/paper.py:177-228`). 응답은 `ord_no`, `dmst_stex_tp`.
- 정정(`_modify_order`, `:765-778`): `mdfy_uv` 를 같은 단가 검사에 통과시킨 뒤 `book.modify`. 응답 `ord_no`, `base_orig_ord_no`, `mdfy_qty`, `dmst_stex_tp`.
- 취소(`_cancel_order`, `:780-790`): `book.cancel`. 응답 `ord_no`, `base_orig_ord_no`, `cncl_qty`.
- 조회는 같은 `book.orders`/`account` 를 읽는다: 미체결 ka10075(`:832-834`, `open_qty > 0`), 체결 ka10076(`:836-838`, `filled_qty > 0`), 주문체결내역 kt00007(`:840-857`, 오늘 날짜만), 잔고 kt00018(`:668-683`), 예수금 kt00001(`:685-703`), 주문가능수량 kt00011(`:705-729`).

### 출력·부수효과

출력은 항상 HTTP 200 JSON 이다(거절도 `return_code` 로 표현). 부수효과는 메모리 안의 `account`/`book`/`requests` 변경뿐이다. 파일·네트워크·환경변수는 건드리지 않는다. 시간 의존: 토큰 만료(`:190`), 주문 시각·날짜(`_stamp`, `:733-735`)는 실제 시계를, 시세 날짜는 `market.session`(테스트에서 `today` 로 고정 가능)을 쓴다.

## 의존 관계

- import(패키지): `kiwoom_client.spec`(카탈로그 `get`, `Field`, `TRSpec`), `kiwoom_client.demo.market`(`BY_CODE`, `KST`, `MARKET_NAMES`, `UNIVERSE`, `Bar`, `DemoStock`, `Market`, `aggregate`, `business_days`, 지연 import `DEFAULT_SEED`), `kiwoom_client.demo.paper`(`ACCOUNT_NO`, `TRADE_TYPE_NAMES`, `OrderRefused`, `PaperAccount`, `PaperBook`, `PaperOrder`, `commission`, `sell_tax`), `kiwoom_client.tick_size.tick_size`. `websocket()` 안에서 `kiwoom_client.demo.websocket.DemoWebSocket` 을 지연 import 한다(순환 import 회피: websocket.py 가 이 모듈을 import 한다).
- 외부: `httpx`, 표준 `json`, `threading`, `zlib`, `datetime`, `random`(`_flow_row` 안 지연 import).
- 이 모듈을 import 하는 곳(Grep): `src/kiwoom_client/demo/__init__.py:15-21`, `src/kiwoom_client/demo/websocket.py:23-30`(`DEMO_KEY`, `DEMO_NOTICE`, `directed`, `rate`, `sign_code`, `signed`, 타입용 `DemoBackend`). 패키지 바깥은 `kiwoom_client.demo` 패키지를 통해 쓴다(`src/kiwoom_client/__init__.py:258`, `:481`, `src/kiwoom_client/mcp/server.py:257`).

## 함수·클래스별 상세

### 서식 함수 (`:80-101`)

- `signed(value)` (`:80-83`): `int()` 로 0 쪽 버림 후 `+d` 서식. 0 이면 `"0"`.
- `directed(price, change)` (`:86-88`): 키움이 `cur_prc` 에 붙이는 방향 부호. 상승 `+`, 하락 `-`, 보합 무부호.
- `rate(value)` (`:91-92`): 소수 둘째 자리, 부호 포함. 0 이면 `"0.00"`.
- `sign_code(change)` (`:95-97`): 전일대비기호 2(상승)/3(보합)/5(하락). 상한(1)·하한(4)은 쓰지 않는다.
- `_hash(*parts)` (`:100-101`): `":"` 로 이은 문자열의 CRC32. 결정론적 채움값의 씨앗.

### `DemoRefusal` (`:104-105`)

핸들러가 "키움이라면 0 이 아닌 return_code 로 답할" 요청을 알릴 때 던진다. `_dispatch` 가 잡아 `return_code: 2` 로 바꾼다.

### `DemoBackend.__init__` (`:119-152`)

`seed` 가 None 이면 `DEFAULT_SEED`(7). `Market`, `PaperAccount`, `PaperBook`, `requests`, `_lock` 을 만들고 api_id→핸들러 표를 채운다.

| api_id | TR | 핸들러 |
|--------|----|--------|
| ka10099 | 종목정보 리스트 | `_stock_list` |
| ka10001 | 주식기본정보요청 | `_basic_info` |
| ka10095 | 관심종목정보요청 | `_watchlist` |
| ka10081 / ka10082 / ka10083 / ka10094 | 일·주·월·년봉 차트 | `_chart("day"/"week"/"month"/"year")` |
| ka10080 | 주식분봉차트 | `_minute_chart` |
| ka10030 | 당일거래량상위 | `_top_volume` |
| ka10027 | 전일대비등락률상위 | `_top_change` |
| ka10032 | 거래대금상위 | `_top_value` |
| ka10023 | 거래량급증 | `_volume_spike` |
| ka10059 | 종목별투자자기관별 | `_investor_flow` |
| ka00001 | 계좌번호조회 | `_account_no` |
| kt00001 | 예수금상세현황 | `_deposit` |
| kt00011 | 증거금율별주문가능수량 | `_orderable_qty` |
| kt00018 | 계좌평가잔고내역 | `_balance` |
| kt10000 / kt10001 | 주식 매수·매도주문 | `_new_order("buy"/"sell")` |
| kt10002 | 주식 정정주문 | `_modify_order` |
| kt10003 | 주식 취소주문 | `_cancel_order` |
| ka10075 | 미체결요청 | `_open_orders` |
| ka10076 | 체결요청 | `_filled_orders` |
| kt00007 | 계좌별주문체결내역상세 | `_order_history` |

### `transport()` (`:156-158`) / `websocket()` (`:160-164`)

`httpx.MockTransport(self.handle)` 은 sync·async 클라이언트 모두에서 쓸 수 있다. `websocket()` 은 호출마다 새 `DemoWebSocket` 을 만든다(백엔드·시장은 공유).

### `attach(api)` (`:166-184`)

위 "진입" 참고. `old.base_url`·`old.timeout` 만 옮기고, 그 밖의 httpx 설정은 원래 `BaseClient`/`KiwoomAuth` 가 쓰지 않으므로 잃는 것이 없다. `api` 의 `base_url`·`is_mock`·`token_cache` 는 건드리지 않는다(소견 3).

### `handle(request)` (`:186-208`) / `_json` (`:210-213`) / `_dispatch` (`:215-238`) / `_refuse` (`:240-242`)

위 "요청 처리"·"분기" 참고. `_json` 은 `DEMO_KEY` 를 항상 마지막 키로 덮어쓴다. `_refuse` 는 메시지 끝에 `" (데모)"` 를 붙이고 `return_code` 2 를 쓴다(키움에서 2 는 일반 오류 코드로 쓰인다).

### `_shape` (`:246-268`) / `_fill_row` (`:270-274`) / `_context` (`:276-278`) / `_guess` (`:280-311`) / `_generic` (`:313-335`)

위 "카탈로그 맞춤" 참고. `_shape` 는 카탈로그에 없는 api_id 면 데이터를 그대로 돌려주고, 최상위 필드가 없으면 그대로 돌려준다(`:248-255`). `_context` 는 코드가 유니버스에 없으면 `UNIVERSE[0]`(삼성전자) 시세를 쓴다. 따라서 계좌 TR 의 채움 필드도 삼성전자 시세 값에서 나온다.

### `_quote(stock)` (`:339-374`)

오늘 봉·상하한가·호가단위·전일 거래량으로 공통 시세 키 26개를 만든다. `_price` 는 내부용(정수 현재가)이고, 핸들러는 `_` 로 시작하는 키를 빼고 쓴다. 단위: `trde_prica` 백만원, `mac` 억원, `stkcnt` 천주. `sel_bid` 는 현재가+1틱, `buy_bid` 는 현재가.

### 시세 핸들러

- `_stock_list` (`:376-398`): `mrkt_tp` 와 정확히 같은 시장의 유니버스 종목만. `listCount` 16자리 0채움, `lastPrice` 8자리(전일 종가), `state` 에 증거금율.
- `_basic_info` (`:400-444`): `_require_stock` 후 일봉 전체로 연중 고저, 250일 고저와 날짜·대비율, PER/PBR 로 EPS/BPS, 매출·영업이익 근사치 등을 덧붙인다. 0 인 PER/PBR 은 빈 문자열.
- `_watchlist` (`:446-453`): `stk_cd` 를 `|` 로 나눠 아는 종목만 시세 행으로. 모르는 코드는 조용히 뺀다.
- `_chart(period)` (`:455-473`): 기간별 응답 키를 고르고, `base_dt`(없으면 세션일) 이하 일봉을 주·월·년으로 `aggregate` 한 뒤 최신순으로 뒤집어 `_page`(300행)로 자른다.
- `_minute_chart` (`:475-489`): `tic_scope`(N분)로 묶고 `dt` 를 `cntr_tm` 으로 옮긴다. `base_dt` 가 세션일이 아니면 빈 목록. 900행 페이지.

### 순위 핸들러

- `_ranked` (`:493-501`): `mrkt_tp` "000"(전체: 코스피·코스닥·ETF), "001"(코스피), "101"(코스닥). 모르는 값은 전체.
- `_rank_row` (`:503-506`): 시세 키 + 추가 키.
- `_top_volume` (`:508-520`): 오늘 거래량 내림차순. `pred_rt` 는 전일 대비 비율(%).
- `_top_change` (`:522-539`): `sort_tp` 1·2 상승만(률·폭 내림차순), 3·4 하락만(오름차순), 그 밖은 보합만.
- `_top_value` (`:541-555`): 오늘 거래대금 순위와 전일 순위(`pred_rank`).
- `_volume_spike` (`:557-569`): 오늘 거래량이 전일보다 큰 종목만, 증가율 내림차순.

### 투자자 핸들러

- `_investor_flow` (`:573-580`): `dt` 이하 일봉을 최신순으로 100행 페이지. `amt_qty_tp == "2"` 면 수량 단위.
- `_flow_row` (`:582-612`): 날짜·종목별 시드 `random.Random` 으로 외국인·기관 8세부·기타법인을 정규분포로 뽑고, 개인을 그 합의 음수로 두어 합계를 0 에 맞춘다(반올림 오차 제외). 수량 모드는 백만원을 종가로 나눠 주 수로 바꾼다.

### 계좌 핸들러

- `_account_no` (`:616-617`): `ACCOUNT_NO`("DEMO00000001").
- `_holding_rows` (`:619-658`): 수량>0 보유 종목마다 매입액·평가액·매수/매도 수수료·세금·손익·보유비중을 계산한다. `stk_cd` 는 키움처럼 `A` 접두.
- `_today_qty` (`:660-666`): 오늘(실제 시계) 주문 중 종목·방향이 같은 체결수량 합.
- `_balance` (`:668-683`): 행 합계로 총매입·총평가·총손익·수익률, 추정예탁자산=평가액+현금.
- `_deposit` (`:685-703`): `cash`·`orderable_cash`·`reserved_cash` 로 예수금 계열 키를 채우고 증거금율별 주문가능금액은 모두 주문가능현금.
- `_orderable_qty` (`:705-729`): 단가 `uv`(없으면 현재가)로 주문가능수량을 계산. 종목 증거금율보다 낮은 율의 칸은 0.

### 주문 핸들러

- `_stamp` (`:733-735`): 실제 KST 시각의 `(YYYYMMDD, HHMMSS)`.
- `_new_order(side)` (`:737-752`), `_check_limit_price` (`:754-763`), `_modify_order` (`:765-778`), `_cancel_order` (`:780-790`): 위 "모의 주문" 참고. 단가 검사는 순서대로 `price <= 0` → 상하한가 범위 → 호가단위 배수.
- `_orders(body, side_key, code_flag)` (`:792-801`): 오늘 날짜, 방향(`"1"` 매도·`"2"` 매수), 종목 필터(플래그 `"1"` 이고 코드가 있을 때)를 적용해 최신순으로.
- `_order_row` (`:803-830`): 미체결·체결 공통 행. `trde_tp` 는 `TRADE_TYPE_NAMES` 에 없으면 코드 그대로.
- `_open_orders` (`:832-834`), `_filled_orders` (`:836-838`): 각각 `trde_tp`/`all_stk_tp`, `sell_tp`/`qry_tp` 를 필터 키로 쓴다.
- `_order_history` (`:840-857`): `ord_dt` 가 오늘이 아니면 빈 목록. 오늘이면 `code_flag="1"` 을 주입해 `stk_cd` 가 있으면 항상 종목 필터.

### 보조 (`:861-915`)

- `_require_stock` (`:861-869`): 유니버스에 없으면 `[1902:종목정보가 없습니다]` 를 넣어 `DemoRefusal`. 클라이언트에서는 `KiwoomStockNotFoundError` 가 된다(`tests/test_demo_backend.py:93-94`).
- `_MODIFY_CANCEL` (`:872`): 주문 종류 → 정정/취소 표시.
- `_int` (`:875-880`): 쉼표 제거 후 `int(float(text))`, 빈 값은 0, 숫자가 아니면 `DemoRefusal`. 음수와 소수(버림)를 그대로 받아들인다.
- `_exchange` (`:883-887`): 기본 `"KRX"`, `KRX`/`NXT`/`SOR` 외에는 거절.
- `_children` (`:890-895`): 카탈로그 필드를 부모 id 별로 묶는다.
- `_candle` (`:898-909`): 봉 하나를 차트 행으로(무부호 가격, `pred_pre`·`pred_pre_sig` 포함).
- `_page` (`:912-915`): `next_key` 를 숫자 오프셋으로 해석(숫자가 아니면 0), `size` 행을 자르고 남았으면 다음 오프셋을 문자열로.

## 동시성·오류 처리

- `handle` 은 `threading.Lock` 으로 `_dispatch` 전체를 감싼다(`:204-206`). 여러 스레드가 같은 sync 클라이언트를 써도 계좌·주문 상태가 깨지지 않는다. async 클라이언트에서는 `MockTransport` 가 핸들러를 이벤트 루프 스레드에서 동기 호출하므로 락이 즉시 잡히고 풀린다(핸들러 안에 await 가 없다).
- `DemoWebSocket` 은 락 없이 `_quote`·`_guess`·`market` 을 읽는다. 이것들은 계좌 상태를 읽지 않고 `lru_cache` 된 순수 함수만 부르므로 경쟁 조건은 없다.
- 예상된 오류(`DemoRefusal`, `OrderRefused`)는 `return_code: 2` 응답이 된다. 그 밖의 예외(`ValueError`, `json.JSONDecodeError`, `KeyError`)는 `MockTransport` 를 거쳐 httpx 호출자에게 그대로 올라간다(소견 2).
- 거절 시 상태 불변: `PaperBook.place` 는 모든 검사를 마친 뒤에 주문을 추가하고, `modify` 는 실패하면 예약을 되돌린다. `tests/test_demo_paper.py:101-107` 이 거절 6종에서 현금·보유·주문 수가 그대로임을 확인한다.

## 리뷰 소견

1. [Medium] `src/kiwoom_client/demo/backend.py:743-744` — 단가 검사가 `trde_tp == "0"` 에만 걸린다. `"10"`(보통 IOC), `"20"`(보통 FOK)도 지정가 주문인데 검사를 건너뛴다. 그래서 (a) 호가단위에 맞지 않거나 상하한가를 벗어난 단가도 받아들이고, (b) `ord_uv` 가 비면 `price or None` 이 `None` 이 되어(`:747`) `PaperBook.place` 가 `limit = current` 로 바꾸고(`src/kiwoom_client/demo/paper.py:199`) 현재가에 전량 체결한다. 실서버라면 거절될 주문이 데모에서는 시장가처럼 체결되니, 데모로 주문 흐름을 익히는 사용자가 잘못 배운다. `IMMEDIATE_TYPES - MARKETABLE_TYPES`(= `"10"`, `"20"`)에도 `_check_limit_price` 를 적용하면 고쳐진다.
2. [Low] `src/kiwoom_client/demo/backend.py:477`, `:707` — `tic_scope`·`uv` 를 `_int` 가 아니라 `int(str(...))` 로 바로 변환한다. `"abc"`, `"70,000"`, `"70000.0"` 이 오면 `ValueError` 가 `DemoRefusal` 로 바뀌지 않고 `handle` 밖, httpx 호출자에게 그대로 나간다. 사용자는 `KiwoomAPIError` 대신 트랜스포트 스택의 `ValueError` 를 보게 된다. 같은 파일의 `_int`(`:875-880`)를 쓰면 일관된다.
3. [Low] `src/kiwoom_client/demo/backend.py:174-183` — `attach` 는 httpx 클라이언트만 바꾸고 `api._auth.token_cache` 와 `base_url` 은 그대로 둔다. docstring 이 권하는 "다른 생성자 옵션으로 직접 만든 클라이언트"에 실 `app_key`·`token_cache` 가 있으면, 데모 토큰 발급 뒤 `KiwoomAuth` 가 `"demo-token-not-a-real-kiwoom-token"` 을 (실서버 URL, 실 app_key) 키로 캐시 파일에 저장한다(`src/kiwoom_client/auth.py:156-161`, 키는 `src/kiwoom_client/_token_file.py:38-39`). 그 캐시를 쓰는 실클라이언트는 다음 실행에서 가짜 토큰을 읽고 return_code 3 을 받은 뒤 재발급해야 한다. 네트워크 유출은 없지만, 실키와 같은 기계에서 쓰는 사용자에게 혼란을 준다. `attach` 에서 `holder.token_cache = None`(auth 쪽)을 세우거나 docstring 에 경고를 두면 막을 수 있다.
4. [Low] `src/kiwoom_client/demo/backend.py:125`, `:205` — `self.requests` 는 상한 없이 자란다. `kiwoom-client-mcp --demo` 처럼 오래 도는 프로세스에서는 요청마다 문자열 하나씩 메모리가 늘어난다. 항목이 작아 실제 영향은 작다. `collections.deque(maxlen=...)` 로 바꾸면 테스트 용도(`in` 검사)도 유지된다.
5. [Low] `src/kiwoom_client/demo/backend.py:733-735`, `:793`, `:841` — 주문 날짜·필터는 실제 시계(`datetime.now`)를 쓰고, 시세는 `market.session`(주말이면 직전 금요일, 테스트에서는 고정 `today`)을 쓴다. 자정을 넘겨 도는 데모 프로세스에서는 어제 미체결 주문이 ka10075/ka10076/kt00007 에서 사라지지만, 그 주문의 현금·주식 예약은 그대로 남아 주문가능금액이 줄어든 채 화면에 이유가 보이지 않는다(주문번호를 알면 `book.find` 는 날짜를 보지 않으므로 취소는 된다).
6. [Info] `src/kiwoom_client/demo/backend.py:841` — 카탈로그에서 `ord_dt` 는 선택 필드(`required: false`)인데, 비어 있으면 빈 목록을 돌려준다. 실서버가 빈 `ord_dt` 를 오늘로 해석하는지는 이 레포에서 확인할 수 없다. MCP 의도 도구는 다른 날짜일 때만 kt00007 을 부르므로(`src/kiwoom_client/mcp/intents/orders.py:152-155`) 현재 경로에는 영향이 없다.
7. [Info] `src/kiwoom_client/demo/backend.py:330` — `_generic` 은 행·필드마다 `self._quote(stock)` 를 다시 계산하고, `_quote` 는 `market.daily` 를 세 번 부르며(`:341`, `:342`, `:345`), `daily` 는 600봉 튜플을 매번 리스트로 복사한다(`src/kiwoom_client/demo/market.py:155`). 10행×수십 필드 TR 이면 수백 번 복사한다. 데모 규모에서는 체감되지 않는다.
8. [Info] `src/kiwoom_client/demo/backend.py:367` — `sel_bid` 는 전일 종가 이하이면 무부호로 나가고 `-` 를 붙이지 않는다. 다른 가격 필드(`directed`)와 부호 규칙이 다르다.
9. [Info] `src/kiwoom_client/demo/backend.py:200-206` — 요청 경로(`/api/dostk/...`)를 보지 않고 `api-id` 로만 분기한다. 잘못된 리소스 URL 로 보낸 요청도 정상 응답한다. 모듈의 `RESOURCE_URL` 이 카탈로그와 같은지는 `tests/test_spec_catalog.py:45-52` 가 따로 지킨다.
10. [Info] `src/kiwoom_client/demo/backend.py:826` — `stex_tp` 는 `KRX` 가 아니면 모두 `"2"` 다. SOR 주문도 NXT 로 표시된다.
11. [Info] `src/kiwoom_client/demo/backend.py:188` — `request.content or b"{}"` 는 바로 뒤 조건(`if request.content`) 때문에 쓰이지 않는 분기다.

## 관련 테스트

- `tests/test_demo_backend.py`: 네트워크 차단 픽스처 확인, 모든 REST TR 이 카탈로그 필드를 갖춰 응답(파라미터화), 모르는 api_id·종목 거절, 토큰 흐름, 시드 결정성, 일봉 영업일·페이징, 주말→금요일, 분봉 커버리지·묶음, 종목 리스트, 순위 정렬·시장 필터, 투자자 합계 0, 잔고 합계, async 클라이언트의 백엔드 공유.
- `tests/test_demo_paper.py`: 시장가 매수 체결, 지정가 미체결→취소 시 현금 복구, 정정으로 체결, 거절 6종의 상태 불변, 백엔드별 계좌 분리.
- `tests/test_demo_entry.py`, `tests/test_demo_cli.py`, `tests/test_demo_mock_session.py`, `tests/test_mcp_demo.py`, `tests/test_mcp_demo_cli.py`: `KiwoomAPI.demo()`·CLI·MCP 경로의 오프라인 동작.
- `tests/demo_support.py`: `socket.connect`/DNS 를 막는 `no_network` 픽스처.
- 빈틈: `trde_tp` `"10"`/`"20"` 의 단가 검사(소견 1), 숫자가 아닌 `uv`/`tic_scope`(소견 2), `attach` 와 `token_cache` 의 상호작용(소견 3), 날짜가 바뀔 때의 미체결 표시(소견 5)를 다루는 테스트가 없다.
