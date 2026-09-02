# Attack Surface Map

## Reachable Hosts

| Host | IP | Server | Role | Notes |
|------|----|--------|------|-------|
| intl.anticheatexpert.com | 101.32.104.181 | istio-envoy | Main production | 31 ibox microservices |
| test.intl.anticheatexpert.com | — | istio-envoy | Test environment | /cgi/doc no-auth |
| m.intl.anticheatexpert.com | — | nginx/1.10.3 | Mobile site | Jan 2017 nginx |
| login.auth.sgp.anticheatexpert.com | — | nginx/1.18.0 Ubuntu | Auth service | Stale build Jul 2025, `{{ENV}}` unrendered |
| down.anticheatexpert.com | — | Qnginx/1.3.2 | COS-backed CDN mirror | x-cos-version-id, cross-region replication |
| dl.listdl.com | — | custom | Primary CDN | No auth on all files |
| app.ibox.oa.com | 141.144.196.217 | nginx | Legacy proxy (Nanjing) | Expired cert *.oa.com (Aug 2026), empty 200 |
| appgz.ibox.oa.com | 141.144.196.217 | nginx | Legacy proxy (Guangzhou) | Same as above |
| knot.woa.com | — | iOA gate | Feature flags | Behind Tencent zero-trust VPN (403) |
| test.knot.woa.com | — | iOA gate | Feature flags (test) | Same |
| assets.code.tencent.com | — | CDN | OAuth callbacks + CodeBuddy | CORS: *, no CSP |
| assets.aicode.tencent.com | — | CDN/COS | CodeBuddy AI Copilot JS | 3.5MB bundle public |
| h.trace.qq.com | — | — | Telemetry sink | Write-only, accepts attaid+token |
| rumt-sg.com | — | — | Aegis RUM | 403 without SDK format |

## Internal Only (Unreachable)

| Host | IP | Notes |
|------|----|-------|
| nocode.ibox.woa.com | 175.27.22.2 | Internal nocode platform |
| ace.woa.com | 175.27.22.2 | Internal ACE instance |
| intl.ace.woa.com | 175.27.22.2 | Internal ACE intl |
| login.auth.ace.woa.com | — | Internal auth (HTTP, not HTTPS!) |
| copilot.code.woa.com | — | CodeBuddy backend |
| copilotflow.woa.com | — | CodeBuddy flow |
| git.woa.com | — | Internal GitLab (Gongfeng) |
| km.woa.com | — | Knowledge management |
| iwiki.woa.com | — | Internal wiki |
| test-copilot.code.woa.com | — | CodeBuddy test |
| ut-service-ty.tapd.woa.com | — | TAPD UT service |

## Sinkholed / Dead

| Host | Resolution | Notes |
|------|-----------|-------|
| console.anticheatexpert.com | 0.0.0.1 | Sinkholed |
| mail.anticheatexpert.com | 0.0.0.1 | Sinkholed |
| cms.video.cloud.cctv.com | NXDOMAIN | In OAuth allowlist but doesn't resolve |
| api.anticheatexpert.com | 43.137.23.242 | DNS resolves, all ports closed |
| test.anticheatexpert.com | CNAME → 157.148.33.67 | Unreachable |

## Server Stack

- **Frontend proxy:** istio-envoy (prod/test)
- **Microservice gateway:** nginx/1.27.0 (ibox routing)
- **WAF:** Tencent Cloud WAF (`api.waf-intl.qq.com` feedback)
- **Object storage:** Tencent COS (versioning + cross-region replication)
- **CDN:** Custom (dl.listdl.com), Qnginx (down.anticheatexpert.com)
- **Auth:** Tencent Turing CAPTCHA, ibox OAuth framework
- **Monitoring:** Aegis SDK (rumt-sg.com), Tencent RUM (h.trace.qq.com)
