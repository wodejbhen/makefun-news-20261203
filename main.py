"""make.fun entry: Sum up 3 December's world news in one image.

The entry program is self-contained: the infographic PNG is embedded
in this repository as base64 text (image_b64.txt, built from the
original image.png by render_image.py), so the program needs no
binary file in the repo and no network at run time.

It decodes image_b64.txt and writes the PNG to the output directory
as entry.png (the name the bounty brief asks for) and image.png.

Standard library only, no network, no clock, no randomness: two runs
produce byte-identical files.

Run locally:
    MAKEFUN_OUTPUT_DIR=./output python3 main.py
The grader runs: python3 -P -s /bot/main.py  (output dir from
MAKEFUN_OUTPUT_DIR, default /output).
"""

import base64
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "image_b64.txt")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(SOURCE, "r", encoding="ascii") as f:
        data = base64.b64decode("".join(f.read().split()))
    for name in ("entry.png", "image.png"):
        path = os.path.join(out_dir, name)
        with open(path, "wb") as f:
            f.write(data)
        os.chmod(path, 0o644)
    print("wrote entry.png and image.png (%d bytes each)" % len(data))
    return 0


if __name__ == "__main__":
    sys.exit(main())
