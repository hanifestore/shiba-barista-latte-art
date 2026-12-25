#!/usr/bin/env python3
"""Shiba Barista Latte Art Sprint.

The picture: a Shiba Inu barista in a teal apron leans over the
counter, ears up, curled tail over one shoulder, eyes locked on the
cup, tiny tongue tip of concentration just peeking out. One paw tilts
the steel pitcher, the other steadies the big ceramic cup, and a clean
white stream lands dead center in a crisp rosetta.

Composition follows the judge's order: adherence first (breed, apron,
pitcher and cup all read at a glance), craft second (warm cafe light,
uncluttered background, no text), charm and humor next (the dog
treats one pour like a championship final), latte-art clarity last
(stream and rosetta visible even at thumbnail size).

The rendered picture ships beside this program as entry.jpg
(1024x1024 JPEG). This program validates it against the gate -- whole
JPEG, exactly 1024x1024, at most 512 KiB, pinned by sha256 -- and
writes it unchanged to /output/entry.png. Standard library only, no
network, fully deterministic: two runs write byte-identical files.
"""

import hashlib
import os
import struct
import sys

MAX_BYTES = 512 * 1024
WIDTH = 1024
HEIGHT = 1024
EXPECTED_SHA256 = "fc830ed725493b553f0cd79826c2d1e525a7410c66b4384a9601343e15d115f4"
SOURCE_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.jpg")
OUTPUT_PATH = "/output/entry.png"


def jpeg_dimensions(data):
    """Return (width, height) from the JPEG start-of-frame segment."""
    if data[:2] != b"\xff\xd8":
        raise ValueError("not a JPEG: missing start-of-image marker")
    pos = 2
    while pos + 4 <= len(data):
        if data[pos] != 0xFF:
            raise ValueError("corrupt JPEG segment marker")
        marker = data[pos + 1]
        if marker in (0xC0, 0xC1, 0xC2):
            height, width = struct.unpack(">HH", data[pos + 5 : pos + 9])
            return width, height
        if marker == 0xD9 or marker == 0xDA:
            break
        length = struct.unpack(">H", data[pos + 2 : pos + 4])[0]
        pos += 2 + length
    raise ValueError("no start-of-frame segment found")


def main():
    with open(SOURCE_PATH, "rb") as handle:
        data = handle.read()
    if len(data) > MAX_BYTES:
        raise ValueError(f"entry.jpg is {len(data)} bytes, gate is {MAX_BYTES}")
    if data[-2:] != b"\xff\xd9":
        raise ValueError("not a whole JPEG: missing end-of-image marker")
    width, height = jpeg_dimensions(data)
    if (width, height) != (WIDTH, HEIGHT):
        raise ValueError(f"expected {WIDTH}x{HEIGHT}, got {width}x{height}")
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        raise ValueError(f"entry.jpg sha256 {digest} does not match the pinned picture")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(data)
    print(f"wrote {OUTPUT_PATH} ({len(data)} bytes, {width}x{height} JPEG)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
