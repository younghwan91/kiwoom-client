# `src/kiwoom_client/codes.py` — 코드 리뷰·데이터 흐름 명세

## 역할

키움이 짧은 문자열 코드로 표현하는 요청·응답 필드값에 이름을 붙인 `str` Enum 모음이다. `trde_tp="3"` 은 시장가, `stex_tp="3"` 은 KRX+NXT 통합, `mrkt_tp="101"` 은 코스닥처럼, 같은 필드 이름도 TR 마다 뜻이 달라 오타가 "거부된 주문(또는 더 나쁘게, 받아들여진 엉뚱한 주문)" 이 되는 것을 `AttributeError` 로 바꾸려는 것이다(`src/kiwoom_client/codes.py:1-26`). 모든 멤버가 `str` 이라 엔드포인트에 그대로 넘길 수 있다. 공식 명세에 있는 값만 담고, 각 Enum 이 확인한 TR 을 docstring 에 적는다. TR 마다 방언이 다른 필드(`mrkt_tp` 는 최소 다섯 가지)는 방언별로 Enum 을 따로 둔다.

호출자: 최상위 재수출(`src/kiwoom_client/__init__.py:41` — `Exchange`, `OrderType`, `StockListMarket`), `stocks.py`(`StockListMarket`), `mcp/codes.py`(`OrderType`, `StockListMarket`), 오류 힌트 문구(`src/kiwoom_client/_errors.py:101-104` 가 `exchange_stock_code` 를 안내).

## 공개 인터페이스

| name | kind | 값 | 비고 |
|------|------|----|------|
| `Exchange` | `_Code` Enum | `KRX="KRX"`, `NXT="NXT"`, `SOR="SOR"` | 주문 `dmst_stex_tp` (kt10000-kt10003, kt10006-kt10009) |
| `OrderType` | `_Code` Enum | `LIMIT="0"`, `MARKET="3"`, `CONDITIONAL_LIMIT="5"`, `BEST_LIMIT="6"`, `FIRST_LIMIT="7"`, `LIMIT_IOC="10"`, `MARKET_IOC="13"`, `BEST_IOC="16"`, `LIMIT_FOK="20"`, `MARKET_FOK="23"`, `BEST_FOK="26"`, `STOP_LIMIT="28"`, `MID_PRICE="29"`, `MID_PRICE_IOC="30"`, `MID_PRICE_FOK="31"`, `PRE_MARKET="61"`, `AFTER_HOURS_SINGLE="62"`, `POST_MARKET="81"` | 주문 `trde_tp` (kt10000, kt10001, kt10006, kt10007) |
| `QueryExchange` | `_Code` Enum | `KRX="1"`, `NXT="2"`, `ALL="3"` | 조회 `stex_tp` 의 1/2/3 방언 |
| `Market` | `_Code` Enum | `ALL="000"`, `KOSPI="001"`, `KOSDAQ="101"` | `mrkt_tp` 의 000/001/101 방언 |
| `StockListMarket` | `_Code` Enum | `KOSPI="0"`, `KOSDAQ="10"`, `K_OTC="30"`, `KONEX="50"`, `ETN="60"`, `LOSS_LIMITED_ETN="70"`, `GOLD_SPOT="80"`, `VOLATILITY_ETN="90"`, `INFRA_FUND="2"`, `ELW="3"`, `MUTUAL_FUND="4"`, `WARRANT="5"`, `REIT="6"`, `WARRANT_CERTIFICATE="7"`, `ETF="8"`, `HIGH_YIELD_FUND="9"` | ka10099 `mrkt_tp` |
| `AdjustedPrice` | `_Code` Enum | `RAW="0"`, `ADJUSTED="1"` | 차트 `upd_stkpc_tp` |
| `PriceChangeSign` | `_Code` Enum | `UPPER_LIMIT="1"`, `UP="2"`, `UNCHANGED="3"`, `LOWER_LIMIT="4"`, `DOWN="5"` | 응답 `pred_pre_sig` |
| `exchange_stock_code` | function | `exchange_stock_code(stk_cd: str, exchange: Exchange \| str) -> str` | 반환 `"005930"`/`"005930_NX"`/`"005930_AL"`; `ValueError`(모르는 거래소) |

`__all__`(`src/kiwoom_client/codes.py:32-41`)에 위 8개가 있다. 비공개: `_Code`, `_EXCHANGE_SUFFIX`.

## 데이터 흐름

- Enum: 상수 정의뿐이다. 사용자가 `OrderType.LIMIT` 을 엔드포인트 kwargs 로 넘기면 `BaseClient.request` 가 `httpx` 의 `json=` 으로 직렬화한다. `str` 하위 클래스라 `json.dumps` 결과는 `"0"` 이다(`tests/test_codes.py` 의 `test_json_serialises_to_raw_code`, `test_reaches_the_wire` 가 확인).
- `exchange_stock_code(stk_cd, exchange)`(209-222행):
  1. `stk_cd.split("_", 1)[0]` — 기존 접미(`_NX`, `_AL`)를 떼어 낸다(221행).
  2. `Exchange(exchange)` — 문자열이면 값으로 조회(`"NXT"` → `Exchange.NXT`), 모르는 값이면 `ValueError`(222행).
  3. `_EXCHANGE_SUFFIX`(206행)에서 접미를 붙인다: KRX `""`, NXT `"_NX"`, SOR `"_AL"`.

