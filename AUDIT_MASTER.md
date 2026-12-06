# 코드 감사 결과 (AUDIT_MASTER)

kiwoom-client 0.5.0(`main` f76a171)을 2026-12-07 에 정적 분석한 결과다. 코드는 읽기만 했고 테스트·린터·
인터프리터는 돌리지 않았다. 버그·경쟁 상태·경계값, 성능, 운영·보안(비밀값, `.env`·`.gitignore`, 타임아웃·재시도·백오프,
`print` 와 logger, 죽은 코드·의존성)을 봤다. 구조와 데이터 흐름은 `ARCHITECTURE.md` 에 있다.

`파일:줄` 은 이 커밋 기준이다. 서버 동작에 기대는 항목은 "확인 못 함" 으로 표시했다.

## 1. 요약

| 등급 | 건수 | 항목 |
|---|---|---|
| Critical | 0 | — |
| High | 2 | H1 시간 초과 주문의 중복 창 만료, H2 금액 한도가 재가격 주문 유형에서 `ord_uv` 를 믿음 |
| Medium | 8 | 토큰 재발급 몰림, WebSocket 재연결·수신 루프·구독 목록, 조건검색 세션 경쟁, 종목 목록 중복 다운로드, 0 채움 금액, LOGIN 무기한 대기 |
| Low | 16 | ETF 호가단위, 비유한 숫자, `rate_limit<=0`, `request_all` 잘림, `.gitignore` 등 |

### 상위 5개

1. **H1** — MCP 주문이 시간 초과로 끝나면 결과를 모르는 채로 중복 창(10초)이 이미 지나 있어, 에이전트가 바로 다시
   보내면 같은 실주문이 한 번 더 나갈 수 있다.
2. **H2** — `KIWOOM_MCP_MAX_ORDER_AMOUNT` 가 조건부지정가(`trde_tp=5`)·중간가(29–31)·모르는 코드에서 `ord_uv` 를
   단가로 믿어, 실제 체결 금액이 한도를 넘을 수 있다.
3. **M1** — 토큰이 거절된 동시 요청마다 토큰을 새로 받는다. 같은 앱키를 쓰는 데몬과 엇갈려 서로의 토큰을 무효로
   만들 수 있다(무효화 여부는 확인 못 함).
4. **M2·M3** — WebSocket 재연결이 처음 토큰을 계속 쓰고 1초 간격으로 끝없이 재시도하며, 재구독 중 끊기거나 객체가
   아닌 프레임이 오면 `listen()` 이 조용히 끝난다. MCP 조건검색·`watch` 는 서버를 다시 켤 때까지 시간 초과가 난다.
5. **M4** — MCP 조건검색 세션에 접속 잠금이 없어 병렬 첫 호출이 WebSocket 두 개를 열고, 한쪽 응답이 영구히 사라진다.

### 운영·보안 점검표

