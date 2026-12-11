# CHANGELOG 조각

PR 마다 `CHANGELOG.md` 를 직접 고치지 않고 이 폴더에 파일 하나를 더합니다 — 병렬 PR 이 `[Unreleased]` 맨 위에서
서로 충돌하지 않게 하려는 것입니다(#227).

- 이름: `<PR번호>.<종류>.md` — 종류는 `added`·`changed`·`deprecated`·`removed`·`fixed`·`security`
  (PR 번호를 아직 모르면 `us-websocket.added.md` 같은 슬러그도 됩니다)
- 본문: [Keep a Changelog](https://keepachangelog.com/ko/1.1.0/) 항목 하나. 앞의 `- ` 는 생략해도 되고, 제목(`#`)은 쓰지 않습니다.
  끝에 `(#이슈번호)` 를 붙입니다.
- 한 PR 에 종류가 여럿이면 파일도 여럿(`212.added.md`, `212.fixed.md`).
- `src/` 를 바꾼 PR 에 조각이 없으면 CI(`changelog` 잡)가 실패합니다. 사용자에게 보이는 변화가 없으면
  `skip-changelog` 라벨을 붙입니다.

```bash
python scripts/changelog.py check     # 이름·본문 검사
python scripts/changelog.py preview   # 다음 릴리스 절 미리 보기
```

릴리스 때 메인테이너가 `python scripts/changelog.py release X.Y.Z` 로 조각을 `## [X.Y.Z] - 날짜` 절에 모으고
조각 파일을 지웁니다.
