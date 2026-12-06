# `src/kiwoom_client/parsing.py` — 코드 리뷰·데이터 흐름 명세

## 역할

키움 응답의 문자열 값을 쓸 수 있는 파이썬 값으로 바꾸는 헬퍼 모음이다. 키움은 모든 필드를 부호·쉼표가 붙은 문자열로 보낸다(가격 `"+70000"`, 등락률 `"-1.23"`, 거래량 `"1,234,567"`). 동시에 앞자리 0 이 의미 있는 식별자(`"005930"`)와 숫자처럼 보이는 날짜(`"20260815"`)는 그대로 지켜야 한다 — 앞의 것은 값 모양으로, 뒤의 것은 필드 이름으로 가린다(`src/kiwoom_client/parsing.py:1-10`). 차트 응답을 OHLCV DataFrame/행 리스트로 바꾸는 함수도 있다.

호출자: 사용자 코드(최상위 재수출 `src/kiwoom_client/__init__.py:53-60`), CLI(`src/kiwoom_client/cli.py:43` — `_unsigned_number`, `extract_records`), MCP 차트 인텐트(`mcp/intents/chart.py` — `ohlcv_rows`).

## 공개 인터페이스

| name | kind | signature | returns | raises |
|------|------|-----------|---------|--------|
| `is_textual_key` | function | `is_textual_key(key: str) -> bool` | 식별자·날짜 필드면 True | `AttributeError`(key 가 str 아님) |
| `to_number` | function | `to_number(value: Any) -> Any` | int/float/None/원값 | 없음 |
| `normalize` | function | `normalize(data: Any, exclude: Iterable[str] \| None = None) -> Any` | 같은 모양의 새 구조 | 없음 |
| `extract_records` | function | `extract_records(response: Any, key: str \| None = None) -> tuple[str \| None, list[dict]]` | `(키, 레코드)` | `KeyError`(명시 키 없음) |
| `to_dataframe` | function | `to_dataframe(response: Any, key: str \| None = None, numeric: bool = True) -> pandas.DataFrame` | DataFrame | `ImportError`, `KeyError` |
| `to_ohlcv` | function | `to_ohlcv(response: Any, key: str \| None = None, keep: Iterable[str] = ()) -> pandas.DataFrame` | 시간 인덱스 OHLCV DataFrame | `ImportError`, `KeyError`, `ValueError` |
| `ohlcv_rows` | function | `ohlcv_rows(response: Any, key: str \| None = None, keep: Iterable[str] = ()) -> list[dict]` | 시간순 dict 리스트 | `KeyError`, `ValueError` |

`__all__`(18-25행): `extract_records`, `normalize`, `ohlcv_rows`, `to_dataframe`, `to_number`, `to_ohlcv`. `is_textual_key` 는 `_` 접두가 없지만 `__all__` 밖이다. 비공개: `_NUMERIC`, `_TEXTUAL_SUFFIXES`, `_TEXTUAL_NAMES`, `_TIME_FIELDS`, `_OHLCV_FIELDS`, `_TIME_FORMATS`, `_unsigned_number`(CLI 가 import), `_pick`, `_ohlcv_layout`, `_iso_stamp`, `_import_pandas`.

## 데이터 흐름

### `to_number(value)` — 60-93행

1. 문자열이 아니면 그대로(73-74행).
2. `strip()` 후 비면 `None`(76-78행).
3. 쉼표 제거 후 `^[+-]?\d+(\.\d+)?$`(27행) 에 안 맞으면 **원래 값**(공백 포함) 그대로(80-82행). 지수 표기(`1e5`), `%`, 소수점으로 시작(`.5`)도 원값.
4. 부호를 뗀 숫자부가 두 자리 이상이고 `0` 으로 시작하며 둘째 글자가 `.` 이 아니면(`"005930"`, `"-005"`) 식별자로 보고 원값(84-89행). `"0"`, `"0.5"`, `"-0"` 은 숫자.
5. `.` 이 있으면 `float`, 없으면 `int`(91-93행).

### `normalize(data, exclude)` — 96-121행

재귀 `_walk(node, key)`: `Mapping` 은 새 dict(키 유지), `list`/`tuple` 은 새 list(부모 키를 자식에게 전달), 스칼라는 키가 `exclude` 에 있거나 `is_textual_key` 면 그대로, 아니면 `to_number`. 입력을 바꾸지 않는다. 튜플은 리스트가 된다.

### `is_textual_key(key)` — 49-57행

소문자로 바꿔 `dt, date, ymd, cd, code, no, id, nm, name, tm, time` 자체이거나 `_dt, _date, _ymd, _cd, _code, _no, _id, _nm, _name, _tm, _time` 로 끝나면 True.

