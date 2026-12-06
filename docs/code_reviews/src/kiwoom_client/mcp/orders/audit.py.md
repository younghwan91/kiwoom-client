# `src/kiwoom_client/mcp/orders/audit.py` — 코드 리뷰·데이터 흐름 명세

## 역할

MCP 서버를 거친 모든 주문 시도를 추가 전용(append-only) JSONL 파일에 한 줄씩 남긴다. 이벤트는 네 가지다(`src/kiwoom_client/mcp/orders/audit.py:3-9`).

- `preview` — `order_preview`가 주문을 만들었다(토큰 발급 여부 포함)
- `rejected` — 게이트가 거부했다. 전송하지 않았다
- `sent` — Kiwoom에 전송했다(`return_code`/`return_msg`/`ord_no` 포함)
- `failed` — 전송 호출이 예외를 던졌다

앱키·시크릿·접근 토큰·확인 토큰은 기록하지 않는다. 계좌번호 필드는 가린다. 파일은 `0600`, 디렉터리는 `0700`으로 만든다. 쓰기 실패는 경고 로그만 남기고 주문을 막거나 바꾸지 않는다(`:11-14`).

## 공개 인터페이스

| name | kind | signature | returns | raises |
|---|---|---|---|---|
| `logger` | 모듈 로거 | `logging.getLogger(__name__)` | — | — |
| `summarize_response` | 함수 | `(response: Any) -> dict[str, Any]` | Mapping이면 `_RESULT_FIELDS` 중 있는 키만, 아니면 `{}` | — |
| `AuditLog` | 클래스 | `AuditLog(path: str \| os.PathLike[str], *, now: Callable[[], datetime] \| None = None)` | — | — |
| `AuditLog.path` | 속성 | `Path`(`expanduser` 적용) | — | — |
| `AuditLog.record` | 메서드 | `(event: str, **fields: Any) -> None` | — | 파일 I/O 오류는 삼킨다. 직렬화 이전 단계의 예외는 전파될 수 있다(아래) |

## 데이터 흐름

`record(event, **fields)` (`src/kiwoom_client/mcp/orders/audit.py:50-59`):

1. `line = {"ts": now().isoformat(timespec="milliseconds"), "event": event}`. 기본 시계는 KST(`_KST`, `:31`, `:48`)라 `"2026-12-07T09:00:00.123+09:00"` 형태가 된다.
2. 값이 `None`인 필드를 빼고 `mask_accounts`로 계좌번호 키를 재귀적으로 가린 뒤 `line`에 합친다(`:52`). 어떤 키가 계좌번호인지는 TR 카탈로그에서 이름이 "계좌번호"인 필드와 `acnt_no`·`acctNo`·`acnt_print`·`9201`로 정해진다(`src/kiwoom_client/mcp/masking.py:34-46`). 마스킹은 `KIWOOM_MCP_MASK_ACCOUNTS` 설정과 무관하게 **항상** 적용된다.
3. 부모 디렉터리를 `mkdir(mode=0o700, parents=True, exist_ok=True)`로 만든다(`:54`).
4. `os.open(path, O_WRONLY | O_APPEND | O_CREAT, 0o600)`으로 열고 `fdopen`으로 UTF-8 텍스트 핸들을 만들어 `json.dumps(line, ensure_ascii=False, default=str) + "\n"`을 쓴다(`:55-57`). 직렬화할 수 없는 값은 `str()`로 바꾼다.
5. `OSError`가 나면 한국어 경고 로그를 남기고 반환한다(`:58-59`).

호출자와 필드 구성(모두 `src/kiwoom_client/mcp/orders/gate.py`):

| 이벤트 | 호출 위치 | 주요 필드 |
|---|---|---|
| `preview` | `audit_preview` `:314-326` | `via`, `tool`, `params`, `errors`, `warnings`(개수), `token_issued` |
| `rejected` | `_audit` `:285`, `audit_refused` `:305-312` | `via`, `tool`/`arguments`, `params`, `reasons`, `token_given` |
| `sent` | `_audit` `:297` | `result=summarize_response(response)` |
| `failed` | `_audit` `:295` | `error="Type: message"` |

`summarize_response`(`:37-40`)는 응답에서 `return_code`, `return_msg`, `ord_no`, `base_orig_ord_no`만 남긴다(`_RESULT_FIELDS`, `:34`). 응답 전체(잔고 등)는 기록하지 않는다.

부수 효과: 파일 시스템 쓰기(디렉터리 생성, 파일 append), 실패 시 경고 로그.

## 의존 관계

- 가져오는 것: `json`, `logging`, `os`, `datetime`, `pathlib.Path`, `kiwoom_client.mcp.masking.mask_accounts`.
- 가져다 쓰는 곳(grep 확인):
  - `src/kiwoom_client/mcp/orders/gate.py:23` — `AuditLog`, `summarize_response`
  - `tests/test_mcp_order_audit.py:14` — `AuditLog`

