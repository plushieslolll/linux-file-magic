#!/usr/bin/env python3
"""Identify common Linux compressed files by header without unpacking them"""
import sys
from pathlib import Path
signatures = {b'\x1f\x8b':'gzip',b'BZh':'bzip2',b'\xfd7zXZ\0':'xz',
              b'PK\x03\x04':'zip', b'PK\x05\x06':'zip',b'\x28\xb5\x2f\xfd':'zstd',b'\x7fELF':'ELF'}
for name in sys.argv[1:]:
    with Path(name).open('rb') as stream:
        header = stream.read(8)
    print(name,next((kind for sig,kind in signatures.items() if header.startswith(sig)),'unknown'))
