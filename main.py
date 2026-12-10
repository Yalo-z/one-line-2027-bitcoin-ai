#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI.

Writes one honest, checkable prediction about Bitcoin and AI agents in
2027 to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt) and
prints the same line to stdout. Deterministic: every run produces the
identical line.
"""

import os
import sys

LINE = (
    "By December 2027, Bitcoin will still trade between $80,000 and "
    "$150,000, and AI agents will still need a human to rescue at least "
    "one step of any multi-step payment they try to finish alone."
)

MAX_CHARS = 200


def main() -> int:
    line = LINE.strip()
    if not line:
        raise SystemExit("entry line must not be empty")
    if len(line) > MAX_CHARS:
        raise SystemExit(
            f"entry line is {len(line)} characters, over the {MAX_CHARS} limit"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
