#!/usr/bin/env python3
"""The One-Line Laugh-Off (round 2 entry).

Writes a single funny line to /output/entry.txt.
Deterministic: the same bytes on every run, stdlib only.
"""

import os
import stat

ENTRY = "After 45 minutes, I reach the front. The cashier slides me ticket 1, for tomorrow."

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    os.chmod(OUTPUT_DIR, 0o755)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
