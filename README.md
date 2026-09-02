# ACE Security Research

Security assessment of `intl.anticheatexpert.com` — Tencent ACE (Anti-Cheat Expert) web console.

> This research was conducted under authorized responsible disclosure. See `security.txt` and `security-policy.html` on the target domain.

## Summary

| Severity | Count | Key Findings |
|----------|-------|-------------|
| **Critical** | 3 | IDOR secret keys (93 games), IDOR admin data (450 games), OAuth code theft |
| **High** | 7 | 21 no-auth services, COS bucket leak, docs exposure, test env, CDN no-auth |
| **Medium** | 9 | Game ID enum, SSRF endpoint, rate limit CRUD, missing headers, stale services |

## Structure

```
HANDOFF.md              <- START HERE for continuing research in a new LLM session
FINDINGS.md             <- All vulnerabilities with reproduction steps
infrastructure/         <- Attack surface maps, service tables, CDN architecture
vulnerabilities/        <- Per-vulnerability detail files
scripts/                <- Scanning and monitoring tools
data/                   <- Machine-readable findings (services, channels, game IDs)
appendix/               <- JS analysis, blocked vectors, timeline
```

## Quick Start

```bash
# Monitor ibox gateway for recovery (main blocker)
python3 -u scripts/ace_gateway_monitor.py

# Enumerate CDN channels
python3 scripts/ace_cdn_enum.py --platform ios -o cdn_ios.json

# Brute-force game IDs (no auth needed)
python3 scripts/ace_gameid_brute.py live_ids.json

# IDOR scan (needs cookies)
ACE_COOKIES="ibox_auth_user_token=...; ibox_auth_user_id=..." \
  python3 scripts/ace_idor_scan.py -o results.json
```

## Continuing Research

Paste the contents of `HANDOFF.md` into a new Claude/GPT session. It contains the complete attack surface, all findings, blocked vectors, and prioritized next steps.

## Current Blocker

The ibox microservice gateway (nginx/1.27.0) is returning 500 on all CGI endpoints. 21 services without auth enforcement cannot be tested until it recovers. Run the gateway monitor to be notified when it comes back.

## Timeline

- **Sep 1, 2026** — Initial reconnaissance, IDOR discovery, game ID brute-force, CDN enumeration
- **Sep 2, 2026** — ibox service mapping (31 found), test env discovery, OAuth callback analysis, CodeBuddy exposure, gateway down
