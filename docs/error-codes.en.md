---
seo_title: "Kiwoom REST API error codes — all 37 with fixes"
description: "All 37 official Kiwoom Securities REST API error codes (8005 token, 8030 live/paper mismatch, 1700 rate limit and more) with the exception class and hint kiwoom-client raises."
---

# Error codes

<!-- 자동 생성 파일 — 손으로 고치지 마세요. `python scripts/gen_docs.py` 로 다시 만듭니다. -->

Kiwoom puts a 4-digit error code inside a failed response's `return_msg`, as `[8005:…]`. This table lists all **37** codes in Kiwoom's official spec, with the exception class kiwoom-client raises and the hint it attaches, generated from the code. For symptom-by-symptom advice see [Troubleshooting](troubleshooting.md).

```python
from kiwoom_client import KiwoomAPI, KiwoomAPIError, spec

api = KiwoomAPI.from_env(is_mock=True)
try:
    api.stock_info.basic_stock_info(stk_cd="005930")
except KiwoomAPIError as e:
    print(e.error_code)        # 8005 — the code inside return_msg, or None
    print(e.official_message)  # the official message from this table, or None
    print(e.hint)              # the hint from this table (may name the server), or None

spec.error_code(8030).message    # look a code up directly — KeyError if unknown
spec.error_code(8030).exception  # KiwoomServerMismatchError
```

- Every **exception** is a subclass of `KiwoomAPIError` (`kiwoom_client.errors`); `KiwoomAPIError` in the table means there is no dedicated subclass. Errors during token issue/revoke (`/oauth2/*`) surface as `KiwoomAuthError`.
- The library's **hints** are in Korean (on `e.hint` and the second line of `str(e)`). For 8001, 8002, 8030 and 8031 the real hint also names the server you connected to.

Source: the `error_codes` table of Kiwoom Securities' official spec [`kiwoom/_data/kiwoom_api_spec.json`](https://github.com/Kiwoom-Securities/Kiwoom-REST-API/blob/9234fda/kiwoom/_data/kiwoom_api_spec.json) (commit `9234fda`, Apache-2.0 — notices ship as `kiwoom_client/spec/LICENSE` and `NOTICE`). Messages are verbatim Korean; `{?}` is filled in by Kiwoom in real responses.

