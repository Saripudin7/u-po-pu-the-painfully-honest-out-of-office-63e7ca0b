#!/usr/bin/env python3
"""The Painfully Honest Out-of-Office.

Writes one brutally honest but still polite out-of-office auto-reply to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The reply is a single sentence of at most 200 characters: honest first
(the inbox is already taller than the enthusiasm), polite second, with a
turn of phrase a reader might quote.

Standard library only, no network access, deterministic output.
"""

import os
import sys

ENTRY = (
    "I'm away recharging \u2014 my inbox is already taller than my "
    "enthusiasm, but I'll answer everything when I'm back, and thank "
    "you for your patience."
)


def main() -> int:
    # Gate guard: the entry must be 1-200 characters of non-whitespace text.
    text = ENTRY.strip()
    if not (1 <= len(text) <= 200):
        raise SystemExit(
            f"entry must be 1-200 characters, got {len(text)}"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
