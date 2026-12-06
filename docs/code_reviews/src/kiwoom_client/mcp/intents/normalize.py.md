# `src/kiwoom_client/mcp/intents/normalize.py` — 코드 리뷰·데이터 흐름 명세

## 역할

intent 도구 응답에 쓰는 값 정규화 함수 모음이다. Kiwoom은 모든 값을 문자열로, 여러 모양으로 보낸다(`src/kiwoom_client/mcp/intents/normalize.py:3-8`).

- 부호와 자릿수 구분: `"+70000"`, `"-1,200"`
- 0 채움(부호가 앞에 옴): `"000000070000"`, `"-00000001200"`
- 가격의 부호가 음수 가격이 아니라 등락 **방향**인 경우(`cur_prc="-70000"`은 하락 중인 종목)

intent 도구는 이를 평범한 숫자와 읽기 쉬운 키로 바꿔, 에이전트가 직접 파싱하지 않게 한다. 식별자(코드, 주문번호)는 문자열로 남긴다.

## 공개 인터페이스

| name | kind | signature | returns | raises |
|---|---|---|---|---|
| `num` | 함수 | `(value: Any) -> int \| float \| None` | 부호를 유지한 숫자, 숫자가 아니면 `None` | — |
| `price` | 함수 | `(value: Any) -> int \| float \| None` | 절댓값(가격·거래량) | — |
| `pct` | 함수 | `(value: Any) -> float \| None` | float 백분율 | — |
| `date` | 함수 | `(value: Any) -> str \| None` | ISO 8601 날짜·시각 문자열 또는 원래 텍스트 | — |
| `text` | 함수 | `(value: Any) -> str \| None` | strip한 문자열, 비면 `None` | — |
| `stock_code` | 함수 | `(value: Any) -> str \| None` | 접두(`A`/`J`/`Q`)와 거래소 접미(`_NX` 등)를 뗀 코드 | — |
| `mask_account` | 함수 | `(value: Any) -> str \| None` | 마지막 4자리만 남긴 계좌번호 | — |
| `pick` | 함수 | `(record: Mapping[str, Any], fields: Mapping[str, tuple[str, Any]]) -> dict[str, Any]` | 출력 행 | 변환 함수의 예외 |

## 데이터 흐름

모두 상태가 없는 순수 함수다. intent 모듈은 응답 행을 `pick(record, {out_key: (source_field, converter)})`로 바꾸고, 변환기로 `num`/`price`/`pct`/`date`/`text`/`stock_code`를 쓴다.

`num(value)` (`src/kiwoom_client/mcp/intents/normalize.py:23-38`):
1. `None`이나 `bool`이면 `None`(`:29-30`). `True`가 1이 되는 것을 막는다.
2. `int`/`float`이면 그대로(`:31-32`). NaN·inf float도 그대로 통과한다.
3. 문자열화 → strip → `,` 제거 → 오른쪽 `%` 제거 → strip(`:33`).
4. 정규식 `^[+-]?\d+(\.\d+)?$`(`:20`)에 맞지 않으면 `None`(`:34-35`). 지수 표기, `".5"`, `"5."`, 공백 포함 부호(`"+ 5"`)는 거부한다.
5. 소수점이 있으면 `float`, 없으면 `int`(`:36-38`). `int("-00000001200")` = -1200처럼 0 채움도 처리한다.

`price` = `abs(num)`(`:41-44`), `pct` = `float(num)`(`:47-50`).

`date(value)` (`:53-75`): strip한 숫자 문자열을 길이로 판별한다. 8자 → `YYYY-MM-DD`, 12자 → `YYYY-MM-DDTHH:MM`, 14자 → `YYYY-MM-DDTHH:MM:SS`, 6자 → `HH:MM:SS`. 숫자가 아니거나 다른 길이면 원래 텍스트를 돌려준다.

`stock_code(value)` (`:86-99`): `text` → 첫 `_` 앞까지 → 길이 7이고 첫 글자가 `A`/`J`/`Q`면 첫 글자 제거.

`mask_account(value)` (`:102-107`): `text` → 길이-4만큼 `*` + 마지막 4자.

`pick(record, fields)` (`:110-120`): `fields`의 순서대로, `record`에 원본 필드가 **있을 때만** 변환해 넣는다. TR이 보내지 않은 필드는 `None`으로도 나타나지 않는다(`:113-114`).

## 의존 관계

