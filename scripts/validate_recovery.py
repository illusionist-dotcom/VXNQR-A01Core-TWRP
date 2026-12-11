#!/usr/bin/env python3
"""Perform conservative structural checks on an Android boot-format image."""
import argparse
from pathlib import Path
import struct
import sys

MAGIC = b"ANDROID!"
MIN_HEADER = 1632  # Android boot image v0 header length
RECOVERY_PARTITION_BYTES = 33_554_432


def validate(path: Path) -> None:
    size = path.stat().st_size
    with path.open("rb") as image:
        header = image.read(MIN_HEADER)
    if len(header) < 44:
        raise ValueError("file is too short to contain an Android boot header")
    if header[:8] != MAGIC:
        raise ValueError("missing ANDROID! boot image magic")
    kernel_size, kernel_addr, ramdisk_size = struct.unpack_from("<III", header, 8)
    if not kernel_size or not ramdisk_size:
        raise ValueError("kernel or ramdisk size in header is zero")
    if size < MIN_HEADER or size > RECOVERY_PARTITION_BYTES:
        raise ValueError(f"image size {size} is outside [1632, {RECOVERY_PARTITION_BYTES}] bytes")
    print(f"PASS: {path} ({size} bytes), Android boot magic present")
    print(f"Header fields: kernel_size={kernel_size}, kernel_addr=0x{kernel_addr:x}, ramdisk_size={ramdisk_size}")
    print("Note: structural checks do not establish device or firmware compatibility.")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("image", type=Path)
    args = parser.parse_args()
    try:
        validate(args.image)
    except (OSError, ValueError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

