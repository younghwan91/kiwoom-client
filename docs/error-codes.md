---
seo_title: "키움 REST API 오류코드 전체 표 — 37개와 해결 힌트"
description: "키움증권 REST API 공식 오류코드 37개(8005 토큰, 8030 모의/실전 불일치, 1700 호출 제한 등)의 원문 메시지와 kiwoom-client 가 내는 예외 클래스·다음 할 일 힌트."
---

# 오류코드 전체 표 (Error codes)

<!-- 자동 생성 파일 — 손으로 고치지 마세요. `python scripts/gen_docs.py` 로 다시 만듭니다. -->

키움은 실패 응답의 `return_msg` 안에 4자리 오류코드를 `[8005:…]` 꼴로 넣습니다. 키움 공식 명세의 오류코드 **37개** 전부와, kiwoom-client 가 그 코드에 내는 예외 클래스·힌트를 코드에서 그대로 뽑은 표입니다. 증상별 설명은 [문제 해결](troubleshooting.md)에 있습니다.

```python
from kiwoom_client import KiwoomAPI, KiwoomAPIError, spec

api = KiwoomAPI.from_env(is_mock=True)
try:
    api.stock_info.basic_stock_info(stk_cd="005930")
except KiwoomAPIError as e:
    print(e.error_code)        # 8005 — return_msg 안의 코드, 없으면 None
    print(e.official_message)  # 이 표의 공식 메시지, 표에 없으면 None
    print(e.hint)              # 이 표의 힌트(서버 이름이 들어가기도 함), 없으면 None

spec.error_code(8030).message    # 코드로 직접 찾기 — 표에 없으면 KeyError
spec.error_code(8030).exception  # KiwoomServerMismatchError
```

- **예외 클래스**는 모두 `KiwoomAPIError` 의 하위 클래스입니다(`kiwoom_client.errors`). `KiwoomAPIError` 로 적힌 코드는 전용 하위 클래스가 없다는 뜻입니다. 토큰 발급·폐기(`/oauth2/*`) 중에 난 오류는 `KiwoomAuthError` 로 올라옵니다.
- **힌트**는 예외의 `hint` 와 `str(e)` 둘째 줄에 붙습니다. 8001·8002·8030·8031 은 실제로는 연결한 서버 이름이 들어갑니다.

