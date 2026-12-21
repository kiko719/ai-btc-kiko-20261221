#!/usr/bin/env python3
"""AI Stocks or Bitcoin: one sharp line, at most 180 characters."""

import os

LINE = (
    "Bitcoin beats AI stocks in the next 12 months: AI must re-earn its "
    "valuation every quarter, Bitcoin only has to stay scarce - 21 "
    "million coins, no earnings call, no capex bill."
)
MAX_CHARS = 180


def validate(line):
    assert line == line.strip()
    assert "\n" not in line and "\r" not in line
    assert "Bitcoin" in line and "AI stocks" in line
    assert 1 <= len(line) <= MAX_CHARS, len(line)
    return len(line)


def main():
    validate(LINE)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
