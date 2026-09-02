# ACE-2024-10: CDN Anti-Cheat Files Accessible Without Authentication

**Severity:** HIGH
**Status:** Confirmed
**Date:** 2026-09-01

## Vulnerability

All CDN-delivered anti-cheat rule files, VM images, configs, and scripts are downloadable without any authentication, token, or rate limiting.

## URL Pattern

```
https://dl.listdl.com/iedsafe/Client/{platform}/{channel}/{hash_A}/{filename}
```

Where:
- `platform`: `ios`, `android`, `win`
- `channel`: SDK version ID (e.g., 2139 = PUBG Global)
- `hash_A`: CRC32-based hash from `config2.xml` manifest
- `filename`: rule file name

## Scale

| Platform | Channels | Unique Files | Notes |
|----------|----------|-------------|-------|
| iOS | 36 | ~200 | mrpcs, ob_x.zip, comm.dat |
| Android | 36+ | ~250 | All iOS types + ob_cdn1.zip, gs1.cdc scripts |
| Windows | 7 | ~30 | ob_x_ver_86.zip, ob_cs2_86.zip, comm.zip |
| **Total** | | **~456 unique** | |

## File Types

| Filename | Type | Description |
|----------|------|-------------|
| `mrpcs_i.data` | OBJVM rules | Initial rule set (XOR 0x46) |
| `mrpcs.data` / `mrpcsZ_cp.data` | OBJVM rules | Full/cross-platform rules |
| `mrpcsZ_dp.data` | OBJVM rules | **New type** (unknown suffix) |
| `mrpcs-cs-*-ios.data` | OBJVM rules | Channel-specific rules |
| `ob_x.zip` | OBJVM images | Detection VM bytecode (a64.dat) |
| `ob_cs2.zip` | OBJVM images | CS2-specific detection module |
| `ob_cdn1.zip` | OBJVM images | Android-only (a32.dat + a64.dat) |
| `ob_x_ver_86.zip` | OBJVM images | **Windows x86** detection module |
| `comm.dat` / `comm.zip` | Config | Feature flags (TLV format) |
| `tssmua.zip` | Module | Security module update |
| `pubgm_script_id_28.gs1.cdc` | **Python bytecode** | Process scanner script (new format) |

## Reproduction

```bash
# Get manifest for PUBG Global iOS
curl -sk "https://dl.listdl.com/iedsafe/Client/ios/2139/config2.xml"

# Download a specific rule file (hash from manifest)
curl -sk "https://dl.listdl.com/iedsafe/Client/ios/2139/{hash_A}/mrpcs_i.data" -o mrpcs_i.data

# Windows detection module
curl -sk "https://dl.listdl.com/iedsafe/Client/win/2139/{hash_A}/ob_x_ver_86.zip" -o ob_x_win.zip
```

## 36 Known iOS Channels

PUBG Global (2139), PUBG CN (2131), PUBG VN (2202), PUBG KR/JP (6139), PUBG TW (2244), CODM Global (2257), CODM CN (2152), CODM Garena (2292), CODM KR (2297), CODM VN (2352), Arena Breakout (2487), Honor of Kings CN (2577), HoK Global (2915), Arena of Valor Global (2919), AoV VN (2920), Delta Force Global (10039), and 20 others.

## Impact

- Anti-cheat detection rules can be analyzed offline to find bypass methods
- VM bytecode can be decompiled to understand detection logic
- Config files reveal feature flags and scan schedules
- Process scanner scripts reveal exactly what is being detected
- No rate limiting enables bulk downloading of all rules across all games
- Rule updates can be monitored in real-time

## Remediation

- Implement per-device token authentication for CDN file downloads
- Add rate limiting to prevent bulk enumeration
- Consider encrypting rule files with per-device keys
