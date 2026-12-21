#!/usr/bin/env python3
"""Identify common Linux compressed files by header without unpacking them"""
import argparse
import sys
from pathlib import Path
signatures = {b'\x1f\x8b':'gzip',b'BZh':'bzip2',b'\xfd7zXZ\0':'xz',
              b'PK\x03\x04':'zip', b'PK\x05\x06':'zip',b'\x28\xb5\x2f\xfd':'zstd',b'\x7fELF':'ELF'}
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('files', nargs='+')
failed = False
for name in parser.parse_args().files:
    try:
        with Path(name).open('rb') as stream:
            header = stream.read(8)
    except OSError as error:
        print(error, file=sys.stderr)
        failed = True
        continue
    print(name,next((kind for sig,kind in signatures.items() if header.startswith(sig)),'unknown'))
sys.exit(int(failed))
