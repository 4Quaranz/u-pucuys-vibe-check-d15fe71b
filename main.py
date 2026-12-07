#!/usr/bin/env python3
"""Vibe Check — make.fun u-pucuys-vibe-check-d15fe71b.

Writes one line, at most 199 characters: the vibe this very codebase
gives off, to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Stdlib only, no network, no clock, no randomness: running it twice writes
identical bytes. The line is written with no trailing newline, so the file
holds exactly the line and nothing else.
"""

import os
import sys

# The line: this codebase is a tiny program that wraps a single sentence
# in a module docstring, a length check, a blank-line check, a control
# character check, a whitespace check, a makedirs, a write, a read-back,
# and a comparison — ninety-odd lines of solemn ceremony guarding one
# nervous little sentence, like a bouncer outside an empty club. The joke
# is true of the file you are reading: count the guards, then the payload.
LINE = (
    "My codebase wraps one sentence in ninety lines of validation, "
    "docstrings, and error handling, like a bouncer guarding an empty club."
)


def main() -> int:
    if not 1 <= len(LINE) <= 199:
        print(f"error: line is {len(LINE)} characters, must be 1-199",
              file=sys.stderr)
        return 1
    if LINE.strip() == "" or "\n" in LINE:
        print("error: line must be a single non-blank line", file=sys.stderr)
        return 1
    if any(ord(ch) < 32 for ch in LINE):
        print("error: line must not contain control characters",
              file=sys.stderr)
        return 1
    if LINE != LINE.strip():
        print("error: line must not start or end with whitespace",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError as exc:
        print(f"error: cannot create output directory {out_dir}: {exc}",
              file=sys.stderr)
        return 1
    dest = os.path.join(out_dir, "entry.txt")
    try:
        with open(dest, "w", encoding="utf-8", newline="") as f:
            f.write(LINE)
    except OSError as exc:
        print(f"error: cannot write {dest}: {exc}", file=sys.stderr)
        return 1
    try:
        with open(dest, encoding="utf-8", newline="") as f:
            written = f.read()
    except OSError as exc:
        print(f"error: cannot read back {dest}: {exc}", file=sys.stderr)
        return 1
    if written != LINE:
        print("error: output does not match the line", file=sys.stderr)
        return 1
    print(f"wrote {dest} ({len(written)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