| 항목 | 결과 |
|---|---|
| 비밀값 노출 | 문제 없음. `repr`·로그·예외 메시지 어디에도 키·시크릿·토큰이 나오지 않는다(`src/kiwoom_client/_redact.py`, `src/kiwoom_client/auth.py` `_http_failure`). 토큰 캐시 파일은 키·시크릿을 저장하지 않고 0600 으로 원자적 교체한다(`src/kiwoom_client/_token_file.py:67-82`) |
| `.env` · `.gitignore` | `.env` 는 무시되지만 `.env.local`·`.env.prod` 같은 변형은 커밋될 수 있다(L6). pre-commit `forbid-local-artifacts` 도 정확히 `.env` 만 막는다 |
| 하드코딩된 비밀값 | 없음. `.env.example` 은 빈 자리표시자다 |
| 타임아웃 | REST·토큰 HTTP 30초(`src/kiwoom_client/base.py:162`, `src/kiwoom_client/auth.py:257`). WebSocket LOGIN 응답은 타임아웃이 없다(M8) |
| 재시도 · 백오프 | REST 는 429·`return_code 5` 에 선형 백오프, 토큰 오류에 1회 재발급. 시간 초과·전송 오류는 재시도하지 않는다 — 비멱등 주문에 맞는 동작이다. WebSocket 재연결은 고정 1초·무한(M2) |
| `print` 와 logger | `print` 는 `cli.py`·`mcp/cli.py`(사용자 출력)와 docstring 예시에만 있다. 라이브러리 경로는 모두 `logging` 을 쓴다. 고칠 것 없음 |
| 로그 내용 | `base.py` 디버그 로그는 api-id·경로·상태·`return_code` 만 남기고 헤더·본문은 남기지 않는다 |
| 주문 가드 | 실주문 opt-in, 읽기 전용, mcpb 고정값, 1회용 HMAC 확인 토큰, 모르는 필드 거절, 감사 로그 권한이 모두 의도대로다. asyncio 에서 검사와 반영 사이에 `await` 가 없어 원자적이다 |
| 워크플로 | `pull_request_target` 없음, 외부 값은 `env:` 로 전달. `publish.yml` 의 `pypa/gh-action-pypi-publish@release/v1` 만 SHA 고정이 아니다(L7) |
| 죽은 코드 | 테스트에서만 쓰는 도우미 2개(L14). 그 밖의 공개 이름은 모두 쓰인다 |
| 의존성 | 런타임 `httpx`·`websockets`, extras `pandas`·`mcp`·`docs`·`dev` 모두 쓰인다. 지울 것 없음 |

## 2. Critical · High

Critical 은 없다.

### H1 [High] 시간 초과된 주문은 중복 창이 이미 지나 있어 재시도하면 두 번 나간다

- 위치: `src/kiwoom_client/mcp/orders/gate.py:291` 이 `await sender()`(`:293`) **전에** `_recent` 에 시각을 찍는다.
- 원인: 중복 창 기본값은 10초(`src/kiwoom_client/mcp/orders/policy.py:33`), HTTP 타임아웃은 30초
  (`src/kiwoom_client/base.py:162`, MCP 서버는 기본값으로 `AsyncKiwoomAPI` 를 만든다). 정리 조건은 `now - t >= window`
  (`gate.py:220`).
- 시나리오: `place_order` 가 키움에 닿아 접수됐지만 응답을 잃어 30초 뒤 `httpx.ReadTimeout` → 도구 오류(감사 `failed`).
  에이전트가 곧바로 다시 시도하면 `order_preview` 의 `duplicate_of_recent`(`src/kiwoom_client/mcp/order_preview.py:465`)도,
  `_duplicate_problem` 도 30초 전 기록을 보지 못한다 → 새 확인 토큰 → **같은 실주문이 한 번 더** 나간다.
  오류 메시지도 원시 httpx 예외라 "결과를 모른다" 는 사실을 에이전트에게 알리지 않는다.
- 수정: 전송이 끝나거나 실패한 시점부터 창을 다시 세고, 결과를 모르는 실패는 "조회로 확인하기 전에는 다시 보내지
  말라" 는 `OrderRejected`(=`ValueError`, 도구 오류로 반환)로 바꾼다. 키움이 답한 `KiwoomAPIError` 는 그대로 올린다.

```diff
--- a/src/kiwoom_client/mcp/orders/gate.py
+++ b/src/kiwoom_client/mcp/orders/gate.py
@@ async def send(
-        self._recent[canonical(call.tool, call.body)] = self._monotonic()
+        key = canonical(call.tool, call.body)
+        self._recent[key] = self._monotonic()
         try:
             response = await sender()
         except Exception as exc:
+            self._recent[key] = self._monotonic()  # 결과를 안 시점부터 창을 다시 센다
             self._audit("failed", call, via, error=f"{type(exc).__name__}: {exc}")
-            raise
+            if isinstance(exc, KiwoomAPIError):
+                raise
+            raise OrderRejected(
+                f"주문 전송 결과를 알 수 없습니다({type(exc).__name__}). 체결·미체결 조회(get_orders)로 "
+                "확인하기 전에는 같은 주문을 다시 보내지 마세요"
+            ) from exc
+        self._recent[key] = self._monotonic()
         self._audit("sent", call, via, result=summarize_response(response))
```

