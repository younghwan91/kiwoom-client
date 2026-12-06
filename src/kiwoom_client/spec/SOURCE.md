# TR 카탈로그 출처 (`catalog.json`, `error_codes.json`)

`catalog.json` 은 키움 REST API 의 TR(api_id)별 요청·응답 필드 표, `error_codes.json` 은 공식 오류코드
표다. 사람이 손으로 적지 않고
`scripts/build_spec_catalog.py` 가 키움 공식 명세에서 만든다.

## 어디서 왔나

| 항목 | 값 |
|------|----|
| 원천 | 키움증권 공식 저장소 [`Kiwoom-Securities/Kiwoom-REST-API`](https://github.com/Kiwoom-Securities/Kiwoom-REST-API) 의 `kiwoom/_data/kiwoom_api_spec.json` |
| 고정 커밋 | `catalog.json` 의 `source.commit` (스크립트의 `SOURCE_COMMIT`) |
| 같은 내용의 다른 경로 | [키움 REST API 포털](https://openapi.kiwoom.com) 첫 화면의 "API 명세서 다운로드"(`kiwoom-rest-api-spec.json`), 공식 `kwcli`·`kiwoom-spec-mcp` 번들 |
| 범위 | 메뉴가 `국내주식`·`OAuth 인증`·`미국주식` 인 TR. 미국주식(`/api/us/...`)은 `kiwoom_client.overseas` (`api.us`)가 감싼다 |

포털의 문서 화면은 JS 로 그리고, 그 화면이 부르는 `POST /guide/getApiInfoListAjax` 는 봇 차단(eversafe)이 걸려
있다. 그래서 공식 저장소에 공개된 같은 명세 파일을 원천으로 쓴다. 문서 파일만 받으며 키움 API 서버
(`api.kiwoom.com`·`mockapi.kiwoom.com`)에는 요청하지 않는다.

## 라이선스

원본 명세 파일은 키움증권 주식회사(Kiwoom Securities Co., Ltd.)에 저작권이 있고, 고정 커밋 기준으로
**Apache License 2.0** 이다(원 저장소 `LICENSE.md`·`NOTICE`, 2026-11-27 커밋 `b976ee3` 에서 독점 라이선스에서
전환). 재배포 조건(Apache-2.0 §4)에 따라 원본 라이선스 전문과 NOTICE 를 이 디렉터리에 같이 싣는다.

| 파일 | 내용 |
|------|------|
| [`LICENSE`](LICENSE) | 원 저장소 `LICENSE.md` 그대로 (Apache License 2.0) |
| [`NOTICE`](NOTICE) | 원 저장소 `NOTICE` 그대로 |

- `catalog.json`·`error_codes.json` 은 원본을 **변환한 파생물**이다(§4(b) 변경 고지): 아래 "무엇을 담고 무엇을 버리나" 대로 필드를
  골라 다시 적었고, `codes` 는 이 레포의 휴리스틱으로 `desc` 를 쪼갠 것이다. 원본의 다른 파일은 싣지 않는다.
- 이 라이선스는 `catalog.json`·`error_codes.json` 과 원본에서 옮긴 필드 설명·오류 메시지(`docs/error-codes*.md` 포함, `docs/reference/*.md`·`.pyi` 독스트링·MCP 입력 스키마에
  다시 나오는 것 포함)에만 해당한다. kiwoom-client 자체 코드는 레포 루트 `LICENSE` 의 MIT 다.
- "키움증권"·"Kiwoom" 명칭과 로고는 키움증권 주식회사의 상표이고 Apache-2.0 으로 사용 허락되지 않는다(§6, NOTICE).
  이 레포는 API 를 가리키는 데 필요한 만큼만 이름을 쓴다.

2026-11 까지는 원본이 독점 라이선스(복제·배포에 사전 동의 필요)였기 때문에 필드 설명·코드값을 빼고
필드 ID·한글명·타입·길이·필수만 실었다. 고정 커밋을 Apache-2.0 전환 뒤로 올리면서 둘을 되살렸다
(명세 파일 내용은 옛 고정본 `c7a3d25` 와 같다).

## 무엇을 담고 무엇을 버리나

- 담는 것: TR 의 api_id·이름·메뉴 위치·HTTP 메서드·URL, 필드별 ID·한글명·타입·길이·필수 여부,
  필드 설명(`desc`, 줄 앞뒤 공백만 정리한 원문)과 거기서 뽑은 코드값(`codes`)
- 버리는 것: TR 개요 문장, 요청/응답 예제, 공통 헤더(`api-id`·`cont-yn`·`next-key`·`authorization` — 라이브러리가
  채운다). 오류 코드 표는 `error_codes.json` 으로 따로 싣는다(아래)

`codes` 는 `"0:보통 , 3:시장가"` 같은 설명을 휴리스틱(`parse_codes`)으로 쪼갠 것이라 틀리거나 빠질 수 있다 —
원문은 늘 `desc` 에 같이 있고, 요청 검증(`validate_params`)과 MCP 입력 스키마는 코드값을 `enum` 으로 강제하지
않는다. 자주 쓰는 코드값(매매구분·거래소·시장구분 등)은 이름 붙은 상수로 `kiwoom_client.codes` 에도 있다.

요청/응답 예제는 TR 337개 합쳐 약 57만 자라 카탈로그(wheel 에 들어간다)를 약 50% 키우고, 674개 중 65개는
JSON 으로 읽히지 않으며(쉼표 누락·말줄임), 값도 자리표시(`"AxserEsdcredca....."`)라 필드 표보다 알려 주는 것이
없다. 그래서 싣지 않는다.

## 오류 코드 표 (`error_codes.json`)

원본 `error_codes`(37행)에서 `No.` 를 버리고 `오류코드`(4자리 숫자 → 정수)·`오류메시지`(줄 앞뒤 공백만 정리한
원문, `{?}` 자리표시 그대로)만 코드 순으로 싣는다. 카탈로그(1 MB 넘음)와 파일을 나눈 것은 예외를 만들 때
(`KiwoomAPIError.official_message`) 작은 파일만 읽기 위해서다.

```jsonc
{"schema_version": 1, "source": {...카탈로그와 같다...},
 "error_codes": [{"code": 1501, "message": "API ID가 Null이거나 값이 없습니다"}, ...]}
```

`kiwoom_client.spec.error_code(8005)`·`error_codes()` 로 읽는다. 예외 클래스 매핑(`base._ERROR_CODE_CLASSES`)과
힌트(`_errors.error_hint`)는 레포 코드이고, `tests/test_error_codes.py` 가 표의 모든 코드에 둘 중 하나가 있는지 본다.

필드의 뜻·단위·코드값이 애매하면 [키움 REST API 포털](https://openapi.kiwoom.com) 문서가 기준이다.

## 출처 수준 (`source`)

| 값 | 뜻 |
|----|----|
| `official` | 위 고정 커밋의 공식 명세에서 그대로 변환 |
| `repo` | 공식 명세에 없는 TR. `scripts/spec_supplement.json` 에 레포 코드·스모크 표에서 확인된 필드만 손으로 적었다. `note` 에 근거가 있다 |

## 스키마 (`schema_version` 1)

```jsonc
{
  "schema_version": 1,
  "source": {"repository": "...", "path": "...", "commit": "...", "license": "Apache-2.0",
             "portal": "..."},
  "trs": {
    "ka10001": {
      "api_id": "ka10001", "name": "주식기본정보요청", "menu": ["국내주식", "종목정보"],
      "method": "POST", "url": "/api/dostk/stkinfo", "transport": "rest",   // 또는 "websocket"
      "source": "official",
      "request":  [{"id": "stk_cd", "name": "종목코드", "type": "string", "length": 20,
                    "required": true, "desc": "거래소별 종목코드\n(KRX:039490,...)"}],
      "response": [{"id": "...", "type": "list"}, {"id": "...", "parent": "<list 필드 id>"}]
    }
  }
}
```

`type` 은 `string`·`list`·`object` 중 하나. `desc`·`codes`(`{"코드": "뜻"}`)는 원본에 설명이 있거나
코드값을 뽑았을 때만 있다. `list` 필드의 자식은 `parent` 에 그 필드 id 를 갖는다.

## 다시 만들기

```bash
uv run python scripts/build_spec_catalog.py --download     # SOURCE_COMMIT 고정본을 GitHub 에서 받아 변환
git diff --stat src/kiwoom_client/spec/catalog.json src/kiwoom_client/spec/error_codes.json
```

명세를 새 버전으로 올릴 때는 스크립트의 `SOURCE_COMMIT` 을 바꾸고 다시 돌린 뒤, `tests/test_spec_catalog.py` 가
라이브러리 api_id 와 어긋난 곳을 알려 준다. 원 저장소의 `LICENSE.md`·`NOTICE` 가 바뀌었으면 이 디렉터리의
`LICENSE`·`NOTICE` 와 스크립트의 `SOURCE_LICENSE` 도 같이 고친다. 필드 설명이 바뀌면 생성물도 다시 만든다:
`python scripts/build_stubs.py`, `python scripts/gen_docs.py`(오류코드 문서 `docs/error-codes*.md` 포함 —
새 오류코드가 생기면 `gen_docs.py` 의 `ERROR_CODE_EN` 에 영어 요약을 더해야 멈추지 않는다).
