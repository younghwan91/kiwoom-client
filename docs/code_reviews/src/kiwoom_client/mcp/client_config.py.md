# `src/kiwoom_client/mcp/client_config.py` — 코드 리뷰·데이터 흐름 명세

## 역할

`kiwoom-client-mcp config <client>` 가 출력하는 MCP 클라이언트 설정 스니펫(Claude Code 명령, Claude Desktop/Cursor/VS Code/Gemini CLI JSON, Codex TOML)을 만든다. 실제 자격 증명을 읽지 않고 placeholder(`YOUR_APP_KEY`/`YOUR_APP_SECRET`)만 쓰며, `KIWOOM_MCP_ALLOW_LIVE_ORDERS` 는 어떤 경우에도 넣지 않는다 — 실주문 허용은 사용자가 직접 편집해야 하는 의식적 행위로 남긴다. 순수 함수 모듈이고 I/O·`mcp` 의존이 없다.

## 공개 인터페이스

| name | kind | signature | returns | raises |
|---|---|---|---|---|
| `CLIENTS` | 상수 | `tuple[str, ...]` | `("claude-code", "claude-desktop", "cursor", "codex", "vscode", "gemini-cli")` | — |
| `RELEASES_URL` | 상수 | `str` | GitHub Releases URL(.mcpb 번들) | — |
| `SERVER_NAME` | 상수 | `str` | `"kiwoom"` | — |
| `APP_KEY_PLACEHOLDER` / `APP_SECRET_PLACEHOLDER` | 상수 | `str` | `"YOUR_APP_KEY"` / `"YOUR_APP_SECRET"` | — |
| `LAUNCHERS` | 상수 | `tuple[str, ...]` | `("uvx", "installed")` | — |
| `launch_command` | 함수 | `(launcher: str, *, demo: bool = False) -> list[str]` | 서버 실행 argv | `ValueError`(알 수 없는 launcher) |
| `server_env` | 함수 | `(*, mock: bool, toolsets: Sequence[str] \| None = None, discovery: bool = False, mode: str \| None = None, demo: bool = False) -> dict[str, str]` | env 블록 | — |
| `Snippet` | frozen dataclass | `Snippet(note: str, body: str)` | — | — |
| `render` | 함수 | `(client: str, *, mock=True, toolsets=None, launcher="uvx", discovery=False, mode=None, demo=False) -> Snippet` | 스니펫 | `ValueError`(알 수 없는 client/launcher) |

비공개: `_mcp_servers_json`, `_toml_str`, `_codex_toml`, `_render`.

## 데이터 흐름

입력: `cli._print_config` 가 넘기는 `client`, `mock`, `toolsets`(정렬 리스트 또는 `None`), `launcher`, `mode`, `demo`.

1. `render` (`src/kiwoom_client/mcp/client_config.py:120-141`) → `_render` 호출.
2. `_render` (`client_config.py:144-200`):
   - `launch_command(launcher, demo)` (`client_config.py:49-56`): uvx 면 `["uvx", "--from", "kiwoom-client[mcp]", "kiwoom-client-mcp", (--demo)]`, installed 면 `["kiwoom-client-mcp", (--demo)]`.
   - `server_env(...)` (`client_config.py:59-89`): 데모가 아니면 키 placeholder 2개와 `KIWOOM_IS_MOCK`("true"/"false"), toolsets 가 있으면 `KIWOOM_MCP_TOOLSETS`, mode(또는 `discovery=True` → `"discovery"`)가 있으면 `KIWOOM_MCP_MODE`. 데모면 키·서버 항목을 넣지 않는다.
   - client 별 분기:
     - `claude-code`: `claude mcp add kiwoom -e 'K=V' ... -- <argv>` 한 줄. `shlex.quote` 로 인용(`client_config.py:157-163`).
     - `claude-desktop`/`cursor`/`gemini-cli`: `{"mcpServers": {"kiwoom": {"command", "args", "env"}}}` JSON(`client_config.py:92-98`).
     - `vscode`: 위 JSON 에 `"type": "stdio"` 추가(`client_config.py:182-191`).
     - `codex`: `[mcp_servers.kiwoom]` TOML(`client_config.py:105-109`).
3. `render` 는 데모면 note 에 "가상 데이터, 실제로 쓰려면 --demo 없이 다시 출력" 을 덧붙인다(`client_config.py:135-140`).

출력: `Snippet(note, body)`. 부수 효과 없음(파일·네트워크·env 읽기 없음).