- 검증: 가짜 monotonic 시계로 sender 가 창보다 오래 걸린 뒤 예외를 내게 하고, 바로 뒤 같은 주문이 거절되는지 본다.

### H2 [High] 금액 한도가 거래소가 가격을 다시 정하는 주문 유형에서 `ord_uv` 를 단가로 믿는다

- 위치: `src/kiwoom_client/mcp/orders/gate.py:122-126` 은 `NO_PRICE_TRADE_TYPES`(`src/kiwoom_client/mcp/codes.py:61-63`)
  일 때만 `ord_uv` 를 버린다. 그 밖의 `trde_tp` — 모르는 값 포함 — 는 `ord_uv` 를 그대로 믿는다(실패 시 열림).
- 시나리오:
  - `trde_tp="5"` 조건부지정가는 `LIMIT_PRICE_TRADE_TYPES`(`codes.py:58`)에 있다. 장중 미체결 잔량은 **종가 단일가
    시장가**로 바뀌므로, 하한가 `ord_uv` 로 큰 수량을 사면 한도 검사는 통과하고 종가에 체결돼 최대 약 1.86배(상한가/하한가)
    금액이 나갈 수 있다. KRX 규칙이라 확실하다.
  - `trde_tp="29"/"30"/"31"`(중간가, `src/kiwoom_client/codes.py`)은 어느 집합에도 없어 `ord_uv` 를 믿는다. 거래소가
    `ord_uv` 와 무관하게 중간가를 정한다면 `ord_uv="1"` 로 한도를 피한다(키움 동작은 확인 못 함).
  - 키움이 받지만 게이트가 모르는 표기(`"03"` 등)도 믿는다.
- 수정: 체결가가 `ord_uv` 를 넘을 수 없는 유형만 허용 목록으로 두고, 나머지는 상한가(ka10001)로 한도를 잰다.
  금 현물(kt50000 계열, `"00"`/`"10"`/`"20"`)은 주식 상한가 조회가 맞지 않을 수 있어 TR별 허용 목록으로 나눈다.

```diff
--- a/src/kiwoom_client/mcp/codes.py
+++ b/src/kiwoom_client/mcp/codes.py
+#: 체결가가 ord_uv 를 넘을 수 없는 trde_tp (순수 지정가 계열).
+#: 5(조건부지정가)는 뺀다 — 잔량이 종가 시장가로 바뀐다.
+PRICE_BOUNDED_TRADE_TYPES: frozenset[str] = frozenset({"0", "10", "20", "28", "62"})
--- a/src/kiwoom_client/mcp/orders/gate.py
+++ b/src/kiwoom_client/mcp/orders/gate.py
-    if kind == "new" and str(body.get("trde_tp", "")).strip() in NO_PRICE_TRADE_TYPES:
-        price = None
+    if kind == "new" and str(body.get("trde_tp", "")).strip() not in PRICE_BOUNDED_TRADE_TYPES:
+        # 거래소가 가격을 정하거나, 시장가로 바뀌거나, 모르는 유형: 한도에 ord_uv 를 믿지 않는다.
+        price = None
```

- 검증: `trde_tp` 5·29·`"03"` 에 작은 `ord_uv` 를 줘도 상한가 기준 금액으로 한도에 걸리는지, 순수 지정가(0)는
  지금처럼 `ord_uv` 로 재는지 본다.

## 3. Medium

### M1 토큰 재발급 몰림 — 거절된 동시 요청마다 새 토큰을 받는다