| Code | Meaning | Kiwoom's message (Korean) | Exception | Hint (Korean) |
|---|---|---|---|---|
| 1501 | API ID is null or empty | API ID가 Null이거나 값이 없습니다 | `KiwoomRequestError` | api-id 헤더가 비었거나 URL 과 짝이 맞지 않습니다 — 엔드포인트 메서드 대신 request() 를 직접 부른다면 kiwoom_client.spec.get(api_id).url 로 짝을 확인하세요. |
| 1504 | API ID not supported on this URI | 해당 URI에서는 지원하는 API ID가 아닙니다. API ID={?}, URI={?} | `KiwoomRequestError` | api-id 헤더가 비었거나 URL 과 짝이 맞지 않습니다 — 엔드포인트 메서드 대신 request() 를 직접 부른다면 kiwoom_client.spec.get(api_id).url 로 짝을 확인하세요. |
| 1505 | API ID does not exist | 해당 API ID는 존재하지 않습니다. API ID={?} | `KiwoomRequestError` | api-id 헤더가 비었거나 URL 과 짝이 맞지 않습니다 — 엔드포인트 메서드 대신 request() 를 직접 부른다면 kiwoom_client.spec.get(api_id).url 로 짝을 확인하세요. |
| 1511 | A required input value is missing | 필수 입력 값에 값이 존재하지 않습니다. 필수입력 파라미터={?} | `KiwoomRequestError` | 필수 필드가 비었거나 값 형식이 틀렸습니다 — kiwoom_client.spec.describe(api_id) 로 필드를 보거나 validate_params="error" 로 보내기 전에 검사하세요. |
| 1512 | HTTP header missing or unreadable | Http header에 값이 설정되지 않았거나 읽을 수 없습니다 | `KiwoomRequestError` | authorization 헤더가 없거나 형식이 틀렸습니다 — 직접 만든 토큰 제공자라면 get_valid_token() 이 'Bearer ' 를 뺀 빈칸 없는 토큰 문자열을 돌려주는지 확인하세요. |
| 1513 | HTTP header must have an `authorization` field | Http Header에 authorization 필드가 설정되어 있어야 합니다 | `KiwoomRequestError` | authorization 헤더가 없거나 형식이 틀렸습니다 — 직접 만든 토큰 제공자라면 get_valid_token() 이 'Bearer ' 를 뺀 빈칸 없는 토큰 문자열을 돌려주는지 확인하세요. |
| 1514 | `authorization` header has the wrong format | 입력으로 들어온 Http Header의 authorization 필드 형식이 맞지 않습니다 | `KiwoomRequestError` | authorization 헤더가 없거나 형식이 틀렸습니다 — 직접 만든 토큰 제공자라면 get_valid_token() 이 'Bearer ' 를 뺀 빈칸 없는 토큰 문자열을 돌려주는지 확인하세요. |
| 1515 | Grant type in `authorization` is not a predefined one | Http Header의 authorization 필드 내 Grant Type이 미리 정의된 형식이 아닙니다 | `KiwoomRequestError` | authorization 헤더가 없거나 형식이 틀렸습니다 — 직접 만든 토큰 제공자라면 get_valid_token() 이 'Bearer ' 를 뺀 빈칸 없는 토큰 문자열을 돌려주는지 확인하세요. |
| 1516 | No token in the `authorization` header | Http Header의 authorization 필드 내 Token이 정의되어 있지 않습니다 | `KiwoomRequestError` | authorization 헤더가 없거나 형식이 틀렸습니다 — 직접 만든 토큰 제공자라면 get_valid_token() 이 'Bearer ' 를 뺀 빈칸 없는 토큰 문자열을 돌려주는지 확인하세요. |
| 1517 | Input value has the wrong format | 입력 값 형식이 올바르지 않습니다. 파라미터={?} 실패사유= {?} | `KiwoomRequestError` | 필수 필드가 비었거나 값 형식이 틀렸습니다 — kiwoom_client.spec.describe(api_id) 로 필드를 보거나 validate_params="error" 로 보내기 전에 검사하세요. |
| 1687 | Call blocked as recursive | 재귀 호출이 발생하여 API 호출을 제한합니다, API ID={?} | `KiwoomRequestError` | 재귀 호출로 판단돼 막혔습니다 — 같은 TR 을 콜백이나 연속조회 루프 안에서 곧바로 다시 부르지 않는지 확인하세요. |
| 1700 | Per-API request limit exceeded | 허용된 API 요청 개수를 초과하였습니다. 유량={?}, API ID={?} | `KiwoomRateLimitError` | 호출 한도를 넘었습니다 — rate_limit 을 낮추거나, 같은 앱키로 여러 프로세스가 같은 TR 을 동시에 부르지 않는지 확인하세요. |
| 1701 | Total request limit exceeded | 허용된 전체 요청 개수를 초과하였습니다. 총유량={?} | `KiwoomRateLimitError` | 호출 한도를 넘었습니다 — rate_limit 을 낮추거나, 같은 앱키로 여러 프로세스가 같은 TR 을 동시에 부르지 않는지 확인하세요. |
| 1702 | Group request limit exceeded | 허용된 그룹 요청 개수를 초과하였습니다. 총유량={?}, API_ID={?} | `KiwoomRateLimitError` | 호출 한도를 넘었습니다 — rate_limit 을 낮추거나, 같은 앱키로 여러 프로세스가 같은 TR 을 동시에 부르지 않는지 확인하세요. |
| 1901 | Market code does not exist for the stock code | 시장 코드값이 존재하지 않습니다. 종목코드={?} | `KiwoomStockNotFoundError` | 종목코드를 확인하세요. NXT/SOR 은 005930_NX / 005930_AL 형식입니다 (kiwoom_client.codes.exchange_stock_code). |
| 1902 | No such stock — check the stock code | 종목 정보가 없습니다. 입력한 종목코드 값을 확인바랍니다. 종목코드={?} | `KiwoomStockNotFoundError` | 종목코드를 확인하세요. NXT/SOR 은 005930_NX / 005930_AL 형식입니다 (kiwoom_client.codes.exchange_stock_code). |
| 1903 | No such stock — check the stock code and exchange | 종목 정보가 없습니다. 입력한 종목코드, 거래소구분 값을 확인바랍니다. 거래소구분={?}, 종목코드={?} | `KiwoomStockNotFoundError` | 종목코드를 확인하세요. NXT/SOR 은 005930_NX / 005930_AL 형식입니다 (kiwoom_client.codes.exchange_stock_code). |
| 1999 | Unexpected server error | 예기치 못한 에러가 발생했습니다. 실패사유={?} | `KiwoomAPIError` | 키움 서버 쪽 예기치 못한 오류입니다 — 잠시 뒤 다시 시도하고, 계속되면 return_msg 의 실패사유를 붙여 키움 고객센터에 문의하세요. |
| 8001 | App key / secret key verification failed | App Key와 Secret Key 검증에 실패했습니다 | `KiwoomAPIError` | 앱키·시크릿키가 맞는지, 키 종류(모의/실전)와 is_mock 이 짝인지 확인하세요. |
| 8002 | App key / secret key verification failed (with reason) | App Key와 Secret Key 검증에 실패했습니다. 실패사유={?} | `KiwoomAPIError` | 앱키·시크릿키가 맞는지, 키 종류(모의/실전)와 is_mock 이 짝인지 확인하세요. |
| 8003 | Failed to look up the access token | Access Token을 조회하는데 실패했습니다. 실패사유={?} | `KiwoomTokenError` | 토큰이 거부됐습니다(자동 재발급 후에도 실패). is_mock 과 키 종류가 짝인지, 다른 곳에서 토큰을 폐기하지 않았는지 확인하세요. |
| 8005 | Token is not valid | Token이 유효하지 않습니다 | `KiwoomTokenError` | 토큰이 거부됐습니다(자동 재발급 후에도 실패). is_mock 과 키 종류가 짝인지, 다른 곳에서 토큰을 폐기하지 않았는지 확인하세요. |
| 8006 | Failed to create the access token | Access Token을 생성하는데 실패했습니다. 실패사유={?} | `KiwoomAPIError` | 토큰 발급에 실패했습니다 — 앱키·시크릿키와 키 종류(모의/실전)·is_mock 짝, 포털의 키 사용 기간을 확인하세요. |
| 8009 | Failed to issue the access token | Access Token을 발급하는데 실패했습니다. 실패사유={?} | `KiwoomAPIError` | 토큰 발급에 실패했습니다 — 앱키·시크릿키와 키 종류(모의/실전)·is_mock 짝, 포털의 키 사용 기간을 확인하세요. |
| 8010 | Token was issued to a different IP than the request's | Token을 발급받은 IP와 서비스를 요청한 IP가 동일하지 않습니다 | `KiwoomTokenError` | 토큰을 발급받은 IP 와 요청한 IP 가 다릅니다 — 프록시·NAT·여러 서버 공유 여부를 확인하세요. |
| 8011 | Token issue failed: no `grant_type` | Access Token을 발급하는데 실패했습니다. 입력값에 grant_type이 들어오지 않았습니다 | `KiwoomAPIError` | 토큰 요청의 grant_type 이 없거나 틀렸습니다 — 라이브러리는 client_credentials 를 채웁니다. /oauth2/token 을 직접 부른다면 grant_type=client_credentials 를 넣으세요. |
| 8012 | Token issue failed: wrong `grant_type` | Access Token을 발급하는데 실패했습니다. grant_type의 값이 맞지 않습니다 | `KiwoomAPIError` | 토큰 요청의 grant_type 이 없거나 틀렸습니다 — 라이브러리는 client_credentials 를 채웁니다. /oauth2/token 을 직접 부른다면 grant_type=client_credentials 를 넣으세요. |
| 8015 | Failed to revoke the access token | Access Token을 폐기하는데 실패했습니다. 실패사유={?} | `KiwoomAPIError` | 토큰 폐기에 실패했습니다 — 이미 만료·폐기된 토큰일 수 있습니다. 같은 앱키를 쓰는 다른 프로세스가 있다면 폐기하지 마세요. |
| 8016 | Token revoke failed: no token given | Access Token을 폐기하는데 실패했습니다. 입력값에 Token이 들어오지 않았습니다 | `KiwoomAPIError` | 폐기 요청에 토큰이 비어 있습니다 — 아직 토큰을 받기 전에 logout() 을 불렀거나, /oauth2/revoke 를 직접 부르면서 token 을 넣지 않았는지 확인하세요. |
| 8020 | `appkey` or `secretkey` missing | 입력파라미터로 appkey 또는 secretkey가 들어오지 않았습니다. | `KiwoomAPIError` | 앱키나 시크릿키가 비어 있습니다 — KIWOOM_APP_KEY·KIWOOM_APP_SECRET 이 설정됐는지(빈 문자열·따옴표 포함 여부) 확인하세요. |
| 8030 | App key is for the other server (live vs paper) | 투자구분(실전/모의)이 달라서 Appkey를 사용할수가 없습니다 | `KiwoomServerMismatchError` | 모의투자 키와 실전투자 키는 서로 다릅니다 — is_mock 을 키 종류에 맞추세요. |
| 8031 | Token is for the other server (live vs paper) | 투자구분(실전/모의)이 달라서 Token를 사용할수가 없습니다 | `KiwoomServerMismatchError` | 모의투자 키와 실전투자 키는 서로 다릅니다 — is_mock 을 키 종류에 맞추세요. |
| 8040 | Device authentication failed | 단말기 인증에 실패했습니다 | `KiwoomAPIError` | 단말기 인증에 실패했습니다 — 키움 REST API 포털에 등록한 IP 에서 호출하는지, 집 인터넷 IP 가 바뀌지 않았는지 확인하세요. |
| 8050 | Designated-device authentication failed | 지정단말기 인증에 실패했습니다 | `KiwoomAPIError` | 단말기 인증에 실패했습니다 — 키움 REST API 포털에 등록한 IP 에서 호출하는지, 집 인터넷 IP 가 바뀌지 않았는지 확인하세요. |
| 8103 | Token or device authentication failed | 토큰 인증 또는 단말기인증에 실패했습니다. 실패사유={?} | `KiwoomTokenError` | 토큰이 거부됐습니다(자동 재발급 후에도 실패). is_mock 과 키 종류가 짝인지, 다른 곳에서 토큰을 폐기하지 않았는지 확인하세요. |
| 8104 | API not available on the paper-trading server | 모의투자에서 지원하지 않는 API 입니다. | `KiwoomUnsupportedError` | 모의투자 서버에서 지원하지 않는 API 입니다 — 실전투자 서버에서만 호출할 수 있습니다. |
| 8200 | API not available to corporate customers | 법인 고객은 해당 API를 지원하지 않습니다. API ID={?}, URI={?} | `KiwoomUnsupportedError` | 법인 계좌에는 제공되지 않는 API 입니다 — 개인 계좌 키로만 부를 수 있습니다. |
