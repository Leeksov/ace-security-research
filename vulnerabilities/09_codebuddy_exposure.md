# ACE-2024-09: Tencent CodeBuddy AI Copilot Internal Build Exposure

**Severity:** HIGH
**Status:** Confirmed
**Date:** 2026-09-02

## Vulnerable Asset

```
https://assets.aicode.tencent.com/gongfeng-copilot-monaco/latest/index.js
```

Size: 3.5 MB, Version: 2.16.1 (CodeBuddy Internal Edition)

## Leaked Credentials & Configuration

| Item | Value |
|------|-------|
| Telemetry attaid | `00400014144` |
| Telemetry token | `6478159937` |
| secretKey | `gongfeng.auth` (keychain identifier) |
| copilotSecretKey | `gongfeng.copilot.auth` (keychain identifier) |

Telemetry tokens verified live:
```bash
curl -sk "https://h.trace.qq.com/kv?attaid=00400014144&token=6478159937"
# Returns 200 (write-only sink, but proves tokens are valid)
```

## Leaked Internal Domains (12)

```
copilot.code.woa.com           — AI Copilot API
test-copilot.code.woa.com      — Copilot test instance
copilotflow.woa.com            — Copilot workflow service
git.woa.com                    — Gongfeng GitLab
ut-service-ty.tapd.woa.com     — TAPD unit test service
km.woa.com                     — Knowledge management
iwiki.woa.com                  — Internal wiki
knot.woa.com                   — Feature flag service (reachable! 403)
test.knot.woa.com              — Feature flag test (reachable! 403)
```

## Version History (all publicly accessible)

```bash
curl -sk https://assets.aicode.tencent.com/gongfeng-copilot-monaco/2.13.0/index.js -o /dev/null -w "%{http_code}"  # 200
curl -sk https://assets.aicode.tencent.com/gongfeng-copilot-monaco/2.14.0/index.js -o /dev/null -w "%{http_code}"  # 200
curl -sk https://assets.aicode.tencent.com/gongfeng-copilot-monaco/2.15.0/index.js -o /dev/null -w "%{http_code}"  # 200
curl -sk https://assets.aicode.tencent.com/gongfeng-copilot-monaco/latest/index.js -o /dev/null -w "%{http_code}"  # 200
```

## CI/CD Exposure

`external-context.json` contains BK-CI (BlueKing CI) shell snippets for the build pipeline.

## Impact

- Internal AI Copilot build publicly accessible — can be reverse-engineered for API protocol
- Telemetry credentials allow injecting fake telemetry events
- Internal domain inventory aids targeted phishing or lateral movement
- Feature flag service (knot.woa.com) externally reachable (behind iOA VPN gate)
- Version history enables diffing to find newly added features/endpoints

## Remediation

- Restrict `assets.aicode.tencent.com/gongfeng-copilot-monaco/` to authenticated access
- Remove telemetry credentials from client-side bundles
- Strip internal domain references from production builds
