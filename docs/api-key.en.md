---
seo_title: "Getting a Kiwoom REST API app key — application, IP registration, mock-trading keys"
description: "Step by step for first-time users of the Kiwoom Securities REST API: open an account, apply for the API, register your IP, get mock-trading keys, put the keys in environment variables, make a first call, and fix the usual errors."
---

# Getting a Kiwoom REST API key, step by step

The Kiwoom Securities REST API needs an **app key and an app secret**. This page walks a first-time user from getting
the keys to a first successful call.

!!! tip "Try it without a key first"
    You can try every feature on synthetic data before you have a key: `KiwoomAPI.demo()` in Python, or
    `kiwoom-client-mcp --demo` for AI agents such as Claude (from 0.6.0). Nothing connects to Kiwoom and no order is sent.

!!! note "Screen names may change"
    The menu names below are the Korean labels on the [Kiwoom REST API portal](https://openapi.kiwoom.com) service
    page as checked in December 2026. The portal is in Korean only and its labels may change.

## Overview

| Step | What you do | Where |
|---|---|---|
| 1 | Open a Kiwoom Securities account | Kiwoom Securities (skip if you have one) |
| 2 | Apply for the API | portal, top right: **API 사용신청** |
| 3 | Register your IP | portal: **계좌 App Key 관리** (account app key management) |
| 4 | Register the account, get the app key and secret | same screen |
| 5 | (recommended) Get mock-trading keys | portal: **모의투자 App Key 관리** |
| 6 | Put the keys in environment variables, make a first call | your computer |

## 1. A Kiwoom Securities account

You need a Kiwoom Securities account to apply. The portal's service page links to account opening.

## 2. Apply for the API

Click **API 사용신청** (apply for API use) at the top right of the [portal](https://openapi.kiwoom.com), log in, read the
terms and notes, and click **신청하기** (apply). A KakaoTalk message confirms the application.

<a id="register-ip"></a>

## 3. Register your IP — the step most people miss

Kiwoom **only accepts API authentication from registered IP addresses.** Register the public IP of the computer you
use before you get the app key. You can register up to 10 IPs.

- To see your public IP, search "what is my IP" in a browser or run `curl https://api.ipify.org`.
- **Home connections change IP from time to time.** If authentication suddenly stops working, check whether your IP
  changed.
- A laptop you move around, a server or a cloud machine needs its own IP registered. Places that get a new IP on every
  run, such as Google Colab, are hard to use with real keys; use the demo mode there.

## 4. Register the account, get the keys

Register your account under **계좌 App Key 관리** to get the app key and app secret.

!!! warning "You can download the keys only once"
    According to the portal, the key download works **once** and is disabled afterwards. Keep the file somewhere safe.
    If you lose it, reissue the keys on the portal. Treat the keys like a password: never paste them into code, GitHub
    or a chat.

## 5. Mock-trading keys (recommended)

Start with **mock trading**. It is a virtual account, so a wrong order costs nothing.

- Mock-trading keys are **separate from live keys**, under the **모의투자 App Key 관리** tab.
- Mock keys work only on the mock server (`mockapi.kiwoom.com`), live keys only on the live server (`api.kiwoom.com`).
  Mixing them gives error 8030 or 8031.
- Some APIs are not available in mock trading (error 8104).

## 6. Put the keys in and make a first call

Keep keys out of your code and in environment variables. The library and the MCP server use the same names.

=== "Windows (PowerShell)"

    ```powershell
    $env:KIWOOM_APP_KEY = "your_app_key"
    $env:KIWOOM_APP_SECRET = "your_app_secret"
    $env:KIWOOM_IS_MOCK = "true"   # for a mock-trading key
    ```

    These last only for the current window. To keep them, use a `.env` file in your project folder (below).

=== "macOS · Linux"

    ```bash
    export KIWOOM_APP_KEY=your_app_key
    export KIWOOM_APP_SECRET=your_app_secret
    export KIWOOM_IS_MOCK=true    # for a mock-trading key
    ```

For a `.env` file, write this in your project folder and read it with `KiwoomAPI.from_env(".env")`. Never commit `.env`
(add it to `.gitignore`).

```text
KIWOOM_APP_KEY=your_app_key
KIWOOM_APP_SECRET=your_app_secret
KIWOOM_IS_MOCK=true
```

Now check. If it prints Samsung Electronics' name, you are set.

```bash
pip install kiwoom-client
```

```python
from kiwoom_client import KiwoomAPI

api = KiwoomAPI.from_env(is_mock=True)  # a mock-trading key; is_mock=False for a live key
info = api.stock_info.basic_stock_info(stk_cd="005930")
print(info["stk_nm"])
```

!!! warning "is_mock defaults to the live server"
    `KiwoomAPI(...)` defaults to `is_mock=False`, the live server. With a live key, `api.order.*` places real orders.
    Pass `is_mock=True` when you use a mock-trading key.

The library gets the access token on the first call and renews it before it expires (after 24 hours).

### Several accounts: profiles

You can keep mock and live keys, or several accounts, side by side and pick one by name. Give each account its own `.env` file (or store it with `kiwoomcli setup` in the keychain) and register it as a profile. Mock or live must be stated.

```bash
kiwoom profiles add paper --env-file ~/kiwoom/paper.env --mock
kiwoom profiles add main --keychain 실전계좌 --live      # pip install "kiwoom-client[keychain]"
kiwoom profiles list                                     # name, mock/live, where the keys are; never a key
kiwoom --profile paper quote 005930
```

```python
from kiwoom_client import KiwoomAPI

api = KiwoomAPI.from_profile("paper", is_mock=True)  # is_mock is a check: a mismatch raises
```

The profiles file is `~/.kiwoom-client/profiles.json` (or `KIWOOM_PROFILES_FILE`) and looks like this:

```json
{
  "version": 1,
  "profiles": {
    "paper": {"is_mock": true, "env_file": "/home/me/kiwoom/paper.env"},
    "main": {"is_mock": false, "keychain": "실전계좌"}
  }
}
```

- Keys never go in this file; a field that looks like one (`app_key`, `secret` ...) is refused. The file is written `0600` (a current-user-only ACL on Windows), and a file other users can write is refused.
- Only the profile's own `.env` is read; a `KIWOOM_APP_KEY` exported in the shell is not mixed in. A `KIWOOM_IS_MOCK` in that `.env`, or the kiwoomcli alias's server, that disagrees with the profile is an error.
- There is no default profile. Without `--profile` or `from_profile()` the environment is used exactly as before.
- For the MCP server start `kiwoom-client-mcp --profile NAME`. The active profile shows in order previews and the audit log, and confirm tokens are bound to it ([MCP server — several accounts](mcp.en.md#several-accounts-profiles)).

## Common errors

| Error code | Meaning | What to do |
|---|---|---|
| 8030 · 8031 | Key type and server don't match | `is_mock=True` for a mock key, `False` for a live key |
| 8001 · 8002 | App key or secret is wrong | Check for stray spaces or quotes from copying |
| 8010 · 8040 · 8050 · 8103 | Device authentication failed (as Kiwoom's own client groups them) | Call from a registered IP; check whether your home IP changed |
| 8104 | Not available in mock trading | The feature works on the live server only |

Other errors are in [Troubleshooting](troubleshooting.md).

## Next

- Connect an AI agent (Claude, Cursor): [MCP server](mcp.md)
- Python examples: [Cookbook](cookbook/index.md)
- Build something from scratch: [condition-search alert bot in 10 minutes](tutorials/condition-alert-bot.md)
