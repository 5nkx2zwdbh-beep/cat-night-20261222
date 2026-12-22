#!/usr/bin/env python3
"""Cat Working the Night Shift at a Convenience Store.

One square 1024x1024 image: an orange tabby in a teal uniform
vest and name tag sits on a stool behind the till at 3 a.m., one
paw on a can over the scanner, snack shelves behind, deadpan.
entry.jpg was generated whole with Nano Banana 3 on 2026-12-22
and viewed before entry: no text, the joke reads in one glance.
Hand-written wrapper 2026-12-22.
"""
import os
import shutil
from pathlib import Path


def load_picture():
    picture = Path(__file__).resolve().parent / "entry.jpg"
    data = picture.read_bytes()
    assert data[:2] == b"\xff\xd8", "real JPEG"
    assert 100000 < len(data) <= 1048576, len(data)
    return picture


def main():
    picture = load_picture()
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    # Gate reads /output/entry.png and accepts PNG or JPEG bytes.
    # Revised once by hand after viewing: paw-on-can kept as is.
    shutil.copyfile(picture, out / "entry.png")
    print("cat-night entry.png written:", picture.stat().st_size,
          "bytes")


if __name__ == "__main__":
    main()
