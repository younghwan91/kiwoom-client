# `src/kiwoom_client/demo/__init__.py` — 코드 리뷰·데이터 흐름 명세

## 역할

데모 모드 패키지의 입구다. 키움 계좌·앱키·네트워크 없이 kiwoom-client 를 써 볼 수 있게 하는 부품을 한곳에서 내보낸다(`src/kiwoom_client/demo/__init__.py:1-11`). 모듈 docstring 이 패키지 전체의 약속을 적는다.

- `DemoBackend` 는 프로세스 안의 가짜 키움 REST 서버(`httpx.MockTransport`)다.
- 실제 종목명·코드에 결정론적 합성 데이터를 내며, **가격은 지어낸 것**이다. 모든 응답에 `"_demo": "가상 데이터 — 실제 시세·계좌가 아닙니다"` 가 붙는다.
- 주문은 메모리 안의 모의 체결이다.
- `DemoWebSocket` 은 실시간 소켓(0B 체결, 조건검색)을 같은 방식으로 흉내 낸다.
- 여기 있는 어떤 것도 소켓을 열지 않는다. 실키도, 실서버도, 모의투자 서버도 쓰지 않는다.

코드 자체는 재수출(re-export)뿐이다.

## 공개 인터페이스

`__all__` (`src/kiwoom_client/demo/__init__.py:25-35`):

| name | kind | 정의 위치 | 설명 |
|------|------|-----------|------|
| `DEFAULT_SEED` | 상수 `int` (7) | `src/kiwoom_client/demo/market.py:35` | 시드를 안 줄 때 쓰는 값 |
| `DEMO_BASE_URL` | 상수 `str` | `src/kiwoom_client/demo/backend.py:57` | 데모 클라이언트의 base URL(`.invalid`) |
| `DEMO_KEY` | 상수 `str` | `src/kiwoom_client/demo/backend.py:52` | `"_demo"` |
| `DEMO_NOTICE` | 상수 `str` | `src/kiwoom_client/demo/backend.py:53` | 가상 데이터 고지문 |
| `UNIVERSE` | 상수 `tuple[DemoStock, ...]` | `src/kiwoom_client/demo/market.py:59-80` | 데모 종목 20개 |
| `DemoBackend` | 클래스 | `src/kiwoom_client/demo/backend.py:108` | 가짜 REST 서버 |
| `DemoRefusal` | 예외 | `src/kiwoom_client/demo/backend.py:104` | 데모 서버의 거절 |
| `DemoStock` | frozen dataclass | `src/kiwoom_client/demo/market.py:41` | 종목 한 개 |
| `DemoWebSocket` | 클래스 | `src/kiwoom_client/demo/websocket.py:227` | 가짜 WebSocket |

시그니처·반환·예외는 각 정의 모듈의 리뷰 문서(`backend.py.md`, `market.py.md`, `websocket.py.md`)에 있다. 이 파일은 함수를 정의하지 않으므로 직접 던지는 예외가 없다. import 시 실패할 수 있는 것은 의존 모듈 import(`httpx`, `websockets`)뿐이다.

## 데이터 흐름

1. `import kiwoom_client.demo` 가 `backend` → (그 안에서 `market`, `paper`, `spec`, `tick_size`) → `market` → `websocket`(그 안에서 `kiwoom_client.websocket`, `websockets`) 순으로 모듈을 불러온다(`:15-23`).
2. 이름을 묶어 `__all__` 로 내보낸다.
3. 부수효과는 모듈 import 뿐이다. 상태·네트워크·파일·환경변수 접근이 없다. 합성 데이터는 `DemoBackend` 를 만들고 요청이 들어올 때 처음 계산된다(`lru_cache`).

이 패키지는 일반 클라이언트 경로에서 import 되지 않는다. `KiwoomAPI.demo()`/`AsyncKiwoomAPI.demo()` 가 함수 안에서 지연 import 하고(`src/kiwoom_client/__init__.py:258`, `:481`), MCP 서버도 데모 표식이 필요할 때만 함수 안에서 import 한다(`src/kiwoom_client/mcp/server.py:257`). 그래서 실키로 쓰는 사용자는 데모 코드를 메모리에 올리지 않는다.

## 의존 관계

- import(패키지): `kiwoom_client.demo.backend`(`DEMO_BASE_URL`, `DEMO_KEY`, `DEMO_NOTICE`, `DemoBackend`, `DemoRefusal`), `kiwoom_client.demo.market`(`DEFAULT_SEED`, `UNIVERSE`, `DemoStock`), `kiwoom_client.demo.websocket`(`DemoWebSocket`).
- 이 패키지를 import 하는 곳(Grep): `src/kiwoom_client/__init__.py:258`, `:481`(`DEMO_BASE_URL`, `DemoBackend`), `src/kiwoom_client/mcp/server.py:257`(`DEMO_KEY`, `DEMO_NOTICE`). `src/kiwoom_client/_redact.py:37` 은 `DEMO_BASE_URL` 을 주석으로만 참조한다. 테스트: `tests/test_demo_backend.py`, `tests/test_demo_paper.py`, `tests/test_demo_websocket.py`, `tests/test_demo_entry.py` 등.

## 함수·클래스별 상세

정의된 함수·클래스가 없다. 재수출 목록은 위 표와 같다. `PaperAccount`, `PaperBook`, `Market`, `DemoConnection`, 서식 함수(`signed` 등)는 내보내지 않으며, 필요하면 하위 모듈에서 직접 import 해야 한다(테스트가 그렇게 한다: `tests/test_demo_websocket.py:10`).

## 동시성·오류 처리

해당 없음. import 순서상 `backend` 가 `websocket` 보다 먼저 불려야 하는데(`websocket.py` 가 `backend` 의 이름을 import 한다), `backend` 는 `websocket` 을 함수 안에서만 지연 import 하므로(`src/kiwoom_client/demo/backend.py:162`) 순환 import 가 생기지 않는다.

## 리뷰 소견

1. [Info] `src/kiwoom_client/demo/__init__.py:15-23` — 패키지를 import 하면 `websockets` 와 `kiwoom_client.websocket` 까지 즉시 불러온다. REST 만 쓰는 데모(`KiwoomAPI.demo()`)에도 그 비용이 들지만, `websockets` 는 패키지의 필수 의존이라 실패할 일은 없다.
2. [Info] `src/kiwoom_client/demo/__init__.py:5-6` — docstring 의 "every response carries `_demo`" 약속은 REST(`src/kiwoom_client/demo/backend.py:213`)와 WebSocket 프레임(`src/kiwoom_client/demo/websocket.py:108`) 모두에서 지켜진다. 이를 확인하는 테스트도 있다(`tests/test_demo_backend.py:69`, `tests/test_demo_websocket.py:58`).

그 밖에 특이 사항 없음.

## 관련 테스트

- `tests/test_demo_backend.py`, `tests/test_demo_websocket.py`, `tests/test_demo_paper.py`, `tests/test_demo_entry.py`: 이 패키지에서 `DEMO_KEY`, `DEMO_NOTICE`, `DEMO_BASE_URL`, `DemoBackend`, `DemoWebSocket` 을 import 해 쓴다.
- `tests/demo_support.py`: 네트워크 차단 픽스처.
- 빈틈: `__all__` 목록 자체를 고정하는 테스트는 없다(재수출 이름이 빠지면 위 테스트들의 import 가 깨지는 것으로 간접 확인된다).
