# `src/kiwoom_client/cli.py` — 코드 리뷰·데이터 흐름 명세

## 역할

`kiwoom` 명령(설치 스크립트 `kiwoom = "kiwoom_client.cli:main"`)의 구현이다. 빠른 **조회 전용** 명령줄 도구로, 하위 명령은 `quote`(현재가, ka10001), `chart`(일·주·월·년·분·틱), `balance`(계좌평가잔고, kt00018), `find`(종목 검색, ka10099), `endpoints`(메서드↔TR 목록, 키 불필요) 다섯 개다. 주문 명령과 토큰 폐기 명령은 일부러 없다 — "Orders belong in code you can review"(`src/kiwoom_client/cli.py:1-25`).

자격 증명은 `KIWOOM_APP_KEY`/`KIWOOM_APP_SECRET`/`KIWOOM_IS_MOCK`(+선택 `--env-file`)에서 읽고, `--mock`/`--live` 가 `KIWOOM_IS_MOCK` 을 덮어쓴다. `--demo` 는 키 없이 어디에도 연결하지 않는 합성 데이터 모드다.

호출자: `kiwoom` 콘솔 스크립트, `python -m kiwoom_client`(`src/kiwoom_client/__main__.py:7`).

## 공개 인터페이스

| name | kind | signature | returns | raises |
|------|------|-----------|---------|--------|
| `main` | function | `main(argv: Sequence[str] \| None = None) -> int` | 0 성공, 1 처리된 오류 | `SystemExit`(argparse: `--help` 0, 인자 오류 2), 처리 목록 밖의 예외 |
| `build_parser` | function | `build_parser() -> argparse.ArgumentParser` | 파서 | — |
| `DEMO_BANNER` | constant | `"[데모] 가상 데이터 — 실제 시세·계좌가 아닙니다 (키움 서버에 연결하지 않음)"` | — | — |

`__all__ = ["main"]`(45행). 비공개: `_CODE`, `_CHART_KINDS`, `_signed`, `_fmt`, `_NUMERIC_CELL`, `_table`, `_print_json`, `_open_api`, `_resolve_code`, `_cmd_quote`, `_today`, `_cmd_chart`, `_cmd_balance`, `_cmd_find`, `_cmd_endpoints`, `_common`, `_COMMANDS`.

### 명령줄

| 옵션/명령 | 위치 | 효과 |
|-----------|------|------|
| `--mock` / `--live` / `--demo` | 전역(하위 명령 앞뒤 모두) | 상호 배타. 모의·실전 강제, 또는 데모 |
| `--env-file PATH` | 전역 | `.env` 경로(환경변수가 우선) |
| `--json` | 전역 | 가공 없는 응답 JSON |
| `-v`/`--verbose` | 전역 | DEBUG 로깅 |
| `quote STOCK` | | 코드 또는 정확한 종목명 |
| `chart STOCK [--daily\|--weekly\|--monthly\|--yearly\|--minute\|--tick] [--scope N] [--date YYYYMMDD] [-n N] [--raw-price]` | | 기본 일봉, 20개 |
| `balance [--exchange KRX\|NXT]` | | kt00018 |
| `find QUERY [-n N]` | | 기본 10개 |
| `endpoints [QUERY]` | | 키·네트워크 불필요 |

## 데이터 흐름

### `main(argv)` (`src/kiwoom_client/cli.py:327-345`)

1. `tolerate_legacy_encoding()` — Windows 레거시 콘솔에서 출력 오류 방지(329행).
2. `build_parser().parse_args(argv)`(330행).
3. `-v` 면 `logging.basicConfig(level=DEBUG)`(331-332행) — 루트 로거에 stderr 핸들러를 달아 `kiwoom_client.base` 의 요청 추적(경로·상태·`return_code`, 헤더·본문 없음)과 httpx/httpcore 의 DEBUG 로그가 나온다.
4. `endpoints` 면 `_cmd_endpoints` 후 0(334-336행) — API 객체를 만들지 않으므로 키·네트워크가 필요 없다.
5. `--demo` 면 배너를 stdout(또는 `--json` 일 때 stderr, JSON 출력 오염 방지)에 찍는다(337-339행).
6. `with _open_api(args) as api:` 로 클라이언트를 열고 `_COMMANDS[args.command](api, args)`(340-341행). 종료 시 `close()` 만 부르고 `logout()` 은 부르지 않는다 — 공유 앱키 토큰을 폐기하지 않는다.
7. `KiwoomError`, `LookupError`, `ValueError`, `OSError`, `httpx.HTTPError` 는 `"kiwoom: {exc}"` 를 stderr 에 찍고 1(343-345행).

### `_open_api(args)` (112-124행)

- `--demo`: `KIWOOM_APP_KEY` 환경변수나 `--env-file` 이 있으면 "데모가 우선" 경고 후 `KiwoomAPI.demo()`.
- 그 밖: `--mock` → `is_mock=True`, `--live` → `False`, 둘 다 없으면 `None`(환경변수 규칙), `KiwoomAPI.from_env(env_file, is_mock=...)`. 키 누락·`KIWOOM_IS_MOCK` 오타는 `ValueError`, `.env` 없음은 `FileNotFoundError`(`OSError`) → 7단계에서 처리.

