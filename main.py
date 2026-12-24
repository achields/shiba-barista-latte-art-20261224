#!/usr/bin/env python3
"""The Perfect Pour: ship the Shiba barista entry image (final, 2026-12-24).

The picture ships beside this file as shiba-barista.jpg.
Before copying it to entry.png in the output directory the
program verifies, with only the standard library, that the
file is a whole JPEG (start and end markers present), at
most 1 MiB, and exactly 1024x1024 by parsing the frame
header. The copy is then verified by SHA-256.
"""
import hashlib
import os
import struct
import sys
from pathlib import Path

SOURCE = Path(__file__).with_name("shiba-barista.jpg")
MAX_BYTES = 1024 * 1024
WANT_SIZE = (1024, 1024)
FRAME_MARKERS = (0xC0, 0xC1, 0xC2)


def jpeg_dimensions(data: bytes) -> tuple[int, int]:
    """Walk JPEG segments until the start-of-frame header."""
    if data[:2] != b"\xff\xd8":
        raise SystemExit("not a JPEG: missing start marker")
    if data[-2:] != b"\xff\xd9":
        raise SystemExit("not a JPEG: missing end marker")
    pos = 2
    while pos + 4 <= len(data):
        if data[pos] != 0xFF:
            raise SystemExit(f"bad JPEG segment at offset {pos}")
        marker = data[pos + 1]
        length = struct.unpack(">H", data[pos + 2:pos + 4])[0]
        if marker in FRAME_MARKERS:
            height, width = struct.unpack(">HH", data[pos + 5:pos + 9])
            return width, height
        pos += 2 + length
    raise SystemExit("no JPEG frame header found")


def load_verified_image() -> bytes:
    data = SOURCE.read_bytes()
    if len(data) > MAX_BYTES:
        raise SystemExit(f"{len(data)} bytes over the 1 MiB cap")
    size = jpeg_dimensions(data)
    if size != WANT_SIZE:
        raise SystemExit(f"image is {size}, gate wants {WANT_SIZE}")
    return data


def main() -> int:
    data = load_verified_image()
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.png"
    target.write_bytes(data)
    digest = hashlib.sha256(data).hexdigest()
    if hashlib.sha256(target.read_bytes()).hexdigest() != digest:
        raise SystemExit("copy hash mismatch")
    print(f"{WANT_SIZE[0]}x{WANT_SIZE[1]}, {len(data)} bytes, sha256 {digest}")
    print(f"wrote {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
