#!/usr/bin/env python3
"""Monitor ibox gateway recovery. Polls key endpoints every 60s, alerts on status change."""

import http.client
import json
import ssl
import sys
import time
from datetime import datetime

TARGETS = [
    ("/ibox_2592/cgi/", "puv_record gateway"),
    ("/ibox_2913/cgi/", "CDN publish gateway"),
    ("/ibox_2094/cgi/", "PC security gateway"),
    ("/ibox_2136/cgi/", "permission system"),
]

HOST = "intl.anticheatexpert.com"
CTX = ssl._create_unverified_context()

last_status = {}

def check(path):
    try:
        conn = http.client.HTTPSConnection(HOST, timeout=10, context=CTX)
        conn.request("POST", path, body="{}", headers={
            "Content-Type": "application/json",
        })
        resp = conn.getresponse()
        body = resp.read(512).decode("utf-8", errors="replace")
        conn.close()
        return resp.status, body[:200]
    except Exception as e:
        return 0, str(e)

def main():
    print(f"[*] ACE ibox gateway monitor started at {datetime.now().isoformat()}")
    print(f"[*] Watching {len(TARGETS)} endpoints on {HOST}")
    print(f"[*] Polling every 60s. Ctrl+C to stop.\n")

    while True:
        ts = datetime.now().strftime("%H:%M:%S")
        changes = []
        for path, label in TARGETS:
            code, body = check(path)
            prev = last_status.get(path)
            if prev is not None and prev != code:
                changes.append((label, prev, code, body))
            last_status[path] = code

        if changes:
            print(f"\n{'='*60}")
            print(f"[!!!] STATUS CHANGE at {datetime.now().isoformat()}")
            for label, old, new, body in changes:
                print(f"  {label}: {old} -> {new}")
                if new != 500 and new != 0:
                    print(f"  Body: {body}")
            print(f"{'='*60}\n")
        else:
            statuses = " | ".join(f"{l}={last_status[p]}" for p, l in TARGETS)
            print(f"[.] {ts} {statuses}")

        time.sleep(60)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n[*] Stopped.")