### `_resolve_code(api, text)` (127-132행)

`strip().upper()` 한 값이 `^(?=.*\d)[0-9A-Z]{6}(?:_NX|_AL)?$`(47행; 6자리 영숫자, 숫자 최소 하나, 선택 거래소 접미)이면 코드로 쓰고, 아니면 `api.stock_code(text)`(ka10099 목록에서 정확한 이름 검색, 없거나 여럿이면 `LookupError`).

### 하위 명령

- `_cmd_quote`(138-152행): `basic_stock_info(stk_cd=code)`. `--json` 이면 그대로. 아니면 종목명(코드), 현재가(부호 제거 `_unsigned_number`), 등락률(`_signed`, 부호 표시), 시/고/저, 거래량.
- `_cmd_chart`(159-184행): `upd_stkpc_tp` 는 `--raw-price` 면 `"0"`, 아니면 `"1"`. 분·틱이면 `tic_scope=str(--scope)`, 분봉만 `--date` 를 `base_dt` 로. 그 밖은 `base_dt = --date 또는 오늘(로컬 날짜, _today 155-156행)`. `_CHART_KINDS`(49-56행)로 메서드 이름을 골라 호출. 레코드를 `extract_records` 로 꺼내 앞 `-n` 개(최신순)를 뒤집어 오래된 순으로 표 출력. 시간 열은 분·틱 `cntr_tm`, 그 밖 `dt`.
- `_cmd_balance`(187-215행): `evaluation_balance_detail(qry_tp="1", dmst_stex_tp=--exchange)`. 총매입·총평가·평가손익·추정예탁자산·수익률, 보유 종목 표(코드 앞 `A`/`J`/`Q` 제거). 계좌번호는 출력하지 않는다.
- `_cmd_find`(218-228행): `api.find_stock(query, limit=-n)` → 코드·이름·시장 표.
- `_cmd_endpoints`(231-252행): `spec.endpoint_index()` 를 정렬 순회, `spec.get(api_id).name` 으로 TR 이름, 질의가 있으면 `"{api_id} {module}.{method} {name}"` 소문자 부분 문자열 필터. 표 또는 JSON.

### 출력 헬퍼

- `_signed`(59-72행): 쉼표 제거 후 int → float, 실패·빈 값·`"+"`/`"-"` 단독은 None. 부호 유지.
- `_fmt`(75-82행): None `"-"`, float 소수 2자리, int 천 단위 쉼표, `signed=True` 면 `+` 표시.
- `_table`(88-101행): 열 폭 = 최대 `len()`, 모든 행이 숫자 모양(`_NUMERIC_CELL`, 85행)인 열은 오른쪽 정렬.
- `_print_json`(104-105행): `ensure_ascii=False, indent=2`.

### 부수효과

- 네트워크: `endpoints` 외 하위 명령은 키움 실서버/모의서버(또는 데모 in-process). 첫 요청에서 토큰 발급, 이름 해석 시 ka10099 목록 다운로드.
- 환경변수: `KIWOOM_APP_KEY` 존재 확인(116행), `from_env` 가 키·플래그·`KIWOOM_TOKEN_CACHE` 를 읽음.
- 파일: `--env-file`, 선택 토큰 캐시.
- 시간: `date.today()`(로컬 시간대).
- 로깅: `-v` 시 루트 로거 DEBUG.
- 표준 출력/오류.

## 의존 관계

- import(패키지): `_console.tolerate_legacy_encoding`(41행), `_errors.KiwoomError`(42행), `parsing._unsigned_number`·`extract_records`(43행), 지연 import `kiwoom_client.KiwoomAPI`(113행), `kiwoom_client.spec`(232행). 외부: `httpx`(예외 타입만).
- 이 모듈을 import 하는 모듈: `src/kiwoom_client/__main__.py:5`(Grep 확인). 설치 스크립트 진입점.

## 함수·클래스별 상세

### `_common(suppress)` (258-276행)

전역 옵션을 담은 부모 파서. 최상위 파서에는 `suppress=False`(기본값 None/False), 하위 파서에는 `suppress=True`(기본값 `argparse.SUPPRESS`)로 붙인다. 그래서 `kiwoom --json quote X` 와 `kiwoom quote X --json` 이 모두 되고, 하위 파서가 최상위에서 준 값을 기본값으로 덮어쓰지 않는다. `--mock`/`--live`/`--demo` 는 같은 상호 배타 그룹이다 — 다만 최상위와 하위 파서는 별개 그룹이라 `kiwoom --mock quote X --live` 는 argparse 가 막지 못하고 나중 값(`live=True`)과 앞 값(`mock=True`)이 모두 켜진다. `_open_api` 는 `mock` 을 먼저 보므로 모의가 이긴다.

### `build_parser()` (279-316행)

`add_subparsers(dest="command", required=True)`. `chart` 의 기간 플래그는 상호 배타 그룹으로 `dest="kind"` 에 상수를 저장한다. `--scope` 는 `int`, `-n` 은 `int`(음수 검증 없음).

### `_COMMANDS` (319-324행)

