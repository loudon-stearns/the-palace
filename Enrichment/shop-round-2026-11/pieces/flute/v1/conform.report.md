# conform — 2 page(s)

2 pages · 0 rich faces · introduced 2 · pre-contract 0 · errored 0
errors 0 · warnings 8 · allowed 0 · report-only · browser: ran at 760 and 1130 px

| piece | mark | declares | uses | errors | warnings |
|---|---|---|---|---|---|
| `Enrichment/shop-round-2026-11/pieces/flute/face/one-flute-single.html` | introduced | nothing · flow | — | 0 | 0 |
| `Enrichment/shop-round-2026-11/pieces/flute/face/one-flute.html` | introduced | nothing · files 1 · flow | — | 0 | 8 |

## Findings

| piece | rule | level | finding |
|---|---|---|---|
| `Enrichment/shop-round-2026-11/pieces/flute/face/one-flute.html` | sandbox-blocked | warn | 8 like this: Access to fetch at 'http://127.0.0.1:57559/rich/Enrichment/shop-round-2026-11/pieces/flute/face/flute-samples/C4.mp3' fr · Failed to load resource: net::ERR_FAILED · Access to fetch at 'http://127.0.0.1:57559/rich/Enrichment/shop-round-2026-11/pieces/flute/face/flute-samples/Cs4.mp3' f … (first: Access to fetch at 'http://127.0.0.1:57559/rich/Enrichment/shop-round-2026-11/pieces/flute/face/flute-samples/C4.mp3' from origin 'null' has been blocked by CORS policy: No 'Access-Control-Allow-Origin' header is present on the requested resource. (at 760 px)) |

## By rule

| rule | family | errors | warnings | pages | what it means |
|---|---|---|---|---|---|
| sandbox-blocked | browser | 0 | 8 | 1 | an error the sandbox causes today (storage, a fetch beside it, the camera); the piece origin should cure it |
