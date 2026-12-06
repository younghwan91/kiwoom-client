# `src/kiwoom_client/mcp/__init__.py` — 코드 리뷰·데이터 흐름 명세

## 역할

`kiwoom_client.mcp` 서브패키지의 표식이다. 파일 전체가 모듈 docstring 한 줄(`"""MCP (Model Context Protocol) stdio server for the Kiwoom REST API."""`, `src/kiwoom_client/mcp/__init__.py:1`)이다. 아무것도 import 하거나 재export 하지 않으므로, `import kiwoom_client.mcp` 는 `mcp` 패키지 없이도 성공한다. 이 성질 덕분에 `kiwoom_client.mcp.cli`·`.modes`·`.toolsets`·`.guard` 처럼 `mcp` 를 쓰지 않는 하위 모듈을 extra 설치 없이 import 할 수 있다.

## 공개 인터페이스

| name | kind | signature | returns | raises |
|---|---|---|---|---|
| (없음) | — | — | — | — |

## 데이터 흐름

없음. import 시 부수 효과 없음(네트워크·파일·env·로깅 없음).

## 의존 관계

- import: 없음.
- 이 패키지를 import 하는 곳: 하위 모듈 import 시 암묵적으로 로드된다 — `pyproject.toml` 의 `kiwoom-client-mcp = "kiwoom_client.mcp.cli:main"`, `mcpb/src/server.py`, `scripts/demo_mock_session.py`, `scripts/gen_docs.py`, `scripts/make_social.py`, 다수 테스트.

## 함수·클래스별 상세

해당 없음.

## 동시성·오류 처리

해당 없음.

## 리뷰 소견

특이 사항 없음. `mcp` 를 import 하는 모듈을 여기서 재export 하지 않는 현재 형태가 "`--help`·`config` 는 `mcp` extra 없이 동작" 이라는 CLI 요구(`src/kiwoom_client/mcp/cli.py:12-16`)의 전제다. 이 파일에 서버 심볼을 재export 하는 변경은 그 요구를 깨뜨린다.

## 관련 테스트

- `tests/test_mcp_cli.py` `test_help_and_config_work_without_the_mcp_package` — `mcp` 없이 서브패키지·CLI import 가 되는지 간접 검사.
- `tests/test_mcp_packaging.py` — 콘솔 스크립트 경로.
- 공백: 특이 사항 없음.
