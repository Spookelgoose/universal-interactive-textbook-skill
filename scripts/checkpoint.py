#!/usr/bin/env python3
"""
checkpoint.py — Folder-Only Session Checkpoint & Recovery Ledger CLI.
Keeps project state recoverable across interrupted sessions or AI handovers
without depending on chat history.

Usage:
    python -X utf8 scripts/checkpoint.py begin "Build Module 1"
    python -X utf8 scripts/checkpoint.py note "Verified keys & 320/820/1360px"
    python -X utf8 scripts/checkpoint.py status
"""
from __future__ import annotations
import argparse, json, sys
from datetime import datetime, timezone
from pathlib import Path

LEDGER = Path('CHECKPOINT-LOG.jsonl')

def append_entry(kind: str, message: str):
    entry = {
        'ts_utc': datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
        'kind': kind,
        'message': message,
    }
    with LEDGER.open('a', encoding='utf8') as f:
        f.write(json.dumps(entry, ensure_ascii=False) + '\n')
    print(f"[{kind.upper()}] {entry['ts_utc']} - {message}")

def show_status():
    if not LEDGER.exists():
        print('No checkpoints recorded yet.')
        return
    lines = [json.loads(l) for l in LEDGER.read_text(encoding='utf8').splitlines() if l.strip()]
    print(f"Total entries: {len(lines)}")
    for e in lines[-5:]:
        print(f"  {e['ts_utc']} [{e['kind']}] {e['message']}")

def main():
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(errors='replace')
    ap = argparse.ArgumentParser(description='Folder-only checkpoint ledger.')
    sub = ap.add_subparsers(dest='cmd', required=True)
    for c in ('begin', 'note', 'done'):
        p = sub.add_parser(c)
        p.add_argument('message')
    sub.add_parser('status')
    args = ap.parse_args()
    if args.cmd == 'status':
        show_status()
    else:
        append_entry(args.cmd, args.message)

if __name__ == '__main__':
    main()
