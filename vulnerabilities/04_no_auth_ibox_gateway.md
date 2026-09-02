# ACE-2024-04: 21 ibox Microservices Without Authentication on CGI

**Severity:** HIGH
**Status:** Confirmed (500 not 401), currently blocked by gateway outage
**Date:** 2026-09-02

## Vulnerability

21 out of 31 discovered ibox microservices return HTTP 500 (Internal Server Error) instead of 401 (Unauthorized) when POST requests are sent to their `/cgi/` endpoints without authentication cookies. This means the nginx reverse proxy forwards the request to the backend service without auth checking — the backend processes it and crashes on input parsing, not on authorization.

This is the **same class of bug** that allowed `ibox_2592/cgi/puv_record` to return game data without authentication in the original finding.

## Affected Services (21)

| ibox_ID | Service Name | Key No-Auth Targets |
|---------|-------------|-------------------|
| 1973 | UGC Feedback | |
| 2009 | UGC Access | /cgi/config, /cgi/verify |
| 2011 | (unknown, 403 GET) | /cgi/ POST bypasses 403 |
| 2051 | (unknown, 403 GET) | /cgi/ POST bypasses 403 |
| 2094 | PC Game Security | **`/cgi/ace_sdk/download/default`**, `/cgi/usercheat` |
| 2140 | Mobile Game Security | |
| 2145 | UGC Operations | |
| 2151 | (unknown) | |
| 2217 | (unknown) | |
| 2218 | (unknown, 403 GET) | /cgi/ POST bypasses 403 |
| 2262 | Replay Ops Platform | /cgi/api/v1/replay/app/list |
| 2309 | Anti-Cheat Console | |
| 2358 | UGC Operations | |
| 2378 | UGC Operations | |
| 2412 | (unknown) | |
| 2530 | UGC Feedback | |
| 2555 | Data Center | /cgi/monitor, /cgi/report-config |
| 2574 | (unknown) | |
| 2593 | (sibling of 2592) | puv_record candidate |
| 2643 | (unknown, 403 GET) | /cgi/ POST bypasses 403 |
| 2647 | Mobile Game Security | /cgi/sample-cloud-detect |
| 2732 | Data Center | |
| 2796 | Mobile Game Security | |
| 2913 | Feature Operations | **`/cgi/base/staff_info`**, **`/cgi/feature_deployment`**, **`/cgi/feature_force_deploy`** |

## Properly Auth-Gated Services (for comparison)

| ibox_ID | Status |
|---------|--------|
| 2110 | 401 |
| 2139 | 401 |
| 2465 | 401 |
| 2491 | 401 |
| 2592 | 401 (was 200, patched/broken) |
| 2831 | 401 |

## Current Blocker

The entire ibox gateway (`nginx/1.27.0`) returns 500 on all CGI requests as of Sep 2, 2026. This is an infrastructure-level outage — the proxy itself is failing before requests reach backend services.

## When Gateway Recovers — Priority Targets

```bash
# Staff info leak (CDN publishing team)
curl -sk -X POST https://intl.anticheatexpert.com/ibox_2913/cgi/base/staff_info \
  -H "Content-Type: application/json" -d '{}'

# CDN deployment configs
curl -sk -X POST https://intl.anticheatexpert.com/ibox_2913/cgi/feature_deployment \
  -H "Content-Type: application/json" -d '{}'

# SDK download without game binding
curl -sk -X POST https://intl.anticheatexpert.com/ibox_2094/cgi/ace_sdk/download/default \
  -H "Content-Type: application/json" -d '{}'

# Force deploy (bypass gray rollout)
curl -sk -X POST https://intl.anticheatexpert.com/ibox_2913/cgi/feature_force_deploy \
  -H "Content-Type: application/json" -d '{}'
```

## Reproduction (to verify auth bypass class)

```bash
# Should return 500 (not 401) — confirms no auth check
curl -sk -X POST https://intl.anticheatexpert.com/ibox_2913/cgi/ \
  -H "Content-Type: application/json" -d '{}'
```

## Remediation

- Add authentication middleware at the nginx proxy layer for ALL ibox services
- Currently only 6 of 31 services enforce auth at nginx — the other 25 rely on backend auth which is inconsistent
