---
seo_title: "키움 REST API OpenAPI 3.1 명세 — openapi.json·인터랙티브 레퍼런스"
description: "키움증권 REST API 국내주식·미국주식·OAuth TR 307개를 kiwoom-client 카탈로그로 생성한 비공식 OpenAPI 3.1 문서(openapi.json)와 Redoc 레퍼런스. Postman·Insomnia 로 가져갈 수 있고 키움 공식 Postman 컬렉션 링크도 있습니다."
hide:
  - navigation
  - toc
---

# OpenAPI 레퍼런스 (OpenAPI 3.1)

키움 REST API 의 REST TR **307개**(국내주식 184·미국주식 121·OAuth 2)를 kiwoom-client 의 TR 카탈로그에서
생성한 **비공식** OpenAPI 3.1 문서입니다. 아래 레퍼런스는 그 파일을 [Redoc](https://github.com/Redocly/redoc)으로 그린 것입니다.

- **파일**: [openapi.json](openapi.json) (약 1.1 MB) — Postman·Insomnia 에서 *Import → OpenAPI 3.1* 로 가져갈 수 있습니다.
  `scripts/gen_openapi.py` 가 만들고, 테스트가 카탈로그와 같은지·OpenAPI 3.1 로 유효한지 확인합니다.
- **키움 공식 Postman 컬렉션**: [kiwoom-openapi.postman_collection.json](https://github.com/Kiwoom-Securities/Kiwoom-REST-API/blob/main/postman/kiwoom-openapi.postman_collection.json)
  (키움증권 공식 저장소, Apache-2.0). Postman 만 쓴다면 이쪽이 원본입니다.
- **경로 읽는 법**: 키움은 한 URL 에 여러 TR 을 두고 `api-id` 헤더로 구분합니다. 그래서 경로를
  `/api/dostk/stkinfo#ka10001` 처럼 URL 조각(`#api_id`)으로 나눴습니다. 조각은 요청에 실리지 않아 실제 요청은
  `x-real-path` 의 경로로 가고, `api-id` 헤더는 TR 마다 값이 정해져 있습니다(`x-kiwoom-api-id`).
  파이썬 메서드는 `x-kiwoom-client-method` 에 있습니다.
- WebSocket(실시간·조건검색)은 OpenAPI 로 적을 수 없어 뺐습니다 — [엔드포인트 전체 목록](endpoints.md)을 보세요.

!!! warning "실서버 주의"
    `servers` 의 첫 항목 `https://api.kiwoom.com` 은 **실서버**입니다. ⚠️ 가 붙은 주문·환전 TR 을 실서버로 보내면
    실계좌에서 그대로 체결됩니다. 가져간 도구에서 시험할 때는 모의투자 키와 `https://mockapi.kiwoom.com` 을 쓰세요.

필드 이름·설명은 키움증권 공식 명세(Apache-2.0)를 변환한 것입니다 —
[출처와 라이선스](https://github.com/younghwan91/kiwoom-client/blob/main/src/kiwoom_client/spec/SOURCE.md).
필드 뜻이 애매하면 [키움 REST API 가이드](https://openapi.kiwoom.com/guide/apiguide)가 기준입니다.

<style>
  .md-main .md-grid { max-width: none; }
  #redoc-container { margin: 0 -0.8rem; }
</style>
<div id="redoc-container"></div>
<script src="https://cdn.jsdelivr.net/npm/redoc@2.5.4/bundles/redoc.standalone.js" integrity="sha384-w447zOpYfw/1Tv/5AK9NfHTlQIqE3RVR6KY62jCyy9zNDgO64cMwGGP1Fj0zJVf5" crossorigin="anonymous"></script>
<script>
  Redoc.init("../openapi.json", {
    scrollYOffset: ".md-header",
    nativeScrollbars: true,
    jsonSampleExpandLevel: 2,
    hideHostname: false
  }, document.getElementById("redoc-container"));
</script>