## 의존 관계

- import: 표준 라이브러리(`json`, `shlex`, `dataclasses`)만.
- 이 모듈을 import 하는 곳: `src/kiwoom_client/mcp/cli.py:29`(`CLIENTS`, `LAUNCHERS`, `render`). 테스트: `tests/test_mcp_cli.py`, `tests/test_mcp_demo_cli.py`, `tests/test_mcp_discovery.py`(`test_config_snippet_can_enable_it`), `tests/test_mcp_smart_mode.py`(`test_config_snippet_mode`).

## 함수·클래스별 상세

### `launch_command` (`client_config.py:49-56`)
launcher 문자열을 argv 로. 알 수 없는 값은 `ValueError`. CLI 는 argparse `choices` 로 이미 막는다.

### `server_env` (`client_config.py:59-89`)
- `mock` 은 데모일 때 무시된다.
- `toolsets` 가 빈 시퀀스면 넣지 않는다(`if toolsets:`).
- `discovery=True` 는 `mode` 를 덮어쓴다(`client_config.py:85-86`).
- 실주문 관련 키(`KIWOOM_MCP_ALLOW_LIVE_ORDERS`)는 생성 경로 자체가 없다.

### `_mcp_servers_json` (`client_config.py:92-98`)
`extra` 를 먼저 깔고 `command`/`args`/`env` 로 덮는다. `ensure_ascii=False, indent=2`.

### `_toml_str` (`client_config.py:101-102`)
TOML basic string 이 JSON 이스케이프와 호환된다는 점을 이용해 `json.dumps` 로 인용한다. `ensure_ascii=False` 라 비ASCII 는 그대로, 제어문자는 `\uXXXX` 로 나가며 둘 다 TOML 에서 유효하다.

### `_codex_toml` (`client_config.py:105-109`)
`command`, `args` 배열, env 가 있으면 인라인 테이블 `env = { K = "v", ... }`. env 키는 고정 식별자라 bare key 로 안전하다.

### `Snippet` (`client_config.py:112-117`)
`body` 는 붙여넣을 본문(유효한 JSON/TOML/셸), `note` 는 위치 안내.

### `render` / `_render` (`client_config.py:120-200`)
알 수 없는 client 는 `_render` 끝에서 `ValueError`. 순서상 `launch_command` 가 먼저 실행되므로 launcher 와 client 가 모두 틀리면 launcher 오류가 먼저 난다.

## 동시성·오류 처리

상태 없는 순수 함수. 오류는 `ValueError` 두 종류(launcher, client)뿐이다.

## 리뷰 소견

1. [Info] `src/kiwoom_client/mcp/client_config.py:157-162` — Claude Code 스니펫은 키를 `-e KIWOOM_APP_KEY=...` 명령행 인자로 둔다. 사용자가 placeholder 를 실제 키로 바꿔 실행하면 셸 히스토리에 키가 남는다. 스니펫 자체는 placeholder 만 담으므로 코드 결함은 아니고 안내 문구 차원의 사항이다.
2. [Info] `src/kiwoom_client/mcp/client_config.py:59-66` — `server_env` 는 `mock` 을 키워드 필수로 받지만 `render` 의 기본은 `mock=True` 다. CLI 기본도 모의(`cli.py:185`)라 일관된다. 스니펫이 실전(`--live`)으로 출력돼도 주문 도구는 opt-in 없이 꺼진 상태로 남는다.

그 외 특이 사항 없음. 실주문 opt-in 을 스니펫에 넣는 경로가 없다는 불변식은 `tests/test_mcp_cli.py` `test_snippets_use_placeholders_and_never_enable_live_orders` 가 고정한다.

## 관련 테스트

- `tests/test_mcp_cli.py` — placeholder·opt-in 부재, 기본 mock, Claude Desktop note 의 번들 안내, VS Code `type: stdio`, JSON 유효성, Codex TOML 유효성, Claude Code 한 줄 명령, stdout/stderr 분리.
- `tests/test_mcp_demo_cli.py` — 데모 스니펫에 키 없음, `config --demo`, `--demo` 와 `--live` 배타.
- `tests/test_mcp_discovery.py`, `tests/test_mcp_smart_mode.py` — mode 가 env 블록에 들어가는지.
- 공백: `launch_command`·`server_env` 를 직접 부르는 단위 테스트는 없고 `render` 경유로만 검사된다. `launcher="installed"` 와 데모의 조합은 확인된 테스트가 없다.
