---
seo_title: "Kiwoom REST API OpenAPI 3.1 spec — openapi.json and interactive reference"
description: "An unofficial OpenAPI 3.1 document (openapi.json) for 307 Kiwoom Securities REST API TRs — Korean stocks, US stocks and OAuth — generated from the kiwoom-client catalog, with a Redoc reference. Import it into Postman or Insomnia; the official Kiwoom Postman collection is linked too."
hide:
  - navigation
  - toc
---

# OpenAPI reference (OpenAPI 3.1)

An **unofficial** OpenAPI 3.1 document for **307** Kiwoom REST API TRs (184 Korean-stock, 121 US-stock, 2 OAuth),
generated from the kiwoom-client TR catalog. The reference below renders that file with [Redoc](https://github.com/Redocly/redoc).

- **File**: [openapi.json](openapi.json) (about 1.1 MB) — import it into Postman or Insomnia with *Import → OpenAPI 3.1*.
  `scripts/gen_openapi.py` generates it; tests check that it matches the catalog and validates as OpenAPI 3.1.
- **Kiwoom's official Postman collection**: [kiwoom-openapi.postman_collection.json](https://github.com/Kiwoom-Securities/Kiwoom-REST-API/blob/main/postman/kiwoom-openapi.postman_collection.json)
  (Kiwoom's official repository, Apache-2.0). If you only use Postman, that is the original.
- **Reading the paths**: Kiwoom serves many TRs on one URL and tells them apart by the `api-id` header, so each
  path carries the TR as a URL fragment, as in `/api/dostk/stkinfo#ka10001`. Fragments are never sent: the request
  goes to the path in `x-real-path`, and the `api-id` header has one fixed value per TR (`x-kiwoom-api-id`).
  The Python method is in `x-kiwoom-client-method`.
- WebSocket (real-time data, condition search) cannot be described in OpenAPI and is left out — see the
  [endpoint reference](endpoints.md).

!!! warning "Live server"
    The first entry in `servers`, `https://api.kiwoom.com`, is the **live server**. Order and currency-exchange TRs
    marked ⚠️ are executed on a real account there. When trying requests from an imported collection, use a paper
    trading key with `https://mockapi.kiwoom.com`.

Field names and descriptions are converted from Kiwoom's official spec (Apache-2.0) —
[source and license](https://github.com/younghwan91/kiwoom-client/blob/main/src/kiwoom_client/spec/SOURCE.md).
Descriptions are in Korean, as in the source; [Kiwoom's REST API guide](https://openapi.kiwoom.com/guide/apiguide)
is the authority on what a field means.

<style>
  .md-main .md-grid { max-width: none; }
  #redoc-container { margin: 0 -0.8rem; }
</style>
<div id="redoc-container"></div>
<script src="https://cdn.jsdelivr.net/npm/redoc@2.5.4/bundles/redoc.standalone.js" integrity="sha384-w447zOpYfw/1Tv/5AK9NfHTlQIqE3RVR6KY62jCyy9zNDgO64cMwGGP1Fj0zJVf5" crossorigin="anonymous"></script>
<script>
  Redoc.init("../../openapi.json", {
    scrollYOffset: ".md-header",
    nativeScrollbars: true,
    jsonSampleExpandLevel: 2,
    hideHostname: false
  }, document.getElementById("redoc-container"));
</script>
