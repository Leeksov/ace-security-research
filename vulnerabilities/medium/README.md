# Medium Severity Findings

| ID | Finding | Detail | Status |
|----|---------|--------|--------|
| M-01 | **No-auth game_id enumeration** | `POST /ibox_2592/cgi/puv_record` accepted `game_id` without cookies. 484 live game IDs found. Now returns 500 (patched or gateway down). | Was confirmed, now blocked |
| M-02 | **Host header validation missing** | Any non-matching `Host:` header → HTTP 200 empty response on all paths. Default vhost in istio-envoy doesn't reject unknown hosts. Enables cache poisoning if CDN sits in front. | Confirmed |
| M-03 | **COS versioning & replication metadata** | `/docs/` and `/docs/admin/` return `x-cos-version-id` and `x-cos-replication-status: Replica`. Reveals bucket has versioning enabled and cross-region replication is active. | Confirmed |
| M-04 | **Swagger/API docs behind auth** | `/api-docs` returns 401 (not 404) on both prod and test. API documentation service exists — accessible with any authenticated session. | Confirmed |
| M-05 | **WebSocket endpoints** | `/api/ws` and `/cgi/ws` return 401. Real-time endpoints exist behind auth. | Confirmed |
| M-06 | **SSRF-capable endpoint (dormant)** | `lower_code_interface_call` on ibox_2084, 2279, 2913 accepts `{url, method, header, para}` — full HTTP proxy. All currently 500. When gateway recovers, this is direct SSRF. | Confirmed (code exists), blocked by gateway |
| M-07 | **Rate limit CRUD endpoints** | ibox_2136 has `auth/api/rate_limit/rule/{create,delete,query,update}`. If accessible, could disable rate limiting for other services. | Discovered, untested (500) |
| M-08 | **login.auth.sgp stale deployment** | Build `100047_oper/2507151708` (Jul 15, 2025). nginx/1.18.0 Ubuntu. `__env: "{{ENV}}"` template not rendered. Over 1 year without updates. | Confirmed |
| M-09 | **Expired TLS certificate** | `*.oa.com` cert expired Aug 17, 2026. GoDaddy-issued. Affects `app.ibox.oa.com`, `appgz.ibox.oa.com`. | Confirmed |
| M-10 | **`/_logout/?url=` parameter** | On login.auth.sgp, accepts URL param with server-side validation (403 for external, 404 for internal). Not an open redirect, but validation logic is visible. | Confirmed, not exploitable |

## Verification Commands

```bash
# M-01: game_id enum (currently 500)
curl -sk -X POST https://intl.anticheatexpert.com/ibox_2592/cgi/puv_record \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -H "Ibox-Request-Trace: bw==" -d "game_id=24011"

# M-02: Host header
curl -sk -H "Host: evil.com" https://intl.anticheatexpert.com/nonexistent

# M-04: API docs
curl -sk -o /dev/null -w "%{http_code}" https://intl.anticheatexpert.com/api-docs

# M-05: WebSocket
curl -sk -o /dev/null -w "%{http_code}" https://intl.anticheatexpert.com/api/ws

# M-09: Expired cert
curl -sv https://app.ibox.oa.com/ 2>&1 | grep "expire date"
```
