# ACE-2024-08: OAuth Configuration & Internal Domain Exposure

**Severity:** HIGH
**Status:** Confirmed
**Date:** 2026-09-01 / 2026-09-02

## Leaked OAuth Configuration (from JS bundles)

| Parameter | Value | Source |
|-----------|-------|--------|
| QQ OAuth appId | `101531192` | Console JS |
| QQ callback | `https://mtp.qq.com/ibox_1914/cgi/qqcallback` | Console JS |
| Gongfeng client_id (prod) | `d15f1aada3db4be2be622afed0019a29` | ibox_2262 JS |
| Gongfeng client_id (test) | `3c457707400c4e6c98f019536c9ad2d7` | ibox_2262 JS |
| WeCom redirect | `intl.anticheatexpert.com/ibox_1914/cgi/weworkcallback` | Console JS |
| Login center origin | `http://login.auth.ace.woa.com` (HTTP!) | login.auth.sgp JS |

## Leaked Internal Domains (allowed-origin.json)

```
lego2bbeta.woa.com       — internal low-code platform (beta)
lego2b.woa.com           — internal low-code platform
devops.woa.com           — Tencent DevOps
zhiyan.woa.com           — monitoring platform
expt.woa.com             — experiment platform
hlego.woa.com            — lego variant
codecraft.weixin.woa.com — WeChat dev tools
lite-playground.weixin.woa.com — WeChat playground
gongfeng-copilot-monaco.pages.woa.com — Copilot pages
cms.video.cloud.cctv.com — CCTV CMS (HTTP, not HTTPS!)
```

## Reproduction

```bash
# OAuth allowed origins
curl -sk https://assets.code.tencent.com/common/oauth/allowed-origin.json

# QQ appId in console JS
curl -sk https://intl.anticheatexpert.com/cloud_100135_oper/2609011453/js/app.js 2>/dev/null | grep -o '101531192'
```

## Impact

- OAuth client_ids enable targeted OAuth phishing
- Internal domain inventory aids further reconnaissance
- `loginCenter.origin` over HTTP enables MITM on internal auth
- CCTV CMS in allowlist over HTTP — downgrade attack vector

## Remediation

- Move OAuth configuration to server-side
- Remove `allowed-origin.json` from public CDN
- Enforce HTTPS for all OAuth origins (especially `cms.video.cloud.cctv.com` and `login.auth.ace.woa.com`)
