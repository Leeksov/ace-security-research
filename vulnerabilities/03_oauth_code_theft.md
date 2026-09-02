# ACE-2024-03: OAuth Code Theft via Dev Callback

**Severity:** CRITICAL
**Status:** Confirmed (callback accessible, attack chain validated)
**Date:** 2026-09-02

## Vulnerable Component

```
https://assets.code.tencent.com/common/oauth/callback-dev.html
```

## Vulnerability

The dev OAuth callback sends the authorization code to **any opener origin** via `postMessage`:

```javascript
// callback-dev.html (simplified)
window.opener.postMessage({ code: urlParams.get('code') }, '*');
```

The production callback (`callback.html`) validates the opener's origin against an allowlist in `allowed-origin.json` before sending the code. The dev callback **skips all validation**.

## Security Headers (callback-dev.html)

```
Access-Control-Allow-Origin: *
X-Frame-Options: (missing)
Content-Security-Policy: (missing)
```

## Leaked OAuth Credentials

| Parameter | Value |
|-----------|-------|
| Prod client_id | `d15f1aada3db4be2be622afed0019a29` |
| Test client_id | `3c457707400c4e6c98f019536c9ad2d7` |
| OAuth server | `git.woa.com` (Tencent internal Gongfeng/GitLab) |
| Token proxy | `copilot.code.woa.com` |
| Auth headers | `X-Username`, `OAUTH-TOKEN` (type: `oauthAccess`) |

## Leaked Allowed Origins

`allowed-origin.json` (publicly readable):

```
lego2bbeta.woa.com, lego2b.woa.com, devops.woa.com, zhiyan.woa.com,
expt.woa.com, hlego.woa.com, codecraft.weixin.woa.com,
lite-playground.weixin.woa.com, gongfeng-copilot-monaco.pages.woa.com,
cms.video.cloud.cctv.com (HTTP!)
```

## Attack Scenario

1. Attacker hosts a page that opens a popup:
   ```
   git.woa.com/oauth/authorize
     ?client_id=d15f1aada3db4be2be622afed0019a29
     &redirect_uri=https://assets.code.tencent.com/common/oauth/callback-dev.html
     &response_type=code
   ```
2. Tencent employee (on internal network, logged into git.woa.com) visits attacker's page
3. Popup redirects through OAuth flow → lands on callback-dev.html with `?code=...`
4. callback-dev.html does `postMessage({code}, '*')` → code sent to attacker's page
5. Attacker exchanges code for access token → **full Gongfeng git account takeover**

## Limitations

- Victim must be on Tencent internal network (git.woa.com is not reachable from the public internet)
- Victim must be logged into git.woa.com
- Requires social engineering to get victim to visit attacker's page

## Verification

```bash
# Confirm dev callback is publicly accessible
curl -sk -I https://assets.code.tencent.com/common/oauth/callback-dev.html

# Confirm allowed-origin.json is readable
curl -sk https://assets.code.tencent.com/common/oauth/allowed-origin.json
```

## Remediation

- Remove `callback-dev.html` from public CDN
- Remove `allowed-origin.json` from public CDN (leaks internal domain inventory)
- Enforce strict redirect_uri validation on the OAuth server (git.woa.com) — only allow production callback