### `extract_records(response, key)` — 124-169행

1. 리스트면 dict 원소만 골라 `(None, ...)`(145-146행) — `request_all()` 결과용.
2. `Mapping` 이 아니면 `(None, [])`.
3. `key` 를 주면: 없을 때 사용 가능한 키 목록을 담은 `KeyError`(151-155행). 값이 `Sequence` 면 `list(value)`, 아니면 `[]`(156-157행). 원소 타입은 검사하지 않는다.
4. 자동 탐지: 비지 않은 리스트이고 원소가 전부 dict 인 값 중 **가장 긴 것**(같은 길이면 먼저 나온 것)(159-169행).

### `to_dataframe(response, key, numeric)` — 172-196행

`_import_pandas()` → `extract_records` → `numeric` 이면 레코드마다 `normalize` → `pd.DataFrame(records)`.

### `to_ohlcv(response, key, keep)` — 240-297행

1. pandas import, 레코드 추출.
2. 레코드가 없으면 OHLCV + `keep` 열의 빈 DataFrame, 인덱스 이름 `"datetime"`(280-283행).
3. `_ohlcv_layout(records)`(300-331행): **첫 레코드**에서 시간 필드(`cntr_tm` → `dt` 순)와 열별 원천 필드(`open_pric`, `high_pric`, `low_pric`, `cur_prc`/`cntr_pric`, `trde_qty`/`acc_trde_qty`)를 고른다. 없으면 `KeyError`. 모든 레코드의 시간 문자열 길이가 하나로 같고 8/12/14 중 하나여야 하며 아니면 `ValueError`.
4. 가격·거래량은 `_unsigned_number`(부호 제거, 앞자리 0 허용), `keep` 열은 `to_number`(286-291행).
5. `pd.to_datetime(stamps, format=fmt)` 로 `DatetimeIndex`, 이름은 일봉 이상 `"date"`, 분·틱 `"datetime"`(293-295행).
6. `sort_index(kind="stable")` — 키움은 최신순으로 보내므로 오래된 순으로 뒤집힌다(297행).

### `ohlcv_rows(response, key, keep)` — 342-381행

pandas 없이 같은 규칙. 시간은 `_iso_stamp` 로 `"2026-11-24"` 또는 `"2026-11-24T09:01:00"` 문자열. 시간 문자열(같은 길이라 사전순 = 시간순)로 정렬.

### 부수효과

없음(순수 변환). pandas 는 필요할 때만 import 한다.

## 의존 관계

- import: 표준 `re`, `collections.abc`, `typing`. pandas 는 `_import_pandas` 에서 지연 import(선택 의존성 `kiwoom-client[pandas]`).
- 이 모듈을 import 하는 모듈: `src/kiwoom_client/__init__.py:53`, `src/kiwoom_client/cli.py:43`, `src/kiwoom_client/mcp/intents/chart.py`(Grep 확인).

## 함수·클래스별 상세

### `_unsigned_number(value)` — 212-230행

문자열이면 `strip`, 쉼표 제거, 앞에 붙은 `+`/`-` 를 개수와 상관없이 제거(`lstrip("+-")`) 후 int → float → 실패 시 `None`. `"000070000"` 은 `70000`. 분·틱 차트의 `"-70000"`(하락 표시)을 가격 70000 으로 읽기 위한 것이다. 문자열이 아니면 그대로.

### `_pick(record, names)` — 233-237행

`names` 중 `record` 에 있는 첫 이름.

### `_ohlcv_layout(records)` — 300-331행

위 3단계. `widths.pop()` 은 집합 원소가 하나일 때만 부른다(328행 조건식).

### `_iso_stamp(stamp)` — 334-339행

8자리면 날짜, 아니면 `[:4]-[4:6]-[6:8]T[8:10]:[10:12]:[12:14 또는 "00"]`. `_ohlcv_layout` 이 길이를 8/12/14 로 보장한 뒤에만 불린다.

### `_import_pandas()` — 384-397행

`ImportError` 를 설치 안내 메시지로 바꾼다. 392-396행의 `pandas is None` 분기는 테스트의 `sys.modules["pandas"] = None` 센티널용이라고 주석에 적혀 있으나, CPython 은 `sys.modules` 값이 `None` 이면 `import` 자체에서 `ImportError` 를 내므로 이 분기에는 도달하지 않는다(리뷰 소견 참고).

## 동시성·오류 처리

