# ACE-2024-07: Test Environment Publicly Accessible

**Severity:** HIGH
**Status:** Confirmed
**Date:** 2026-09-02

## Host

```
https://test.intl.anticheatexpert.com
```

Server: istio-envoy (same as prod)
Build: `cloud_100260_test/2608201250` (vs prod `cloud_100260_oper/2608211122`)

## Findings

### /cgi/doc processes without auth

```bash
curl -sk -X POST https://test.intl.anticheatexpert.com/cgi/doc \
  -H "Content-Type: application/json" \
  -d '{"page_type":1}'
# Returns: {"info":"para unlegal","ret":-1}  (400, NOT 401)
```

On production, the same endpoint returns **401** without auth. On test, the request reaches the backend handler (returns application-level error, not auth error).

### puv_record fixed on test first

`ibox_2592/cgi/puv_record` returns **401** on test (properly auth-gated), but was still open on prod (now 500). This suggests they patched test first, then prod broke.

### All ibox services down on test too

Every ibox_* CGI endpoint returns 500 on test — same infrastructure-level gateway outage.

## Additional Hosts Discovered

| Host | Server | Role |
|------|--------|------|
| `test.intl.anticheatexpert.com` | istio-envoy | Test environment |
| `login.auth.sgp.anticheatexpert.com` | nginx/1.18.0 Ubuntu | Auth login center (stale build Jul 2025) |
| `m.intl.anticheatexpert.com` | nginx/1.10.3 | Mobile site |

## Impact

- Test environments often have weaker WAF rules, debug features enabled, or stale security patches
- `/cgi/doc` auth bypass on test confirms inconsistent security controls between environments
- Test build identifier leaks deployment schedule

## Remediation

- Restrict test environment to internal network or VPN
- Ensure auth middleware is consistent between test and prod
