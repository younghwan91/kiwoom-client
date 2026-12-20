# 변경 이력

이 프로젝트는 [Keep a Changelog](https://keepachangelog.com/ko/1.1.0/) 형식을 따르며,
[유의적 버전](https://semver.org/lang/ko/)을 사용합니다.

## [Unreleased]

## [0.7.1] - 2026-12-20

### Changed

- 실시간 시세에 한글 필드명을 붙이는 `ws.on(..., named=True)` 콜백이 체결 한 건마다 TR 의 필드 이름표를 새로 만들지 않고 타입마다 한 번만 만듭니다(한 건 처리 약 2~3배 빠름). 돌려주는 이름과 값은 그대로입니다. 그 밖에 재시도 판단·토큰 버킷·토큰 캐시·연속조회 루프를 sync/async 가 한 벌씩 공유하도록 내부를 정리했고(#234~#237), 공개 API·동작은 바뀌지 않습니다 (#238)

## [0.7.0] - 2026-12-08

### Added

- 이름 붙인 인증 프로필(여러 계좌) — 프로필 파일(`~/.kiwoom-client/profiles.json`, `KIWOOM_PROFILES_FILE`)이 이름마다 키 위치(`.env` 경로 또는 `kiwoomcli` 키체인 별칭)와 모의/실전만 적고, 키는 넣지 않습니다(비밀값처럼 보이는 필드는 거부). `KiwoomAPI.from_profile(name)`·`AsyncKiwoomAPI.from_profile(name)`, `kiwoom --profile NAME`, `kiwoom profiles list|add|remove`(키를 출력하지 않음), `kiwoom-client-mcp --profile NAME` 를 더했습니다. 서버는 프로필이 정하고 `is_mock`·`--mock`/`--live`·`KIWOOM_IS_MOCK`·`.env` 의 `KIWOOM_IS_MOCK`·kiwoomcli 별칭 서버는 같은지 검사만 합니다 — 다르면 바꾸지 않고 에러(`KiwoomProfileError`, `ValueError` 이기도)입니다. 프로필의 `.env` 만 읽어 셸의 `KIWOOM_APP_KEY` 가 섞이지 않습니다. 기본 프로필은 없어 이름을 주지 않으면 지금과 똑같이 동작합니다. 파일은 `0600`(윈도우는 토큰 캐시와 같은 현재 사용자 전용 ACL)으로 쓰고, POSIX 에서 다른 사용자가 고칠 수 있는 파일은 거부합니다. MCP 서버는 활성 프로필 이름과 모의/실전을 `instructions` 맨 앞·`order_preview`(`profile` 필드, `summary` 앞 `[프로필 이름 · 실전투자]`)·`doctor`·감사 로그의 모든 줄(`profile`·`server`)에 보이고, `confirm_token` 을 프로필에 묶어 다른 프로필로 띄운 서버에서는 거부합니다(프로필이 없으면 토큰 MAC 은 예전과 같음). 실주문 opt-in(`KIWOOM_MCP_ALLOW_LIVE_ORDERS`)은 그대로라 실전 프로필도 그것 없이는 주문 도구를 등록하지 않습니다. 문서 예제의 `from_profile(...)` 도 `is_mock=True` 를 넘기는지 테스트가 봅니다 (#201)
- 미국주식 실시간 WebSocket — `api.create_websocket(market="us")`(sync·async 둘 다)가 `/api/us/websocket`(국내와 같은 호스트, 포트 10000)에 붙는 `KiwoomWebSocket` 을 돌려줍니다. 실시간 타입 `FE`(체결가)·`FT`(10호가)·`F4`(주문 확인)·`F5`(체결)을 `ws.on(..., named=True)` 로 한글 필드명과 함께 받고, LOGIN·PING·끊긴 뒤 재로그인·재등록은 국내 소켓과 같습니다. 등록 요소는 종목코드 문자열이 아니라 `{"jmcode", "stex_tp"}` 맵이라 `kiwoom_client.websocket.us_item("NVDA", "ND")` 로 만들고, 미국 소켓에 문자열 종목코드를 넘기면 보내기 전에 `ValueError` 로 알립니다. 미국주식 조건검색 페이로드는 `api.us.condition_search`(`GCNSRLST`·`GCNSRREQ`·`GCNSRCLR` — usa20280·usa20281·usa20290·usa20291)입니다. URL·REG 모양·`trnm` 이름은 키움 공식 저장소(Apache-2.0, `9234fda`)의 `examples/미국주식/실시간시세`·`조건검색` 예제와 명세에서 가져왔고 **실서버 미검증**입니다(not yet verified live). F4·F5 는 내 주문·체결 알림을 받기만 하고 아무것도 주문하지 않습니다. MCP 서버는 미국주식 실시간을 내놓지 않습니다. `KiwoomAPI.demo()` 의 미국 소켓은 미국 종목 6개의 **가상 달러 가격**으로 FE·FT 를 보내고 조건검색에 답합니다(F4·F5 는 오지 않음). 국내 소켓의 기본값·URL·REG 페이로드·`REALTIME_TYPES`(19종)는 그대로이고, 미국 타입은 `US_REALTIME_TYPES` 에 따로 있습니다 (#209)
- OpenAPI 3.1 문서와 인터랙티브 레퍼런스 — TR 카탈로그의 REST TR 307개(국내주식 184·미국주식 121·OAuth 2)를 `scripts/gen_openapi.py` 가 [`docs/openapi.json`](docs/openapi.json)(약 1.1 MB)으로 만들어 문서 사이트(`/openapi.json`)에 싣고, [OpenAPI 레퍼런스](docs/openapi.md)(·영문) 페이지가 Redoc(jsDelivr 고정 버전 2.5.4, SRI)으로 보여 줍니다. 키움은 한 URL 에 여러 TR 을 두고 `api-id` 헤더로 가르므로 경로를 `/api/dostk/stkinfo#ka10001` 처럼 URL 조각으로 나눴습니다 — 조각은 요청에 실리지 않고, 진짜 경로는 `x-real-path`, TR 코드는 `x-kiwoom-api-id`·`operationId`, 파이썬 메서드는 `x-kiwoom-client-method` 에 있습니다. 서버(실서버·모의투자), Bearer 인증, 요청·응답 필드 스키마(설명 포함), 실주문·실환전 TR 의 ⚠️ 표시, 키움 공식 명세(Apache-2.0)의 출처 고지를 담고 WebSocket 은 뺍니다. Postman·Insomnia 로 가져갈 수 있고, 키움 공식 Postman 컬렉션 링크도 적었습니다. `python scripts/gen_docs.py` 가 같이 만들고, 테스트가 카탈로그와 같은지와 `openapi-spec-validator`(dev extra 에 추가)로 OpenAPI 3.1 유효성을 봅니다. wheel 에는 넣지 않습니다 (#198)
- `api.paginate(method, **fields)` / `api.paginate_rows(method, **fields)` — 엔드포인트 메서드를 그대로 넘겨 연속조회를 한 쪽씩 지연으로 따라가는 이터레이터입니다(`for row in api.paginate_rows(api.chart.stock_daily_chart, stk_cd="005930", max_pages=10)`). URL·api_id 를 적지 않고, `paginate_rows` 는 리스트 키를 TR 카탈로그의 응답 list 필드에서 찾습니다(`data_key=` 로 덮어쓰기). list 필드가 없거나 여럿인 TR 은 요청 전에 `ValueError` 로 알립니다. `AsyncKiwoomAPI` 는 `async for` 로 돌고, 미국주식(`api.us.*`)·`TypedKiwoomAPI`(쪽 타입이 응답 TypedDict 로 남음)에서도 됩니다. 쪽마다 메서드를 부르므로 Rate Limiter·재시도·토큰 갱신·`validate_params` 는 직접 부를 때와 같고, 연속 판정과 `max_pages` 경고(`strict=True` 면 `KiwoomError`)는 `request_all()` 의 것을 씁니다. `BaseClient.request()`·`request_all()` 동작은 바뀌지 않습니다 (#193)
- `to_dataframe()`·`to_ohlcv()`·`ohlcv_rows()`·`extract_records()` 가 리스트뿐 아니라 이터러블(`api.paginate_rows()` 이터레이터·튜플)의 행도 받고, 레코드 리스트를 담은 응답 dict 들의 리스트(`api.paginate()` 쪽, `data_key` 없는 `request_all()`)는 리스트를 이어 붙여 행으로 씁니다. 레코드 리스트가 없는 쪽 dict 리스트는 지금처럼 쪽 dict 가 행입니다 (#193)
- MCP 명세 전용 모드 — `kiwoom-client-mcp --spec-only`(또는 `KIWOOM_MCP_SPEC_ONLY=true`)는 키 없이 패키지 안 TR 카탈로그만 읽는 도구 4개(`spec_search` TR 검색(국내·미국주식), `spec_show` 필드·설명·코드값, `spec_snippet` kiwoom-client 파이썬 호출 코드(`api.<모듈>.<메서드>(...)`, 미국주식은 `api.us.*`, 늘 `is_mock=True`), `spec_error_code` 키움 공식 오류코드)와 `kiwoom://tr/{api_id}` 리소스만 등록합니다. 클라이언트 객체를 만들지 않아 네트워크 호출이 없고 시세·계좌·주문 도구가 하나도 없습니다. 설정된 앱키는 쓰지 않고 stderr 에 알리며, 데모보다 우선합니다. 명시적으로만 켜집니다 — `KIWOOM_MCP_DEMO=auto`(키가 없으면 데모)와 다른 기본값은 그대로입니다. `config <클라이언트> --spec-only` 스니펫, `doctor` 의 명세 전용 점검(`--check-auth` 여도 토큰 발급 안 함), Claude Desktop 번들의 "명세 전용 모드" 스위치(기본 꺼짐)도 더했습니다 (#194)
- `kiwoom call <api_id|모듈.메서드> key=value ...` — 라이브러리가 감싼 REST 조회 TR(국내·미국주식)을 명령줄에서 부릅니다. 필드는 TR 카탈로그로 미리 검사하고(`validate_params="error"`, 틀리면 토큰도 받지 않음), `kiwoom call <api_id> --help` 가 `spec.describe` 도움말을 보여 줍니다. `--all`/`--max-pages N` 은 연속조회를 `api.request_all` 로 끝까지 따라가고, `--demo` 로 키 없이 쓸 수 있습니다. **상태를 바꾸는 TR 은 거부합니다** — 조회만 하는 모듈의 허용 목록과 주문 모듈 안의 조회 세 개(ust31490 주문가능수량·ust31300 환전 예상 금액·ust31301 환율)만 부르고, `order`·`credit_order`(kt10000~kt10009·kt50000~kt50003)·미국주식 주문(ust20000~ust20003)·환전 신청(ust31302)·토큰 발급/폐기(au10001·au10002)·WebSocket·앞으로 생길 모듈은 클라이언트를 만들기 전에 거부합니다. 테스트가 카탈로그에서 상태를 바꾸는 TR 을 계산해 전부 거부되는지 확인합니다. 자동완성은 허용된 대상만 제안합니다 (#197)
- `kiwoom` 의 모든 명령에 `--format table|json|jsonl|csv` — `--json` 은 `--format json` 과 같고 그대로 됩니다. `jsonl`·`csv` 는 응답의 레코드 하나에 한 줄이고, `call` 의 표는 pandas 가 있으면 `to_dataframe()` 으로 숫자를 바꿔 보여 줍니다. `--demo` 배너는 `table` 이 아니면 stderr 로 나갑니다 (#197)
- 응답 키 타입 — `kiwoom_client.typed.TypedKiwoomAPI`·`AsyncTypedKiwoomAPI` 로 만들면 REST 메서드 303개(국내 182·미국주식 121)가 TR 별 응답 TypedDict 를 돌려준다고 타입 검사기에 알려, IDE 가 응답 키를 자동완성하고 mypy 가 오타 키를 잡습니다(`resp["stk_dt_pole_chart_qry"][0]["cur_prc"]` → `str`). 런타임은 `KiwoomAPI`·`AsyncKiwoomAPI` 의 빈 하위 클래스라 동작·응답(평범한 dict)이 같고 추가 의존성이 없습니다. `kiwoom_client.spec.responses` 가 자주 쓰는 TR 10개에서 모든 REST TR 로 늘었고(`KiwoomResponse` 공통 키 `return_code`·`return_msg`·`cont-yn`·`next-key` 포함, 목록은 `list[...Item]`, 필드 설명은 독스트링), 0.6.0 의 이름은 그대로입니다. 미국주식 타입은 `US` 로 시작합니다(`USDailyChartResponse`). `KiwoomAPI` 의 반환 타입은 `dict[str, Any]` 그대로입니다 — TypedDict 는 `dict[str, Any]` 인자에 넘길 수 없고 모르는 키가 mypy 오류라 기존 코드를 깨지 않게 따로 고르게 했습니다. `.pyi` 스텁은 약 291 KB → 499 KB, `responses.py` 는 22 KB → 506 KB, wheel 은 454 KB → 515 KB 가 됩니다 (#196)
- 키움 공식 오류코드 표 37개 — 공식 명세(Apache-2.0 커밋 `9234fda`)의 `error_codes` 를 `scripts/build_spec_catalog.py` 가 `kiwoom_client/spec/error_codes.json` 으로 함께 만듭니다. `spec.error_code(8005)`·`spec.error_codes()` 가 `ErrorCode`(`code`·`message`, 예외 클래스 `exception`·힌트 `hint`)를 돌려주고, `KiwoomAPIError` 에 공식 메시지 `official_message` 속성이 더해졌습니다(표에 없으면 `None`). 내는 예외 클래스와 `code`·`message`·`error_code` 는 그대로입니다. 힌트가 없던 1501·1504·1505·1511~1517·1687·1999·8006·8009·8011·8012·8015·8016·8020·8200 에 힌트를 더해 `str(exc)` 둘째 줄에 붙습니다(첫 줄은 그대로). 문서: [오류코드 전체 표](docs/error-codes.md)(·영문)를 `scripts/gen_docs.py` 가 생성하고, 표에 새 코드가 생겼는데 전용 예외도 힌트도 없으면 테스트가 실패합니다 (#192)
- 셸 자동완성 — `kiwoom completion <bash|zsh|fish|powershell>` 와 `kiwoom-client-mcp completion <셸>` 이 자동완성 스크립트를 출력합니다. 스크립트는 argparse 파서에서 만들어 서브커맨드·옵션·선택지가 저절로 맞고, `kiwoom endpoints` 검색어(api_id·`모듈.메서드`)와 MCP `config` 클라이언트·`--toolsets` 모듈 이름도 완성합니다. 추가 의존성·키·네트워크가 필요 없습니다 (#199)
- 미국주식 REST 엔드포인트 121개 — `api.us.<모듈>`(`kiwoom_client.overseas`)로 계좌(28)·종목정보(33)·시세(5)·차트(7)·주문(5)·순위정보(35)·업종(2)·투자정보(1)·관심종목(2)·환전(3)을 sync·async 둘 다 부릅니다. 시그니처·전송·토큰·연속조회·호출 제한은 국내와 같고, `.pyi` 스텁·필드 레퍼런스(`docs/reference/us_*.md`)·`spec.for_method("us.chart", "daily_chart")` 를 갖습니다. **실서버 미검증**입니다(not yet verified against the live server). `api.us.order`(ust20000~ust20003)와 `api.us.currency_exchange.request_exchange`(ust31302 환전 신청)는 실계좌에서 실제로 주문·환전합니다. MCP 서버는 미국주식을 도구로 내놓지 않고, 데모 백엔드는 미국주식 주문·환전 신청을 거부합니다. 미국주식 실시간은 아래 항목입니다
- 미국주식 계좌 수익률 TR 6개(usa21670·usa21680·usa21690·usa21730·usa21731·usa21732)의 요청 필드 `from` 을 `from_="20261101"` 로 넘길 수 있습니다. `from` 은 파이썬 예약어라 지금까지 `**{"from": ...}` 로만 넘길 수 있었습니다. 메서드가 보내기 전에 `from` 으로 바꾸므로 요청 바디·`validate_params` 검사는 그대로이고, `**{"from": ...}` 도 계속 됩니다. 두 철자를 함께 넘기면 `TypeError` 를 냅니다. `.pyi` 스텁·`api.describe()`·필드 레퍼런스의 호출 예도 `from_=` 를 씁니다. `BaseClient.request()` 동작은 바뀌지 않습니다 (#210)
- TR 카탈로그에 키움 공식 명세의 `미국주식` 메뉴 129개(REST 121·WebSocket 8)를 더했습니다. 국내 TR 과 같은 규칙으로 옮깁니다
- `KiwoomAPI.from_keychain()` / `AsyncKiwoomAPI.from_keychain()` — 키움 공식 CLI 가 `kiwoomcli setup` 으로 OS 키체인(macOS 키체인·Windows 자격 증명 관리자·Linux Secret Service)에 저장한 앱키·시크릿을 읽어 클라이언트를 만듭니다. 새 선택 설치 `pip install "kiwoom-client[keychain]"`(keyring·platformdirs)가 필요하고, 기본 설치와 `from_env()` 동작은 그대로입니다. `profile=`(setup 때의 계좌 별칭)·`is_mock=`·공식 `settings.json` 의 현재 별칭 순으로 항목을 고르며, 정할 수 없거나 별칭의 서버와 `is_mock` 이 다르면 실전 서버로 짐작하지 않고 `KiwoomKeychainError` 를 냅니다. 키체인에 쓰거나 지우지 않고, 키·시크릿을 로그나 예외 메시지에 넣지 않습니다
- 문서: 필드 레퍼런스 영어판 `docs/reference/*.en.md`(국내 15쪽·미국주식 `us_*` 10쪽·목차) — `/en/reference/...` 가 한국어 본문으로 대체되지 않고 hreflang(ko·en·x-default)·sitemap 에 영어판으로 실립니다. TR 제목은 메서드 독스트링의 영어명, 필드 표는 필드 id·영어명·한글명·필수·길이·설명입니다. 번역은 우리가 직접 옮긴 표 둘로 `scripts/reference_en/` 에 둡니다: 필드 id → 영어명 용어집(1,943개, 카탈로그의 필드 id 가 빠지면 테스트 실패)과 한국어 설명 원문 → 영어 표(510개, 원문이 바뀌면 그 칸은 한국어로 나가고 테스트는 경고만). `scripts/gen_docs.py` 가 한국어판과 함께 만들고 같은 신선도 검사를 받습니다 (#200)
- 문서: [공식 SDK와 무엇이 다른가](docs/vs-official.md)(·영문)와 README(한·영) 요약 절 — 키움 공식 저장소(`kwcli`·`kiwoomcli`)와 설치·파이썬 버전·호출 방식·비동기·키 저장·다루는 API 를 비교하고, 공식 쪽이 나은 경우와 `fetch_page` 코드·`kiwoomcli setup` 키를 옮기는 방법을 적었습니다.
- 문서: [왜 kiwoom-client 인가](docs/why.md)(·영문)의 키움 공식 저장소 라이선스를 현재 `LICENSE.md`·`NOTICE` 에 맞춰 Apache-2.0 으로 고쳤습니다

### Changed

- TR 카탈로그를 키움 공식 명세의 Apache-2.0 커밋 `9234fda`(2026-12-03)에 다시 고정하고, 독점 라이선스 시절에 뺐던 필드 설명(`Field.desc`)과 거기서 뽑은 코드값(`Field.codes`)을 국내·미국주식 TR 전부에 되살렸습니다(설명 4,861개·코드값 목록 1,066개). 명세 파일 내용은 옛 고정본 `c7a3d25` 와 같고 라이선스만 바뀌었습니다. `spec.describe()`·필드 레퍼런스(`docs/reference/*.md`)·`.pyi` 독스트링·MCP 입력 스키마와 `kiwoom://tr/*` 리소스가 설명·코드값을 다시 보여 줍니다. 코드값은 휴리스틱이라 검증에서 강제하지 않는 것은 그대로입니다. 요청/응답 예제와 오류 코드 표는 싣지 않습니다(`src/kiwoom_client/spec/SOURCE.md`)
- 키움 공식 명세의 `LICENSE`(Apache License 2.0)와 `NOTICE` 를 `src/kiwoom_client/spec/` 에 같이 싣고 wheel·sdist 에 넣습니다(Apache-2.0 §4). 카탈로그 `source` 에 `license` 를 적습니다. kiwoom-client 자체 코드의 라이선스는 MIT 그대로이고, "키움"·"Kiwoom" 상표 사용 범위도 바뀌지 않습니다
- MCP `--full` 의 `tools/list` 는 필드 설명이 들어가 약 228 K → 248 K 글자로 늘었습니다. 기본 `smart` 모드의 목록 크기는 그대로입니다

### Security

- 토큰 캐시(`token_cache=`·`KIWOOM_TOKEN_CACHE`)를 Windows 에서도 현재 사용자만 읽게 합니다. 지금까지는 `chmod(0o600)` 만 불러 Windows 에서는 폴더에서 물려받은 권한이 그대로였습니다. 이제 임시 파일에 토큰을 쓰기 전에 상속을 끊고 현재 사용자 SID 하나에만 모든 권한을 준 DACL 을 걸고(ctypes·advapi32, 추가 의존성·`icacls` 창 없음, 시스템 언어와 무관), 캐시가 새로 만든 폴더에도 같은 권한을 겁니다. 권한을 걸지 못하면(FAT·네트워크 드라이브 등) 경고만 남기고 캐시는 그대로 씁니다. POSIX 동작은 바뀌지 않습니다 (#195)

## [0.6.0] - 2026-12-07

### Added

- `KiwoomAPI.request_all()` / `AsyncKiwoomAPI.request_all()` — 연속조회를 끝까지 따라가 한 리스트로 돌려주는 공개 메서드입니다. 비공개 `api._client.request_all()` 대신 쓰며, 모듈 메서드처럼 `validate_params` 검사를 거칩니다. `request_all()` 에 키워드 인자 `strict=True` 를 주면 `max_pages` 에서 잘릴 때 경고 대신 `KiwoomError` 를 냅니다(기본은 경고). 쿡북·가이드·AI 규칙 파일이 공개 메서드를 안내합니다 (#180)
- 문서: `ROADMAP.md` — 정적 감사에서 남은 Medium·Low 항목과 구조 개선 방향을 우선순위별로 정리하고 GitHub 이슈(#172–#181)와 연결했습니다
- 문서: `ARCHITECTURE.md`(데이터 흐름·모듈 의존 관계·외부 API·파일·환경변수 표)와 `AUDIT_MASTER.md`(정적 감사 결과와 패치 로드맵)를 더했고, README(한·영)에 설치 → 키 준비 → 실행 순서, 주요 설정 값, 프로젝트 구조를 넣었습니다
- 문서: `docs/code_reviews/` — `src/kiwoom_client/` 소스 파일 88개마다 1:1 로 대응하는 심층 리뷰·데이터 흐름 명세(역할, 공개 인터페이스, 데이터 흐름, 의존 관계, 함수별 상세, 동시성·오류 처리, 리뷰 소견, 관련 테스트). 사이트에는 싣지 않는 작업 기록입니다
- 문서: 쿡북 [외국인·기관 일자별 순매수](docs/cookbook/investor-flow.md)(·영문) — `ka10059` 를 DataFrame 으로 만들고 연속 순매수 일수·최근 5일 합계를 구하는 예제. 금액(백만원)·수량(천주·단주) 단위를 밝힙니다
- 문서: [키 발급 따라하기](docs/api-key.md)(·영문) — 계좌·API 사용신청·IP 등록(빠뜨리기 쉬운 단계)·모의투자 키·환경변수·첫 조회·자주 나는 오류(8030/8031, 8001/8002, 단말기 인증 8010/8040/8050/8103, 8104)를 순서대로. 문제 해결에 등록하지 않은 IP 항목을 더했습니다
- 오류 안내: 8040·8050(단말기 인증 실패)에 "포털에 등록한 IP 에서 호출하는지" 확인하라는 한 줄 힌트를 붙입니다(`e.hint`·메시지). 예외 종류는 그대로입니다
- 문서: 쿡북 [분봉을 받아 5분봉으로 묶기](docs/cookbook/minute-chart.md)(·영문) — `ka10080` 1분봉을 `to_ohlcv()` 로 받아 `resample("5min")` 으로 묶는 예제. 테스트가 가짜 응답으로 실제 실행합니다
- 문서: README(한·영) 빠른 시작에 "키 없이 체험"(`kiwoom-client-mcp --demo`, Claude Code 등록 한 줄)과 `KiwoomAPI.demo()` 안내를, MCP 문서에 데모 모드 절(가상 데이터 경고, 되는 것·안 되는 것, `KIWOOM_MCP_DEMO`·`config --demo`·번들 `데모 모드` 항목)을, 편의 기능 문서에 `kiwoom --demo` 를 더했습니다
- `kiwoom-client-mcp config <client> --demo` — 키 자리표시자 없이 `--demo` 로 띄우는 설정을 출력합니다. `KIWOOM_MCP_DEMO=auto` 는 앱키·시크릿이 없을 때만 데모로 뜹니다. Claude Desktop 번들(.mcpb)은 키 입력을 선택으로 바꾸고 `데모 모드`(기본 `auto`) 항목을 더해, 키 없이 설치하면 바로 데모로 동작하고 키를 넣으면 실제 서버에 연결합니다. `kiwoom-client-mcp --demo doctor` 도 데모를 인식해 키를 요구하지 않고 인증 확인(네트워크)을 건너뜁니다
- 문서: 튜토리얼 [10분 만에 조건검색 알림 봇](docs/tutorials/condition-alert-bot.md)(·영문) — `KiwoomAPI.demo()` 로 키 없이 바로 돌아가는 조건검색 + 실시간 가격 알림 봇입니다. 주문은 하지 않고, 실제 계좌는 클라이언트 한 줄만 바꿉니다. 코드 블록은 테스트가 데모 백엔드로 실제 실행합니다
- MCP 데모 모드 — `kiwoom-client-mcp --demo`(또는 `KIWOOM_MCP_DEMO=true`)는 키 없이 데모 백엔드로 뜹니다. smart 모드의 의도 도구 전부와 `order_preview`→확인 토큰→`place_order` 흐름이 종이 거래로 동작하고, 서버 instructions 가 가상 데이터임을 밝히라고 지시하며 모든 도구 응답 첫 키가 `_demo` 입니다(오류는 `[데모]` 접두). 실제 키가 있어도 경고하고 쓰지 않으며, 데모 주문은 기본적으로 감사 로그에 남기지 않습니다
- CLI `kiwoom --demo` — 키 없이 `quote`·`chart`·`balance`·`find` 를 가상 데이터로 실행합니다. 출력 첫 줄에 `[데모] 가상 데이터` 배너가 붙고(`--json` 이면 stderr), 환경의 실제 앱키는 경고와 함께 무시합니다
- `KiwoomAPI.demo()` / `AsyncKiwoomAPI.demo()` — 키·계좌·네트워크 없이 데모 백엔드에 붙은 클라이언트를 만듭니다(`seed=` 로 합성 데이터 고정). 주문은 메모리 안의 종이 거래가 되고 `create_websocket()` 은 데모 WebSocket 을 돌려줍니다. `api.is_demo`·`api.demo_backend` 로 확인합니다
- 데모 WebSocket `kiwoom_client.demo.DemoWebSocket` — 소켓 없이 LOGIN·실시간 등록(REG/REMOVE)·0B 체결 푸시(합성 가격 주변의 가상 체결)·조건검색(CNSRLST/CNSRREQ, 가상 조건식 4개)을 흉내 냅니다. `KiwoomWebSocket` 의 `subscribe`·`listen`·콜백과 MCP 세션이 그대로 동작합니다
- 데모 종이 거래 — 데모 백엔드가 주식 매수·매도·정정·취소(kt10000~kt10003)를 메모리 안에서 체결·미체결로 시뮬레이션하고, 미체결(ka10075)·체결(ka10076)·주문내역(kt00007)·잔고·예수금에 반영합니다. 키움으로는 아무것도 전송하지 않으며, 신용·금현물 주문은 거부합니다
- 데모 백엔드 `kiwoom_client.demo.DemoBackend` — 키움 계좌·앱키·네트워크 없이 도는 프로세스 안 가짜 키움 서버(`httpx.MockTransport`)입니다. 실제 종목명·코드 20개에 시드 고정 합성 시세(오늘 기준 과거 영업일)를 주고, 응답 키는 TR 카탈로그를 따르며 모든 응답에 `"_demo"` 표시가 붙습니다. 가격은 실제 시세가 아닙니다
- 토큰 파일 캐시 — `KiwoomAPI(..., token_cache="경로")`(async 도 같음, `from_env()` 는 `KIWOOM_TOKEN_CACHE`)를 주면
  받은 토큰을 0600 JSON 파일에 두고, 같은 앱키·서버의 다음 프로세스(크론·스크립트·`kiwoom` CLI)가 만료 전까지
  다시 쓴다. 앱키·시크릿은 저장하지 않고, 갱신·폐기 때 파일도 고치며, 파일 오류는 경고만 남긴다. 기본은 메모리만(동작 변화 없음)
- 실시간: `ws.on("0B", cb, named=True)` — 콜백이 받는 `values` 키를 FID 번호(`"10"`) 대신 키움 스펙의 한글
  필드명(`"현재가"`)으로 바꾼 사본을 준다. 스펙에 없는 FID·타입은 그대로, 같은 타입의 다른 콜백은 FID 키를 받는다
- CI: 단위 테스트를 Windows·macOS 에서도 돌린다
- 문서: [프롬프트 모음](docs/prompts.md)(·영문) — Claude·Cursor 에 그대로 붙여 넣는 질문 19개와 쓰이는 도구·결과를 정리했습니다. 주문은 미리보기까지만 만들고, 테스트가 도구 이름 실존을 확인합니다

### Changed

- 내부 정리(동작 변화 없음): 서버 URL·타임아웃·레이트리밋·재시도·토큰 만료 여유·WebSocket 재접속 간격·MCP 주문 안전 기본값과 `KIWOOM_*` 환경변수 이름을 새 모듈 `kiwoom_client.config`(frozen dataclass + 환경변수 레지스트리)에 모았습니다. 기존 이름(`BaseClient.DEFAULT_TIMEOUT`, `KiwoomWebSocket.PROD_WS_URL`, `mcp.guard.ENV_VAR` 등)은 같은 값의 별칭으로 남고, 기본값·환경변수 해석·에러 메시지는 그대로입니다
- 내부: `src/kiwoom_client` 의 비공개·내부 함수와 클래스에 Google 형식 docstring(Args·Returns·Raises)을 채우고 `__init__` 몇 곳에 `-> None` 을 붙였습니다. 공개 API 의 docstring·시그니처와 동작은 그대로입니다
- README 데모 GIF(`scripts/demo_mock_session.py`)가 자체 가짜 서버 대신 `kiwoom-client-mcp --demo` 와 같은 데모 백엔드로 돌아가도록 바꾸고 GIF 를 다시 만들었습니다. 화면에 `[DEMO]` 배너와 `_demo` 표시가 보입니다
- **동작 변화** `normalize()`·`to_dataframe()`: 0 으로 채운 금액·수량(`"000000070000"`, `"-00000001200"`)을 이제 숫자로 바꿉니다(#178). 전에는 문자열로 남아 `tot_evlt_amt` 같은 열이 `object` 가 되고 `sum()` 이 문자열을 이어 붙였습니다. 필드 이름으로 가리므로 코드·날짜·식별자(`stk_cd`·`ord_no`·`acnt_no`·`*_dt` 등)는 전처럼 문자열이고, 접미사로 못 잡는 코드·시각 필드(`*_tp`·`type`·`*_cls`, WebSocket `item`, 실시간 FID `9203` 주문번호·`908` 체결시간 등)도 0 으로 채운 값은 문자열로 남깁니다. 같은 필드에서 0 채움이 없는 값은 전처럼 숫자로 바꿉니다. 이름 없는 값(`normalize("007")`)과 `to_number()` 단독 호출은 그대로이고, 0 채움 금액을 숫자로 읽으려면 새 키워드 인자 `to_number(v, padded=True)` 를 씁니다. 0 채움 값을 문자열로 기대하던 코드는 `to_dataframe(..., numeric=False)` 나 `normalize(..., exclude=[...])` 로 예전 값을 받을 수 있습니다

### Fixed

- WebSocket 재연결(#173): 끊긴 뒤 처음 받은 토큰을 계속 쓰며 1초마다 끝없이 재시도하던 것을 고쳤습니다. `KiwoomWebSocket(..., token_provider=, max_reconnect_delay=60, login_timeout=10)` 선택 인자를 더했고 `create_websocket()` 은 클라이언트의 토큰 갱신 함수를 넘깁니다. 재시도 간격은 지터를 섞어 두 배씩 늘고(상한 60초), 트레이스는 첫 실패에만 남기며, 실패한 소켓은 닫고, LOGIN 응답이 10초 안에 없으면 `KiwoomWebSocketError` 를 냅니다. 기존 생성자 호출은 그대로 동작합니다
- WebSocket `listen()`(#174): 재구독 중 연결이 끊기면 `ConnectionClosed` 로, `[]`·`1` 같은 객체가 아닌 프레임에는 `AttributeError` 로 끝나던 것을 고쳤습니다. 재구독 실패는 재연결을 이어 가고 객체가 아닌 프레임은 경고 후 건너뜁니다. MCP 조건검색 세션은 리스너가 멈춘 연결을 버리고 다음 요청에서 다시 접속합니다
- MCP 조건검색 세션(#175): 병렬 첫 호출이 WebSocket 을 두 개 열어 한쪽 응답이 사라지던 것을 잠금으로 막았습니다. `seq` 는 문자열로 맞춰 정수 `1` 요청도 키움의 `"1"` 응답과 짝이 맞고, 같은 `(trnm, seq)` 요청이 진행 중이면 앞 요청을 덮어쓰지 않고 오류를 돌려줍니다
- WebSocket 구독 목록(#176): 일부 종목만 `unsubscribe` 하면 재연결 때 다시 등록되고 같은 `subscribe` 를 반복하면 목록이 계속 자라던 것을 고쳤습니다. 등록을 `(grp_no, type, item)` 집합으로 기억해 해지한 종목만 빼고, `refresh="0"` 은 그 그룹을 바꾸며, 재연결 때는 그룹·타입별 REG 를 다시 만듭니다
- 토큰 재발급 몰림(#172): 같은 토큰으로 나간 요청이 동시에 거절(`return_code 3`·HTTP 401)되면 요청마다 `/oauth2/token` 을 불렀는데, 이제 요청마다 보낸 토큰을 기억해 그 토큰이 아직 현재 토큰일 때만 재발급하므로 동시에 거절된 요청들이 재발급 한 번을 함께 씁니다. `KiwoomAuth.refresh_token(stale=None)`(async 도 같음)이 선택 인자를 받고, `stale` 이 없는 기존 사용자 `TokenProvider` 는 예전처럼 인자 없이 불립니다
- 토큰 파일 캐시(`token_cache`): 재발급할 때 파일에 다른 프로세스가 쓴 더 새 토큰이 있으면 지우지 않고 받아 씁니다. 메모리의 토큰이 만료 직전이면 `get_valid_token()` 이 새로 발급하기 전에 파일의 더 새 토큰을 먼저 받아들입니다
- 토큰 발급·폐기 응답이 HTTP 200 인데 본문이 JSON 이 아니거나(점검 안내 HTML 등) JSON 객체가 아니면 `json.JSONDecodeError`·`AttributeError` 대신 `KiwoomAuthError` 를 냅니다(#179)
- REST 응답 본문이 JSON 객체가 아닌 JSON(배열·문자열·숫자)이면 맨 `TypeError` 대신 `KiwoomAPIError`(`code` -1)를 냅니다. JSON 이 아닌 본문은 전처럼 `ValueError` 입니다(#179)
- 종목 검색: 종목 목록 캐시가 비어 있을 때 `find_stock`·`stock_code`·`stock_list` 를 동시에 부르면(MCP 병렬 도구 호출, 여러 스레드) 호출마다 ka10099 전체 목록을 따로 받던 것을 고쳤습니다. 이제 시장마다 한 번만 받고 나머지 호출은 그 결과를 기다려 씁니다(동기는 `threading.Lock`, 비동기는 `asyncio.Lock`). `refresh=True` 는 전처럼 매번 받습니다
- `extract_records(resp, key=...)`·`to_dataframe(resp, key=...)`: 지정한 키의 값이 문자열(또는 bytes)이면 글자 하나하나를 레코드로 돌려주던 것 — 이제 레코드가 없는 것으로 봅니다(#179)
- MCP `order_preview`·`place_order`·`modify_order`: 클라이언트의 ka10099 종목 캐시에 ETF·ETN·ELW 로 올라 있는 종목은 주식 호가단위 표로 단가를 맞추지 않습니다. 전에는 올바른 ETF 매수가(35,045원)가 35,000원으로 내려가고, `side` 없는 정정 35,055원이 "호가단위 아님" 으로 거절됐습니다. 이제 넣은 단가를 원 단위 정수로만 받아 그대로 보내고(키움이 호가단위를 검사합니다) 경고를 붙입니다. 캐시에 없는 종목은 전처럼 주식 표로 맞춥니다
- MCP 주문: 수량·단가에 `"Infinity"`·`"NaN"`·`"sNaN"` 을 넣으면 `OverflowError`·`decimal.InvalidOperation` 이 새어 나가 감사 로그에 `rejected` 가 남지 않던 것. 이제 `order_preview` 는 "유한한 숫자" 오류를 돌려주고, 주문 게이트는 이런 값을 거부하며 `rejected` 를 기록합니다(전송은 전에도 되지 않았습니다)
- `RateLimiter`·`PerKeyRateLimiter`(async 포함)와 `BaseClient`·`KiwoomAPI` 가 `rate_limit<=0`·`rate_burst<=0` 을 생성할 때 `ValueError` 로 거부합니다. 전에는 0 이 세 번째 요청에서 `ZeroDivisionError` 로, 음수가 음수 sleep 으로 터졌습니다. 제한을 끄려면 전처럼 `rate_limit=None` 을 씁니다
- `tick_size(nan)` 이 docstring 대로 `ValueError` 를 냅니다(전에는 `decimal.InvalidOperation`). `round_to_tick`·`round_up_to_tick`·`add_ticks`·`ticks_between` 도 NaN·무한대에 `ValueError` 를 내고, `is_on_tick` 은 `False` 를 돌려줍니다. 유한한 가격의 결과는 그대로입니다
- `.env` 읽기: `KEY="값" # 주석` 처럼 따옴표 값 뒤에 붙은 주석을 먼저 떼고 따옴표를 벗깁니다. 전에는 따옴표가 남아 `KIWOOM_IS_MOCK="true" # 모의` 가 파싱에 실패했습니다. 따옴표 안의 `#` 은 그대로 값입니다
- `request_all()`: `data_key` 를 줬는데 그 키가 없거나 리스트가 아닌 쪽(빈 마지막 쪽 등)에서 응답 dict 전체가 행으로 섞이던 것(`[행, 행, {"return_code": 0, ...}]`). 이제 그 쪽은 아무것도 더하지 않습니다. `data_key` 없이 부르면 전처럼 쪽마다 응답 dict 를 돌려줍니다 (#180)
- `request_all()` 이 `max_pages`(기본 100)에 닿아 남은 쪽을 버릴 때 아무 신호가 없던 것. 이제 `kiwoom_client` 로거에 경고를 남깁니다 (#180)
- `validate_params` 를 켜도 `api._client.request_all()` 은 검사를 건너뛰던 것. 검증 층이 `request_all()` 도 검사한 뒤 넘깁니다 (#180)
- 저장소: `.gitignore` 와 pre-commit 이 `.env.local`·`.env.prod` 같은 `.env.*` 사본도 막습니다(`.env.example` 만 예외). PyPI 게시 액션을 커밋 SHA(v1.14.3)로 고정했고, `server.json` 의 `KIWOOM_IS_MOCK`·`KIWOOM_MCP_MODE` 설명을 실제 기본값에 맞췄습니다

- MCP 주문 중복 방지: 중복 판단 시간(`KIWOOM_MCP_DUPLICATE_WINDOW`, 기본 10초)을 보낸 순간이 아니라 응답(또는 오류)을 받은 순간부터 잽니다. 전에는 응답이 HTTP 타임아웃(30초) 뒤에 실패하면 곧바로 다시 보낸 같은 주문을 중복으로 보지 못해 두 번 나갈 수 있었습니다. 키움 응답 없이 끝난 전송(타임아웃·연결 끊김)은 "주문 결과 불명" 도구 오류로 돌려주고 `get_orders` 로 먼저 확인하라고 안내하며, 감사 로그 `failed` 에 `outcome: "unknown"` 을 남깁니다. 키움이 오류로 답한 경우는 전처럼 그대로 전달합니다
- MCP 주문 금액 한도(`KIWOOM_MCP_MAX_ORDER_AMOUNT`)가 순수 지정가 계열(`trde_tp` 0·10·20·28·62, 금현물 00·10·20)에서만 `ord_uv` 를 믿습니다. 전에는 거래소 가격 주문만 상한가로 계산해, 장 마감에 시장가로 바뀌는 조건부지정가(5)·중간가(29~31)·목록에 없는 코드는 `ord_uv` 보다 비싸게 체결될 수 있는데도 단가로 금액을 계산했습니다. 이제 이 주문들도 상한가로 금액을 묶고, `order_preview` 는 예상금액을 비우고 경고합니다
- Claude Desktop 번들(.mcpb)이 실주문 opt-in(`KIWOOM_MCP_ALLOW_LIVE_ORDERS`)을 직접 `false` 로 고정합니다. 전에는 값이 없기만을 기대해, 사용자 환경변수(Windows 사용자 변수 등)에 `true` 가 있으면 번들 설명과 달리 실전 주문 도구가 등록될 수 있었습니다. 번들 빌드 검사가 고정값을 확인합니다
- MCP 주문 감사 로그: 데모 모드에서 `KIWOOM_MCP_AUDIT_LOG=""`(빈 값)이면 기본 경로로 풀려 종이 거래가 실제 감사 로그에 `sent` 로 섞이던 것 — 데모에서는 빈 값도 끔으로 본다. `place_order`·`modify_order`·`cancel_order` 가 스키마 밖 인자나 주문을 만들 수 없는 인자로 거부한 경우도 이제 `rejected` 로 남긴다(토큰은 쓰지 않음)
- MCP: 주문 금액 한도(`KIWOOM_MCP_MAX_ORDER_AMOUNT`)가 시장가·최유리·최우선 같은 거래소 가격 주문에서도 `ord_uv` 를 믿어, `ord_uv:"0"`(또는 하한가)을 넣으면 금액이 작게 계산돼 한도를 통과하던 것. 이 주문들은 `ord_uv` 를 무시하고 상한가로 금액을 묶으며, 0 이하 단가도 읽을 수 없는 값으로 본다. 원시 TR 미리보기는 이 경우 예상금액을 비우고 경고한다
- 토큰 만료 시각: 키움의 `expires_dt`(한국 시각)를 컴퓨터의 현지 시각으로 읽어, UTC 서버(Docker·CI)에서는 만료된 토큰을 9시간 더 유효하게 보던 것. 이제 어느 시간대에서든 KST 로 읽는다. 새 토큰 파일 캐시가 죽은 토큰을 다음 프로세스에 넘기거나 WebSocket LOGIN 이 실패하던 일이 없어진다. KST 컴퓨터에서는 동작이 같다
- Windows: 출력이 파이프·파일로 가면 쓰이는 레거시 코드 페이지(cp949·cp1252)에서 `kiwoom --help`·
  `kiwoom-client-mcp --help` 등이 `UnicodeEncodeError` 로 죽던 것. 인코딩할 수 없는 글자(cp949 의 `—` 등)는 `?` 로 찍는다
- 개발용 Claude Code 훅 `live_order_guard.py` 가 cp1252·cp949 콘솔에서 차단 메시지를 못 찍어 명령을 그대로
  통과시키던 것(fail-open). 응답을 ASCII JSON 으로 쓰고 stdin 은 UTF-8 로 읽는다. Windows 경로(`C:\...\x.py`)로 가리킨 스크립트도 읽는다

- MCP: 2단계 주문 — `order_preview` 가 그 주문에만 쓸 수 있는 1회용 `confirm_token`(HMAC, 120초)을 돌려주고,
  종목명·수량·단가로 주문하는 `place_order`·`modify_order`·`cancel_order` 는 토큰이 없거나 파라미터가 다르거나
  만료·재사용이면 전송하지 않고 거부한다(실주문 opt-in 가드 뒤에만 등록). `order_preview` 는 정정·취소(`action`)와
  신용·금현물 TR(`tool`+`params`) 미리보기도 만든다
- MCP: `order_preview` 가 서버 연결이 있으면 상·하한가(ka10001)·매수 주문가능수량(kt00011)·매도가능수량(kt00018)을
  조회해 위반은 `errors`(토큰 발급 안 함), 근접·조회 실패는 `warnings` 로 돌려준다
- MCP: 주문 한도·허용 종목 — `KIWOOM_MCP_MAX_ORDER_AMOUNT`(원, 시장가는 상한가로 계산)·`KIWOOM_MCP_MAX_ORDER_QTY`·
  `KIWOOM_MCP_ALLOWED_STOCKS`(쉼표)·`KIWOOM_MCP_DAILY_ORDER_LIMIT`(프로세스·KST 하루). `order_preview` 와 전송 직전
  둘 다에서 강제하고, 설정하지 않으면 제한 없음
- MCP: 중복 주문 방지 — TR 도구·요청 필드가 똑같은 주문이 `KIWOOM_MCP_DUPLICATE_WINDOW`(기본 10초, `0` = 끔) 안에
  다시 오면 새 토큰이어도 전송하지 않고 거부한다
- MCP: 주문 감사 로그 — 미리보기·거부·전송·실패를 JSONL 로 `KIWOOM_MCP_AUDIT_LOG`(기본
  `~/.kiwoom-client/mcp-audit.jsonl`, `off` = 끔)에 남긴다. 키·토큰은 쓰지 않고 계좌번호는 마스킹, 파일 `0600`
- MCP: 읽기 전용 모드 `KIWOOM_MCP_READ_ONLY=true` — 모의투자·opt-in 과 상관없이 주문 도구를 하나도 등록하지 않는다
  (`doctor` 도 보고)
- MCP: `place_order`·`modify_order`·`cancel_order` 가 스키마 밖 인자(`trde_tp` 등)를 받으면 전송하지 않고 거부한다.
  주문 안전장치 회귀 테스트 묶음 — 모든 경로 × 차단 조건에서 주문 요청 0건, 문서에 안전장치 표
- 문서 사이트: 모든 페이지에 Open Graph·Twitter Card 메타, 홈에 JSON-LD(SoftwareApplication·SoftwareSourceCode).
  CI 가 빌드한 사이트를 `scripts/check_site_seo.py` 로 검사한다
- 문서 사이트: 한/영 `hreflang` 을 절대 URL + `x-default` 로. 영어판이 없어 한국어 본문으로 대체된 `/en/` 사본은
  canonical 을 한국어판으로 돌리고 hreflang·sitemap 에서 뺀다(중복 문서 정리)
- 문서 사이트: 주요 페이지(홈·why·migration·MCP·FAQ·문제 해결·쿡북 등, 한/영)에 검색 결과용 제목(`seo_title`)과
  설명(`description`) — 내비게이션 이름은 그대로
- 문서 사이트: 생성 페이지(엔드포인트 목록·필드 레퍼런스 15쪽)도 `scripts/gen_docs.py` 가 검색 제목·설명을 함께 만든다
- 문서 배포 뒤 바뀐 페이지 URL 을 IndexNow(Bing·Naver 등)에 알린다 — `scripts/indexnow.py`, 키 파일 `docs/<키>.txt`.
  실패해도 배포는 성공으로 둔다
- 문서 사이트: 쓸모 있는 링크를 단 404 페이지(noindex), 바닥글 GitHub·PyPI 링크, `site_author`
- 문서: "맥·리눅스에서 키움증권 API 쓰기"(한/영) — OCX 없이 설치부터 첫 조회·일봉 DataFrame·실시간 체결·서버 실행까지
- README(한/영) 첫 문단에 OpenAPI+(OCX) 대체·자동매매 용도를 밝힌다
- PyPI 요약·키워드에 "OCX 없이 macOS·Linux" (`openapi-plus`·`macos`·`linux`)
- 문서(영어): "Migrating from OpenAPI+ (OCX) / pykiwoom" — TR·함수·주문 코드·실시간 타입 대응표 영어판.
  영어판 링크의 "(Korean)" 표시가 번역이 생긴 페이지에 남지 않게 검사(`tests/test_docs_en.py`)
- 문서(영어): 쿡북 첫 페이지·일봉 DataFrame·연속조회(pagination) 영어판 — 예제는 한국어판처럼 테스트가 가짜 응답에 대고 실행한다
- 문서(영어): 쿡북 "호가단위에 맞춘 지정가 주문(모의투자)"·"잔고·평가 요약" 영어판
- 문서(영어): 쿡북 "WebSocket 실시간 체결·호가"·"조건검색 실시간" 영어판
- 문서(영어): 쿡북 "asyncio 동시 조회"·"호출 제한(429) 다루기" 영어판 — 쿡북 전 페이지 영어판 완료
- 문서(영어): "편의 기능"(from_env·종목코드 찾기·코드값 상수·to_ohlcv·호가 계산·예외·CLI) 영어판
- MCP: 의도 도구 골격 `kiwoom_client.mcp.intents` — 등록 레지스트리, 숫자·퍼센트·날짜 정규화, 종목 인자(이름 또는 코드)
  해석(모호하면 후보 목록 에러), 기본 행 수 제한. `stock_snapshot` 은 `stock`(종목명)도 받고 가격의 등락 부호를 떼어 낸다
- MCP 프롬프트 `market_today`(오늘 시장)·`rebalance`(리밸런싱 계획 — 미리보기와 사용자 확인 전에는 주문 안 함).
  서버 `instructions`·`kiwoom://guide` 는 "편의 도구 먼저 → 없으면 `search_tools` → 주문은 미리보기·확인 뒤
  `confirm_token`" 순서로 다시 썼다
- MCP: `get_chart` 의도 도구 — 일·주·월·분봉 OHLCV(오름차순)와 요약(기간 수익률·고저·평균 거래량·5/20 이동평균)을
  한 번에, 연속조회로 `count` 개까지. pandas 없이 쓰는 `ohlcv_rows()`(`to_ohlcv` 와 같은 필드 규칙) 추가
- Claude Desktop 원클릭 번들 `kiwoom-client-<버전>.mcpb`(MCPB manifest 0.4, `uv` 서버 — 코드는 PyPI 에서 받는다).
  설치 화면에서 앱키·시크릿(가림), 모의투자 여부(기본 켬), 모드, toolset 을 받고 실주문 opt-in 은 넣지 않는다.
  `scripts/build_mcpb.py` 가 공식 `@anthropic-ai/mcpb` 로 검증·팩하고, CI 가 매 PR 에 돌린다.
  릴리스 태그 때 PyPI 배포가 끝나면 GitHub Release 에 붙는다(`mcpb-release.yml`)
- `kiwoom-client-mcp doctor` — 서버를 띄우지 않고 설정 점검: 파이썬·`mcp` 버전, 환경변수 유무(값은 출력 안 함),
  모의/실전·모드·toolset·실주문 가드 상태, 노출될 도구 수와 `tools/list` 크기. 기본은 네트워크 호출 없음,
  `--check-auth` 일 때만 토큰을 한 번 발급한다(폐기 안 함)
- MCP: `get_quotes` 의도 도구 — 최대 20종목의 현재가·등락률·거래량·거래대금·시가총액을 ka10095 요청 한 번에. 종목별 부분 실패는 그 종목만 error
- `kiwoom-client-mcp config vscode`(GitHub Copilot 의 `.mcp.json`·`~/.copilot/mcp-config.json`, `type: "stdio"`)·
  `config gemini-cli`(`~/.gemini/settings.json`). `config claude-desktop` 안내에 `.mcpb` 원클릭 설치를 먼저 적는다
- 문서: MCP 페이지(한/영)를 "무엇을 물어보면 되나" 표(질문 → 쓰이는 도구 → 호출 수)로 시작한다. why 페이지에 공식 MCP 와의
  구조 차이를 사실만 두 줄
- MCP: `market_movers` 의도 도구 — 거래량·상승률·하락률·거래대금·거래량 급증 상위를 시장별로, 순위 TR 요청 코드를 채워 정규화된 행으로
- MCP: `investor_flow` 의도 도구 — 종목의 일별 투자자별(개인·외국인·기관 등) 순매수와 기간 합계·순매수일 수(ka10059)
- MCP: `get_orders`(미체결·체결 주문, 다른 날 포함 — 미체결 행에 취소 미리보기 인자)·`get_buying_power`(종목별 주문가능수량·
  금액, 계좌 예수금·D+2·주문가능금액) 의도 도구
- MCP: `get_portfolio` 의도 도구 — 보유 종목별 비중(총자산·주식 대비)·평가손익·수익률, 현금(D+2)·주문가능금액·총자산, 계좌번호 마스킹
- MCP: `rebalance_plan` 의도 도구 — 목표 비중까지 매수/매도 수량(정수 주식·호가단위 단가, 매도 먼저, 현금 안에서만 매수)을
  계산만 하고 주문은 보내지 않는다. 행마다 `order_preview` 에 넘길 인자
- MCP: `watch` 의도 도구 — WebSocket 실시간 체결(0B)을 최대 60초 모아 종목별 요약(마지막가·고저·매수/매도 체결량·틱 수),
  `until` 가격 조건에 걸리면 즉시 반환. 서버의 WebSocket 하나를 조건검색과 함께 쓴다
- MCP: `condition_search_run` 의도 도구 — 조건검색식을 이름(일부)이나 번호로 바로 실행해 종목명·현재가·등락률을 숫자로(목록조회·seq 불필요)

### Changed

- README·문서 첫 화면의 데모 GIF 흐름을 바꿨습니다 — 포트폴리오 요약 → 리밸런싱 계산 → 주문 미리보기(전송 없음) 흐름이고, 화면마다 "가상 데이터" 표시가 보입니다
- MCP 프롬프트(`analyze_stock`·`review_account`·`market_today`·`rebalance`), `kiwoom://guide`, 서버 instructions 가
  TR 도구 대신 의도 도구(`get_chart`·`investor_flow`·`get_portfolio`·`get_orders`·`market_movers`·`rebalance_plan`)를
  안내합니다. smart 모드에서 `search_tools` 왕복이 줄어듭니다. 프롬프트가 다시 TR 도구를 가리키면 테스트가 실패합니다.
- MCP 서버의 기본 모드가 `smart` 로 바뀝니다: `tools/list` 에 편의 도구(`stock_search`·`stock_snapshot`·
  `account_summary`·`order_preview` 등)와 메타 도구 3개(`search_tools`·`describe_tool`·`call_tool`)만 올리고,
  나머지 TR 도구는 메타 도구로 찾아 부릅니다. TR 도구 181개를 전부 올리면 도구 정의만 약 222 K 글자라
  에이전트 컨텍스트를 대화 전에 다 써 버리기 때문입니다(smart 는 약 7.5 K). 전처럼 전부 올리려면
  `KIWOOM_MCP_MODE=full` 또는 `kiwoom-client-mcp --full`. 실주문 가드·toolset 필터는 모든 모드에서 먼저 적용됩니다.
  파이썬에서 직접 부르는 `build_server()` 의 기본은 그대로 전체 목록입니다
- MCP: 실전 서버에서 opt-in 으로 노출한 TR 주문 도구(`order_*`·`credit_order_*`)가 `order_preview` 의 `confirm_token` 을
  요구한다 — `KIWOOM_MCP_REQUIRE_CONFIRM`(실전 기본 `true`, 모의 기본 `false`). 토큰은 요청 필드로 전송되지 않는다
- MCP: TR 주문 도구(`order_*`·`credit_order_*`)가 TR 카탈로그의 요청 필드만 받는다 — 모르는 키가 섞이면 전송하지 않고
  거부한다(입력 스키마 `params` 도 `additionalProperties: false`). 조회 도구는 그대로
- MCP: 도구 응답의 계좌번호 필드(`acnt_no`·`acctNo`·`acnt_print` 등, TR 카탈로그 기준)를 끝 4자리만 남기고 가린다.
  그대로 받으려면 `KIWOOM_MCP_MASK_ACCOUNTS=false`

## [0.5.0] - 2026-11-21

기존 코드는 그대로 돕니다 — `request()`·토큰 갱신·Rate Limiter·`tick_size`/`round_to_tick` 결과·
`is_mock=False` 기본값은 바뀌지 않았습니다. MCP 서버를 쓴다면 아래 **Changed** 의 두 항목을 확인하세요.

### Added

**시작·조회 편의**

- `KiwoomAPI.from_env()` / `AsyncKiwoomAPI.from_env()` — `KIWOOM_APP_KEY`·`KIWOOM_APP_SECRET`·`KIWOOM_IS_MOCK`
  환경변수나 `.env` 파일로 클라이언트를 만든다. `is_mock` 이 어디에도 없으면 실전 + 경고 (#14)
- `api.find_stock()`·`api.stock_code("삼성전자")`·`api.stock_list()` — 종목명↔종목코드 (ka10099 캐시) (#48)
- `to_ohlcv()` — 차트 응답을 시간 인덱스 `open/high/low/close/volume` DataFrame 으로 (#41)
- 호가 산술 `add_ticks()`·`ticks_between()`·`round_up_to_tick()`·`is_on_tick()` (#30)
- `kiwoom_client.codes` — `OrderType`·`Exchange`·`Market` 등 공식 코드값 `str` Enum, `exchange_stock_code()` (#18)
- `timeout=` 옵션(기본 30초 그대로)과 DEBUG 요청 추적 로그 — 헤더·본문은 남기지 않는다 (#57)
- 조회 전용 CLI `kiwoom` — `quote`·`chart`·`balance`·`find`·`endpoints` (주문 기능 없음) (#64)

**TR 명세·검증**

- `kiwoom_client.spec` — 키움 공식 명세에서 만든 TR 요청·응답 필드 카탈로그 (#21)
- `api.describe("ka10001")` — 호출 예·필수 필드·응답 필드를 네트워크 없이 (#65)
- `spec.label()` / `spec.field_names()` — 응답 필드·실시간 FID 를 한글명으로 (#66)
- `kiwoom_client.spec.responses` — 자주 쓰는 TR 10개의 응답 TypedDict (#71)
- `validate_params="warn"|"error"` — 보내기 전에 필드 오타·빠진 필수 필드를 알린다 (기본 꺼짐) (#45)
- 엔드포인트 메서드 `.pyi` 스텁 — 요청 필드가 IDE 자동완성·mypy 에 키워드 인자로 보인다 (#27)

**오류·디버깅**

- 예외 계층 `KiwoomError` 와 `KiwoomTokenError`·`KiwoomServerMismatchError`·`KiwoomRateLimitError`·
  `KiwoomRequestError`·`KiwoomStockNotFoundError`·`KiwoomUnsupportedError` — 모두 `KiwoomAPIError` 하위라
  기존 `except` 는 그대로 잡는다. `KiwoomAPIError.error_code` (#24)
- `exc.hint` — 다음 할 일 한 줄 (예: 모의/실전 불일치면 맞는 `is_mock`) (#37)
- 클라이언트·인증·WebSocket 객체의 `repr()` 이 시크릿·토큰을 가린다 (#51)

**MCP 서버**

- `order_preview` — 주문을 보내지 않고 호가단위 보정·필드 검증·예상 금액 (#25)
- 편의 도구 `stock_search`·`stock_snapshot`·`account_summary` (조회 전용) (#53)
- discovery 모드(`KIWOOM_MCP_MODE=discovery` / `--discovery`) — 메타 도구 3개로 도구 정의 컨텍스트를 크게 줄인다 (#32)
- `KIWOOM_MCP_TOOLSETS` / `--toolsets` 로 노출할 모듈 선택, `max_rows` 로 큰 리스트 응답 자르기 (#11, #43)
- resources(가이드·도구 목록·코드표·`kiwoom://tr/{api_id}`)와 prompts(`analyze_stock`·`review_account`·`order_checklist`) (#61)
- 도구 `title`·annotations(조회 `readOnlyHint`, 주문 `destructiveHint`), `serverInfo` 의 version·instructions (#9, #67)
- `kiwoom-client-mcp --help`·`--version`·`--mock`, `config claude-code|claude-desktop|cursor|codex` 설정 스니펫 (#19)
- MCP 레지스트리용 `server.json` (#67)

**AI 코딩 도구**

- `llms.txt`·`llms-full.txt`, `AGENTS.md`, Cursor 규칙·Copilot 지침 — 같은 규칙에서 생성 (#29, #56, #69)
- Claude Code 스킬과 플러그인 마켓플레이스 — `/plugin marketplace add younghwan91/kiwoom-client` (#63)

**문서**

- 문서 사이트(MkDocs, 한·영) — 엔드포인트 전체 표, TR별 필드 레퍼런스, MCP 서버, 편의 기능, 쿡북(모의투자 레시피 8개),
  문제 해결(오류코드별), FAQ, OpenAPI+·pykiwoom 옮겨 오기, 비교, 자료 모음, 쓰이는 곳
  (#13, #23, #33, #49, #50, #58, #60, #62, #68, #75, #76, #77, #78)
- 문서 사이트를 GitHub Pages(https://younghwan91.github.io/kiwoom-client/)에 main 머지마다 자동 배포,
  사이트 루트에 `llms.txt`·`llms-full.txt`. 패키지 `Documentation` URL·README 링크가 사이트를 가리킨다 (#86, #88)
- `SECURITY.md`·`CODE_OF_CONDUCT.md`, 이슈 폼·PR 템플릿, CONTRIBUTING 보강 (#20, #22, #38)
- 사용법 질문은 GitHub Discussions 로 — 이슈 선택 화면·CONTRIBUTING·FAQ 에 안내 (#87)

### Changed

- **MCP 서버가 `KIWOOM_IS_MOCK=1`/`yes`/`on` 을 이제 모의투자로 읽는다** — 전에는 `true` 만 모의로 보고 나머지는
  실전으로 붙었다. `from_env()` 와 같은 규칙이며, 모르는 값(`ture` 등)은 서버를 띄우지 않고 시작 오류로 끝난다.
  미설정은 지금처럼 실전. `KIWOOM_MCP_ALLOW_LIVE_ORDERS` 는 여전히 `true` 만 인정한다 (#73)
- **`[mcp]` extra 가 `mcp>=2.0,<3`** — 서버는 mcp 2.x API 를 쓰는데 `mcp>=1.0` 을 허용해, 1.x 가 깔린 환경에서는
  import 부터 실패했다. CI 가 하한(mcp 2.0.0)에서도 테스트한다 (#67, #83)
- 힌트가 있는 오류는 `str(exc)` 둘째 줄에 `힌트: …` 가 붙는다. 첫 줄·`code`·`message`·예외 타입은 그대로 (#37)
- 토큰 발급이 HTTP 오류로 끝나면 메시지에 응답의 `return_msg` 를 덧붙인다 (#37)
- MCP REST 도구의 입력 스키마·설명에 공식 TR 이름·api_id·필드 한글명·필수 여부가 실린다.
  `params={...}` 호출은 그대로이고, 필드를 평평하게 넘겨도 받는다 (#42, #55)
- TR 카탈로그(`kiwoom_client.spec`)에서 키움 명세 원문의 필드 설명(`desc`)·코드값 목록(`codes`)을 뺐다 —
  필드 ID·한글명·타입·길이·필수만 남는다. `Field.desc`/`Field.codes` 는 하위 호환으로 남아 늘 비어 있고,
  `describe()`·MCP 스키마·필드 레퍼런스에서도 빠졌다. 자주 쓰는 코드값은 `kiwoom_client.codes`, 나머지는
  키움 REST API 포털 문서를 본다 (#85)
- README 첫 화면과 빠른 시작을 `from_env()`·MCP 30초 시작 위주로 다시 썼다 (#46, #68)

### Fixed

- 문서·예제의 TR 요청이 공식 명세와 달랐다 — 순위 예제의 없는 필드명, 일봉의 `upd_stkpc_tp`(수정주가구분)와
  계좌 조회·거래량 상위의 빠진 필수 필드. 문서 테스트가 이제 없는 필드와 빠진 필수 필드를 모두 잡는다 (#72, #79)
- `KiwoomAPIError`(와 하위 예외)·`KiwoomParamError` 를 pickle 할 수 있다 — multiprocessing 워커에서 던진 예외가
  부모 프로세스로 넘어온다 (#80)
- PyPI 프로젝트 페이지에서 README 그림·링크가 깨지던 문제 (#40)
- MCP `initialize` 응답의 `serverInfo.version` 이 빈 문자열이던 문제 (#67)

## [0.4.0] - 2026-09-13

### Added

- **MCP 서버.** `pip install 'kiwoom-client[mcp]'` 후 `kiwoom-client-mcp`로
  실행하면 Claude Code/Cursor 등에서 182개 REST 엔드포인트 + condition_search
  4종을 도구로 직접 호출할 수 있습니다. 주문/신용주문 도구는 실전투자 계좌에서
  `KIWOOM_MCP_ALLOW_LIVE_ORDERS=true`를 명시해야 노출됩니다.
- **`tick_size`/`round_to_tick`/`ticks_in`.** KRX 호가단위(2023-01-25 통합
  기준) 유틸. scalp-it·krx-signal-engine이 각자 구현해둔 같은 표를 여기로
  모았다 — 주문가를 실제로 계산하는 이 레포가 정본이 되는 게 맞다.

### Fixed

- **`request_all()`가 실제 페이지네이션이 필요한 엔드포인트에서 1페이지 만에
  조용히 멈췄습니다.** Kiwoom은 연속조회 여부(`cont-yn`/`next-key`)를 응답
  **헤더**로 주는데, `_accumulate()`는 JSON 바디에서만 그 키를 찾고 있었습니다
  — 실제로는 바디에 없으니 매번 즉시 종료, 에러도 없이 데이터만 덜 옵니다.
  `request()`가 이제 응답 헤더를 바디에 옮겨 넣어 채워줍니다. (scalp-it을
  이 클라이언트로 옮기려다 발견 — 테마·차트처럼 페이지가 여러 장 나오는
  엔드포인트를 실제로 쓰는 코드가 아직 없어서 안 걸렸던 것으로 보입니다.)

## [0.3.0] - 2026-09-05

### ⚠️ Breaking

- **임포트 경로가 바뀌었습니다.** 저장소·PyPI 배포명(`kiwoom-client`)과
  실제 파이썬 모듈명이 서로 달라 혼란을 준다는 지적에 따라, 모듈명을
  `kiwoom_rest_api` 에서 `kiwoom_client` 로 통일했습니다.

  ```python
  # 이전 (0.2.x)
  from kiwoom_rest_api import KiwoomAPI

  # 이후 (0.3.0+)
  from kiwoom_client import KiwoomAPI
  ```

  `sed -i 's/kiwoom_rest_api/kiwoom_client/g'` 로 기존 코드베이스를 일괄
  치환할 수 있습니다. GitHub 저장소 이름도 `kiwoom-rest-api` 에서
  `kiwoom-client` 로 함께 바꿨습니다 (GitHub 이 이전 URL을 자동 리다이렉트).

## [0.2.2] - 2026-08-30

문서·배포 파이프라인만 손봅니다. **라이브러리 코드는 0.2.1 과 한 줄도 다르지
않으므로, 0.2.1 사용자가 굳이 올릴 이유는 없습니다.**

### 문서

- README 를 축약 이전의 전체 문서로 되돌렸습니다. PyPI 프로젝트 페이지 본문이
  README 라, 이 릴리즈로 페이지가 함께 갱신됩니다.
- 사실 오류를 고쳤습니다 — "186개 엔드포인트"는 REST **182개 + 조건검색 4종**
  입니다(코드의 고유 `api_id` 는 182개이고 조건검색 4개는 `api_id` 가 없습니다).
  조건검색 표의 `ka10171`~`ka10174` 는 코드에 없는 ID 라 `trnm`
  (`CNSRLST`/`CNSRREQ`/`CNSRCLR`) 기준으로 다시 썼고, `api.login()` 주석의
  `au10001`/`au10002` 도 걷어냈습니다. 무인자로 부르던
  `top_volume_today()` 예제에 필수 파라미터 6개를 채웠습니다.

### CI

- 배포 워크플로가 `actions/checkout` 에서 죽던 문제를 고쳤습니다. `permissions`
  블록에 `id-token: write` 만 적혀 있어 `contents` 가 `none` 으로 깎였고,
  `GITHUB_TOKEN` 에 읽기 권한이 없어 GitHub 이 404 를 돌려주고 있었습니다
  (`remote: Repository not found`). `contents: read` 를 추가했습니다.

## [0.2.1] - 2026-08-15

실서버 프로토콜 검증에서 드러난 문제를 고칩니다. **0.2.0 사용자는 업그레이드를
권합니다** — 토큰 자동 갱신의 안전망이 실제로는 작동하지 않았습니다.

### 수정

- **만료 토큰 자동 재발급이 트리거되지 않던 문제.** 키움은 무효·만료 토큰에
  HTTP 401 이 아니라 **HTTP 200 + `return_code: 3`**
  (`"인증에 실패했습니다[8005:Token이 유효하지 않습니다]"`)을 돌려줍니다.
  0.2.0 은 401 만 보고 있어서 재발급이 걸리지 않고 `KiwoomAPIError` 가
  그대로 터졌습니다. 이제 `return_code` 도 함께 봅니다
  (`BaseClient.TOKEN_ERROR_RETURN_CODES`).
  선제 갱신 경로는 0.2.0 에서도 정상이었으므로, 그쪽으로 막히던 경우가
  대부분이고 이번 수정은 안전망을 되살리는 것입니다.
- WebSocket 핸드셰이크 중 서버가 연결을 끊으면 raw `ConnectionClosedOK` 가
  올라와 원인을 알 수 없었습니다. 이제 `KiwoomWebSocketError` 로 상황을
  설명합니다. LOGIN 응답이 JSON 이 아닌 경우도 마찬가지입니다.

### 추가

- `tests/integration_ws_smoke.py` — 실서버 프로토콜 검증 하네스. 라이브러리의
  가정(만료 필드명·인증 실패 신호·WebSocket 프레임 구조)이 실제 서버와 맞는지
  확인하고, 자동 재발급이 실제로 도는지까지 실증합니다. 비밀값은 출력하지
  않습니다.

  ```bash
  python tests/integration_ws_smoke.py --prod --env-file /path/to/.env
  ```

### 실서버 확인 결과 (2026-08-15, api.kiwoom.com)

| 항목 | 실제 |
|---|---|
| 토큰 만료 필드 | `expires_dt` (`yyyyMMddHHmmss`, 약 18시간) |
| 토큰 키 | `token` |
| 무효 토큰 | HTTP 200 + `return_code: 3` |
| 토큰 재발급 | 유효기간 내에는 **같은 토큰**을 반환하고 기존 토큰도 유효 |
| WS LOGIN 응답 | `{"trnm":"LOGIN","return_code":0,"return_msg":"","sor_yn":"Y"}` |
| WS PING | `{"trnm":"PING"}` — 필드 없는 프레임 |
| WS REG 응답 | `{"trnm":"REG","return_code":0,"return_msg":""}` |
| WS 동시 세션 | 같은 토큰으로 2세션 동시 접속 가능 |

REAL 프레임의 항목 필드명(`item`/`values`)은 장 마감 중이라 아직 미확정입니다.

## [0.2.0] - 2026-08-15

0.1.x 를 쓰고 계셨다면 코드 수정 없이 그대로 업그레이드됩니다. 동작이 바뀌는 부분은
아래 "변경"에 정리했습니다.

### 추가

- **액세스 토큰 자동 갱신.** 토큰 만료 60초 전에 선제 재발급하고, API 가 401 을
  돌려주면 재발급 후 한 번 재시도합니다. 장시간 도는 봇이 토큰 만료로 죽지 않습니다.
  - `KiwoomAuth` 가 토큰과 만료 시각을 캐싱합니다 (`token`, `expires_at`).
  - `expiry_margin` 으로 갱신 시점을 조절할 수 있습니다.
  - `TokenProvider` 프로토콜을 구현하면 Redis 등 외부 토큰 캐시로 교체할 수 있습니다.
- **asyncio 클라이언트 `AsyncKiwoomAPI`.** sync 와 동일한 엔드포인트 집합에
  `await` 만 붙이면 됩니다. 서로 다른 TR 호출이 동시에 나갑니다.
  ```python
  async with AsyncKiwoomAPI(app_key="...", app_secret="...") as api:
      info = await api.stock_info.basic_stock_info(stk_cd="005930")
  ```
- **응답 파싱 헬퍼.** 키움이 문자열로 주는 값을 숫자로 바꿔줍니다.
  - `to_number("+70000")` → `70000`
  - `normalize(response)` — 응답 전체를 재귀 변환
  - `extract_records(response)` — 엔드포인트마다 다른 페이로드 키를 자동 탐지
  - `to_dataframe(response)` — pandas DataFrame 으로 변환
    (`pip install 'kiwoom-client[pandas]'`)
  - 종목코드(`"005930"`)와 날짜(`base_dt`)는 문자열로 남습니다.
- `KiwoomAuthError` — 토큰 발급/폐기 실패 시 raw httpx 예외 대신 이 예외가 납니다.
- `pandas` optional extra 추가.
- **WebSocket 조건검색 연동.** `api.condition_search`가 만든 페이로드를
  `ws.send()`로 보내고 `ws.on_trnm()`으로 응답을 받습니다.
- WebSocket 콜백에 async 함수를 등록할 수 있습니다. `ws.on_message()`로 모든
  프레임을 볼 수 있습니다.

### 변경

- **`login()` 이 선택 사항이 되었습니다.** 첫 API 호출에서 토큰이 자동 발급됩니다.
  기존처럼 `login()` 을 호출해도 그대로 동작하며, 잘못된 키를 즉시 확인하고 싶을 때
  유용합니다.
- 토큰 발급 실패 시 `httpx.HTTPStatusError` 대신 `KiwoomAuthError` 가 발생합니다.
- `BaseClient` 가 재시도할 때마다 인증 헤더를 새로 만듭니다. 예전에는 요청 시작
  시점의 헤더를 재사용해서, 재시도 중 토큰이 갱신돼도 반영되지 않았습니다.
- 엔드포인트 모듈이 `Generic[ResponseT]` 가 되었습니다. sync 사용자에게는
  타입이 그대로(`dict[str, Any]`)이지만, 모듈을 직접 임포트해 타입을 명시하던
  코드라면 `Account` → `Account[dict[str, Any]]` 로 파라미터를 채워야 합니다.
- **WebSocket 콜백이 받는 데이터 모양이 바뀌었습니다.** 이제 REAL 프레임의 항목
  하나(`{"type", "item", "values"}`)를 받습니다. `values` 의 키는 FID 번호입니다.
  기존 콜백은 애초에 호출되지 않았으므로 실동작이 깨질 코드는 없습니다.
- `KiwoomWebSocket.send_condition_search()` 가 `send()` 로 바뀌었습니다.
- `create_websocket()` 이 `login()` 을 요구하지 않습니다.

### 수정

- `kiwoom_rest_api.__version__` 이 `"0.1.0"` 으로 고정돼 있어 실제 버전과
  달랐습니다. 이제 패키지 메타데이터에서 읽습니다.
- **WebSocket 프로토콜이 키움 스펙과 어긋나 있었습니다.** 아래 넷을 고쳤습니다.
  - `LOGIN` 핸드셰이크를 보내지 않고 토큰을 HTTP 헤더에만 실었습니다.
  - 서버 `PING` 에 응답하지 않아 연결이 끊겼습니다. 이제 프레임을 그대로 반향합니다.
  - 등록 메시지가 `{"trnm":"subscribe","stk_cd_lst":[...]}` 였습니다.
    실제 포맷은 `{"trnm":"REG","grp_no":"1","refresh":"1","data":[{"item":[...],"type":[...]}]}` 입니다.
  - 수신 메시지를 `grp_no`/`api_id` 로 찾아 **`ws.on("0B", ...)` 콜백이 한 번도
    호출되지 않았습니다.** 실제 구조는 `{"trnm":"REAL","data":[{"type":"0B",...}]}` 이며,
    이제 항목별 `type` 으로 디스패치합니다.
- 재연결 시 로그인과 구독을 복원하지 않아, 끊긴 뒤로는 데이터가 오지 않았습니다.
- 조건검색 모듈이 REST 형식(`{"api_id":"ka10171"}`)을 만들었습니다. 조건검색은
  WebSocket `trnm`(`CNSRLST`/`CNSRREQ`/`CNSRCLR`)으로 나갑니다.

### 개발

- CI 에 ruff·mypy 검사 추가. ruff/mypy 설정을 `pyproject.toml` 에 고정했습니다.
- 테스트 43개 → 144개. WebSocket 은 로컬 서버로 프로토콜을 검증합니다.

### 알려진 이슈

- WebSocket 수정은 키움 공식 프로토콜 문서를 근거로 구현하고 로컬 프로토콜
  테스트로 검증했지만, **실계좌 검증은 아직입니다.** 특히 REAL 프레임 항목의
  세부 필드명(`item`/`values`)은 등록 메시지 구조에서 유추한 부분이 있습니다.
  실제 동작이 다르면 [이슈](https://github.com/younghwan91/kiwoom-client/issues)로
  알려주세요.

## [0.1.14] - 2026-08

### 변경

- 수급 앱 코드를 별도 레포로 분리해 라이브러리를 가볍게 유지합니다.

## [0.1.13]

### 추가

- TR(api_id)별 Rate Limiter 와 429 자동 재시도. 실측 한도(초당 1건, 버스트 2)에
  맞춰 기본값을 잡았습니다.

### 수정

- 토큰 발급/폐기 요청의 필드명을 `appsecretkey` → `secretkey` 로 수정.

[0.2.1]: https://github.com/younghwan91/kiwoom-client/releases/tag/v0.2.1
[0.2.0]: https://github.com/younghwan91/kiwoom-client/releases/tag/v0.2.0
[0.1.14]: https://github.com/younghwan91/kiwoom-client/releases/tag/v0.1.14
[0.1.13]: https://github.com/younghwan91/kiwoom-client/releases/tag/v0.1.13
