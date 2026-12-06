# `src/kiwoom_client/__main__.py` — 코드 리뷰·데이터 흐름 명세

## 역할

`python -m kiwoom_client` 진입점이다. 설치 스크립트 `kiwoom`(`pyproject.toml` 의 `[project.scripts]` → `kiwoom_client.cli:main`)과 똑같이 동작하도록 `kiwoom_client.cli.main()` 을 불러 그 반환값을 프로세스 종료 코드로 쓴다. 파일 전체가 7줄이다.

호출자: 파이썬 인터프리터(`-m` 실행). 패키지 안에서 이 모듈을 import 하는 곳은 없다.

## 공개 인터페이스

| name | kind | signature | returns | raises |
|------|------|-----------|---------|--------|
| (모듈 실행) | 스크립트 | `python -m kiwoom_client [args]` | 종료 코드(`cli.main()` 반환값: 0 성공, 1 오류, argparse 오류는 2) | `SystemExit` (항상) |

공개 함수·클래스·상수는 없다.

## 데이터 흐름

1. `src/kiwoom_client/__main__.py:5` — `kiwoom_client.cli.main` 을 import 한다. 이 import 는 `kiwoom_client/__init__.py` 를 먼저 실행하므로 패키지 전체(httpx, websockets, 15개 엔드포인트 모듈, `_registry`, `spec.validation` 등)가 로드된다.
2. `src/kiwoom_client/__main__.py:7` — `sys.exit(main())`. `main()` 은 `sys.argv[1:]` 를 argparse 로 읽고(`src/kiwoom_client/cli.py:330`), 결과 정수를 돌려준다.
3. 부수효과: 모두 `cli.main()` 의 것(표준 출력·표준 오류 출력, 환경변수·`.env` 읽기, 네트워크). 이 파일 자체는 상태를 갖지 않는다.

## 의존 관계

- import: `kiwoom_client.cli.main` (`src/kiwoom_client/__main__.py:5`), 표준 `sys`.
- 이 모듈을 import 하는 패키지 모듈: 없다(Grep 확인). `__main__` 은 `-m` 실행 전용이다.

## 함수·클래스별 상세

함수·클래스가 없다. 모듈 최상위 코드(`src/kiwoom_client/__main__.py:1-7`)만 있다.

- 1행: 모듈 docstring — "same as the `kiwoom` command".
- 3행: `import sys`.
- 5행: `from kiwoom_client.cli import main`.
- 7행: `sys.exit(main())` — `if __name__ == "__main__":` 가드 없이 최상위에서 실행된다. `-m` 실행 외의 경로로 이 모듈을 import 하면(예: `import kiwoom_client.__main__`) CLI 가 실행되고 `SystemExit` 이 난다. `__main__.py` 의 관례적 형태라 문제는 아니다.

## 동시성·오류 처리

동시성 없음. 예외 처리는 전부 `cli.main()` 이 한다(`src/kiwoom_client/cli.py:343` 이 `KiwoomError`, `LookupError`, `ValueError`, `OSError`, `httpx.HTTPError` 를 잡아 1을 돌려준다). 그 밖의 예외(예: `KeyboardInterrupt`, `RuntimeError`)는 traceback 과 함께 그대로 올라간다.

## 리뷰 소견

- [Info] `src/kiwoom_client/__main__.py:7` — 최상위 `sys.exit` 라 import 만 해도 CLI 가 돈다. `-m` 전용 파일의 일반적인 형태이고, 패키지 안에서 이 모듈을 import 하는 곳이 없어 실제 영향은 없다.

그 밖에는 특이 사항 없음.

## 관련 테스트

- `tests/test_cli.py` 의 `test_python_dash_m_help` — `python -m kiwoom_client --help` 를 서브프로세스로 실행해 종료 코드 0 과 도움말에 `quote`·`endpoints` 가 있는지 본다.
- `tests/test_console_encoding.py` — `python -m kiwoom_client --help`, `python -m kiwoom_client endpoints 체결` 을 cp949/cp1252 콘솔 인코딩에서 실행해 크래시가 없는지 본다.
- 나머지 `tests/test_cli.py`, `tests/test_demo_cli.py` 테스트는 `cli.main(argv)` 를 직접 부른다(이 파일은 거치지 않음).
- 공백: 오류 종료 코드(1)가 `-m` 경로로 그대로 전달되는지 확인하는 테스트는 없다. 서브프로세스 테스트는 모두 0 종료만 확인한다.