전역 상태가 없어 스레드 안전하다. 던지는 예외: `extract_records` 의 `KeyError`, `_ohlcv_layout` 의 `KeyError`/`ValueError`, `_import_pandas` 의 `ImportError`, `pd.to_datetime` 의 파싱 오류(형식은 맞는데 날짜가 무효일 때, 예: `"20261340"`). 잡는 예외: `_unsigned_number` 의 `ValueError`, `_import_pandas` 의 `ImportError`.

## 리뷰 소견

- [Low] `src/kiwoom_client/parsing.py:31-46` — 텍스트 보존 접미 목록에 `_tp`(구분), `_sig`(기호), `_yn`(여부)이 없다. `normalize`/`to_dataframe` 은 `pred_pre_sig: "2"` 를 정수 `2` 로, `trde_tp: "3"` 을 `3` 으로 바꾼다. 그러면 `codes.PriceChangeSign.UP`(`"2"`)·`OrderType.MARKET`(`"3"`) 와의 비교가 `False` 가 된다(`2 == "2"` 는 거짓). 앞자리 0 이 있는 코드(`"00"`)는 문자열로 남아 같은 필드 안에서 타입이 섞일 수도 있다. 이 모듈의 원칙("코드는 수량이 아니다")에 비춰 보면 구분 코드 접미를 목록에 넣는 편이 일관적이다. 기존 사용자의 결과 타입이 바뀌므로 변경 시 CHANGELOG 대상이다.
- [Low] `src/kiwoom_client/parsing.py:156-157` — 명시 `key` 의 값이 문자열이면 `Sequence` 라서 `list("abc")` → 글자 리스트가 레코드로 나온다(예: `extract_records(resp, "return_msg")`). 반환 타입 `list[dict]` 와 어긋난다. 자동 탐지 경로(159-169행)처럼 `list` 이고 원소가 dict 인지 확인하면 막힌다.
- [Info] `src/kiwoom_client/parsing.py:392-396` — 도달하지 않는 분기다. CPython 은 `sys.modules["pandas"] is None` 이면 `import pandas` 에서 바로 `ModuleNotFoundError` 를 낸다. 해가 없는 방어 코드이고, 위 `except ImportError` 가 같은 메시지를 내므로 결과는 같다.
- [Info] `src/kiwoom_client/parsing.py:84-89` — 키움이 앞자리 0 을 채워 보내는 수치(분봉 가격 `"000070000"` 등)는 `to_number`/`normalize` 에서 문자열로 남는다. docstring 이 의도라고 밝히고(`_unsigned_number` docstring, 215-217행), OHLCV 경로는 `_unsigned_number` 로 따로 처리한다. `to_dataframe` 으로 차트를 받으면 해당 열이 문자열이 될 수 있다는 점은 사용자 문서에 있으면 좋다.
- [Info] `src/kiwoom_client/parsing.py:309-324` — 열 원천 필드를 첫 레코드로만 정한다. 같은 응답 안 레코드는 같은 필드 구성이라 실제 문제는 없다.
- [Info] `src/kiwoom_client/parsing.py:280-283` — 빈 결과의 인덱스 이름은 늘 `"datetime"` 이다. 일봉 요청이어도 빈 결과는 `"date"` 가 아니다. 레코드가 없으면 형식을 알 수 없으니 불가피하다.

## 관련 테스트

- `tests/test_parsing.py` — `to_number`(부호, 쉼표, 공백→None, 코드형 문자열 유지, 0 과 0.5, int/float 구분, 비문자열 통과), `normalize`(중첩, 입력 불변, 날짜·코드 키 유지, `exclude`), `extract_records`(가장 긴 dict 리스트, 스칼라 리스트 무시, 명시 키, 없는 키 `KeyError`, 리스트 입력, 빈 응답), `to_dataframe`(숫자 열, `numeric=False`, 빈 응답, pandas 없을 때 안내).
- `tests/test_ohlcv.py` — 일봉, 분봉 부호 제거, 앞자리 0 수치, 빈 값 → NaN, `keep`, 명시 키, 차트 아님 오류, 잘못된 시간 형식, 금현물 별칭(`cntr_pric`, `acc_trde_qty`), `request_all` 리스트 입력, 빈 결과, 입력 불변, 최상위 재수출, pandas 없을 때.
- `tests/test_mcp_intent_chart.py` — `ohlcv_rows` 와 `to_ohlcv` 가 같은 규칙을 따르는지(MCP 차트 인텐트 경유).
- 공백: `_tp`/`_sig` 필드의 변환 결과, 명시 키 값이 문자열인 경우, `_iso_stamp` 단위 테스트는 없다(`ohlcv_rows` 경유로만).
