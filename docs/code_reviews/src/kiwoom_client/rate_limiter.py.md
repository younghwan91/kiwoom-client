# `src/kiwoom_client/rate_limiter.py` — 코드 리뷰·데이터 흐름 명세

## 역할

키움 REST API 호출 한도에 맞춘 토큰 버킷 rate limiter 네 종류를 둔다. 키움은 한도를 **TR(api_id)마다 따로** 건다(실측: burst 2, 초당 약 1회 보충, 초과 시 HTTP 429 또는 `return_code 5`). 전역 limiter 하나는 다른 TR 끼리 쓸데없이 막으므로 키별로 독립 버킷을 둔다(`src/kiwoom_client/rate_limiter.py:1-8`).

호출자: `BaseClient`(`src/kiwoom_client/base.py:307-309`, 요청마다 `src/kiwoom_client/base.py:362-363`), `AsyncBaseClient`(`src/kiwoom_client/base.py:503-507`, `src/kiwoom_client/base.py:551-552`). 둘 다 키로 `api_id` 를 쓴다.

## 공개 인터페이스

| name | kind | signature | returns | raises |
|------|------|-----------|---------|--------|
| `RateLimiter` | class | `RateLimiter(rate: float, capacity: float \| None = None)` | — | — |
| `RateLimiter.acquire` | method | `acquire() -> None` | None (필요하면 블로킹) | `ZeroDivisionError`(rate=0), `ValueError`(rate<0 일 때 음수 sleep) |
| `PerKeyRateLimiter` | class | `PerKeyRateLimiter(rate: float, capacity: float \| None = None)` | — | — |
| `PerKeyRateLimiter.acquire` | method | `acquire(key: str) -> None` | None | 위와 같음 |
| `AsyncRateLimiter` | class | `AsyncRateLimiter(rate: float, capacity: float \| None = None)` | — | — |
| `AsyncRateLimiter.acquire` | async method | `acquire() -> None` | None (필요하면 await) | `ZeroDivisionError`(rate=0) |
| `AsyncPerKeyRateLimiter` | class | `AsyncPerKeyRateLimiter(rate: float, capacity: float \| None = None)` | — | — |
| `AsyncPerKeyRateLimiter.acquire` | async method | `acquire(key: str) -> None` | None | 위와 같음 |
| 공개 속성 | attributes | `rate`, `capacity`(버킷: `float`, per-key: 원래 인자 `float \| None`) | — | — |

`__all__` 은 없다. 비공개 속성: `_tokens`, `_last_refill`, `_lock`, `_buckets`.

## 데이터 흐름

### 버킷 하나 — `RateLimiter.acquire()` (`src/kiwoom_client/rate_limiter.py:32-46`)

1. 락을 잡는다(34행).
2. 경과 시간 × `rate` 만큼 토큰을 보충하되 `capacity` 를 넘지 않는다(35-38행). 시계는 `time.monotonic()`(시스템 시간 변경에 영향 없음).
3. 토큰이 1 이상이면 1 을 빼고 끝(45-46행).
4. 1 미만이면 `(1 - tokens) / rate` 초 동안 **락을 쥔 채** `time.sleep`(40-42행). 깬 뒤 토큰을 0 으로, 보충 시각을 지금으로(43-44행) — 기다린 끝에 생긴 토큰 하나를 바로 쓴 것으로 처리한다.

초기 상태: `_tokens = capacity`(가득 참). 기본 설정(`rate=1.0`, `capacity=2`)에서는 처음 2회는 즉시, 이후 약 1초 간격이다.

### 키별 — `PerKeyRateLimiter.acquire(key)` (`src/kiwoom_client/rate_limiter.py:66-74`)

1. 관리자 락 안에서 `key` 의 버킷을 찾고 없으면 만든다(68-72행).
2. 관리자 락을 **놓은 뒤** 버킷의 `acquire()` 를 부른다(74행). 한 TR 이 기다리는 동안 다른 TR 은 막히지 않는다.

### 비동기 — `AsyncRateLimiter` / `AsyncPerKeyRateLimiter` (77-134행)

같은 알고리즘. `asyncio.Lock` 과 `await asyncio.sleep` 을 써서 기다리는 동안 이벤트 루프를 막지 않는다. 같은 키의 대기자는 락 순서대로 하나씩 깨어난다.

### 상태와 부수효과

- 상태: 키 → 버킷 dict(프로세스 수명 동안 커지기만 함, TR 수만큼이라 상한이 작다), 버킷마다 토큰 수·마지막 보충 시각.
- 부수효과: 시간(`time.monotonic`, `time.sleep`/`asyncio.sleep`). 네트워크·파일·환경변수·로깅 없음.
- 한계: 프로세스 안에서만 공유된다. 같은 앱키를 쓰는 여러 프로세스(CLAUDE.md 의 scalp-it·daytrade-it 데몬 + Airflow)는 서로의 호출을 모른다.

