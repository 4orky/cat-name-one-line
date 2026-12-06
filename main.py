#!/usr/bin/env python3
"""Your Cat's Name and Why It's Called That: One Line.

Writes a single original line — a cat's name and the real reason behind
it — to /output/entry.txt (or $OUTPUT_PATH when set). The line is exactly
one line, 93 characters, UTF-8, no trailing newline.
"""

import os

LINE = "Kevin, because he looks like a Kevin \u2014 permanently disappointed in everything, especially me."


def main() -> None:
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