- 위치: `src/kiwoom_client/base.py:380-389`, `:414-423`(비동기 `:567-576`, `:600-609`)가 `refresh_token()` 을 무조건
  부르고, `src/kiwoom_client/auth.py:342-348`(비동기 `:449-455`)는 매번 `_clear()` 후 발급한다.
- 시나리오: 같은 낡은 토큰으로 나간 요청 N개가 `return_code 3` 을 받으면 잠금이 줄만 세울 뿐 N번 발급한다. 키움이 새 발급
  때 이전 토큰을 무효로 한다면(확인 못 함) 먼저 재시도한 요청이 다시 거절되고, 재발급 기회를 이미 써서
  `KiwoomTokenError` 가 난다. `token_cache` 를 쓰면 `_clear()` 가 다른 프로세스가 저장한 **더 새 토큰**도 지운다.
  이 앱키는 실매매 데몬과 공유된다.
- 수정: 요청에 실제로 쓴 토큰을 기억하고, 그 토큰이 아직 현재 토큰일 때만 재발급한다. `TokenProvider` 프로토콜은
  선택 인자로 넓혀 호환을 지킨다.

```diff
--- a/src/kiwoom_client/auth.py
+++ b/src/kiwoom_client/auth.py
-    def refresh_token(self) -> str:
+    def refresh_token(self, stale: str | None = None) -> str:
         with self._lock:
+            if stale is not None and self._token is not None and self._token != stale:
+                return self._token  # 다른 호출이 이미 바꿨다
             self._clear()
             self.issue_token()
--- a/src/kiwoom_client/base.py
+++ b/src/kiwoom_client/base.py
-            headers = self._build_headers(api_id, self._current_token(), cont_yn, next_key, extra_headers)
+            used_token = self._current_token()
+            headers = self._build_headers(api_id, used_token, cont_yn, next_key, extra_headers)
 ...
-                self.token_provider.refresh_token()
+                self._refresh(used_token)  # KiwoomAuth 면 stale 을 넘기고, 사용자 provider 는 예전대로
```

- 검증: `asyncio.gather` 로 5개 요청이 한 번씩 `return_code 3` 을 받을 때 `/oauth2/token` 이 정확히 한 번 불리는지.

### M2 WebSocket 재연결이 처음 토큰을 계속 쓰고, 1초 간격으로 끝없이 재시도하며, 실패한 소켓을 닫지 않는다

- 위치: `src/kiwoom_client/__init__.py:326`, `:542` 가 토큰 **문자열**을 넘기고 `src/kiwoom_client/websocket.py:102` 가
  저장, `_reconnect`(`:304-325`)가 재사용한다.
- 시나리오: 토큰 만료 뒤 연결이 끊기면 모든 재연결 LOGIN 이 실패 → 1초마다 `logger.exception`(스택 트레이스) → 하루
  약 8만 6천 번 LOGIN 시도. 실패할 때마다 새로 연 소켓이 덮어써져 닫히지 않는다.
- 수정: 지수 백오프(상한 60초, 지터), 첫 실패 뒤에는 트레이스 없는 경고, 실패한 소켓 닫기, 그리고 재연결 때 새 토큰을
  받는 선택 인자 `token_provider`.

```diff
--- a/src/kiwoom_client/websocket.py
+++ b/src/kiwoom_client/websocket.py
     async def _reconnect(self) -> bool:
+        delay = self.reconnect_delay
         while self._running:
-            await asyncio.sleep(self.reconnect_delay)
+            await asyncio.sleep(delay)
+            delay = min(delay * 2, self.max_reconnect_delay)
             try:
+                if self._token_provider is not None:
+                    self.access_token = await self._token_provider()
                 self._ws = await websockets.connect(self.ws_url)
                 await self._login()
             except (OSError, websockets.WebSocketException, KiwoomWebSocketError):
-                logger.exception("Reconnection failed. Retrying...")
+                logger.warning("Reconnection failed; next attempt in %.0fs", delay)
+                if self._ws is not None:
+                    with contextlib.suppress(Exception):
+                        await self._ws.close()
                 continue
--- a/src/kiwoom_client/__init__.py   (AsyncKiwoomAPI.create_websocket)
-        return KiwoomWebSocket(await self._auth.get_valid_token(), self._is_mock)
+        return KiwoomWebSocket(await self._auth.get_valid_token(), self._is_mock,
+                               token_provider=self._auth.get_valid_token)
```

