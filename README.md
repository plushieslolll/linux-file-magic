# linux-file-magic

Identify common Linux compressed files by header without unpacking them.

Pass one or more regular files. Checks leading bytes for gzip, bzip2, xz, zip, zstd or ELF. Headers alone do not verify contents.

## Try it

Requires Python 3.10+ with no third-party packages. Run from the downloaded repository.

```sh
python3 linux-file-magic.py linux-file-magic.py
```

```text
linux-file-magic.py unknown
```

## Test

Run `python3 test_cli.py` to check the command line examples.

## Input notes

Empty ZIP archives start with an end-of-central-directory record instead of a local file header. Both signatures are recognized.
