# JavaScript Bundle Analysis

## Two Frontends on One Domain

| Property | Marketing Site | Console |
|----------|---------------|---------|
| Framework | Nuxt SSR | Vue 2 SPA (ibox framework) |
| Build path | `cloud_100260_oper/2608211122` | `cloud_100135_oper/2609011453` |
| Test build | `cloud_100260_test/2608201250` | — |
| Server | istio-envoy | istio-envoy |
| Entry | `/` | `/console/` |
| Chunks | 44 webpack chunks | ibox.root.js + lazy modules |

Console updated **Sep 1, 2026** (build `2609011453`, was `2608201042`).

## Marketing Site JS

44 webpack chunks total. Key findings:
- `downloadFile` function: `<a href="${url}" download>.click()` — SDK files fetched via auth-gated `/cgi` API, then downloaded as direct URL
- `puv_record` in chunk: page-view tracking, sends `game_id` to `/ibox_2592/cgi/puv_record`
- Aegis monitoring: `id: "QVeqJFJ5gPX97gK186"`, reports to `rumt-sg.com`

## Console JS (ibox framework)

150+ Vue router routes extracted. Categories:
- Game management (create, configure, delete)
- SDK download and version management
- Rule authoring and deployment
- User/device query and ban management
- Real-time monitoring dashboards
- Compliance testing
- Admin and permission management

## ibox.root.js Chunk Map

Lazy-loaded modules for each ibox service. Module IDs correspond to ibox_* numbers:
- 2009: UGC access
- 2094: PC game security
- 2136: Permission system
- 2262: Replay platform
- 2555: Data center
- 2913: Feature operations

## SDK Version History (from /cgi/sdk_info page_type=1,2)

| Version | Date | Changes |
|---------|------|---------|
| 8.1.31 | 2026-08-06 | Enhanced server-side SDK detection |
| 8.1.18 | 2026-07-29 | Enhanced emulator detection |
| 8.0.36 | 2026-06-29 | Enhanced cheat detection |
| 8.0.35 | 2026-06-10 | Enhanced cheat detection (2 builds, different MD5) |
| 8.0.32 | 2026-06-09 | Enhanced Android App Container Detection |
| 8.0.21 | 2026-05-20 | Enhanced Server-side SDK Detection |
| 8.0.20 | 2026-04-15 | Enhanced cheat detection |
| 7.8.11 | (earlier) | Baseline |

## Internal References in JS

| Reference | Source |
|-----------|--------|
| `logx.woa.com` | Tencent internal logging |
| `nocode.ibox.woa.com` | Internal nocode platform |
| `app.ibox.oa.com` | Internal ibox proxy (Nanjing) |
| `appgz.ibox.oa.com` | Internal ibox proxy (Guangzhou) |
| `login.auth.ace.woa.com` | Internal auth service (HTTP!) |
| `assets.aicode.tencent.com` | CodeBuddy AI Copilot CDN |
| `assets.code.tencent.com` | Gongfeng code platform CDN |
