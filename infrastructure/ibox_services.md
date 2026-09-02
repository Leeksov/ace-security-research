# ibox Microservice Map

31+ microservices on intl.anticheatexpert.com. Range: ibox_1000–ibox_3311.

## Live Frontend (200)

| ibox | Title | Purpose | Key Routes | CGI Auth |
|------|-------|---------|------------|----------|
| 1973 | UGC反馈系统 | UGC Feedback | — | **No** (500) |
| 2009 | UGC接入系统 | UGC Access / Content Detection | /punish-standard, /config-manager, /blackbox-test | **No** (500) |
| 2094 | 端游安全 | **PC Game Security Console** | /sdk-download, /realtime-data, /usercheat-query, /sample-check, /cheat-monitor | **No** (500) |
| 2136 | 权限系统 | **Permission System** | — | **No** (500), `nocode/get_area` → 401 |
| 2140 | 手游安全 | Mobile Game Security | — | **No** (500) |
| 2145 | UGC运营系统 | UGC Operations | — | **No** (500) |
| 2151 | — | Unknown | — | **No** (500) |
| 2217 | — | Unknown | — | **No** (500) |
| 2262 | Replay运营平台 | **Replay Ops Platform** (Monaco+AI) | /webIDE, /cos-file-manage, /model-training, /module-develop | **No** (500) |
| 2309 | Anti-Cheat | Anti-Cheat Console | — | **No** (500) |
| 2358 | UGC运营系统 | UGC Operations | — | **No** (500) |
| 2378 | UGC运营系统 | UGC Operations | — | **No** (500) |
| 2412 | — | Unknown | — | **No** (500) |
| 2530 | UGC反馈系统 | UGC Feedback | — | **No** (500) |
| 2555 | 数据中心 | **Data Center** | /monitor, /penalty-statistics, /report-config, /simulator | **No** (500) |
| 2574 | — | Unknown | — | **No** (500) |
| 2647 | 手游安全 | Mobile Security | /sample-cloud-detect, /cheat-purchase, /device-mgr | **No** (500) |
| 2732 | 数据中心 | Data Center (clone) | Same as 2555 | **No** (500) |
| 2796 | 手游安全 | Mobile Game Security | — | **No** (500) |
| 2913 | 特征运营系统 | **CDN Feature Operations** | /cdn-pub, /idip-pub, /svrsdk-pub, /feature-pub-history | **No** (500) |

## Auth Required (401)

| ibox | Notes |
|------|-------|
| 2491 | Unknown |
| 2592 | puv_record (was no-auth, now fixed/down) |
| 2593 | Sibling of 2592 (frontend 404, CGI no auth → 500) |
| 2831 | Unknown |

## Forbidden (403 frontend)

| ibox | CGI Auth | Notes |
|------|----------|-------|
| 2011 | **No** (500) | Unknown |
| 2051 | **No** (500) | Unknown |
| 2110 | Yes (401) | Properly gated |
| 2139 | Yes (401) | Coincidence with PUBG channel ID |
| 2218 | **No** (500) | Unknown |
| 2465 | Yes (401) | Properly gated |
| 2643 | **No** (500) | Unknown |

## Special / Indirect

| ibox | Type | Notes |
|------|------|-------|
| 2357 | Replay CGI backend | Separate path `/replay/cgi/`, same broken gateway |
| 2556 | Shell Hardening | Referenced as `service_id` in file uploads |
| 2774 | Bad Gateway | Returns 502 |
| 3311 | Audit/Report | `reportUrl: "/ibox_3311/cgi/audit/report"` |

## Decommissioned (404)

| ibox | Was | Notes |
|------|-----|-------|
| 1914 | OAuth callback (QQ/WeCom) | Removed between sessions |
| 2084 | Lowcode proxy (SSRF) | Removed |
| 2279 | Lowcode proxy (SSRF) | Removed |

## Key Service Details

### ibox_2913 — CDN Feature Publishing
- Routes: `/cdn-pub`, `/idip-pub`, `/svrsdk-pub`, `/feature-pub-history`
- APIs: `feature_deployment`, `feature_force_deploy` (bypass rollout), `base/staff_info`
- Backend: `upload_dat.py` (Python), service ID 2931
- Publishes mrpcs/dat with gray-limit (% rollout), SMS/email to staff

### ibox_2094 — PC Game Security Console
- Routes: `/sdk-download`, `/realtime-data`, `/usercheat-query`, `/sample-check`, `/cheat-monitor`
- APIs: `ace_sdk/download/default`, `ace_sdk/download/update_sdk`, `getTVMConfigToolUrl`, `download_pack_tool`, `upload_std_file` (.zip/.exe, service_id 2556)
- Frontend: `cloud_2094_oper` (build 2608271105)

### ibox_2262 — Replay Operations Platform
- 66 REST API endpoints under `/api/v1/`
- Monaco editor + Tencent CodeBuddy AI Copilot (v2.16.1)
- Git integration: `push_code_to_git`, `sync_git_code`
- COS/CFS file management, WebIDE (工蜂 iframe)
- Model training/evaluation/deployment pipeline
- `/api/v1/gongfeng_ai/token` — AI auth token
- `/api/v1/plat_info/game_list` — full game list
- REST endpoints properly auth-gated (401)

### ibox_2136 — Permission System
- 15 CGI endpoints: `_set_cookie`, `auth_group`, `auth/api/rate_limit/rule/{create,delete,query,update}`, `get_ibox_app`, `service_info`, `nocode/get_area`
- `nocode/get_area` returns 401 (live backend)

## Gateway Status

The entire ibox nginx/1.27.0 gateway returns 500 as of 2026-09-02. Infrastructure-level outage (possibly triggered by scan traffic). All 21 no-auth services become testable when it recovers.