### M3 재구독 중 끊기거나 객체가 아닌 JSON 프레임이 오면 `listen()` 이 끝난다

- 위치: `src/kiwoom_client/websocket.py:319-320` 의 재구독 `send` 가 `try` 밖에 있고, `:297-302`·`:328` 은 `data.get`
  전에 타입을 보지 않는다.
- 시나리오: 빠른 재연결 직후 서버가 닫으면(`websocket.py:143-145` 주석의 사례) `ConnectionClosed` 가 `listen()` 밖으로
  나간다. `[]`·`1` 같은 프레임은 `AttributeError`. MCP `ConditionSearchSession` 은 죽은 리스너를 보지 않아
  (`src/kiwoom_client/mcp/condition_search_session.py:48-52`) 이후 조건검색·`watch` 가 전부 15초 시간 초과가 난다.

```diff
--- a/src/kiwoom_client/websocket.py
+++ b/src/kiwoom_client/websocket.py
-            for payload in list(self._subscriptions):
-                await self.send(payload)
+            try:
+                for payload in list(self._subscriptions):
+                    await self.send(payload)
+            except (RuntimeError, websockets.ConnectionClosed):
+                logger.warning("Connection lost while restoring subscriptions. Retrying...")
+                continue
@@ def listen
-            await self._dispatch(data)
+            if not isinstance(data, dict):
+                logger.warning("Unexpected WebSocket frame: %r", raw)
+                continue
+            await self._dispatch(data)
--- a/src/kiwoom_client/mcp/condition_search_session.py
+++ b/src/kiwoom_client/mcp/condition_search_session.py
     async def _ensure_connected(self) -> KiwoomWebSocket:
+        if self._listen_task is not None and self._listen_task.done():
+            self._ws, self._listen_task = None, None  # 리스너가 죽었으면 다시 연결
+            self._dispatched_trnms.clear()
         if self._ws is None:
```

### M4 MCP 조건검색 세션의 접속 경쟁

- 위치: `src/kiwoom_client/mcp/condition_search_session.py:48-52` 에 잠금이 없다. MCP SDK 는 요청을 동시에 처리한다.
- 시나리오: 조건 목록 조회와 `watch` 가 함께 오면 둘 다 `_ws is None` 을 보고 각자 접속한다. A 는 wsA 에 `CNSRLST`
  디스패처를 달고, B 가 `_ws` 를 wsB 로 덮는다. 이후 `CNSRLST` 는 wsB 로 나가지만 디스패처는 이미 있다고 기록돼 wsB 에는
  달리지 않는다 → 그 요청 종류는 **영구 시간 초과**. wsA 는 닫히지 않는다. 같은 `(trnm, seq)` 동시 요청은 첫 future 를
  덮어쓰고, 정수 `seq` 는 문자열 응답과 맞지 않는다(`:65`, `:91-95`).

```diff
--- a/src/kiwoom_client/mcp/condition_search_session.py
+++ b/src/kiwoom_client/mcp/condition_search_session.py
+        self._connect_lock = asyncio.Lock()
     async def _ensure_connected(self) -> KiwoomWebSocket:
-        if self._ws is None:
-            self._ws = await self._connect()
-            self._listen_task = asyncio.create_task(self._ws.listen())
-        return self._ws
+        async with self._connect_lock:
+            if self._ws is None:
+                self._ws = await self._connect()
+                self._listen_task = asyncio.create_task(self._ws.listen())
+            return self._ws
@@ request / _dispatch
-        seq = payload.get("seq")
+        seq = None if payload.get("seq") is None else str(payload["seq"]).strip()
```