상태 없음. 네트워크·파일·환경변수·로깅·시간 의존 없음.

## 의존 관계

- import: 표준 `enum.Enum` 뿐.
- 이 모듈을 import 하는 모듈: `src/kiwoom_client/__init__.py:41`, `src/kiwoom_client/stocks.py:24`, `src/kiwoom_client/mcp/codes.py`(Grep 확인). `codes.py` 자신의 docstring 예제(11행)도 import 문을 담고 있어 Grep 에 잡힌다.

## 함수·클래스별 상세

### `_Code(str, Enum)` — 44-56행

Python 3.12 부터 mixin Enum 의 `format()` 이 `ClassName.MEMBER` 를 찍도록 바뀐 것에 대비해 `__str__` 과 `__format__` 을 고정한다. 그래서 `f"{OrderType.LIMIT}"` 가 모든 지원 버전(3.10+)에서 `"0"` 이다. `==` 비교는 `str` 비교라 `OrderType.LIMIT == "0"` 이 참이다.

### `Exchange` — 59-73행

docstring: 계좌 TR(kt00004/kt00018)은 `KRX`/`NXT` 만, 이력 TR(kt00007, kt00009)은 `"%"`(전체)도 받는다 — `"%"` 는 멤버가 아니다. 모의 서버는 `KRX` 만 지원한다.

### `OrderType` — 76-119행

멤버마다 한국어 docstring(지정가, 시장가, IOC/FOK 등). `STOP_LIMIT` 은 `cond_uv` 에 조건단가가 필요하다고 적혀 있다. 다른 TR(순위 TR 의 순매수/순매도 `trde_tp`)에 쓰지 말라고 경고한다(80-81행).

### `QueryExchange` — 122-134행

ka10075/ka10076/ka10085 는 통합을 `"0"` 으로 쓰는 다른 방언이라 이 Enum 을 쓰면 안 된다고 경고한다(127-128행).

### `Market` — 137-149행

일부 TR(ka10020-ka10022, ka10044, ka10058, ka10069)은 `KOSPI`/`KOSDAQ` 만 받는다고 적는다.

### `StockListMarket` — 152-179행

ka10099 전용 방언. 값이 `"0"`, `"10"`, `"30"` 처럼 1-2자리 문자열이다.

### `AdjustedPrice` — 182-188행, `PriceChangeSign` — 191-203행

각각 차트 요청의 수정주가 여부, 응답의 전일대비기호.

### `_EXCHANGE_SUFFIX`, `exchange_stock_code` — 206-222행

위 데이터 흐름 참고. 접미 제거는 첫 `_` 기준이라 `"005930_XX"` 같은 모르는 접미도 떼어 낸다.

## 동시성·오류 처리

불변 상수와 순수 함수라 스레드 안전하다. 예외는 `exchange_stock_code` 의 `ValueError`(`Exchange(...)` 실패)와, `Exchange` 를 거친 뒤에는 일어나지 않는 `KeyError` 뿐이다. `stk_cd` 가 문자열이 아니면 `AttributeError`.

## 리뷰 소견

- [Low] `src/kiwoom_client/codes.py:44-56` — `str` mixin 이라 단일 멤버도 문자열처럼 **순회 가능**하다. `Sequence[StockListMarket | str]` 을 받는 API 에 리스트 대신 멤버 하나를 넘기면(`api.stock_list(StockListMarket.KOSDAQ)`) 값 `"10"` 이 `"1"`, `"0"` 두 글자로 쪼개져 두 시장 코드로 처리된다(`src/kiwoom_client/stocks.py` 리뷰 참고). Enum 정의 쪽 결함은 아니지만, 이 설계가 만드는 함정이라 `stocks.py`·`__init__.py` 쪽 인자 검사로 막는 편이 낫다.
- [Info] `src/kiwoom_client/codes.py:221` — `split("_", 1)` 은 모르는 접미도 조용히 제거한다. 문서("Any existing suffix on `stk_cd` is replaced")와 일치한다.
- [Info] `src/kiwoom_client/codes.py:209` — `exchange` 에 소문자(`"nxt"`)를 주면 `ValueError` 다. 대소문자 관용이 없는 것은 Enum 값 조회의 기본 동작이고 docstring 의 Raises 와 일치한다.

그 밖에는 특이 사항 없음. 값 자체의 정확성(예: `OrderType` 코드표)은 공식 명세와 대조하지 않았다 — 이 리뷰는 코드 구조만 본다.

## 관련 테스트

- `tests/test_codes.py` — Enum 별 값(`test_exchange`, `test_order_type`, `test_query_exchange`, `test_market`, `test_stock_list_market`, `test_adjusted_price_and_sign`), 값 중복 없음, `str`/`format` 이 원시 코드, JSON 직렬화, 값으로 조회, 실제 요청 본문에 원시 코드가 실리는지, `exchange_stock_code` 접미·기존 접미 교체·모르는 거래소, 최상위 재수출.
- `tests/test_stocks.py` — `StockListMarket` 을 `markets=[...]` 로 넘기는 경로.
- `tests/test_mcp_resources.py` — MCP 리소스가 코드표를 노출하는지.
- 공백: Enum 멤버 하나를 시퀀스 자리에 넘겼을 때의 동작에 대한 테스트는 없다.
