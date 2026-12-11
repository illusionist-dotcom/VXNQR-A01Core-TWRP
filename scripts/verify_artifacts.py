#!/usr/bin/env python3
"""Check required files and recorded SHA-256 values in an artifact directory."""
import argparse
import hashlib
from pathlib import Path
import sys
import tarfile

REQUIRED = ("recovery.img", "recovery.tar", "SHA256SUMS.txt", "build.log")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("directory", type=Path)
    parser.add_argument("--allow-missing", action="store_true")
    args = parser.parse_args()
    absent = [name for name in REQUIRED if not (args.directory / name).is_file()]
    for name in absent:
        print(f"MISSING: {name}")
    sums = args.directory / "SHA256SUMS.txt"
    bad = []
    verified = set()
    if sums.is_file():
        for line in sums.read_text(encoding="utf-8").splitlines():
            digest, sep, name = line.partition("  ")
            target = args.directory / name
            if not sep or len(digest) != 64 or name in verified or not target.is_file():
                bad.append(name or line)
                continue
            actual = hashlib.sha256(target.read_bytes()).hexdigest()
            if actual != digest:
                bad.append(name)
            else:
                verified.add(name)
    for name in ("recovery.img", "recovery.tar"):
        if name not in verified:
            bad.append(f"missing checksum: {name}")
    for name in bad:
        print(f"CHECKSUM FAIL: {name}")
    archive_ok = False
    archive = args.directory / "recovery.tar"
    image = args.directory / "recovery.img"
    if archive.is_file() and image.is_file():
        try:
            with tarfile.open(archive, "r") as tar:
                members = tar.getmembers()
                archive_ok = len(members) == 1 and members[0].name == "recovery.img" and tar.extractfile(members[0]).read() == image.read_bytes()
        except (OSError, tarfile.TarError, AttributeError):
            archive_ok = False
        print("PASS: recovery.tar integrity" if archive_ok else "ARCHIVE FAIL: recovery.tar is invalid or does not contain the matching recovery.img")
    if absent or bad or (archive.is_file() and image.is_file() and not archive_ok):
        return 0 if args.allow_missing else 1
    print("PASS: required files exist and listed SHA-256 values match")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

