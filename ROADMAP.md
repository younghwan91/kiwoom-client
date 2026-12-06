# 로드맵

kiwoom-client 의 다음 작업 순서입니다. 2026-12-07 정적 감사(`AUDIT_MASTER.md`)에서 남은 Medium·Low 항목과
구조 개선 방향을 우선순위대로 정리했습니다. 각 항목은 GitHub 이슈로 추적합니다. 순서는 바뀔 수 있고,
릴리스 날짜는 약속하지 않습니다.

## 원칙

- **실주문 경로가 먼저입니다.** 주문 가드는 더하기만 하고 약하게 하지 않습니다.
- **더하고, 바꾸지 않습니다.** 소비자(krx-quant-core, 실매매 데몬, Airflow 이미지)가 하한(`>=`)만 걸어 다음 lock 때
  새 버전을 그대로 받습니다. 공개 이름·기본값·예외 종류를 바꾸는 변경은 선택 인자나 새 이름으로 들이고
  CHANGELOG 에 적습니다.
- **고칠 때 테스트를 같이 넣습니다.** 같은 종류의 문제가 다시 생기지 않게 막는 검사를 남깁니다.

## 지금 — 실주문 안전 (진행 중)

감사의 High 두 건은 별도 PR `fix/audit-critical-high` 에서 고칩니다.

| 항목 | 내용 |
|---|---|
| H1 | MCP 주문이 시간 초과로 끝나면 중복 창이 이미 지나 있어, 바로 다시 보내면 같은 실주문이 한 번 더 나갈 수 있습니다 |
| H2 | 금액 한도가 조건부지정가·중간가·모르는 `trde_tp` 에서 `ord_uv` 를 단가로 믿습니다 |

## 다음 — 연결 안정성 (priority: high)

오래 도는 데몬과 MCP 서버가 사람 손 없이 회복하게 만드는 묶음입니다.

| 이슈 | 내용 |
|---|---|
| [#172](https://github.com/younghwan91/kiwoom-client/issues/172) | 토큰 재발급 몰림 — 거절된 동시 요청마다 새 토큰을 받습니다. 같은 앱키를 쓰는 프로세스끼리 엇갈릴 수 있습니다 |
| [#173](https://github.com/younghwan91/kiwoom-client/issues/173) | WebSocket 재연결이 처음 토큰을 계속 쓰고, 1초 간격으로 끝없이 재시도하며, LOGIN 응답에 타임아웃이 없습니다 |
| [#174](https://github.com/younghwan91/kiwoom-client/issues/174) | `listen()` 이 재구독 중 끊김·비객체 프레임에 끝나고, MCP 조건검색 세션이 알아채지 못합니다 |
| [#175](https://github.com/younghwan91/kiwoom-client/issues/175) | MCP 조건검색 세션의 접속 경쟁과 `seq` 타입 불일치 |

## 그다음 — 정확성과 성능 (priority: medium)

| 이슈 | 내용 |
|---|---|
| [#176](https://github.com/younghwan91/kiwoom-client/issues/176) | 부분 구독 해지가 재연결 목록에 남고, 구독 목록이 계속 자랍니다 |
| [#177](https://github.com/younghwan91/kiwoom-client/issues/177) | 캐시가 빌 때 동시 이름 조회가 ka10099 전체 목록을 중복으로 받습니다 |
| [#178](https://github.com/younghwan91/kiwoom-client/issues/178) | `to_number`·`to_dataframe` 이 0 으로 채운 금액을 문자열로 남깁니다 |

## 여유 있을 때 (priority: low)

| 이슈 | 내용 |
|---|---|
| [#179](https://github.com/younghwan91/kiwoom-client/issues/179) | 입력 경계값 — ETF 호가단위, 비유한 숫자, `rate_limit<=0`, `.env` 주석, JSON 이 아닌 응답 |
| [#180](https://github.com/younghwan91/kiwoom-client/issues/180) | `request_all` — 잘림 경고, 응답 dict 행 섞임, 검증을 거치는 공개 퍼사드 메서드 |
| [#181](https://github.com/younghwan91/kiwoom-client/issues/181) | 저장소 설정 — `.gitignore` 의 `.env.*`, publish 액션 SHA 고정, `server.json` 의 `KIWOOM_IS_MOCK` 기본값 |

이슈로 만들지 않고 측정한 뒤 판단할 것:

- 실시간 `named=True` 콜백이 REAL 항목마다 필드 이름표를 다시 만듭니다(`spec.label`). 0D 호가를 많이 구독할 때만 의미가 있습니다.
- `discover_rest_tools()`·`is_textual_key`·`search_stocks` 의 반복 계산 — 각각 밀리초 단위라 프로파일에서 보일 때 캐시합니다.
- 중복 창을 0 으로 끈 MCP 서버에서 `_recent` 가 정리되지 않습니다(주문 건수 규모라 작음). H1 수정 PR 에서 함께 다룰 수 있습니다.
- 테스트에서만 쓰는 `mcp.modes.discovery_from_env`, `mcp.orders.fields.order_tool_names` — 반공개 이름이라 지금은 둡니다.

## 구조 방향

| 방향 | 내용 |
|---|---|
| 설정을 한곳에 | 흩어진 환경변수·기본값·매직 넘버를 타입 있는 설정 객체로 모읍니다(PR `refactor/typed-configs-and-schemas`). 공개 이름과 기본값은 그대로 둡니다 |
| 토큰 수명 공유 | REST 와 WebSocket 이 같은 `TokenProvider` 를 써서 재연결·재발급이 한 경로를 지나게 합니다(#172, #173) |
| WebSocket 회복력 | 구독 상태를 집합으로 관리하고, 재연결·재구독·리스너 생존을 한 곳에서 책임지게 합니다(#173–#176) |
| 연속조회를 공개 API 로 | 퍼사드에 `request_all` 을 두고 검증·경고를 같은 경로에 태웁니다(#180) |
| 실서버 검증 | WebSocket REAL 프레임의 `item`/`values` 필드명은 장중 실서버로만 확인할 수 있어 아직 미확정입니다. 확인되면 README "검증 상태" 를 갱신합니다 |
| 품질 게이트 | CI 에 타임아웃·커버리지 산출물을 더했습니다(PR `ci/workflows-and-quality-gates`). 다음 후보는 `ruff format` 강제, mypy `warn_return_any`, 커버리지 하한입니다 |

## 기여

이슈에 댓글로 맡겠다고 남기고 PR 을 보내 주세요. 개발 환경과 테스트 명령은 `CONTRIBUTING.md` 에 있습니다.
