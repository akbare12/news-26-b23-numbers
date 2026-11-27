#!/usr/bin/env python3
"""Copy the pre-rendered entry image to the grader output directory.

This program uses only the Python standard library (os, shutil, hashlib,
sys). It deliberately imports nothing else: the grader runs with the
standard library only, so an import of PIL or numpy would fail the run.
The image itself is rendered at build time by gen.py (Pillow) and is
committed to this repository as entry.png next to this file.
"""
import hashlib
import os
import shutil
import sys


def sha256_of(path):
    """Return the hex SHA-256 digest of the file at path."""
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        while True:
            chunk = handle.read(65536)
            if not chunk:
                break
            digest.update(chunk)
    return digest.hexdigest()


def main():
    """Copy entry.png from this repository into MAKEFUN_OUTPUT_DIR.

    The destination directory is created when it does not exist yet,
    because the grader may hand us a fresh, empty output directory.
    """
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    destination = os.path.join(out_dir, "entry.png")
    if not os.path.isfile(source):
        print("entry.png not found next to main.py", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(source, destination)
    src_size = os.path.getsize(source)
    dst_size = os.path.getsize(destination)
    if src_size != dst_size:
        print("size mismatch after copy", file=sys.stderr)
        return 1
    if sha256_of(source) != sha256_of(destination):
        print("sha256 mismatch after copy", file=sys.stderr)
        return 1
    if dst_size > 1048576:
        print("entry.png exceeds 1 MiB", file=sys.stderr)
        return 1
    print("copied entry.png (%d bytes) to %s" % (dst_size, destination))
    print("sha256=%s" % sha256_of(destination))
    print("entry is within the 1 MiB limit")
    return 0


if __name__ == "__main__":
    sys.exit(main())