### M5 일부 종목만 구독 해지하면 재연결 목록에 남고, 구독 목록이 끝없이 자란다

- 위치: `src/kiwoom_client/websocket.py:228-244`, 재전송 `:319-320`.
- 시나리오: `subscribe("0B", ["005930", "000660"])` 뒤 `unsubscribe("0B", "005930")` 은 같은 페이로드가 아니라 아무것도
  지우지 않는다. 재연결 뒤 005930 이 다시 등록돼 끈 종목의 콜백이 돈다. 감시 목록을 돌리는 데몬은 `subscribe` 마다 목록이
  늘고, 재연결 때 전부 다시 보낸다.
- 수정: `(grp_no, type, item)` 집합으로 기억하고 재연결 때 그룹별 REG 를 다시 만든다. `__repr__` 의 개수도 집합 기준으로.

```diff
--- a/src/kiwoom_client/websocket.py
+++ b/src/kiwoom_client/websocket.py
-        self._subscriptions: list[dict[str, Any]] = []
+        self._registered: set[tuple[str, str, str]] = set()  # (grp_no, type, item)
@@ subscribe
-        self._subscriptions.append(payload)
+        if refresh == "0":
+            self._registered = {r for r in self._registered if r[0] != grp_no}
+        self._registered |= {(grp_no, t, i) for t in data["type"] for i in data["item"]}
@@ unsubscribe
-        self._subscriptions = [s for s in self._subscriptions if s != registered]
+        self._registered -= {(grp_no, t, i) for t in data["type"] for i in data["item"]}
```

### M6 종목 목록 캐시가 비어 있을 때 동시 이름 조회가 각자 ka10099 전체를 받는다

- 위치: `src/kiwoom_client/__init__.py:546-559`(비동기), `:330-349`(동기, 스레드).
- 시나리오: MCP 에서 "삼성전자, SK하이닉스, LG 시세" 처럼 병렬 호출이 오면 모두 캐시가 낡았다고 보고 여러 쪽짜리
  다운로드를 각자 한다. ka10099 는 TR별 초당 1회로 줄을 서므로 첫 응답 지연이 N배가 된다.

```diff
--- a/src/kiwoom_client/__init__.py   (AsyncKiwoomAPI)
+++ b/src/kiwoom_client/__init__.py
         self._stock_cache = StockCache()
+        self._stock_list_lock = asyncio.Lock()
@@ async def stock_list(...)
-        for market in self._stock_cache.stale(markets, refresh, cache_ttl):
-            ...
+        async with self._stock_list_lock:  # 한 번만 받고 동시 호출은 결과를 같이 쓴다
+            for market in self._stock_cache.stale(markets, refresh, cache_ttl):
+                ...
```

### M7 `to_number`·`to_dataframe` 이 0 으로 채운 금액을 문자열로 남긴다

- 위치: `src/kiwoom_client/parsing.py:88-89` 는 숫자가 `0` 으로 시작하면 그대로 돌려준다. 이 패키지의
  `src/kiwoom_client/mcp/intents/normalize.py:6` 은 키움이 금액을 `"000000070000"` 처럼 보낸다고 적고 있다.
- 시나리오: `to_dataframe(api.account.evaluation_balance_detail(...))` 의 `tot_evlt_amt` 열이 `object` 가 돼 `sum()` 이
  문자열을 이어 붙인다. `normalize()` 는 이미 키 이름으로 코드·날짜를 지키므로(`is_textual_key`) 앞자리 0 휴리스틱은
  그 경로에선 중복이다.
- 수정: `to_number(value, *, padded=False)` 를 더하고 `normalize` 가 숫자 키에 `padded=True` 를 넘긴다. 공개 기본 동작은
  그대로라 호환된다.

