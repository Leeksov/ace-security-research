# ACE-2024-06: Documentation Files Accessible Without Authentication

**Severity:** HIGH
**Status:** Confirmed
**Date:** 2026-09-02

## Vulnerable Paths

| Path | Type | Size | Status |
|------|------|------|--------|
| `/docs/ACE-files/ugc_access/ace_scene_register_guide.pdf` | PDF | 1.14 MB | 200 |
| `/docs/ACE-files/ugc_access/content_api_test.xlsx` | Excel | 12 KB | 200 |
| `/doc-center/{sha1_hash}` (7 pages) | Vue SSR HTML | ~17 KB each | 200 |

## Reproduction

```bash
# Download PDF without auth
curl -sk https://intl.anticheatexpert.com/docs/ACE-files/ugc_access/ace_scene_register_guide.pdf -o guide.pdf

# Download Excel without auth
curl -sk https://intl.anticheatexpert.com/docs/ACE-files/ugc_access/content_api_test.xlsx -o test.xlsx
```

## Impact

- Internal integration documentation exposed to unauthenticated users
- API test data in Excel file may contain endpoint specifications, test credentials, or internal URLs
- Doc-center pages (Vue SSR) may contain technical details about ACE integration not meant for public access
- Directory structure (`/docs/ACE-files/ugc_access/`) hints at other potential paths to enumerate

## Remediation

- Gate all `/docs/` and `/doc-center/` paths behind authentication
- Review all files in `/docs/ACE-files/` for sensitive content
