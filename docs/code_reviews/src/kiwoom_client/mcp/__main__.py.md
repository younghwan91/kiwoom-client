# `src/kiwoom_client/mcp/__main__.py` — 코드 리뷰·데이터 흐름 명세

## 역할

`python -m kiwoom_client.mcp` 진입점이다. `kiwoom-client-mcp` 콘솔 스크립트와 똑같이 `kiwoom_client.mcp.cli.main()` 을 호출한다(`src/kiwoom_client/mcp/__main__.py:3-5`). 콘솔 스크립트가 PATH 에 없는 환경(가상환경 안에서 모듈로 실행, 일부 MCP 클라이언트 설정)에서 쓰인다.

## 공개 인터페이스

| name | kind | signature | returns | raises |
|---|---|---|---|---|
| (모듈 실행) | 스크립트 | `python -m kiwoom_client.mcp [args]` | — | `SystemExit`(cli 가 정한 코드) |

## 데이터 흐름

1. `from kiwoom_client.mcp.cli import main` (`__main__.py:3`).
2. `main()` (`__main__.py:5`) — 인자는 `sys.argv` 에서 argparse 가 읽는다. 이후 흐름(설정 해석, 키 확인, 실주문 가드 판정, 서버 기동)은 `cli.py`·`server.py` 리뷰 참고.

부수 효과: `cli.main` 의 부수 효과 전부(stdio 서버, 네트워크, 감사 로그 파일 등).

## 의존 관계

- import: `kiwoom_client.mcp.cli.main`.
- 이 모듈을 import 하는 곳: 없음(`python -m` 전용). `tests/test_mcp_cli.py` `test_module_entry_point_runs` 가 서브프로세스로 실행한다.

## 함수·클래스별 상세

해당 없음(최상위 호출 한 줄).

## 동시성·오류 처리

`cli.main` 에 위임.

## 리뷰 소견

1. [Info] `src/kiwoom_client/mcp/__main__.py:5` — `if __name__ == "__main__":` 가드 없이 최상위에서 `main()` 을 호출한다. `__main__.py` 의 관례라 `python -m` 에서는 문제없지만, 도구가 이 모듈을 import 하면(예: 문서 생성기의 모듈 순회) 서버가 실행된다. 현재 그런 import 는 없다.

## 관련 테스트

- `tests/test_mcp_cli.py` `test_module_entry_point_runs`.
- 공백: 특이 사항 없음.
