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

<p align="center"><sub>국내 REST 엔드포인트 182개, 조건검색 4종, 실시간 19종을 15개 모듈로 감쌌습니다. 타일 하나가 엔드포인트 하나입니다.</sub></p>

<p align="center">
  <img alt="데모 모드: 에이전트가 get_portfolio 로 포트폴리오를 요약하고 rebalance_plan 으로 리밸런싱 수량을 계산한 뒤 order_preview 로 주문 미리보기를 만드는 터미널 화면(가상 데이터, 주문 전송 없음)" src="https://raw.githubusercontent.com/younghwan91/kiwoom-client/main/docs/images/demo-mock.gif" width="100%">
</p>

<p align="center"><sub><b>데모 모드</b> — 실제 MCP 서버를 <code>--demo</code>(가상 데이터, 키 불필요)로 띄워 도구 호출을 재생했습니다. 주문은 나가지 않습니다.</sub></p>

## 빠른 시작

<!-- mcp-name: io.github.younghwan91/kiwoom-client (MCP 레지스트리 PyPI 소유 확인용, server.json 참고) -->

```bash
pip install kiwoom-client
kiwoom --demo quote 삼성전자                              # 키 없이 가상 시세 확인
uvx --from 'kiwoom-client[mcp]' kiwoom-client-mcp --demo  # 키 없이 MCP 서버 실행
```

```python
from kiwoom_client import KiwoomAPI

api = KiwoomAPI.from_env(is_mock=True)  # 키가 아직 없으면 KiwoomAPI.demo()
info = api.stock_info.basic_stock_info(stk_cd=api.stock_code("삼성전자"))
print(info["stk_nm"])
```

