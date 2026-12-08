#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start.

Writes a single line of advice for someone starting over to
/output/entry.txt. One sentence, plain words, actionable today.
"""

import os

LINE = "Before lunch, finish one small thing \u2014 a dish, a call, a walk \u2014 and let that be the whole fresh start."

OUTPUT_PATH = "/output/entry.txt"


def main():
    # The gate allows 1-120 UTF-8 characters, not only whitespace.
    text = LINE.strip()
    assert 1 <= len(text) <= 120, "entry line must be 1-120 characters"
    assert text == LINE, "entry line must have no leading/trailing whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