출처: 키움증권 공식 명세 [`kiwoom/_data/kiwoom_api_spec.json`](https://github.com/Kiwoom-Securities/Kiwoom-REST-API/blob/9234fda/kiwoom/_data/kiwoom_api_spec.json) 의 `error_codes` (커밋 `9234fda`, Apache-2.0 — 고지문은 패키지의 `kiwoom_client/spec/LICENSE`·`NOTICE`). 메시지는 원문 그대로이고 `{?}` 는 키움이 실제 응답에서 채우는 자리입니다.

| 코드 | 키움 공식 메시지 | 예외 클래스 | 힌트 |
|---|---|---|---|
| 1501 | API ID가 Null이거나 값이 없습니다 | `KiwoomRequestError` | api-id 헤더가 비었거나 URL 과 짝이 맞지 않습니다 — 엔드포인트 메서드 대신 request() 를 직접 부른다면 kiwoom_client.spec.get(api_id).url 로 짝을 확인하세요. |
| 1504 | 해당 URI에서는 지원하는 API ID가 아닙니다. API ID={?}, URI={?} | `KiwoomRequestError` | api-id 헤더가 비었거나 URL 과 짝이 맞지 않습니다 — 엔드포인트 메서드 대신 request() 를 직접 부른다면 kiwoom_client.spec.get(api_id).url 로 짝을 확인하세요. |
| 1505 | 해당 API ID는 존재하지 않습니다. API ID={?} | `KiwoomRequestError` | api-id 헤더가 비었거나 URL 과 짝이 맞지 않습니다 — 엔드포인트 메서드 대신 request() 를 직접 부른다면 kiwoom_client.spec.get(api_id).url 로 짝을 확인하세요. |
| 1511 | 필수 입력 값에 값이 존재하지 않습니다. 필수입력 파라미터={?} | `KiwoomRequestError` | 필수 필드가 비었거나 값 형식이 틀렸습니다 — kiwoom_client.spec.describe(api_id) 로 필드를 보거나 validate_params="error" 로 보내기 전에 검사하세요. |
| 1512 | Http header에 값이 설정되지 않았거나 읽을 수 없습니다 | `KiwoomRequestError` | authorization 헤더가 없거나 형식이 틀렸습니다 — 직접 만든 토큰 제공자라면 get_valid_token() 이 'Bearer ' 를 뺀 빈칸 없는 토큰 문자열을 돌려주는지 확인하세요. |
| 1513 | Http Header에 authorization 필드가 설정되어 있어야 합니다 | `KiwoomRequestError` | authorization 헤더가 없거나 형식이 틀렸습니다 — 직접 만든 토큰 제공자라면 get_valid_token() 이 'Bearer ' 를 뺀 빈칸 없는 토큰 문자열을 돌려주는지 확인하세요. |
| 1514 | 입력으로 들어온 Http Header의 authorization 필드 형식이 맞지 않습니다 | `KiwoomRequestError` | authorization 헤더가 없거나 형식이 틀렸습니다 — 직접 만든 토큰 제공자라면 get_valid_token() 이 'Bearer ' 를 뺀 빈칸 없는 토큰 문자열을 돌려주는지 확인하세요. |
| 1515 | Http Header의 authorization 필드 내 Grant Type이 미리 정의된 형식이 아닙니다 | `KiwoomRequestError` | authorization 헤더가 없거나 형식이 틀렸습니다 — 직접 만든 토큰 제공자라면 get_valid_token() 이 'Bearer ' 를 뺀 빈칸 없는 토큰 문자열을 돌려주는지 확인하세요. |
| 1516 | Http Header의 authorization 필드 내 Token이 정의되어 있지 않습니다 | `KiwoomRequestError` | authorization 헤더가 없거나 형식이 틀렸습니다 — 직접 만든 토큰 제공자라면 get_valid_token() 이 'Bearer ' 를 뺀 빈칸 없는 토큰 문자열을 돌려주는지 확인하세요. |
| 1517 | 입력 값 형식이 올바르지 않습니다. 파라미터={?} 실패사유= {?} | `KiwoomRequestError` | 필수 필드가 비었거나 값 형식이 틀렸습니다 — kiwoom_client.spec.describe(api_id) 로 필드를 보거나 validate_params="error" 로 보내기 전에 검사하세요. |
| 1687 | 재귀 호출이 발생하여 API 호출을 제한합니다, API ID={?} | `KiwoomRequestError` | 재귀 호출로 판단돼 막혔습니다 — 같은 TR 을 콜백이나 연속조회 루프 안에서 곧바로 다시 부르지 않는지 확인하세요. |
| 1700 | 허용된 API 요청 개수를 초과하였습니다. 유량={?}, API ID={?} | `KiwoomRateLimitError` | 호출 한도를 넘었습니다 — rate_limit 을 낮추거나, 같은 앱키로 여러 프로세스가 같은 TR 을 동시에 부르지 않는지 확인하세요. |
| 1701 | 허용된 전체 요청 개수를 초과하였습니다. 총유량={?} | `KiwoomRateLimitError` | 호출 한도를 넘었습니다 — rate_limit 을 낮추거나, 같은 앱키로 여러 프로세스가 같은 TR 을 동시에 부르지 않는지 확인하세요. |
| 1702 | 허용된 그룹 요청 개수를 초과하였습니다. 총유량={?}, API_ID={?} | `KiwoomRateLimitError` | 호출 한도를 넘었습니다 — rate_limit 을 낮추거나, 같은 앱키로 여러 프로세스가 같은 TR 을 동시에 부르지 않는지 확인하세요. |
| 1901 | 시장 코드값이 존재하지 않습니다. 종목코드={?} | `KiwoomStockNotFoundError` | 종목코드를 확인하세요. NXT/SOR 은 005930_NX / 005930_AL 형식입니다 (kiwoom_client.codes.exchange_stock_code). |
| 1902 | 종목 정보가 없습니다. 입력한 종목코드 값을 확인바랍니다. 종목코드={?} | `KiwoomStockNotFoundError` | 종목코드를 확인하세요. NXT/SOR 은 005930_NX / 005930_AL 형식입니다 (kiwoom_client.codes.exchange_stock_code). |
| 1903 | 종목 정보가 없습니다. 입력한 종목코드, 거래소구분 값을 확인바랍니다. 거래소구분={?}, 종목코드={?} | `KiwoomStockNotFoundError` | 종목코드를 확인하세요. NXT/SOR 은 005930_NX / 005930_AL 형식입니다 (kiwoom_client.codes.exchange_stock_code). |
| 1999 | 예기치 못한 에러가 발생했습니다. 실패사유={?} | `KiwoomAPIError` | 키움 서버 쪽 예기치 못한 오류입니다 — 잠시 뒤 다시 시도하고, 계속되면 return_msg 의 실패사유를 붙여 키움 고객센터에 문의하세요. |
| 8001 | App Key와 Secret Key 검증에 실패했습니다 | `KiwoomAPIError` | 앱키·시크릿키가 맞는지, 키 종류(모의/실전)와 is_mock 이 짝인지 확인하세요. |
| 8002 | App Key와 Secret Key 검증에 실패했습니다. 실패사유={?} | `KiwoomAPIError` | 앱키·시크릿키가 맞는지, 키 종류(모의/실전)와 is_mock 이 짝인지 확인하세요. |
| 8003 | Access Token을 조회하는데 실패했습니다. 실패사유={?} | `KiwoomTokenError` | 토큰이 거부됐습니다(자동 재발급 후에도 실패). is_mock 과 키 종류가 짝인지, 다른 곳에서 토큰을 폐기하지 않았는지 확인하세요. |
| 8005 | Token이 유효하지 않습니다 | `KiwoomTokenError` | 토큰이 거부됐습니다(자동 재발급 후에도 실패). is_mock 과 키 종류가 짝인지, 다른 곳에서 토큰을 폐기하지 않았는지 확인하세요. |
| 8006 | Access Token을 생성하는데 실패했습니다. 실패사유={?} | `KiwoomAPIError` | 토큰 발급에 실패했습니다 — 앱키·시크릿키와 키 종류(모의/실전)·is_mock 짝, 포털의 키 사용 기간을 확인하세요. |
| 8009 | Access Token을 발급하는데 실패했습니다. 실패사유={?} | `KiwoomAPIError` | 토큰 발급에 실패했습니다 — 앱키·시크릿키와 키 종류(모의/실전)·is_mock 짝, 포털의 키 사용 기간을 확인하세요. |
| 8010 | Token을 발급받은 IP와 서비스를 요청한 IP가 동일하지 않습니다 | `KiwoomTokenError` | 토큰을 발급받은 IP 와 요청한 IP 가 다릅니다 — 프록시·NAT·여러 서버 공유 여부를 확인하세요. |
| 8011 | Access Token을 발급하는데 실패했습니다. 입력값에 grant_type이 들어오지 않았습니다 | `KiwoomAPIError` | 토큰 요청의 grant_type 이 없거나 틀렸습니다 — 라이브러리는 client_credentials 를 채웁니다. /oauth2/token 을 직접 부른다면 grant_type=client_credentials 를 넣으세요. |
| 8012 | Access Token을 발급하는데 실패했습니다. grant_type의 값이 맞지 않습니다 | `KiwoomAPIError` | 토큰 요청의 grant_type 이 없거나 틀렸습니다 — 라이브러리는 client_credentials 를 채웁니다. /oauth2/token 을 직접 부른다면 grant_type=client_credentials 를 넣으세요. |
| 8015 | Access Token을 폐기하는데 실패했습니다. 실패사유={?} | `KiwoomAPIError` | 토큰 폐기에 실패했습니다 — 이미 만료·폐기된 토큰일 수 있습니다. 같은 앱키를 쓰는 다른 프로세스가 있다면 폐기하지 마세요. |
| 8016 | Access Token을 폐기하는데 실패했습니다. 입력값에 Token이 들어오지 않았습니다 | `KiwoomAPIError` | 폐기 요청에 토큰이 비어 있습니다 — 아직 토큰을 받기 전에 logout() 을 불렀거나, /oauth2/revoke 를 직접 부르면서 token 을 넣지 않았는지 확인하세요. |
| 8020 | 입력파라미터로 appkey 또는 secretkey가 들어오지 않았습니다. | `KiwoomAPIError` | 앱키나 시크릿키가 비어 있습니다 — KIWOOM_APP_KEY·KIWOOM_APP_SECRET 이 설정됐는지(빈 문자열·따옴표 포함 여부) 확인하세요. |
| 8030 | 투자구분(실전/모의)이 달라서 Appkey를 사용할수가 없습니다 | `KiwoomServerMismatchError` | 모의투자 키와 실전투자 키는 서로 다릅니다 — is_mock 을 키 종류에 맞추세요. |
| 8031 | 투자구분(실전/모의)이 달라서 Token를 사용할수가 없습니다 | `KiwoomServerMismatchError` | 모의투자 키와 실전투자 키는 서로 다릅니다 — is_mock 을 키 종류에 맞추세요. |
| 8040 | 단말기 인증에 실패했습니다 | `KiwoomAPIError` | 단말기 인증에 실패했습니다 — 키움 REST API 포털에 등록한 IP 에서 호출하는지, 집 인터넷 IP 가 바뀌지 않았는지 확인하세요. |
| 8050 | 지정단말기 인증에 실패했습니다 | `KiwoomAPIError` | 단말기 인증에 실패했습니다 — 키움 REST API 포털에 등록한 IP 에서 호출하는지, 집 인터넷 IP 가 바뀌지 않았는지 확인하세요. |
| 8103 | 토큰 인증 또는 단말기인증에 실패했습니다. 실패사유={?} | `KiwoomTokenError` | 토큰이 거부됐습니다(자동 재발급 후에도 실패). is_mock 과 키 종류가 짝인지, 다른 곳에서 토큰을 폐기하지 않았는지 확인하세요. |
| 8104 | 모의투자에서 지원하지 않는 API 입니다. | `KiwoomUnsupportedError` | 모의투자 서버에서 지원하지 않는 API 입니다 — 실전투자 서버에서만 호출할 수 있습니다. |
| 8200 | 법인 고객은 해당 API를 지원하지 않습니다. API ID={?}, URI={?} | `KiwoomUnsupportedError` | 법인 계좌에는 제공되지 않는 API 입니다 — 개인 계좌 키로만 부를 수 있습니다. |
