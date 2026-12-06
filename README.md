<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/younghwan91/kiwoom-client/main/docs/images/brand/wordmark-dark.svg">
  <img alt="kiwoom-client" src="https://raw.githubusercontent.com/younghwan91/kiwoom-client/main/docs/images/brand/wordmark-light.svg" height="56">
</picture>

# kiwoom-client

**키움 REST API, 파이썬과 AI 에이전트로.**

OpenAPI+의 COM/OCX 없이 Windows · macOS · Linux 어디서나 동작하는 비공식 오픈소스 클라이언트입니다.

[![PyPI version](https://img.shields.io/pypi/v/kiwoom-client)](https://pypi.org/project/kiwoom-client/)
[![Python](https://img.shields.io/pypi/pyversions/kiwoom-client)](https://pypi.org/project/kiwoom-client/)
[![CI](https://github.com/younghwan91/kiwoom-client/actions/workflows/ci.yml/badge.svg)](https://github.com/younghwan91/kiwoom-client/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/github/license/younghwan91/kiwoom-client)](https://github.com/younghwan91/kiwoom-client/blob/main/LICENSE)

[문서 사이트](https://younghwan91.github.io/kiwoom-client/) · [사용 가이드](https://younghwan91.github.io/kiwoom-client/guide/) · [엔드포인트](https://younghwan91.github.io/kiwoom-client/endpoints/) · [English](https://github.com/younghwan91/kiwoom-client/blob/main/README.en.md)

</div>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/younghwan91/kiwoom-client/main/docs/images/hero-dark.png">
  <img alt="kiwoom-client가 감싼 키움 REST 엔드포인트 182개와 WebSocket 호출 23개를 도메인별 타일로 그린 모자이크" src="https://raw.githubusercontent.com/younghwan91/kiwoom-client/main/docs/images/hero-light.png" width="100%">
</picture>

<p align="center"><sub>REST 엔드포인트 182개, 조건검색 4종, 실시간 19종을 15개 모듈로 감쌌습니다. 타일 하나가 엔드포인트 하나입니다.</sub></p>

<p align="center">
  <img alt="데모 모드: 에이전트가 get_portfolio 로 포트폴리오를 요약하고 rebalance_plan 으로 리밸런싱 수량을 계산한 뒤 order_preview 로 주문 미리보기를 만드는 터미널 화면(가상 데이터, 주문 전송 없음)" src="https://raw.githubusercontent.com/younghwan91/kiwoom-client/main/docs/images/demo-mock.gif" width="100%">
</p>

<p align="center"><sub><b>데모 모드</b> — 진짜 MCP 서버를 `--demo`(가상 데이터, 키 불필요)로 띄우고 도구 호출을 스크립트로 재생했습니다. 주문은 나가지 않습니다.</sub></p>

```bash
uvx --from 'kiwoom-client[mcp]' kiwoom-client-mcp            # MCP 서버 시작 (KIWOOM_APP_KEY·KIWOOM_APP_SECRET 필요)
uv run --extra mcp python scripts/demo_mock_session.py      # 위 데모를 키 없이 재생 (레포 루트)
```

## 빠른 시작

```bash
pip install kiwoom-client
```

```python
from kiwoom_client import KiwoomAPI

api = KiwoomAPI.from_env(is_mock=True)  # KIWOOM_APP_KEY·KIWOOM_APP_SECRET 환경변수 (.env 는 from_env(".env"))

info = api.stock_info.basic_stock_info(stk_cd=api.stock_code("삼성전자"))  # 종목명 → 005930
chart = api.chart.stock_daily_chart(stk_cd="005930", base_dt="20260326", upd_stkpc_tp="1")  # 일봉
print(info["stk_nm"])
```

접근토큰은 첫 호출에서 자동 발급되며 만료 전에 갱신됩니다. 앱키·시크릿키는 [키움 REST API 포털](https://openapi.kiwoom.com)에서 발급받고, 처음에는 모의투자(`is_mock=True`)로 시작하세요. 키가 아직 없으면 `KiwoomAPI.demo()` 로 먼저 써 볼 수 있습니다([데모 모드](https://younghwan91.github.io/kiwoom-client/mcp/#데모-모드-키-없이-체험) — 가상 데이터이고 어디에도 연결하지 않습니다).

### AI 에이전트에서 (MCP)

<!-- mcp-name: io.github.younghwan91/kiwoom-client (MCP 레지스트리 PyPI 소유 확인용, server.json 참고) -->

[uv](https://docs.astral.sh/uv/)가 있으면 설치 없이 한 줄로 띄웁니다.

```bash
uvx --from 'kiwoom-client[mcp]' kiwoom-client-mcp
```

Claude Code 에는 이렇게 붙입니다(키는 모의투자 키, `KIWOOM_IS_MOCK=true`).

```bash
claude mcp add kiwoom -e KIWOOM_APP_KEY=YOUR_APP_KEY -e KIWOOM_APP_SECRET=YOUR_APP_SECRET \
  -e KIWOOM_IS_MOCK=true -- uvx --from 'kiwoom-client[mcp]' kiwoom-client-mcp
```

**키 없이 체험**(0.6.0부터): `--demo` 를 붙이면 계좌·앱키 없이 가상 시세·가상 계좌로 바로 동작합니다. 키움에 연결하지 않고 주문은 메모리 안의 종이 거래이며, 모든 응답에 가상 데이터 표시가 붙습니다(실제 시세가 아닙니다).

```bash
uvx --from 'kiwoom-client[mcp]' kiwoom-client-mcp --demo                         # 서버만 띄워 보기
claude mcp add kiwoom -- uvx --from 'kiwoom-client[mcp]' kiwoom-client-mcp --demo   # Claude Code 에 데모로 등록
```

<details>
<summary>Claude Desktop · Cursor · Codex 설정</summary>

**Claude Desktop** — `claude_desktop_config.json` 의 `mcpServers` 에 병합합니다.

```json
{
  "mcpServers": {
    "kiwoom": {
      "command": "uvx",
      "args": ["--from", "kiwoom-client[mcp]", "kiwoom-client-mcp"],
      "env": { "KIWOOM_APP_KEY": "YOUR_APP_KEY", "KIWOOM_APP_SECRET": "YOUR_APP_SECRET", "KIWOOM_IS_MOCK": "true" }
    }
  }
}
```

**Cursor** — 같은 JSON 을 `~/.cursor/mcp.json` 또는 `<프로젝트>/.cursor/mcp.json` 에 넣습니다.

**Codex** — `~/.codex/config.toml` 에 추가합니다.

```toml
[mcp_servers.kiwoom]
command = "uvx"
args = ["--from", "kiwoom-client[mcp]", "kiwoom-client-mcp"]
env = { KIWOOM_APP_KEY = "YOUR_APP_KEY", KIWOOM_APP_SECRET = "YOUR_APP_SECRET", KIWOOM_IS_MOCK = "true" }
```

`kiwoom-client-mcp config <claude-code|claude-desktop|cursor|codex|vscode|gemini-cli>` 가 같은 설정을 출력합니다.

</details>

이제 Claude Code에서 "삼성전자 지금 얼마야?"라고 물으면 시세를 조회합니다. 환경변수와 도구 목록은 [MCP 서버 문서](https://younghwan91.github.io/kiwoom-client/mcp/)를 참고하세요. 그대로 붙여 넣을 질문은 [프롬프트 모음](https://younghwan91.github.io/kiwoom-client/prompts/)에 있습니다.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/younghwan91/kiwoom-client/main/docs/images/demo-mcp-ko-dark.png">
  <img alt="예시 화면: MCP 클라이언트가 stock_info_basic_stock_info 도구로 삼성전자 시세를 조회하고, 실전투자 서버에서 매수를 요청하자 주문 도구가 등록돼 있지 않아 거절하는 대화" src="https://raw.githubusercontent.com/younghwan91/kiwoom-client/main/docs/images/demo-mcp-ko-light.png" width="100%">
</picture>

<p align="center"><sub>실서버를 호출하지 않고 만든 예시 화면입니다(시세 값은 가상). 실전투자 서버에서는 `KIWOOM_MCP_ALLOW_LIVE_ORDERS=true`를 켜기 전까지 주문 도구가 등록되지 않습니다.</sub></p>

## 무엇을 하나

- **크로스 플랫폼**: REST 기반이라 Windows · macOS · Linux와 헤드리스 서버에서 모두 동작합니다.
- **sync / async 동시 지원**: `KiwoomAPI`와 `AsyncKiwoomAPI`가 같은 엔드포인트를 제공합니다.
- **자동 토큰·속도 제어**: 토큰 발급·만료 전 갱신·401 재발급과 TR별 Rate Limiter(1 req/s, 버스트 2)를 내장했습니다.
- **자동 페이지네이션과 파싱**: `request_all()`이 연속조회를 끝까지 따라가고, `to_dataframe()`이 문자열 응답을 숫자로 바꿉니다.
- **실시간 WebSocket**: 체결·호가·잔고 등 19종 구독과 조건검색, PING 응답·재연결·구독 복원을 지원합니다. 미국주식 실시간 4종(FE·FT·F4·F5)과 조건검색은 `create_websocket(market="us")` 로 씁니다(실서버 미검증).
- **MCP 서버 내장**: 15개 모듈의 REST 엔드포인트 전부와 조건검색 4종, 실전 주문 opt-in 가드를 제공합니다.
- **미국주식 REST 121개**: 키움 공식 명세의 미국주식 TR(`usa*`·`ust*`)을 `api.us.<모듈>` 로 감쌌습니다(계좌·종목정보·시세·차트·주문·순위·업종·투자정보·관심종목·환전). **실서버 미검증**이며 MCP 도구로는 내놓지 않습니다. `api.us.order` 와 환전 신청(`ust31302`)은 실계좌에서 실제로 주문·환전합니다.

## 공식 SDK와 무엇이 다른가

키움증권은 공식 저장소 [Kiwoom-REST-API](https://github.com/Kiwoom-Securities/Kiwoom-REST-API)와 CLI `kiwoomcli`(PyPI `kwcli`)를 냅니다. 같은 REST API 를 부르므로 함께 써도 됩니다.

| | 키움 공식 | kiwoom-client |
|---|---|---|
| 설치 · 파이썬 | `pip install kwcli`(CLI + `kiwoom` 패키지, pandas 필수) · 3.13+ | `pip install kiwoom-client`(pandas 선택) · 3.10+ |
| 호출 | `get_client().fetch_page(api_id=..., path=..., body=...)` | TR별 메서드와 `.pyi` 자동완성, sync · async |
| 키 없이 | API 스펙 검색 MCP | 가상 시세 · 종이 거래 데모 |
| 범위 | 337개 (미국주식 129 포함) | 국내주식 182개 + 미국주식 REST 121개(실서버 미검증) + 실시간 · 조건검색 + 미국주식 실시간 4종·조건검색(실서버 미검증) |

키움이 직접 관리하는 도구, 미국주식, 주문까지 되는 CLI 가 필요하면 공식 SDK 가 맞습니다. `kiwoomcli setup` 으로 키체인에 저장한 키는 `pip install "kiwoom-client[keychain]"` 뒤 `KiwoomAPI.from_keychain(is_mock=True)` 로 그대로 씁니다. 항목별 비교와 `fetch_page` 코드 옮기기는 [공식 SDK와 비교](https://younghwan91.github.io/kiwoom-client/vs-official/)에 있습니다.

## 설치와 환경 설정

Python **3.10 이상**이 필요합니다.

**1. 설치**

```bash
pip install kiwoom-client            # 기본
pip install 'kiwoom-client[pandas]'  # to_dataframe() 포함
pip install 'kiwoom-client[mcp]'     # MCP 서버 포함
pip install 'kiwoom-client[keychain]' # kiwoomcli setup 으로 저장한 키 읽기
uv add kiwoom-client                 # uv 프로젝트
```

**2. 키 준비** — 작업 폴더에 `.env` 를 만듭니다([`.env.example`](https://github.com/younghwan91/kiwoom-client/blob/main/.env.example) 참고). 키가 없으면 이 단계를 건너뛰고 데모로 실행하세요.

```bash
KIWOOM_APP_KEY=발급받은_앱키
KIWOOM_APP_SECRET=발급받은_시크릿키
KIWOOM_IS_MOCK=true
```

**3. 실행**

```bash
kiwoom --demo quote 삼성전자                     # 키 없이 가상 데이터로 시세 확인
kiwoom --env-file .env --mock quote 삼성전자     # 모의투자 키로 시세 확인 (조회 전용 CLI)
python my_script.py                              # KiwoomAPI.from_env(".env", is_mock=True) 를 쓰는 스크립트
uvx --from 'kiwoom-client[mcp]' kiwoom-client-mcp doctor   # MCP 서버 설정 점검 (서버는 띄우지 않음)
```

| 구분 | 실전투자 | 모의투자 |
|---|---|---|
| `is_mock` | `False` (기본값) | `True` |
| REST URL | `https://api.kiwoom.com` | `https://mockapi.kiwoom.com` |
| WebSocket URL | `wss://api.kiwoom.com:10000` | `wss://mockapi.kiwoom.com:10000` |

### 주요 설정 값

`KiwoomAPI(...)`·`AsyncKiwoomAPI(...)`·`from_env(...)` 가 받는 값입니다. 기본값으로도 동작합니다.

| 인자 | 기본값 | 뜻 |
|---|---|---|
| `is_mock` | `False` | `True` 면 모의투자 서버. **기본값은 실전 서버입니다** |
| `rate_limit` · `rate_burst` | `1.0` · `2` | TR별 초당 요청 수와 순간 허용량. `rate_limit=None` 이면 끕니다 |
| `max_retries` · `retry_backoff` | `3` · `1.1` | HTTP 429 · `return_code 5` 때 재시도 횟수와 대기 기준(초, 시도마다 늘어남) |
| `timeout` | `30` | API · 토큰 요청의 HTTP 타임아웃(초) |
| `expiry_margin` | `60` | 토큰 만료 몇 초 전에 새로 받을지 |
| `token_cache` | 없음 | 토큰을 저장할 JSON 파일(0600). 다음 실행이 같은 토큰을 다시 씁니다 |
| `validate_params` | `False` | `"warn"`·`"error"` 면 보내기 전에 요청 필드를 공식 명세와 대조합니다 |

| 환경변수 | 뜻 |
|---|---|
| `KIWOOM_APP_KEY` · `KIWOOM_APP_SECRET` | 앱키 · 시크릿키 (`from_env` 와 MCP 서버가 읽음) |
| `KIWOOM_IS_MOCK` | `true` 면 모의투자. 비우면 경고와 함께 실전 서버 |
| `KIWOOM_TOKEN_CACHE` | `from_env` 의 `token_cache` |
| `KIWOOM_MCP_*` | MCP 서버 모드 · 툴셋 · 주문 한도 · 감사 로그 — [MCP 서버 문서](https://younghwan91.github.io/kiwoom-client/mcp/) |

전체 목록과 각 값이 쓰이는 위치는 [ARCHITECTURE.md](https://github.com/younghwan91/kiwoom-client/blob/main/ARCHITECTURE.md#환경변수)에 있습니다.

## 프로젝트 구조

```text
src/kiwoom_client/
├── __init__.py      KiwoomAPI · AsyncKiwoomAPI
├── base.py          요청 · 재시도 · 속도 제한 · 오류 매핑
├── auth.py          토큰 발급 · 갱신 · 캐시
├── websocket.py     실시간 WebSocket
├── parsing.py       to_dataframe · to_ohlcv
├── domestic/        REST 모듈 15개 (TR 하나 = 메서드 하나)
├── overseas/        미국주식 REST 모듈 10개 — api.us.<모듈>
├── spec/            TR 요청 · 응답 필드 카탈로그와 검증
├── demo/            키 없는 가상 서버 (데모 모드)
└── mcp/             MCP 서버, 의도 도구, 주문 안전장치
tests/  examples/  docs/  scripts/  mcpb/
```

요청이 흐르는 경로, 모듈 의존 관계, 외부 인터페이스는 [ARCHITECTURE.md](https://github.com/younghwan91/kiwoom-client/blob/main/ARCHITECTURE.md)에 정리했습니다. 개발 환경과 테스트 명령은 [CONTRIBUTING.md](https://github.com/younghwan91/kiwoom-client/blob/main/CONTRIBUTING.md)에 있습니다.

## 주의 사항

- **기본값은 실전투자 서버입니다**: `KiwoomAPI(...)`의 기본값은 `is_mock=False`입니다. 파이썬 직접 호출에는 주문 가드가 없으므로 테스트 시 `is_mock=True`를 사용하세요.
- **모의투자는 KRX만 지원합니다**: 실전투자와 모의투자의 앱키·시크릿키는 서로 다르므로 `is_mock`과 맞춰야 합니다.
- **미국주식(`api.us.*`)은 실서버 미검증입니다**: 메서드와 필드는 키움 공식 명세에서 만들었고 실제 응답으로 확인하지 않았습니다. 미국주식 실시간(`/api/us/websocket`, `create_websocket(market="us")` — FE·FT·F4·F5, 조건검색 `api.us.condition_search`)도 실서버 미검증입니다. MCP 서버는 미국주식 실시간을 내놓지 않습니다.
- **WebSocket REAL 항목 필드명은 미확정입니다**: LOGIN · PING · REG 응답은 실서버에서 확인했으나 `item`/`values` 필드명은 장중 검증이 필요합니다.

## 주문 안전장치

- **MCP 서버**: 실전투자 서버에서는 `KIWOOM_MCP_ALLOW_LIVE_ORDERS=true` 를 켜기 전까지 주문 도구가 등록되지 않습니다. 켠 뒤에도 `order_preview` 확인 토큰·한도·허용 종목·중복 방지 같은 장치가 서버에서 동작합니다([실주문 가드](https://younghwan91.github.io/kiwoom-client/mcp/#실주문-가드)).
- **[kiwoom-order-guard](https://github.com/younghwan91/kiwoom-order-guard)**: 키움 공식 MCP·플러그인으로 내는 주문도 전송 전에 금액·종목·횟수를 검사하는 Claude Code 훅입니다. kiwoom-client 를 쓰지 않는 에이전트에도 붙일 수 있습니다.

## 같이 쓰면 좋은 것

| 레포 | 한 줄 소개 |
|---|---|
| [krx-news-client](https://github.com/younghwan91/krx-news-client) | DART 공시와 토스증권 뉴스를 한 스키마로 받는 파이썬 클라이언트 |
| [krx-fundamentals-client](https://github.com/younghwan91/krx-fundamentals-client) | DART·KRX·네이버의 기업 펀더멘탈을 Pydantic 모델로 돌려주는 라이브러리 |
| [fin-checkup](https://github.com/younghwan91/fin-checkup) | 상장사 재무제표 지표 17개를 계산식·경계값과 함께 신호등으로 보여 주는 MCP 서버 |
| [sector-flow](https://github.com/younghwan91/sector-flow) | 투자 주체별 순매매로 오늘 어느 섹터에 돈이 들고 났는지 한 장의 지도로 보여 줍니다 |

## 문서

| 문서 | 내용 |
|---|---|
| [사용 가이드](https://younghwan91.github.io/kiwoom-client/guide/) | 계좌·주문, 호가단위, asyncio, DataFrame, WebSocket, 연속조회, Rate Limit, 아키텍처, FAQ |
| [엔드포인트 전체 목록](https://younghwan91.github.io/kiwoom-client/endpoints/) | 국내 182개·미국주식 121개 REST 메서드의 api_id·URL·한글 TR 이름 |
| [MCP 서버](https://younghwan91.github.io/kiwoom-client/mcp/) | Claude Code · Cursor · Codex 설정, 도구 목록, 실주문 가드 |
| [편의 기능](https://younghwan91.github.io/kiwoom-client/convenience/) | 종목 검색, 코드값 상수, 조회 CLI, 로깅·타임아웃 |
| [왜 kiwoom-client 인가](https://younghwan91.github.io/kiwoom-client/why/) | OpenAPI+ · pykiwoom · 다른 REST 래퍼와 비교 |
| [공식 SDK와 비교](https://younghwan91.github.io/kiwoom-client/vs-official/) | 키움 공식 `kwcli` · `kiwoomcli` 와의 차이, 코드 · 키 옮기기 |
| [OpenAPI+에서 옮겨 오기](https://younghwan91.github.io/kiwoom-client/migration-from-openapi-plus/) | OCX 함수 · TR 코드의 REST 대응표 |
| [Cookbook](https://younghwan91.github.io/kiwoom-client/cookbook/) | 바로 실행할 수 있는 모의투자 레시피 모음 |
| [문제 해결](https://younghwan91.github.io/kiwoom-client/troubleshooting/) · [FAQ](https://younghwan91.github.io/kiwoom-client/faq/) | 에러 코드별 해결 방법과 자주 묻는 질문 |

## 기여 및 지원

- **버그 제보 및 기능 요청**: [GitHub Issues](https://github.com/younghwan91/kiwoom-client/issues)에서 접수합니다.
- **기여 안내**: 개발 환경과 테스트 규칙은 [CONTRIBUTING.md](https://github.com/younghwan91/kiwoom-client/blob/main/CONTRIBUTING.md)를 확인하세요.
- **보안 제보**: 실주문 가드 우회나 키 유출 문제는 [SECURITY.md](https://github.com/younghwan91/kiwoom-client/blob/main/SECURITY.md)의 비공개 경로로 알려주세요.

## 라이선스

[MIT](https://github.com/younghwan91/kiwoom-client/blob/main/LICENSE) — 키움증권과 무관한 비공식 오픈소스 프로젝트입니다. "키움"·"Kiwoom"은 키움증권(주)의 상표이며, 이 프로젝트는 키움증권이 공개한 REST API를 호출하는 클라이언트일 뿐입니다.

함께 배포하는 TR 카탈로그(`kiwoom_client/spec/catalog.json`)는 키움증권 공식 명세(Apache License 2.0)를 변환한 것이라 원본 [`LICENSE`](https://github.com/younghwan91/kiwoom-client/blob/main/src/kiwoom_client/spec/LICENSE)·[`NOTICE`](https://github.com/younghwan91/kiwoom-client/blob/main/src/kiwoom_client/spec/NOTICE)를 같이 싣습니다([출처](https://github.com/younghwan91/kiwoom-client/blob/main/src/kiwoom_client/spec/SOURCE.md)).

<sub>만든 사람: [채영환 (@younghwan91)](https://github.com/younghwan91) · [quant-airflow](https://github.com/younghwan91/quant-airflow)에서 매일 사용 중</sub>
