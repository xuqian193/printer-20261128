#!/usr/bin/env python3
"""The Printer Finally Answers -- make.fun entry.

The program writes one line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output): the office printer's comeback, in the printer's own
voice. Standard library only. Deterministic: the same line on every run
-- no network, no clock, no randomness, no input files.
"""

import os
import sys

# The entry: 122 characters, one line, in the printer's own voice.
LINE = (
    "I have printed 41,208 pages and jammed on exactly one: "
    "the one you needed in five minutes. "
    "I am not broken. I am punctual."
)
MAX_CHARS = 240


def main() -> int:
    if "\n" in LINE or "\r" in LINE:
        print("entry must be a single line", file=sys.stderr)
        return 2
    if not LINE.strip():
        print("entry must not be only whitespace", file=sys.stderr)
        return 2
    if not 1 <= len(LINE) <= MAX_CHARS:
        print(
            f"entry is {len(LINE)} characters, limit is {MAX_CHARS}",
            file=sys.stderr,
        )
        return 2
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)
    print(f"wrote {len(LINE)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