```diff
--- a/src/kiwoom_client/parsing.py
+++ b/src/kiwoom_client/parsing.py
-def to_number(value: Any) -> Any:
+def to_number(value: Any, *, padded: bool = False) -> Any:
 ...
-    if len(digits) > 1 and digits[0] == "0" and digits[1] != ".":
+    if not padded and len(digits) > 1 and digits[0] == "0" and digits[1] != ".":
         return value
```

### M8 WebSocket LOGIN 응답에 타임아웃이 없다

- 위치: `src/kiwoom_client/websocket.py:141` `await self._ws.recv()`.
- 시나리오: 핸드셰이크는 끝냈지만 LOGIN 에 답하지 않는 서버면 `connect()` 가 영원히 멈춘다. MCP 세션은 15초
  `wait_for` 보다 앞에서 접속하므로 도구 호출이 돌아오지 않는다(서버 동작에 따라 다름).

```diff
--- a/src/kiwoom_client/websocket.py
+++ b/src/kiwoom_client/websocket.py
-            raw = await self._ws.recv()
+            raw = await asyncio.wait_for(self._ws.recv(), self.login_timeout)  # 기본 10초
+        except asyncio.TimeoutError as exc:
+            raise KiwoomWebSocketError("LOGIN 응답이 없습니다(시간 초과)") from exc
```

## 4. Low