`endpoints` 는 API 객체 없이 도는 특례라 여기에 없다.

## 동시성·오류 처리

단일 스레드, 동기 `KiwoomAPI`. 처리하는 예외는 위 7단계의 다섯 종류이고, `KiwoomParamError`(`ValueError` 하위)·`json.JSONDecodeError`(`ValueError` 하위)도 여기에 포함된다. `KeyError`(예: `_CHART_KINDS` 는 argparse 가 막으므로 실제로는 없음), `RuntimeError`, `KeyboardInterrupt` 는 traceback 으로 나간다.

## 리뷰 소견

- [Low] `src/kiwoom_client/cli.py:264-269`, `src/kiwoom_client/cli.py:288` — 서버 선택 플래그의 상호 배타가 파서 단위라 `kiwoom --live quote 005930 --mock` 처럼 하위 명령 앞뒤에 나눠 주면 오류 없이 둘 다 켜지고 `_open_api`(120-123행)의 순서에 따라 `--mock` 이 이긴다. `--demo` 와 `--live` 를 나눠 주면 `--demo` 가 이긴다(115행). 실서버를 의도한 사용자가 조용히 다른 서버를 쓰게 되는 방향이라 안전 쪽 실패지만, 사용자가 원한 서버가 아니다. `main` 에서 `mock + live + demo` 개수를 확인해 2 이상이면 오류로 하면 막힌다.
- [Low] `src/kiwoom_client/cli.py:304`, `src/kiwoom_client/cli.py:312`, `src/kiwoom_client/cli.py:174` — `-n` 이 음수·0 인지 검사하지 않는다. `chart -n -1` 은 `records[:-1]` 로 "마지막 하나를 뺀 전부" 를 보여 주고, `find -n 0` 은 `search_stocks(..., limit=0)` 으로 빈 결과("맞는 종목이 없습니다")를 낸다. 오해를 부르는 출력이다. `type=` 에 양의 정수 검사 함수를 쓰면 된다.
- [Low] `src/kiwoom_client/cli.py:155-156` — `--date` 기본값이 호스트 로컬 날짜다. 해외 서버·UTC 컨테이너에서 한국 시각 0-9시 사이에 실행하면 전날 날짜로 조회한다. MCP 쪽은 `today_kst`(`mcp/intents/common.py`)를 쓰는 것과 다르다. `auth.py` 의 `_KST` 처럼 KST 기준 날짜를 쓰는 편이 일관적이다.
- [Info] `src/kiwoom_client/cli.py:90-99` — 열 폭을 `len()` 으로 재서 한글(터미널에서 두 칸)이 섞인 `name` 열은 정렬이 어긋난다. 출력 가독성 문제다.
- [Info] `src/kiwoom_client/cli.py:205` — `lstrip("AJQ")` 는 앞쪽 `A`/`J`/`Q` 를 **반복해서** 지운다. kt00018 의 `stk_cd` 는 접두 한 글자 + 6자리라 실제로는 한 글자만 지워진다.
- [Info] `src/kiwoom_client/cli.py:43` — 다른 모듈의 비공개 함수 `_unsigned_number` 를 import 한다. 같은 패키지 안이라 허용되는 결합이지만 `parsing` 쪽 이름이 바뀌면 CLI 가 깨진다(테스트가 잡는다).
- [Info] `src/kiwoom_client/cli.py:331-332` — `-v` 는 루트 로거를 DEBUG 로 올려 httpx/httpcore 로그도 나온다. 이들 라이브러리의 DEBUG 로그는 요청 줄·연결 이벤트를 남기며, 이 리뷰에서 헤더 값까지 찍는지는 확인하지 않았다. 패키지 자체 로그(`kiwoom_client.base`)는 헤더·본문을 남기지 않는다.

"주문·토큰 폐기 명령 없음" 원칙은 코드와 일치한다: `_COMMANDS` 에 조회 명령만 있고, `with` 종료 시 `close()` 만 부른다(`src/kiwoom_client/__init__.py:307-316`). `tests/test_cli.py` 의 `test_no_order_or_logout_subcommand` 가 이를 지킨다.

## 관련 테스트

- `tests/test_cli.py` — 코드·이름으로 `quote`(이름은 ka10099 경유), 일·분·틱 차트와 기간 플래그, 기본 일봉(오늘 날짜), `--json`, `balance`(보유·빈 잔고), `find`, `endpoints`(키 불필요·무결과·JSON), 전역 옵션을 하위 명령 앞에 둘 때, `--mock`/`--live` 상호 배타, `--live`, 자격 증명 누락과 API 오류가 깔끔한 오류(종료 코드 1)인지, 주문·로그아웃 하위 명령이 없는지, `python -m kiwoom_client --help`.
- `tests/test_demo_cli.py` — `--demo` 경로(배너, 키 무시 경고, JSON 일 때 배너 위치).
- `tests/test_console_encoding.py` — cp949/cp1252 콘솔.
- 공백: 서버 플래그를 하위 명령 앞뒤로 나눈 경우, 음수 `-n`, 한국 시각과 로컬 날짜가 다른 경우에 대한 테스트는 없다.