접근토큰은 첫 호출에서 자동 발급되며 만료 전에 갱신됩니다. 앱키는 [키움 REST API 포털](https://openapi.kiwoom.com)에서 받아 모의투자(`is_mock=True`)부터 시작하세요([키 발급 따라하기](https://younghwan91.github.io/kiwoom-client/api-key/)). Claude Code · Claude Desktop · Cursor · Codex · VS Code · Gemini CLI 연결과 `--spec-only` 모드는 [MCP 서버 문서](https://younghwan91.github.io/kiwoom-client/mcp/)와 [프롬프트 모음](https://younghwan91.github.io/kiwoom-client/prompts/)에 있습니다.

## 무엇을 하나

- **크로스 플랫폼 · sync/async**: REST 기반이라 Windows · macOS · Linux에서 COM/OCX 없이 동작하며, `KiwoomAPI`와 `AsyncKiwoomAPI`가 같은 엔드포인트를 제공합니다.
- **자동 토큰 · 속도 제어**: 토큰 발급·만료 전 갱신·401 재발급과 TR별 Rate Limiter(1 req/s, 버스트 2)를 내장했습니다.
- **연속조회 · 파싱 · 타입**: `paginate_rows()`·`request_all()`로 연속조회를 끝까지 받고, `to_dataframe()`·`to_ohlcv()`·`TypedKiwoomAPI`(303개 REST 응답 타입)를 지원합니다.
- **실시간 WebSocket**: 국내 19종 구독(PING·재연결·구독 복원)과 조건검색, 미국주식 실시간 4종(FE·FT·F4·F5)·조건검색(`create_websocket(market="us")`, 실서버 미검증)을 지원합니다.
- **미국주식 REST 121개**: 10개 모듈(`api.us.<모듈>`)로 제공합니다(실서버 미검증, MCP 미노출). `api.us.order`와 환전 신청(`ust31302`)은 실계좌에서 실제로 주문·환전합니다.
- **MCP 서버 · OpenAPI 3.1**: 15개 국내 모듈과 조건검색, 의도 도구, `--demo`·`--spec-only`, 실주문 opt-in 가드를 내장했고, 307개 TR의 [OpenAPI 3.1 레퍼런스](https://younghwan91.github.io/kiwoom-client/openapi/)를 제공합니다.

재무제표 쪽은 [fin-checkup](https://github.com/younghwan91/fin-checkup) 이 맡습니다 — DART 키 없이 재무비율 17개를 계산식과 함께 읽는 MCP 서버입니다.

## 공식 SDK와 무엇이 다른가

키움증권은 공식 저장소 [Kiwoom-REST-API](https://github.com/Kiwoom-Securities/Kiwoom-REST-API)와 CLI `kiwoomcli`(PyPI `kwcli`)를 냅니다. 같은 REST API를 호출하므로 함께 써도 됩니다.

| | 키움 공식 | kiwoom-client |
|---|---|---|
| 설치 · 파이썬 | `pip install kwcli`(CLI + `kiwoom` 패키지, pandas 필수) · 3.13+ | `pip install kiwoom-client`(pandas 선택) · 3.10+ |
| 호출 | `get_client().fetch_page(api_id=..., path=..., body=...)` | TR별 메서드와 `.pyi` 자동완성, sync · async |
| 키 없이 | API 스펙 검색 MCP | 가상 시세 · 종이 거래 데모, `--spec-only` MCP |
| 범위 | 337개 (미국주식 129 포함) | 국내주식 182개 + 미국주식 REST 121개(실서버 미검증) + 실시간 · 조건검색 + 미국주식 실시간 4종·조건검색(실서버 미검증) |

`kiwoomcli setup`으로 키체인에 저장한 키는 `pip install "kiwoom-client[keychain]"` 뒤 `KiwoomAPI.from_keychain(is_mock=True)`로 읽습니다. 자세한 비교와 `fetch_page` 코드 옮기기는 [공식 SDK와 비교](https://younghwan91.github.io/kiwoom-client/vs-official/)에 있습니다.

## 설치와 환경 설정

Python **3.10 이상**이 필요합니다. 선택 기능은 extra로 설치합니다.

```bash
pip install 'kiwoom-client[pandas]'    # to_dataframe() 포함
pip install 'kiwoom-client[mcp]'       # MCP 서버 포함
pip install 'kiwoom-client[keychain]'  # kiwoomcli setup 으로 저장한 키 읽기
```

- **`.env`와 환경변수**: 작업 폴더에 `.env`([`.env.example`](https://github.com/younghwan91/kiwoom-client/blob/main/.env.example))를 두고 `KIWOOM_APP_KEY`, `KIWOOM_APP_SECRET`, `KIWOOM_IS_MOCK=true`를 넣으면 `KiwoomAPI.from_env(".env", is_mock=True)`와 `kiwoom --env-file .env`가 읽습니다. 파일을 저절로 찾아 읽지는 않으며, MCP 서버에는 클라이언트 설정의 `env`나 아래 프로필로 키를 넘깁니다.
- **여러 계좌 프로필**: `kiwoom profiles add paper --env-file ... --mock`으로 계좌별 프로필을 등록하고 `KiwoomAPI.from_profile("paper", is_mock=True)`, `kiwoom --profile paper`, `kiwoom-client-mcp --profile paper`로 골라 씁니다([프로필 안내](https://younghwan91.github.io/kiwoom-client/api-key/#계좌가-여럿이면-프로필)).
- **조회 CLI와 설정 점검**: `kiwoom --env-file .env --mock quote 삼성전자`로 시세를 확인하고, `uvx --from 'kiwoom-client[mcp]' kiwoom-client-mcp doctor`로 MCP 설정을 점검합니다.

실전/모의 URL, 생성자 인자(`rate_limit`, `token_cache`, `validate_params`), 환경변수 전체 표는 [사용 가이드 — 주요 설정 값](https://younghwan91.github.io/kiwoom-client/guide/#주요-설정-값)과 [ARCHITECTURE.md](https://github.com/younghwan91/kiwoom-client/blob/main/ARCHITECTURE.md#환경변수)에 있습니다.

## 주의 사항

- **기본값은 실전투자 서버입니다**: `KiwoomAPI(...)`의 기본값은 `is_mock=False`입니다. 파이썬 직접 호출에는 주문 가드가 없으므로 테스트할 때는 `is_mock=True`를 넘기세요.
- **모의투자는 KRX만 지원합니다**: 실전투자와 모의투자의 앱키·시크릿키는 서로 다르므로 `is_mock`과 맞춰야 합니다.
- **미국주식(`api.us.*`)은 실서버 미검증입니다**: REST 121개와 실시간(`/api/us/websocket`, `create_websocket(market="us")` — FE·FT·F4·F5, 조건검색)은 키움 공식 명세 기준이며 실서버 응답으로 확인하지 않았습니다. MCP 서버는 미국주식을 내놓지 않습니다.
- **WebSocket REAL 항목 필드명은 미확정입니다**: LOGIN · PING · REG 응답은 실서버에서 확인했으나 `item`/`values` 필드명은 장중 검증이 필요합니다.
- **MCP 실주문 가드**: 실전 서버에서는 `KIWOOM_MCP_ALLOW_LIVE_ORDERS=true`를 켜기 전까지 주문 도구가 등록되지 않으며, 켠 뒤에도 `order_preview` 확인 토큰·한도·허용 종목·중복 방지가 동작합니다([실주문 가드](https://younghwan91.github.io/kiwoom-client/mcp/#실주문-가드)). 공식 MCP·플러그인 주문까지 막으려면 [kiwoom-order-guard](https://github.com/younghwan91/kiwoom-order-guard)를 함께 쓰세요.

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
| [사용 가이드](https://younghwan91.github.io/kiwoom-client/guide/) | 계좌·주문, 호가단위, asyncio, DataFrame, WebSocket, 연속조회, Rate Limit, 주요 설정 값, 아키텍처, FAQ |
| [키 발급 따라하기](https://younghwan91.github.io/kiwoom-client/api-key/) | API 신청, IP 등록, 모의투자 키, 여러 계좌 프로필, 자주 나는 오류 |
| [엔드포인트 전체 목록](https://younghwan91.github.io/kiwoom-client/endpoints/) | 국내 182개·미국주식 121개 REST 메서드의 api_id·URL·한글 TR 이름 |
| [OpenAPI 3.1 레퍼런스](https://younghwan91.github.io/kiwoom-client/openapi/) | REST TR 307개의 OpenAPI 3.1 명세(`openapi.json`)와 Redoc 레퍼런스 |
| [MCP 서버](https://younghwan91.github.io/kiwoom-client/mcp/) | Claude Code · Desktop · Cursor · Codex · VS Code · Gemini CLI 설정, 도구 목록, 실주문 가드 |
| [편의 기능](https://younghwan91.github.io/kiwoom-client/convenience/) | 종목 검색, 코드값 상수, 조회 전용 CLI(`kiwoom call`), 로깅·타임아웃 |
| [Cookbook](https://younghwan91.github.io/kiwoom-client/cookbook/) | 바로 실행할 수 있는 모의투자 레시피 10선 |
| [왜 kiwoom-client 인가](https://younghwan91.github.io/kiwoom-client/why/) · [공식 SDK와 비교](https://younghwan91.github.io/kiwoom-client/vs-official/) · [OpenAPI+에서 옮겨 오기](https://younghwan91.github.io/kiwoom-client/migration-from-openapi-plus/) | 비교와 전환 가이드 |
| [문제 해결](https://younghwan91.github.io/kiwoom-client/troubleshooting/) · [FAQ](https://younghwan91.github.io/kiwoom-client/faq/) | 에러 코드별 해결 방법과 자주 묻는 질문 |

## 기여 및 지원

- **버그 제보 및 기능 요청**: [GitHub Issues](https://github.com/younghwan91/kiwoom-client/issues)에서 접수합니다.
- **기여 안내**: 개발 환경과 테스트 규칙은 [CONTRIBUTING.md](https://github.com/younghwan91/kiwoom-client/blob/main/CONTRIBUTING.md)를 확인하세요.
- **보안 제보**: 실주문 가드 우회나 키 유출 문제는 [SECURITY.md](https://github.com/younghwan91/kiwoom-client/blob/main/SECURITY.md)의 비공개 경로로 알려주세요.

## 라이선스

[MIT](https://github.com/younghwan91/kiwoom-client/blob/main/LICENSE) — 키움증권과 무관한 비공식 오픈소스 프로젝트입니다. "키움"·"Kiwoom"은 키움증권(주)의 상표이며, 이 프로젝트는 키움증권이 공개한 REST API를 호출하는 클라이언트일 뿐입니다.

함께 배포하는 TR 카탈로그(`kiwoom_client/spec/catalog.json`)는 키움증권 공식 명세(Apache License 2.0)를 변환한 것이라 원본 [`LICENSE`](https://github.com/younghwan91/kiwoom-client/blob/main/src/kiwoom_client/spec/LICENSE)·[`NOTICE`](https://github.com/younghwan91/kiwoom-client/blob/main/src/kiwoom_client/spec/NOTICE)를 같이 싣습니다([출처](https://github.com/younghwan91/kiwoom-client/blob/main/src/kiwoom_client/spec/SOURCE.md)).

<sub>만든 사람: [채영환 (@younghwan91)](https://github.com/younghwan91) · [quant-airflow](https://github.com/younghwan91/quant-airflow)에서 매일 사용 중</sub>
