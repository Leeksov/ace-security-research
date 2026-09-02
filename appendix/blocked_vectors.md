# Blocked Attack Vectors

Vectors tested and confirmed non-exploitable. Documented to avoid re-testing.

## Web Application

| Vector | Result | Detail |
|--------|--------|--------|
| **SQL Injection** | Blocked | Tencent Cloud WAF blocks `OR`, `UNION`, encoded variants. Single quote → `"params invalid"` (backend filters at application level). WAF feedback UUID from `api.waf-intl.qq.com`. Same WAF on both prod and test. |
| **SSTI** | Not vulnerable | `{{ENV}}` on login.auth.sgp is a static server-rendered config block, not user-controllable. `{{7*7}}` in params/headers/path has no effect. |
| **Open Redirect** | Not found | QQ OAuth (`graph.qq.com`) strictly validates `redirect_uri`. Fragment injection, subdomain bypass, path traversal — all rejected. `/_logout/?url=` on login.auth.sgp validates server-side (403 for external). |
| **Source Maps** | Not deployed | All `.js.map` → 404. No `X-SourceMap` or `//# sourceMappingURL` in any bundle. Both marketing and console builds are stripped. |
| **Verb Tampering** | No effect | GET/PUT/PATCH/DELETE/OPTIONS → 401 consistently. TRACE → 405. `X-HTTP-Method-Override`, `X-Original-Method` — no effect. |
| **Header Injection** | No effect | `X-Forwarded-For: 127.0.0.1`, `X-Real-IP: 10.0.0.1`, `X-Originating-IP`, `X-Custom-IP-Authorization` — no auth bypass, no routing change. |
| **Host Header Bypass** | No backend routing | Non-matching Host → 200 empty response from default vhost. Request never reaches backend. |

## Infrastructure

| Vector | Result | Detail |
|--------|--------|--------|
| **nginx CVE** | WAF blocks | nginx/1.10.3 (Jan 2017) and nginx/1.18.0 — known CVEs exist but Tencent Cloud WAF blocks exploitation vectors. |
| **Path Traversal (CDN)** | Normalized | `../` normalized by CDN proxy layer. URL-encoded variants (`%2e%2e/`, `..%2f`) also blocked. No directory listing — bare paths return `retcode:-21006`. |
| **COS Bucket Listing** | Blocked | Qnginx proxy strips COS API params (`?list-type=2`, `?prefix=`, `?acl`, `?cors`, `?versioning`). Returns generic CDN 404. |
| **COS Bucket Enumeration** | Not found | 261 bucket name/appid/region combos tested — all 404 or timeout. Known bucket geo-restricted to mainland China. |
| **Debug Endpoints** | All 404 | `/debug/pprof` (was 403 on prod, 404 on test), `/metrics`, `/healthz`, `/actuator/*`, `/swagger.json` — all 404 on both environments. Exception: `/api-docs` → 401 (exists behind auth). |
| **Dotfiles** | WAF blocks | `.env`, `.git/*`, `.htaccess`, `.DS_Store` — all return 403 WAF block page. |

## Authentication

| Vector | Result | Detail |
|--------|--------|--------|
| **Cookie Manipulation** | Not exploitable | `ibox_auth_user_token` is cryptographically bound to `ibox_auth_user_id`. Changing user_id invalidates token. |
| **SDK Download** | Server-side check | Returns `-102` ("no active game service"). Checked against DB, not bypassable via headers or parameter tampering. |
| **Game Creation** | Manual review | Company verification (status=0) required. Game stays in "Reviewing" state — SDK download not unlocked. |
| **Istio Header Bypass** | No effect | CVE-2026-26308 style headers tested — no auth bypass. |

## External

| Vector | Result | Detail |
|--------|--------|--------|
| **Telemetry Readback** | Write-only | `h.trace.qq.com/kv` accepts data (200) but returns empty body. Cannot read telemetry data or enumerate projects. Fire-and-forget sink. |
| **knot.woa.com** | iOA VPN gate | Feature flag service returns iOA gate page (zero-trust VPN). Requires Tencent employee iOA/WeCom authentication. |
| **CCTV CMS** | NXDOMAIN | `cms.video.cloud.cctv.com` (in OAuth allowlist) doesn't resolve publicly. Cannot be used as XSS pivot. |
| **Internal Domains** | Unreachable | `*.woa.com` (nocode.ibox, ace, intl.ace) resolve to internal IPs but ports are closed from outside. |
| **`*.oa.com` Proxy** | Empty shell | `app.ibox.oa.com` / `appgz.ibox.oa.com` respond but return empty bodies — nginx proxy with no upstream routing. Expired TLS cert (Aug 2026). |
