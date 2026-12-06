---
seo_title: "키움 공식 SDK(kwcli·kiwoomcli)와 kiwoom-client 비교 — 언제 무엇을 쓰나"
description: "키움증권 공식 저장소 Kiwoom-REST-API(PyPI kwcli, CLI kiwoomcli)와 kiwoom-client 를 설치·호출 방식·파이썬 버전·비동기·실시간·키 저장·미국주식 기준으로 사실대로 비교하고, fetch_page 코드와 kiwoomcli setup 키를 옮기는 방법을 정리했습니다."
---

# 공식 SDK와 무엇이 다른가

키움증권은 [Kiwoom-Securities/Kiwoom-REST-API](https://github.com/Kiwoom-Securities/Kiwoom-REST-API)에서 공식 파이썬
런타임(`kiwoom`), CLI `kiwoomcli`(PyPI 패키지 `kwcli`), MCP 서버 2종, API 스펙과 예제를 냅니다. kiwoom-client 는 같은
키움 REST API 를 감싼 **비공식** 라이브러리입니다. 둘 다 같은 서버에 같은 앱키로 붙으므로, 하려는 일에 맞는 쪽을 고르거나
함께 쓰면 됩니다.

이 페이지의 공식 쪽 내용은 2026-12-07 기준 공식 저장소(`main`)와 PyPI `kwcli` 1.0.3 에서 확인했습니다. 바뀔 수 있으니
고르기 전에 공식 저장소도 확인하세요.

## 한눈에

| 항목 | 키움 공식 (`kiwoom` · `kwcli`) | kiwoom-client |
|---|---|---|
| 누가 관리하나 | 키움증권 | 개인 오픈소스 (키움증권과 무관) |
| 파이썬 | 3.13 이상 | 3.10 이상 |
| 설치 | `pip install kwcli` (CLI 와 함께 파이썬 패키지 `kiwoom` 이 깔립니다. pandas 3 이상 등이 필수 의존). README 는 파이썬 사용에 저장소 클론 후 `uv sync` 를 안내합니다 | `pip install kiwoom-client` (필수 의존은 httpx 등 최소, pandas 는 선택) |
| 호출 방식 | `get_client().fetch_page(api_id=..., path=..., body=...)` — api_id 와 URL 을 직접 넘깁니다 | TR 하나에 메서드 하나(`api.stock_info.basic_stock_info(...)`), `.pyi` 스텁으로 필드 자동완성 |
| 동기·비동기 | REST 는 동기(`requests`), WebSocket 은 asyncio | `KiwoomAPI`·`AsyncKiwoomAPI` 가 같은 메서드를 가집니다 |
| 호출 속도 | 클라이언트 쪽 조절 없이 간격을 두라고 안내 | TR별 레이트 리미터(약 1 req/s, 버스트 2)와 429 재시도 내장 |
| 실시간 | WebSocket 클라이언트, FID→한글 필드명 디코더 | `KiwoomWebSocket`, `named=True` 로 한글 필드명, 재연결·구독 복원 |
| 응답 가공 | 예제가 `pandas.DataFrame` 으로 출력 | `to_dataframe()`·`to_number()`·`to_ohlcv()` 를 라이브러리 함수로 제공 |
| 키 저장 | `kiwoomcli setup` 이 OS 키체인에 저장 | 환경변수·`.env`, 그리고 `from_keychain()` 으로 공식 키체인 항목을 읽기 |
| 키 없이 써 보기 | `kiwoom-spec-mcp` 로 API 스펙 검색·예제 코드 | `KiwoomAPI.demo()`·`kiwoom --demo`·`kiwoom-client-mcp --demo` — 가상 시세와 종이 거래 |
| 다루는 API | 337개 (국내주식 206 · 미국주식 129 · OAuth 2) | 국내주식 REST 182개 · 조건검색 4종 · 실시간 19종 · 미국주식 REST 121개(`api.us.*`, 실서버 미검증) · 미국주식 실시간 4종·조건검색 4종(`create_websocket(market="us")`, 실서버 미검증) |
| 예제 | 함수명 기반 예제 362개, Postman 컬렉션 | [쿡북](cookbook/index.md)·[튜토리얼](tutorials/condition-alert-bot.md), 문서 코드를 테스트가 실행 |
| 라이선스 | Apache-2.0 (`LICENSE.md`·`NOTICE`, "키움" 상표는 제외) | MIT |

## 공식 SDK가 더 나은 경우

- **키움증권이 직접 관리하는 도구**가 필요할 때. API 스펙의 정본에 가장 가깝습니다.
- 실서버로 **검증된** 미국주식 호출·실시간이 필요할 때. kiwoom-client 는 미국주식 REST 121개와 실시간(FE·FT·F4·F5)·조건검색을 감쌌지만 실서버 검증 전입니다.
- **터미널에서 조회·주문까지** 하는 CLI 가 필요할 때. kiwoom-client 의 `kiwoom` CLI 는 조회 전용입니다.
- **키를 파일에 두지 않는 것**이 중요할 때. 공식 CLI 는 처음부터 OS 키체인에 저장합니다. kiwoom-client 는 키를 저장하지 않고,
  공식 CLI 가 저장한 것을 읽을 수만 있습니다(아래).

## kiwoom-client 가 맞는 경우

- 파이썬 3.10~3.12 환경이거나, pandas 같은 무거운 의존 없이 가볍게 설치하고 싶을 때.
- api_id·URL 을 외우지 않고 메서드 이름과 자동완성으로 TR 을 부르고 싶을 때.
- 여러 TR 을 `asyncio.gather` 로 동시에 부르면서 TR별 호출 한도를 라이브러리가 지켜 주길 바랄 때.
- 키 발급 전에 가상 시세·종이 거래로 코드를 먼저 돌려 보고 싶을 때.

## 공식 코드에서 옮겨 오기

### `fetch_page(...)` → 메서드 호출

공식 SDK 에서는 api_id 와 URL 을 직접 넘깁니다.

<!-- docs-test: skip -->
```python
from kiwoom import get_client

res = get_client().fetch_page(api_id="ka10001", path="/api/dostk/stkinfo", body={"stk_cd": "005930"})
```

kiwoom-client 에서는 같은 TR 이 메서드 하나입니다. 요청 필드 이름(`stk_cd`)은 키움 가이드와 같습니다.

```python
from kiwoom_client import KiwoomAPI

api = KiwoomAPI.from_keychain(is_mock=True)  # kiwoomcli setup 으로 저장한 모의투자 키
info = api.stock_info.basic_stock_info(stk_cd="005930")  # ka10001
print(info["stk_nm"])
```

api_id 로 메서드를 찾으려면 [엔드포인트 전체 목록](endpoints.md)을 보세요. 아직 감싸지 않은 TR 은
`api._client.request("/api/dostk/stkinfo", "ka10001", {"stk_cd": "005930"})` 처럼 저수준으로 보낼 수 있습니다.
연속조회는 `fetch_page`·`iterate_pages` 대신 `cont_yn="Y", next_key=...` 를 넘기거나 `api._client.request_all(...)` 을 씁니다.

### `kiwoomcli setup` 으로 저장한 키 쓰기

`kiwoomcli setup` 을 마쳤다면 키를 다시 꺼내 `.env` 에 적을 필요가 없습니다. `keychain` 추가 설치 후
`from_keychain()` 이 같은 OS 키체인 항목을 읽습니다(쓰거나 지우지는 않습니다).

```bash
pip install "kiwoom-client[keychain]"   # keyring + platformdirs
```

```python
from kiwoom_client import KiwoomAPI

api = KiwoomAPI.from_keychain(profile="모의계좌", is_mock=True)  # setup 때 입력한 계좌 별칭
```

| 부르는 법 | 읽는 항목 |
|---|---|
| `from_keychain(profile="별칭")` | 그 별칭의 키. 서버(모의/실전)는 공식 `settings.json` 에서 읽고, `is_mock` 을 함께 넘기면 일치하는지 검사합니다 |
| `from_keychain(is_mock=True)` | 서버별 항목(`kiwoom-demo`), 없으면 같은 서버의 현재 별칭 또는 유일한 별칭 — 기본값으로 setup 한 `모의계좌` 도 여기서 찾습니다 |
| `from_keychain()` | `kiwoomcli` 의 현재 별칭(`kiwoomcli setup` 이 마지막으로 고른 것). 모의투자 별칭일 때만 — 실전은 `profile=` 이나 `is_mock=False` 로 직접 지정 |

- 어느 키인지 정할 수 없으면 실전 서버로 짐작하지 않고 `KiwoomKeychainError` 를 냅니다. `keyring` 이 없거나 키체인을 쓸 수
  없거나 항목이 없을 때도 같은 예외이고, 메시지에 키·시크릿은 들어가지 않습니다.
- 공식 SDK 의 `KIWOOM_PROFILE`·`KIWOOM_MODE` 환경변수는 읽지 않습니다 — 별칭과 서버는 인자로만 정합니다.
- 키체인을 쓸 수 없는 서버·도커에서는 지금처럼 [`from_env()`](api-key.md) 를 쓰세요.

## 함께 쓰기

둘은 같은 키움 REST API 를 부르므로 한 컴퓨터에서 함께 써도 됩니다. 예를 들어 키 저장과 터미널 조회는 `kiwoomcli` 로,
파이썬 봇은 kiwoom-client 로 짤 수 있습니다. 같은 앱키로 토큰을 따로 받으면 앞서 받은 토큰이 무효가 될 수 있으니,
여러 프로세스가 동시에 돌 때는 토큰 공유([`token_cache`](guide.md#토큰을-프로세스끼리-나눠-쓰기))나 실행 시각을 조정하세요.

다른 파이썬 라이브러리·MCP 서버와의 비교는 [왜 kiwoom-client 인가](why.md)에 있습니다.