| # | 위치 | 문제 | 수정 |
|---|---|---|---|
| L1 | `src/kiwoom_client/mcp/order_preview.py:134-140`, `:294-300` | ETF·ETN·ELW 에 주식 호가단위 표를 쓴다. ETF 35,045원 매수가 35,000원으로 내려가고, 올바른 35,055원 정정이 "호가단위 아님" 으로 거절된다(안전한 쪽 오류) | 종목 구분(ka10099 `marketCode`)으로 ETF 계열은 별도 단위를 쓰거나, 맞추지 말고 명시 가격을 요구 |
| L2 | `src/kiwoom_client/mcp/orders/gate.py:103-108`, `order_preview.py:114-131`, `orders/checks.py:156-158` | `"Infinity"`·`"sNaN"` 이 `OverflowError`/`InvalidOperation` 으로 새어 나가 `rejected` 감사가 남지 않는다(전송은 안 됨) | `Decimal` 결과가 `is_finite()` 가 아니면 `None`/`ValueError` |
| L3 | `src/kiwoom_client/rate_limiter.py:41`, `:104` | `rate_limit=0` 이면 세 번째 요청에서 `ZeroDivisionError`, 음수면 음수 sleep | 생성자에서 `rate <= 0` 이면 `ValueError("use rate_limit=None to disable")` |
| L4 | `src/kiwoom_client/base.py:253-258`, `:457-464` | `request_all` 이 `max_pages` 에서 말없이 잘리고, `data_key` 없는 쪽은 응답 dict 전체를 행으로 넣는다 | 리스트가 아니면 건너뛰고, 잘리면 `logger.warning` |
| L5 | `src/kiwoom_client/_token_file.py:92-102` | 여러 프로세스가 한 캐시 파일을 쓰면 읽고-고치고-쓰기 사이에 서로 항목을 덮는다 | 옆 `.lock` 파일에 `fcntl.flock` (Windows 는 생략) |
| L6 | `.gitignore:7` | `.env` 만 무시해 `.env.local`·`.env.prod` 가 공개 레포에 올라갈 수 있다 | `.env.*` 와 `!.env.example` 추가, pre-commit 패턴도 같이 |
| L7 | `.github/workflows/publish.yml` | OIDC 게시 권한을 가진 잡이 `pypa/gh-action-pypi-publish@release/v1`(브랜치) 를 쓴다 | 다른 액션처럼 커밋 SHA + 버전 주석으로 고정 |
| L8 | `src/kiwoom_client/__init__.py:326`, `:542` | `create_websocket` 이 `is_mock` 만 보고 WS 주소를 고른다. `base_url` 만 모의로 바꾸면 REST 는 모의, WS 는 실서버 | `base_url` 로 WS 주소를 정하고, 모르는 주소면 `ws_url` 요구 |
| L9 | `src/kiwoom_client/spec/__init__.py:275-305` | `on(..., named=True)` 면 REAL 항목마다 필드 이름표(0B 57개, 0D 177개)를 다시 만든다. 시장 활동에 비례하는 유일한 CPU 경로 | 내부 `lru_cache` + `MappingProxyType`, 공개 `field_names` 는 복사본 반환 |
| L10 | `src/kiwoom_client/mcp/orders/gate.py:216-221`, `:291` | `KIWOOM_MCP_DUPLICATE_WINDOW=0` 이면 `_recent` 를 정리하지 않아 프로세스 수명 동안 자란다 | 창이 0 이면 기록하지 않는다 |
| L11 | `src/kiwoom_client/mcp/tools.py:48-81` | `discover_rest_tools()` 가 부를 때마다 15개 모듈을 반사한다(시작 때 2–4번) | `lru_cache` 로 튜플을 기억하고 리스트 복사본 반환 |
| L12 | `src/kiwoom_client/parsing.py:49-57` | `is_textual_key` 를 행 × 키마다 다시 계산 | `lru_cache(maxsize=8192)` |
| L13 | `src/kiwoom_client/stocks.py:60-81`, `:139-150` | 이름 검색마다 약 4,500개 이름을 다시 정규화하고 병합 목록을 다시 만든다 | `store()` 때 미리 계산 (프로파일로 필요할 때만) |
| L14 | `src/kiwoom_client/mcp/modes.py:53-56`, `src/kiwoom_client/mcp/orders/fields.py:35-36` | `discovery_from_env`, `order_tool_names` 는 테스트에서만 쓰인다 | 내부 API 로 보면 지우고 테스트로 옮긴다. 반공개로 보면 그대로 둔다 |
| L15 | `docs/cookbook/pagination.md:36-50`, `src/kiwoom_client/spec/validation.py:132-133` | 쿡북이 비공개 `api._client.request_all` 을 안내하고, 이 경로는 `validate_params` 를 건너뛴다 | 퍼사드에 공개 `request_all` 을 두거나 문서에 한계를 적는다 |
| L16 | `server.json` | `KIWOOM_IS_MOCK` 기본값을 `"true"` 로 적지만 코드 기본값은 실전이다. 값을 채워 주지 않는 클라이언트는 실전 서버에 붙는다(실주문 도구는 opt-in 이라 조회만) | 매니페스트 설명에 "비우면 실전" 을 적거나 코드와 맞춘다 |

## 5. 패치 로드맵

| 순서 | 묶음 | 항목 | 비고 |
|---|---|---|---|
| 1 | 주문 안전 | H1, H2 | #184 에서 수정됨 |
| 2 | 토큰 | M1, L5 | #172. 공유 앱키를 쓰는 데몬에 영향 — 릴리스 노트에 적는다 |
| 3 | WebSocket 안정성 | M2, M3, M5, M8, L8 | #173, #174, #176. `KiwoomWebSocket` 생성자에 선택 인자만 더해 호환 유지 |
| 4 | MCP 동시성 | M4, M6, L10, L11 | #175, #177 |
| 5 | 파싱 · 페이지 | M7, L4, L12, L15 | #178, #180. `to_number` 기본 동작은 그대로 둔다 |
| 6 | 입력 검증 | L1, L2, L3 | #179 |
| 7 | 저장소 위생 | L6, L7, L16 | #181. 코드 변경 없음 |
| 8 | 정리 | L9, L13, L14 | 측정 뒤 필요할 때 |

남은 Medium·Low 는 `ROADMAP.md` 와 GitHub 이슈(#172–#181)로 추적한다.
