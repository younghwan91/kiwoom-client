---
seo_title: "키움 REST API 앱키 발급 방법 — 사용신청·IP 등록·모의투자 키 따라하기"
description: "키움증권 REST API 를 처음 쓰는 분을 위한 앱키·시크릿키 발급 순서. 계좌 개설, API 사용신청, IP 등록, 모의투자 키, 키를 환경변수에 넣고 첫 조회로 확인하기, 자주 나는 오류까지."
---

# 키움 REST API 키 발급 따라하기

키움증권 REST API 를 쓰려면 **앱키(App Key)와 시크릿키(App Secret)** 가 필요합니다. 이 페이지는 처음 쓰는 분이
키를 받아 첫 조회를 성공할 때까지의 순서입니다.

!!! tip "키 없이 먼저 해 보기"
    키를 받기 전에도 가상 데이터로 모든 기능을 써 볼 수 있습니다. 파이썬은 `KiwoomAPI.demo()`, Claude 같은
    AI 에이전트는 `kiwoom-client-mcp --demo` 입니다(0.6.0부터). 키움에 연결하지 않고 주문도 나가지 않습니다.

!!! note "화면 이름은 바뀔 수 있습니다"
    아래 메뉴 이름은 2026년 12월에 [키움 REST API 포털](https://openapi.kiwoom.com) 안내 페이지에서 확인한 것입니다.
    포털이 바뀌면 이름이 다를 수 있습니다. 공식 안내는 포털의 서비스 소개 페이지에 있습니다.

## 순서 한눈에

| 단계 | 하는 일 | 어디서 |
|---|---|---|
| 1 | 키움증권 계좌 만들기 | 키움증권 (이미 있으면 건너뜀) |
| 2 | API 사용신청 | 포털 오른쪽 위 **API 사용신청** |
| 3 | 내 IP 등록 | 포털 **계좌 App Key 관리** |
| 4 | 계좌 등록, 앱키·시크릿키 받기 | 같은 화면 |
| 5 | (권장) 모의투자 키 받기 | 포털 **모의투자 App Key 관리** |
| 6 | 키를 환경변수에 넣고 첫 조회 | 내 컴퓨터 |

## 1. 키움증권 계좌

REST API 는 키움증권 계좌가 있어야 신청할 수 있습니다. 포털 안내 페이지에 계좌 개설로 가는 버튼이 있습니다.

## 2. API 사용신청

[포털](https://openapi.kiwoom.com) 오른쪽 위의 **API 사용신청** 을 눌러 로그인한 뒤, 약관과 유의사항을 읽고
**신청하기** 를 누릅니다. 신청이 끝나면 카카오톡으로 알림이 옵니다.

<a id="register-ip"></a>

## 3. 내 IP 등록 — 빠뜨리기 가장 쉬운 단계

키움은 **등록한 IP 에서만 API 인증을 허용합니다.** 앱키를 받기 전에 지금 쓰는 컴퓨터의 공인 IP 를 등록하세요.
IP 는 최대 10개까지 등록할 수 있습니다.

- 내 공인 IP 는 브라우저에서 "내 IP 확인"을 검색하거나, 터미널에서 `curl https://api.ipify.org` 로 볼 수 있습니다.
- **집 인터넷은 IP 가 가끔 바뀝니다.** 어느 날 갑자기 인증이 안 되면 IP 가 바뀌었는지부터 보세요.
- 노트북을 들고 다니거나 서버·클라우드에서 돌린다면 그곳의 IP 도 등록해야 합니다. Google Colab 처럼 실행할
  때마다 IP 가 바뀌는 곳에서는 실제 키를 쓰기 어렵습니다. 이럴 때는 데모 모드로 써 보세요.

## 4. 계좌 등록, 앱키·시크릿키 받기

**계좌 App Key 관리** 에서 계좌를 등록하면 앱키와 시크릿키를 받을 수 있습니다.

!!! warning "키 다운로드는 한 번뿐입니다"
    포털 안내에 따르면 키 다운로드는 **한 번만** 되고 그 뒤에는 막힙니다. 받은 파일을 안전한 곳에 보관하세요.
    잃어버렸다면 포털에서 다시 발급받아야 합니다. 키는 비밀번호와 같습니다. 코드·깃허브·메신저에 붙여 넣지 마세요.

## 5. 모의투자 키 (권장)

처음에는 **모의투자** 로 시작하세요. 가상 계좌라 주문을 잘못 내도 돈이 나가지 않습니다.

- 모의투자 키는 **실전투자 키와 따로** 받습니다. 포털의 **모의투자 App Key 관리** 탭입니다.
- 모의투자 키는 모의투자 서버(`mockapi.kiwoom.com`)에서만, 실전투자 키는 실서버(`api.kiwoom.com`)에서만 됩니다.
  섞어 쓰면 8030·8031 오류가 납니다.
- 일부 API 는 모의투자에서 지원하지 않습니다(8104 오류).

## 6. 키를 넣고 첫 조회

키는 코드에 직접 적지 말고 환경변수로 넣습니다. 이 라이브러리와 MCP 서버가 같은 이름을 씁니다.

=== "Windows (PowerShell)"

    ```powershell
    $env:KIWOOM_APP_KEY = "발급받은_앱키"
    $env:KIWOOM_APP_SECRET = "발급받은_시크릿키"
    $env:KIWOOM_IS_MOCK = "true"   # 모의투자 키라면
    ```

    이 방식은 지금 연 창에서만 유지됩니다. 계속 쓰려면 프로젝트 폴더의 `.env` 파일을 쓰세요(아래).

=== "macOS · Linux"

    ```bash
    export KIWOOM_APP_KEY=발급받은_앱키
    export KIWOOM_APP_SECRET=발급받은_시크릿키
    export KIWOOM_IS_MOCK=true    # 모의투자 키라면
    ```

`.env` 파일로 두려면 프로젝트 폴더에 이렇게 쓰고 `KiwoomAPI.from_env(".env")` 로 읽습니다.
`.env` 는 깃에 올리지 마세요(`.gitignore` 에 추가).

```text
KIWOOM_APP_KEY=발급받은_앱키
KIWOOM_APP_SECRET=발급받은_시크릿키
KIWOOM_IS_MOCK=true
```

이제 확인합니다. 삼성전자 이름이 찍히면 성공입니다.

```bash
pip install kiwoom-client
```

```python
from kiwoom_client import KiwoomAPI

api = KiwoomAPI.from_env(is_mock=True)  # 모의투자 키. 실전 키라면 is_mock=False
info = api.stock_info.basic_stock_info(stk_cd="005930")
print(info["stk_nm"])
```

!!! warning "is_mock 의 기본값은 실서버입니다"
    `KiwoomAPI(...)` 의 기본값은 `is_mock=False`(실전투자 서버)입니다. 실전 키로 `api.order.*` 를 부르면 실제
    주문이 나갑니다. 모의투자 키를 쓸 때는 `is_mock=True` 를 꼭 넘기세요.

접근 토큰은 라이브러리가 첫 호출에서 받고, 만료(24시간) 전에 알아서 다시 받습니다.

### 계좌가 여럿이면: 프로필

모의투자·실전, 또는 계좌 여러 개의 키를 같이 두고 이름으로 골라 쓸 수 있습니다. 계좌마다 `.env` 파일을 따로 두고(또는 `kiwoomcli setup` 으로 키체인에 저장하고) 프로필로 등록합니다. 모의/실전은 꼭 적어야 합니다.

```bash
kiwoom profiles add paper --env-file ~/kiwoom/paper.env --mock
kiwoom profiles add main --keychain 실전계좌 --live      # pip install "kiwoom-client[keychain]"
kiwoom profiles list                                     # 이름·모의/실전·키 위치만, 키는 출력하지 않음
kiwoom --profile paper quote 005930
```

```python
from kiwoom_client import KiwoomAPI

api = KiwoomAPI.from_profile("paper", is_mock=True)  # is_mock 은 검사용: 프로필과 다르면 에러
```

프로필 파일은 `~/.kiwoom-client/profiles.json`(다른 곳이면 `KIWOOM_PROFILES_FILE`)이고 이렇게 생겼습니다.

```json
{
  "version": 1,
  "profiles": {
    "paper": {"is_mock": true, "env_file": "/home/me/kiwoom/paper.env"},
    "main": {"is_mock": false, "keychain": "실전계좌"}
  }
}
```

- 키는 이 파일에 넣지 않습니다. `app_key`·`secret` 처럼 보이는 필드가 있으면 읽기를 거부합니다. 파일은 `0600`(윈도우는 현재 사용자만 읽는 ACL)으로 쓰고, 다른 사용자가 고칠 수 있는 파일은 거부합니다.
- 프로필의 `.env` 만 읽습니다. 셸에 내보낸 `KIWOOM_APP_KEY` 가 섞이지 않습니다. `.env` 안의 `KIWOOM_IS_MOCK` 이나 kiwoomcli 의 별칭 서버가 프로필과 다르면 에러입니다.
- 기본 프로필은 없습니다. `--profile`·`from_profile()` 을 쓰지 않으면 지금처럼 환경변수를 씁니다.
- MCP 서버에서는 `kiwoom-client-mcp --profile 이름` 으로 띄웁니다. 활성 프로필이 주문 미리보기·감사 로그에 표시되고 확인 토큰이 프로필에 묶입니다([MCP 서버 — 여러 계좌](mcp.md#여러-계좌-프로필)).

## 자주 나는 오류

| 오류 코드 | 뜻 | 할 일 |
|---|---|---|
| 8030 · 8031 | 키 종류와 서버가 다름 | 모의투자 키면 `is_mock=True`, 실전 키면 `False` |
| 8001 · 8002 | 앱키·시크릿키가 맞지 않음 | 복사할 때 공백·따옴표가 섞이지 않았는지 확인 |
| 8010 · 8040 · 8050 · 8103 | 단말기 인증 실패 (키움 공식 클라이언트의 분류) | 등록한 IP 에서 호출하는지, 집 IP 가 바뀌지 않았는지 확인 |
| 8104 | 모의투자에서 지원하지 않는 API | 실전투자 서버에서만 되는 기능 |

다른 오류는 [문제 해결](troubleshooting.md)에 정리했습니다.

## 다음 단계

- AI 에이전트(Claude·Cursor)에 붙이기: [MCP 서버](mcp.md)
- 파이썬 예제: [쿡북](cookbook/index.md)
- 처음부터 하나 만들어 보기: [10분 만에 조건검색 알림 봇](tutorials/condition-alert-bot.md)
