#!/usr/bin/env python3
"""Why Every Variable Is Now data2 — a one-line entry.

Every variable in the codebase got renamed to data2, because the old
names lied. This program just carries the line to the output file.
"""

import os
import sys
from pathlib import Path

LINE = (
    "All variables are now data2. user_count once held a timestamp, "
    "so I removed the lying names; data2 holds everything and promises "
    "nothing, which makes it the most honest name in the codebase."
)

MAX_CHARS = 200


def main() -> int:
    if LINE != LINE.strip():
        print("error: entry line has leading or trailing whitespace", file=sys.stderr)
        return 1
    text = LINE.strip()
    if not text:
        print("error: entry line is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            f"error: entry line is {len(text)} chars, over the {MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1
    if any(ch.isspace() and ch != " " for ch in text):
        print("error: entry line must be a single line", file=sys.stderr)
        return 1

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(text + "\n", encoding="utf-8")
    print(f"wrote {len(text)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
