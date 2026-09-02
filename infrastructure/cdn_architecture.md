# ACE CDN Architecture

All CDN files accessible **without authentication, tokens, or rate limiting**.

## Platforms

| Platform | Base Path | Channels | Notes |
|----------|-----------|----------|-------|
| iOS | `/iedsafe/Client/ios/{channel}/` | 36 | Primary target |
| Android | `/iedsafe/Client/android/{channel}/` | 36+ | 98 game hashes on ch2139 (vs 44 iOS) |
| Windows | `/iedsafe/Client/win/{channel}/` | 7 | ob_x_ver_86.zip, ob_cs2_86.zip (x86 OBJVM) |

## CDN Hosts

| Host | Server | Role |
|------|--------|------|
| dl.listdl.com | custom | Primary CDN |
| down.anticheatexpert.com | Qnginx/1.3.2 | COS-backed mirror, versioned bucket |

## Download Flow

```
GET config2.xml → per-game file list (hash_A, hash_B, filename, CRC)
↓
GET https://dl.listdl.com/iedsafe/Client/{platform}/{channel}/{hash_A}/{filename}
```

## Known Channels

| Channel | Game | iOS | Android | Win |
|---------|------|:---:|:-------:|:---:|
| 2139 | PUBG Mobile (Global) | + | + | + |
| 2131 | PUBG Mobile (Chinese) | + | + | + |
| 2202 | PUBG Mobile (Vietnam) | + | + | |
| 6139 | PUBG Mobile (Korea/Japan) | + | + | |
| 2244 | PUBG Mobile (Taiwan) | + | + | |
| 2257 | Call of Duty Mobile (Global) | + | + | + |
| 2152 | Call of Duty Mobile (Chinese) | + | + | + |
| 2292 | Call of Duty Mobile (Garena) | + | + | + |
| 2297 | Call of Duty Mobile (Korea) | + | + | |
| 2352 | Call of Duty Mobile (Vietnam) | + | + | |
| 2487 | Arena Breakout (Global) | + | + | |
| 2577 | Honor of Kings (Chinese) | + | + | + |
| 8888 | ACE Test ID | + | + | + |
| 2915 | Delta Force Mobile (Global) | + | + | |
| 20714 | Arena Breakout (variant) | + | + | |
| 10039 | Delta Force (Garena SEA) | + | + | |
| 29001 | Free Fire | + | + | |
| +19 more | Various titles | | | |

## File Types

| File | Format | Purpose |
|------|--------|---------|
| mrpcs_i.data | XOR-encoded TLV | Initial rule set (OBJVM AST) |
| mrpcs.data | XOR-encoded flat-stream | OBJVM rule stream |
| mrpcsZ_cp.data | XOR+ZIP | Cross-platform rules |
| **mrpcsZ_dp.data** | XOR+ZIP | **NEW** — unknown dp suffix |
| **mrpcs-add-com.data** | XOR (0x2C) | **NEW** — 184 bytes, test channel 8888 only |
| mrpcs_all.data | XOR-encoded | Aggregate rules |
| mrpcs_i_v.data | XOR-encoded | Versioned initial rules |
| mrpcs-{N}-ios.data | XOR-encoded | Per-channel iOS rules |
| mrpcs-cs-{N}-ios.data | XOR-encoded | Per-channel CS iOS rules |
| ob_x.zip | ZIP(a64.dat+sig) | OBJVM VM images (ARM64) |
| ob_cs2.zip | ZIP | OBJVM VM images (variant) |
| **ob_cdn1.zip** | ZIP(a32+a64+sig) | **Android only** — 32+64 bit OBJVM |
| **ob_x_ver_86.zip** | ZIP | **Windows** — x86 OBJVM (185KB) |
| **ob_cs2_86.zip** | ZIP | **Windows** — x86 OBJVM variant |
| comm.dat / comm.zip | TLV | Feature flags (33+ config keys) |
| tssmua.zip | ZIP | Unknown module |
| **pubgm_script_id_28.gs1.cdc** | Python bytecode | **NEW** — process scanner (Android only) |

## Windows CDN Detail

| Channel | Game | ob_x_ver_86 | ob_cs2_86 | comm.zip |
|---------|------|:-----------:|:---------:|:--------:|
| 2139 | PUBG Global | A+B | yes | A+B |
| 2131 | PUBG CN | — | — | A+B |
| 2257 | CODM Global | 70% rollout | — | — |
| 2152 | CODM CN | A+B | — | yes |
| 2292 | CODM Garena | 70% rollout | — | — |
| 2577 | HoK CN | A+B | yes | yes |
| 8888 | ACE Test | — | — | yes |

## Security Notes

- Path traversal blocked (CDN normalizes `../`)
- No directory listing (bare paths → `retcode:-21006`)
- No auth on any file
- COS versioning enabled on down.anticheatexpert.com
- Android config3.xml maps game APK versions to rule hashes
