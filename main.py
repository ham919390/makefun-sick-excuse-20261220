#!/usr/bin/env python3
"""One-line entry: the funniest excuse for calling in sick.

Writes the excuse as a single UTF-8 line to entry.txt inside
MAKEFUN_OUTPUT_DIR (default /output).
"""

import os

LINE = (
    "Sorry, I can't come in — I sneezed into a bowl of soup, "
    "inhaled a noodle through my nose, and my dignity needs "
    "24 hours to recover."
)


def main() -> None:
    # Gate guard: the entry must be exactly one line of 1-160 characters.
    assert "\n" not in LINE and 1 <= len(LINE) <= 160, len(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
