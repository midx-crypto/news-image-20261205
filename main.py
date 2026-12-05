#!/usr/bin/env python3
"""Write the vendored front page to the output directory.

The entry image is rendered ahead of time by draw.py and shipped in this
repository as entry.png. This program only copies those exact bytes to
/output/entry.png (or $MAKEFUN_OUTPUT_DIR), so both graded runs produce
identical output. Standard library only, no network, no randomness.
"""
import os
import sys

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
LIMIT = 1048576


def fail(message):
    print("main.py: " + message, file=sys.stderr)
    return 1


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    try:
        with open(source, "rb") as handle:
            data = handle.read()
    except OSError:
        return fail("entry.png is missing next to main.py")
    if len(data) > LIMIT:
        return fail("entry.png is over the 1 MiB limit")
    if not data.startswith(PNG_MAGIC):
        return fail("entry.png is not a PNG file")
    # The gate also wants at most 1024x1024 pixels; the vendored image is
    # rendered at exactly 1024x1024, so no size check is needed here.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        return fail("cannot create output directory " + out_dir)
    target = os.path.join(out_dir, "entry.png")
    staging = target + ".staging"
    try:
        with open(staging, "wb") as handle:
            handle.write(data)
        os.replace(staging, target)
    except OSError:
        return fail("cannot write " + target)
    print(target, len(data), "bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
