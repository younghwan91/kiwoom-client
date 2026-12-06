# `src/kiwoom_client/_console.py` — 코드 리뷰·데이터 흐름 명세

## 역할

Windows 레거시 콘솔 코드페이지(한국어 Windows 의 cp949, 그 밖의 cp1252)에서 CLI 가 `UnicodeEncodeError` 로 죽지 않게 한다. 파이프·리다이렉트된 출력은 ANSI 코드페이지를 쓰는데, cp949 에는 `—`·`✓` 가 없고 cp1252 에는 한글이 없다. 기본 `errors="strict"` 대신 `errors="replace"` 로 바꿔 표현할 수 없는 글자를 `?` 로 찍게 한다(`src/kiwoom_client/_console.py:1-8`).

호출자: `kiwoom` CLI(`src/kiwoom_client/cli.py:329`)와 MCP CLI(`src/kiwoom_client/mcp/cli.py`, `tolerate_legacy_encoding` import). 둘 다 `main()` 첫 줄에서 부른다.

## 공개 인터페이스

| name | kind | signature | returns | raises |
|------|------|-----------|---------|--------|
| `tolerate_legacy_encoding` | function | `tolerate_legacy_encoding() -> None` | None | 없음(내부에서 `LookupError`, `ValueError`, `OSError` 를 삼킨다) |

모듈은 `_` 접두라 패키지 내부용이다. `__all__` 은 없다.

## 데이터 흐름

입력: 프로세스 전역 `sys.stdout`, `sys.stderr`.

1. `src/kiwoom_client/_console.py:24` — 두 스트림을 차례로 본다.
2. `src/kiwoom_client/_console.py:25-26` — `io.TextIOWrapper` 가 아니면 건너뛴다. pytest 캡처(`EncodedFile`/`CaptureIO`)나 사용자가 바꿔 끼운 스트림, MCP stdio 전송이 쓰는 바이너리 버퍼는 손대지 않는다.
3. `src/kiwoom_client/_console.py:28-29` — `codecs.lookup(stream.encoding).name` 이 `"utf-8"` 이면 건너뛴다. 별칭(`UTF8`, `utf_8`)도 `codecs.lookup` 이 정규화하므로 같이 걸러진다. `utf-8-sig` 는 정규 이름이 `utf-8-sig` 라 재설정 대상이 되지만 `errors` 만 바뀌므로 무해하다.
4. `src/kiwoom_client/_console.py:30` — `stream.reconfigure(errors="replace")`. 인코딩은 그대로 두고 오류 처리기만 바꾼다.
5. `src/kiwoom_client/_console.py:31-32` — 알 수 없는 인코딩 이름(`LookupError`), 이미 쓰기가 시작돼 재설정이 안 되는 경우(`ValueError`), 닫힌 스트림 등(`OSError`)은 조용히 넘어간다.

출력: 없음. 부수효과는 전역 `sys.stdout`/`sys.stderr` 의 `errors` 속성 변경뿐이다. 네트워크·파일·환경변수·로깅·시간 의존은 없다.

## 의존 관계

- import: 표준 `codecs`, `io`, `sys` 뿐. 패키지 내부 import 없음.
- 이 모듈을 import 하는 모듈: `src/kiwoom_client/cli.py:41`, `src/kiwoom_client/mcp/cli.py`(Grep 확인).

## 함수·클래스별 상세

### `tolerate_legacy_encoding()` — `src/kiwoom_client/_console.py:17-32`

- 목적: 위 데이터 흐름과 같다.
- 매개변수: 없음.
- 경계 사례:
  - `PYTHONIOENCODING=cp949` 처럼 사용자가 인코딩을 강제한 경우에도 동작한다(테스트가 바로 이 방법으로 재현한다).
  - `PYTHONIOENCODING=cp949:strict` 처럼 오류 처리기까지 지정해도 이 함수가 `replace` 로 덮어쓴다. CLI 출력이 죽지 않게 하려는 목적에는 맞다.
  - 인코딩이 이미 UTF-8 이면 아무것도 하지 않으므로, 리눅스·macOS 와 UTF-8 모드(`PYTHONUTF8=1`)의 Windows 에서는 no-op 이다.
- 오류 경로: 세 예외만 삼킨다. `stream.encoding` 이 `None` 인 `TextIOWrapper` 는 정상 경로로는 만들어지지 않으므로 `TypeError` 는 고려하지 않았다.
- 멱등성: 여러 번 불러도 같은 결과다.

## 동시성·오류 처리

스레드·asyncio 를 쓰지 않는다. 프로세스 시작 직후 한 번 부르는 전제다. 다른 스레드가 같은 스트림에 쓰는 중에 `reconfigure` 를 부르면 `ValueError` 가 날 수 있지만 잡아서 넘긴다. 이 함수가 밖으로 던지는 예외는 없다.

## 리뷰 소견

- [Info] `src/kiwoom_client/_console.py:28` — `utf-8-sig` 같은 UTF-8 변형도 재설정 대상이 된다. `errors` 만 바뀌고 인코딩은 그대로라 출력 결과에는 차이가 없다.
- [Info] `src/kiwoom_client/_console.py:30` — `stdout`·`stderr` 두 스트림만 다룬다. `stdin` 은 대상이 아니다. CLI 가 표준 입력을 읽지 않으므로 맞는 범위다.

그 밖에는 특이 사항 없음.

## 관련 테스트

- `tests/test_console_encoding.py` — `PYTHONIOENCODING` 을 `cp949`/`cp1252` 로 두고 `python -m kiwoom_client --help`, `... endpoints 체결`, `python -m kiwoom_client.mcp --help`, `... config claude-desktop` 을 서브프로세스로 실행해 종료 코드 0 과 비어 있지 않은 출력을 확인한다.
- 공백: 함수 단위 테스트(비 `TextIOWrapper` 스트림 건너뛰기, `LookupError` 경로)는 없다. 서브프로세스 테스트로 주 경로만 덮는다.
