#!/usr/bin/env python3
"""Enumerate ACE CDN channels and download config manifests."""

import argparse
import http.client
import json
import ssl
import sys
import xml.etree.ElementTree as ET

CDN_HOST = "dl.listdl.com"
CTX = ssl._create_unverified_context()

KNOWN_CHANNELS = [
    (2131, "PUBG Mobile (Chinese)"),
    (2139, "PUBG Mobile (Global)"),
    (2152, "Call of Duty Mobile (Chinese)"),
    (2202, "PUBG Mobile (Vietnam)"),
    (2244, "PUBG Mobile (Taiwan)"),
    (2257, "Call of Duty Mobile (Global)"),
    (2292, "Call of Duty Mobile (Garena)"),
    (2297, "Call of Duty Mobile (Korea)"),
    (2352, "Call of Duty Mobile (Vietnam)"),
    (2487, "Arena Breakout (Global)"),
    (2577, "Honor of Kings (Chinese)"),
    (2915, "Delta Force Mobile"),
    (6139, "PUBG Mobile (Korea/Japan)"),
    (8888, "ACE Test"),
    (10039, "Delta Force (Garena)"),
    (20714, "Arena Breakout (newer)"),
    (29001, "Free Fire"),
]

def fetch(host, path):
    try:
        conn = http.client.HTTPSConnection(host, timeout=15, context=CTX)
        conn.request("GET", path)
        resp = conn.getresponse()
        body = resp.read()
        conn.close()
        return resp.status, body
    except Exception as e:
        return 0, str(e).encode()

def parse_config2(xml_bytes):
    games = []
    try:
        root = ET.fromstring(xml_bytes)
        for game in root.findall(".//game"):
            entry = {"attributes": dict(game.attrib), "files": []}
            for child in game:
                entry["files"].append({"tag": child.tag, "attributes": dict(child.attrib)})
            games.append(entry)
    except ET.ParseError:
        pass
    return games

def main():
    parser = argparse.ArgumentParser(description="ACE CDN channel enumerator")
    parser.add_argument("--platform", "-p", default="ios", choices=["ios", "android", "win"])
    parser.add_argument("--output", "-o", default="cdn_enum.json")
    parser.add_argument("--channels", nargs="+", type=int, help="Specific channel IDs")
    args = parser.parse_args()

    channels = args.channels or [c for c, _ in KNOWN_CHANNELS]
    channel_names = {c: n for c, n in KNOWN_CHANNELS}
    results = []

    print(f"[*] Enumerating {len(channels)} channels on platform={args.platform}")

    for ch in channels:
        path = f"/iedsafe/Client/{args.platform}/{ch}/config2.xml"
        status, body = fetch(CDN_HOST, path)
        name = channel_names.get(ch, "Unknown")

        if status == 200:
            games = parse_config2(body)
            file_count = sum(len(g["files"]) for g in games)
            print(f"[+] ch={ch} ({name}): {len(games)} games, {file_count} files")
            results.append({
                "channel": ch,
                "game": name,
                "platform": args.platform,
                "status": status,
                "game_count": len(games),
                "file_count": file_count,
                "games": games,
            })
        else:
            print(f"[-] ch={ch} ({name}): HTTP {status}")

    with open(args.output, "w") as f:
        json.dump(results, f, indent=2)

    total_files = sum(r["file_count"] for r in results)
    print(f"\n[*] Done. {len(results)} live channels, {total_files} total files. Saved to {args.output}")

if __name__ == "__main__":
    main()
