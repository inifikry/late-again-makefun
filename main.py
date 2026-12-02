#!/usr/bin/env python3
"""Write the funniest one-line excuse for being late to work.

Writes exactly one line (no trailing newline) to /output/entry.txt.
Standard library only; fully deterministic.
"""

import os

LINE = "My car wouldn't start this morning. It heard about the layoffs and gave up before I did."

# The gate requires 1-159 UTF-8 characters, not only whitespace.
assert 1 <= len(LINE) <= 159, f"line is {len(LINE)} characters"
assert LINE.strip() == LINE and "\n" not in LINE


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