## 의존 관계

- import: 표준 `asyncio`, `threading`, `time` 뿐. 패키지 내부 import 없음.
- 이 모듈을 import 하는 모듈: `src/kiwoom_client/base.py:15`(Grep 확인).

## 함수·클래스별 상세

### `RateLimiter` — 17-46행

- `__init__`(25-30행): `capacity` 가 None 이면 `float(rate)`. `rate` 를 검증하지 않는다.
- `acquire`(32-46행): 위 흐름. 락을 쥔 채 자는 것은 같은 버킷의 대기자를 직렬화(FIFO 에 가깝게)하려는 설계다. `threading.Lock` 은 공정성을 보장하지 않으므로 순서는 엄밀한 FIFO 가 아니다.

### `PerKeyRateLimiter` — 49-74행

`capacity` 를 그대로 버킷 생성자에 넘긴다. 키 수 제한·만료가 없다.

### `AsyncRateLimiter` — 77-109행

`asyncio.Lock()` 을 생성자에서 만든다. Python 3.10+ 에서 락은 처음 경합할 때 이벤트 루프에 묶이므로, 같은 인스턴스를 다른 루프에서 쓰면 `RuntimeError` 가 날 수 있다. 대기 중 태스크가 취소되면 `asyncio.sleep` 에서 `CancelledError` 가 나고, 43-44행에 해당하는 토큰 소비(106-107행)가 일어나지 않은 채 락이 풀린다 — 토큰을 잃지 않으므로 정확하다.

### `AsyncPerKeyRateLimiter` — 112-134행

`PerKeyRateLimiter` 와 같은 구조. 관리자 락은 dict 조회 동안만 잡는다.

## 동시성·오류 처리

- 동기: 버킷마다 `threading.Lock`, 관리자 `threading.Lock`. 스레드 안전하다.
- 비동기: `asyncio.Lock` — 한 이벤트 루프 안에서만 안전하다. 스레드 간 공유는 지원하지 않는다(`AsyncBaseClient` 사용 전제와 같다).
- 예외: `rate == 0` 이면 버킷이 비었을 때 `ZeroDivisionError`(41행/104행), `rate < 0` 이면 동기판은 음수 `time.sleep` 으로 `ValueError`, 비동기판은 `asyncio.sleep` 이 음수를 0 처럼 다뤄 제한 없이 통과한다. 이 모듈은 예외를 잡지 않는다.

## 리뷰 소견

- [Low] `src/kiwoom_client/rate_limiter.py:25-30`, `src/kiwoom_client/rate_limiter.py:88-93` — `rate` 를 검증하지 않는다. `KiwoomAPI(rate_limit=0)` 은 "제한 없음" 처럼 보이지만 처음 `capacity`(기본 2)회 뒤 `ZeroDivisionError` 로 요청이 실패한다. 제한을 끄는 올바른 방법은 `rate_limit=None` 이다(`src/kiwoom_client/base.py:307-309`). 생성자에서 `rate <= 0` 을 `ValueError` 로 거절하면 원인을 바로 알 수 있다.
- [Info] `src/kiwoom_client/rate_limiter.py:40-44` — 락을 쥔 채 자므로 같은 TR 의 대기자는 직렬로 깨어난다. 의도된 동작이고, 다른 TR 은 영향받지 않는다(74행 주석).
- [Info] 프로세스 간 조율이 없다. 같은 앱키를 여러 프로세스가 쓰면 각자 1 req/s 를 소비해 합계가 키움 한도를 넘을 수 있고, 그때는 `base.py` 의 429/`return_code 5` 재시도가 마지막 방어선이다. `error_hint` 가 이 상황을 안내한다(`src/kiwoom_client/_errors.py:95-99`).

## 관련 테스트

- `tests/test_rate_limiter.py` — 버킷 소진 후 대기, 한도 안에서는 대기 없음, `capacity` 와 `rate` 분리, 키별 버킷 독립, `BaseClient` 기본 limiter 가 per-key 인지, `rate_limit` 인자, `rate_limit=None` 이면 비활성.
- `tests/test_async.py` — 비동기 burst 후 대기, 키 독립, 대기 중 이벤트 루프를 막지 않음, 다른 TR 동시 진행.
- `tests/test_cookbook_exec.py` — 문서 예제에서 `AsyncRateLimiter` 사용.
- 공백: `rate <= 0`, 대기 중 취소(`CancelledError`)에 대한 테스트는 없다.
