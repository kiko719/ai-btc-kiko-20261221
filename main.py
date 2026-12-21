#!/usr/bin/env python3
"""One-line entry: AI stocks vs Bitcoin, one year out.

Picks Bitcoin over AI stocks with a scarcity-vs-valuation rationale.
Stdlib only. Writes the single line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt).
"""

import os
import sys

LINE = (
    "Bitcoin beats AI stocks in the next 12 months: AI must re-earn "
    "its valuation every quarter, Bitcoin only has to stay scarce - "
    "21 million coins, no earnings call, no capex bill."
)
LIMIT = 180


def validate(line: str) -> None:
    if "\n" in line or "\r" in line or "\t" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be empty")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing space")
    if "  " in line:
        raise ValueError("entry must not contain double spaces")
    if len(line) > LIMIT:
        raise ValueError(f"entry is {len(line)} chars, over the {LIMIT} limit")
    words = line.split()
    if len(words) < 10:
        raise ValueError("entry is too terse to carry a reason")
    lowered = line.lower()
    if "bitcoin" not in lowered:
        raise ValueError("entry must mention Bitcoin")
    if "ai stocks" not in lowered:
        raise ValueError("entry must mention AI stocks")
    # The pick must be explicit, not just a mention of both sides.
    if not lowered.startswith("bitcoin beats ai stocks"):
        raise ValueError("entry must state the pick up front")


def main() -> int:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