- 가져오는 것: `re`, `collections.abc.Mapping`.
- 가져다 쓰는 곳(grep 확인):
  - intent 모듈(`chart.py`는 쓰지 않는다): `conditions.py:17`, `flow.py:15`, `lookup.py:15`, `movers.py:20`, `orders.py:20`, `portfolio.py:20-21`, `quotes.py:14`, `resolve.py:17`, `watch.py:18`
  - 주문 안전 계층: `src/kiwoom_client/mcp/orders/checks.py:31`(`price`를 `to_price`로)
  - 테스트: `tests/test_mcp_intents.py:11`

## 함수·클래스별 상세

### `num` (`:23-38`)
위를 참고한다. `"12.50%"` → 12.5. `"--"`, `""`, `"N/A"` → `None`.

### `price` (`:41-44`)
가격과 거래량용이다. 부호가 방향을 뜻하는 필드에 쓴다. 진짜 음수(예: 손익)에는 쓰면 안 된다. 각 모듈은 손익·전일대비에 `num`을 쓴다.

### `pct` (`:47-50`)
정수 문자열도 float로 바꾼다(`"3"` → 3.0).

### `date` (`:53-75`)
6자 숫자는 항상 시각으로 본다. `"202611"`(연월)이 오면 `"20:26:11"`이 된다. 현재 쓰는 필드(체결시간 `20`, `tm`, `ord_tm`)는 시각이라 실제 문제는 없다.

### `text` (`:78-83`)
`str(value).strip()`. 숫자도 문자열로 바뀐다.

### `stock_code` (`:86-99`)
- `"A005930"` → `"005930"`, `"005930_NX"` → `"005930"`, `"J12345A"`(7자 ELW) → `"12345A"`.
- 7자가 아닌 접두 코드나 `A`/`J`/`Q` 이외의 접두는 그대로다.
- 반환값이 유효한 6자 코드인지는 검사하지 않는다. 검사는 `resolve.looks_like_code`가 한다.

### `mask_account` (`:102-107`)
4자 이하이면 가리지 않는다(`max(len-4, 0)`). 같은 이름의 함수가 `src/kiwoom_client/mcp/masking.py:49-54`에도 있는데, 그쪽은 비문자열을 그대로 통과시키고 이쪽은 `str()`로 바꾼다.

### `pick` (`:110-120`)
변환기가 예외를 던지면 전파된다. 현재 변환기는 모두 예외를 내지 않는다.

## 동시성·오류 처리

순수 함수라 동시성 문제가 없다. 변환 실패는 예외가 아니라 `None`으로 표현한다. `lookup._convert`처럼 숫자가 아닌 텍스트를 보존하고 싶은 호출자는 별도로 처리한다.

## 리뷰 소견

1. **[Info] `num`이 NaN·inf float를 그대로 통과시킨다** — `src/kiwoom_client/mcp/intents/normalize.py:31-32`. Kiwoom 응답은 문자열이라 실제로는 생기지 않는다. 다만 `orders/checks.py`가 이 함수(`price`)를 안전 검사에 쓰므로, 숫자 타입 입력을 받을 수 있는 경로가 생기면 `math.isfinite` 검사가 필요해진다.
2. **[Info] 같은 이름의 `mask_account`가 두 곳에 있다** — `src/kiwoom_client/mcp/intents/normalize.py:102-107`과 `src/kiwoom_client/mcp/masking.py:49-54`. 비문자열 처리만 조금 다르다. 계좌 마스킹의 정본은 `masking.py`(카탈로그 기반 필드 판별 포함)이므로, `portfolio.py`도 그쪽을 쓰면 중복이 줄어든다.
3. **[Info] `date`의 길이 기반 판별** — `:67-74`. 6자 숫자를 항상 시각으로 보므로, 연월(`YYYYMM`) 필드에 쓰면 잘못 바뀐다. 현재 호출처에는 그런 필드가 없다.

특이 사항 없음(위 Info 외).

## 관련 테스트

- `tests/test_mcp_intents.py` — `test_num`, `test_price_drops_direction_sign`, `test_pct_is_float`, `test_date`, `test_stock_code_strips_prefix_and_suffix`, `test_mask_account_keeps_last_four`, `test_pick_skips_absent_fields`.
- 각 intent 모듈 테스트(`tests/test_mcp_intent_*.py`)가 실제 응답 모양으로 간접 검증한다.