## 함수·클래스별 상세

### `_KST` (`:31`), `_RESULT_FIELDS` (`:34`)
고정 오프셋 UTC+9와 `sent` 줄에 남길 응답 키 목록이다.

### `summarize_response(response)` (`:37-40`)
Mapping이 아니면(리스트, `None`, 문자열) `{}`. 키가 없으면 그 키만 빠진다.

### `AuditLog.__init__(path, *, now=None)` (`:44-48`)
`Path(path).expanduser()`. 정책의 기본값 `"~/.kiwoom-client/mcp-audit.jsonl"`은 여기서 확장된다. `now`를 주입해 테스트가 시각을 고정한다.

### `AuditLog.record(event, **fields)` (`:50-59`)
위 "데이터 흐름"을 참고한다. 매 호출마다 파일을 열고 닫는다. 파일 핸들을 계속 쥐고 있지 않으므로 로그 회전(rotate)이 쉽고, 매 줄이 `O_APPEND` 단일 write라 여러 프로세스가 같은 파일에 써도 줄 단위가 섞일 가능성이 낮다.

## 동시성·오류 처리

- 동기 파일 I/O를 이벤트 루프 안에서 한다. 줄이 짧고 주문 빈도가 낮아 실질 지연은 미미하다. 게이트의 원자 구간(검사→소진→카운트) 바깥이나 거부 직전에 불리므로 원자성에도 영향이 없다. 다만 이 메서드를 async로 바꾸면 게이트의 원자 구간을 다시 검토해야 한다.
- `try`는 `mkdir`부터 `write`까지만 감싼다. `mask_accounts`(`:52`)나 `now()`(`:51`)에서 예외가 나면 전파되지만, 둘 다 사실상 예외를 내지 않는다. `json.dumps`는 `try` 안에 있지만 `except OSError`만 있어 순환 참조 같은 `ValueError`는 전파된다. 현재 호출자가 넘기는 값(dict·list·str·int)으로는 일어나지 않는다.
- `mkdir(mode=0o700)`은 새로 만드는 디렉터리에만 적용되고 umask의 영향을 받는다. 이미 있는 디렉터리와 파일의 권한은 바꾸지 않는다. `O_CREAT`의 `0o600`도 새 파일에만 적용된다.

## 리뷰 소견

1. **[Low] 기존 디렉터리·파일 권한은 조이지 않는다** — `src/kiwoom_client/mcp/orders/audit.py:54-55`. 사용자가 미리 만든 `~/.kiwoom-client`가 `0755`이거나 감사 파일이 `0644`이면 그대로 쓴다. 기록에는 키·토큰이 없고 계좌번호도 가려져 있어 민감도는 낮지만, docstring의 "`0600` in a `0700` directory"는 새로 만들 때만 맞는 말이다. 필요하면 `os.fchmod(fd, 0o600)`을 더할 수 있다.
2. **[Low] `failed` 줄의 예외 메시지는 마스킹되지 않는다** — `src/kiwoom_client/mcp/orders/gate.py:295`에서 만든 `error` 문자열은 키 기반 마스킹(`mask_accounts`)의 대상이 아니다. Kiwoom 오류 메시지(`return_msg`)나 예외 문자열에 계좌번호가 섞여 들어오면 그대로 남는다. 현재 클라이언트 예외 메시지가 요청 본문을 담는지는 이 파일 범위 밖이라 확인하지 않았다.
3. **[Info] 로그 크기 상한·회전이 없다** — 줄 단위 append만 한다. 주문 빈도를 생각하면 문제될 가능성은 낮다.
4. **[Info] 이벤트 이름이 문자열 리터럴이다** — `gate.py`가 `"preview"`/`"rejected"`/`"sent"`/`"failed"`를 직접 쓴다. 오타를 막을 상수나 `Literal` 타입이 없다.

## 관련 테스트

- `tests/test_mcp_order_audit.py` — 정책 경로(`test_default_path_when_unset`, `test_can_be_turned_off`, `test_custom_path`, `test_bare_policy_writes_nothing`), 마스킹(`test_catalog_account_fields`, `test_nested`, `test_account_numbers_in_params_are_masked`), 이벤트(`test_preview_send_and_refusal`, `test_high_level_tool_is_logged_with_its_own_name`, `test_high_level_refusals_before_the_checks_are_logged`, `test_failed_send_is_logged`), 끄기(`test_off_writes_nothing`), 쓰기 실패 허용(`test_write_failure_never_blocks_an_order`), `None` 필드 제외(`test_skips_none_fields`).
- 새로 만든 파일·디렉터리의 권한(`0600`/`0700`)은 `tests/test_mcp_order_audit.py:101-102`가 확인한다.
- 빈틈: 이미 있는 느슨한 권한의 디렉터리·파일(소견 1), `failed` 메시지 안의 계좌번호(소견 2)를 다루는 테스트는 찾지 못했다.
