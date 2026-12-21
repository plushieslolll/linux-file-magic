#!/usr/bin/env python3
"""Identify common Linux compressed files by header without unpacking them"""
import json
import argparse
import sys
from pathlib import Path
signatures = {b'\x1f\x8b':'gzip',b'BZh':'bzip2',b'\xfd7zXZ\0':'xz',
              b'PK\x03\x04':'zip', b'PK\x05\x06':'zip',b'\x28\xb5\x2f\xfd':'zstd',b'\x7fELF':'ELF'}
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('files', nargs='+')
failed = False
parser.add_argument('--jsonl', action='store_true', help='Write one JSON object per result')
args = parser.parse_args()
for name in args.files:
    try:
        with Path(name).open('rb') as stream:
            header = stream.read(8)
    except OSError as error:
        print(error, file=sys.stderr)
        failed = True
        continue
    kind = next((kind for sig,kind in signatures.items() if header.startswith(sig)),'unknown')
    if args.jsonl:
        print(json.dumps({
            'path': name,
            'format': kind,
        }, allow_nan=False))
    else:
        print(name, kind)
sys.exit(int(failed))
