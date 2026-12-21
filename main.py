#!/usr/bin/env python3
"""Aica Text From Dad — make.fun one-line entry.

Writes one dad text-message line to ``$MAKEFUN_OUTPUT_DIR/entry.txt``
(default ``/output/entry.txt``).

Contract (from the competition gate):
  * the file holds a single line of 1..160 characters;
  * no trailing newline is added — the file is exactly the line,
    UTF-8 encoded, so byte-for-byte reruns are deterministic.

Standard library only. Validation is deliberately stricter than the
gate: besides length / single-line / padding, it rejects control
characters, tabs, and typographic "smart" quotes (which would make
the text look pasted from a word processor rather than typed in a
text message). The one intentional non-ASCII character is the em
dash, written as an explicit escape so the source stays plain ASCII.
"""

import os
import sys
import unicodedata

LINE = (
    "Sounds good. Wear a jacket. And if he says 'let's split the check,' "
    "split \u2014 I didn't raise you to finance strangers. Love Dad"
)

MIN_CHARS = 1
MAX_CHARS = 160

# Characters a dad would not produce from a phone keyboard, and which
# the gate does not need: curly single/double quotes and primes.
SMART_QUOTES = frozenset("\u2018\u2019\u201a\u201b\u201c\u201d\u201e\u2032\u2033")


def validate(line: str) -> None:
    """Raise SystemExit with a clear reason if *line* breaks the gate."""
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        raise SystemExit(f"line length {len(line)} outside {MIN_CHARS}..{MAX_CHARS}")
    if line != line.strip():
        raise SystemExit("line must not have leading/trailing padding")
    if "  " in line:
        raise SystemExit("line must not contain double spaces")
    for char in line:
        if char in SMART_QUOTES:
            raise SystemExit(f"smart quote {char!r} not allowed; use plain ASCII quotes")
        # Category Cc/Cf covers \n, \r, \t and other control/format chars;
        # the explicit checks above give friendlier messages for padding,
        # this loop is the catch-all for anything invisible in the file.
        if unicodedata.category(char) in ("Cc", "Cf"):
            raise SystemExit(f"control/format character U+{ord(char):04X} not allowed")


def main() -> int:
    validate(LINE)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    # newline="" plus writing LINE verbatim guarantees no newline
    # translation and no trailing newline on any platform.
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

    print(LINE)
    print(f"{len(LINE)} characters")
    return 0


if __name__ == "__main__":
    sys.exit(main())
