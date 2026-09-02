# OAuth Flow Analysis

## QQ OAuth

| Field | Value |
|-------|-------|
| AppId | `101531192` |
| Callback | `https://mtp.qq.com/ibox_1914/cgi/qqcallback` |
| Status | **Decommissioned** (ibox_1914 → 404) |

QQ OAuth (`graph.qq.com`) strictly validates `redirect_uri`. Fragment injection, subdomain bypass, path traversal all rejected.

## Gongfeng (工蜂) OAuth — VULNERABLE

| Field | Value |
|-------|-------|
| Prod client_id | `d15f1aada3db4be2be622afed0019a29` |
| Test client_id | `3c457707400c4e6c98f019536c9ad2d7` |
| OAuth server | `git.woa.com` (internal) |
| Token type | `oauthAccess` |
| Auth headers | `X-Username`, `OAUTH-TOKEN` |

### Callbacks

**Production** (`assets.code.tencent.com/common/oauth/callback.html`):
- Validates `state` against `allowed-origin.json`
- Posts code only to validated origin

**Development** (`assets.code.tencent.com/common/oauth/callback-dev.html`):
- `window.opener.postMessage({code}, '*')` — **NO VALIDATION**
- Public CDN, `Access-Control-Allow-Origin: *`, no CSP

### Allowed Origins (leaked)

```json
[
  "https://lego2bbeta.woa.com",
  "https://lego2b.woa.com",
  "https://devops.woa.com",
  "https://zhiyan.woa.com",
  "https://expt.woa.com",
  "https://hlego.woa.com",
  "https://codecraft.weixin.woa.com",
  "https://lite-playground.weixin.woa.com",
  "https://gongfeng-copilot-monaco.pages.woa.com",
  "http://cms.video.cloud.cctv.com"
]
```

## WeCom OAuth

| Field | Value |
|-------|-------|
| Callback | `ibox_1914/cgi/weworkcallback` |
| Status | **Decommissioned** (404) |

## Login Flow

- Tencent Turing CAPTCHA (`TJNCaptcha-global.js`)
- Login center: `login.auth.sgp.anticheatexpert.com`
- Internal: `login.auth.ace.woa.com` (HTTP!)
- Auth options: WeChat, QQ, OA

## Cookie Structure

| Cookie | Purpose | Expiry |
|--------|---------|--------|
| ibox_auth_user_token | Session token (~500 hex chars) | 7 days |
| ibox_auth_user_id | Email | 7 days |
| ibox_auth_user_name | Email | 7 days |
| ibox_auth_source | `AccountLogin` | 7 days |
| D_CK | Numeric session | Session |
| af8e8a5b95037d16 | URL-encoded blob | Session |
| TDC_itoken | `{uid}:{timestamp}` | 1 year |
| ace_lang | `en` | 1 year |
