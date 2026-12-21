#!/usr/bin/env python3
"""Aica Text From Dad — make.fun one-line entry.

Writes one dad text-message line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Standard library only, deterministic.
"""

import os
import sys

LINE = (
    "Sounds good. Wear a jacket. And if he says 'let's split the check,' "
    "split \u2014 I didn't raise you to finance strangers. Love Dad"
)


def main() -> int:
    if not (1 <= len(LINE) <= 160):
        raise SystemExit(f"line length {len(LINE)} outside 1..160")
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("line must be a single line")
    if LINE != LINE.strip():
        raise SystemExit("line must not have leading/trailing padding")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

    print(LINE)
    print(f"{len(LINE)} characters")
    return 0


if __name__ == "__main__":
    sys.exit(main())
