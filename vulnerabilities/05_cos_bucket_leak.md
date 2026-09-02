# ACE-2024-05: COS Bucket Name Disclosure in JS

**Severity:** HIGH
**Status:** Confirmed (bucket name found, geo-restricted)
**Date:** 2026-09-02

## Vulnerability

Tencent Cloud Object Storage (COS) bucket names leaked in frontend JavaScript bundles.

## Leaked Buckets

| Bucket | AppID | Source | Contents |
|--------|-------|--------|----------|
| `iegss-ugc-accessvr-1258344700` | 1258344700 | ibox_2009 JS | `system_download/ace_auth_demo.zip`, UGC HTTP integration package |
| `domain-config-1256704386` | 1256704386 | WAF block page | WAF configuration data |
| (unnamed)-`1786004140` | 1786004140 | SDK download path `/cos/demo/1786004140.75/` | SDK APK/ZIP files |

## Full Bucket URL

```
https://iegss-ugc-accessvr-1258344700.cos.ap-guangzhou.myqcloud.com/
```

## Access Status

- **Geo-restricted:** timeout from non-China IPs
- **From China/VPN:** accessible (bucket exists, listing likely blocked)
- Region: `ap-guangzhou` only (tested ap-singapore, ap-hongkong — no resolution)

## COS Metadata from CDN Proxy

`down.anticheatexpert.com` acts as a COS proxy and leaks storage headers:

```
x-cos-version-id: <version hash>
x-cos-storage-class: STANDARD
x-cos-replication-status: Replica
content-type: application/x-directory
```

This confirms: versioning enabled, cross-region replication active.

## Reproduction

```bash
# Verify bucket existence (from China IP or VPN)
curl -sk --max-time 10 https://iegss-ugc-accessvr-1258344700.cos.ap-guangzhou.myqcloud.com/

# COS metadata via CDN proxy
curl -sk -I https://down.anticheatexpert.com/static/iegssibox/
```

## Impact

- Bucket names enable targeted COS API attacks (ListObjects, GetBucketAcl) from within China
- AppIDs can be used to enumerate other buckets belonging to the same Tencent Cloud account
- Cross-region replication reveals multi-region infrastructure

## Remediation

- Remove hardcoded bucket URLs from frontend JS
- Use server-side presigned URLs instead of exposing bucket names
