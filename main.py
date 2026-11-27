#!/usr/bin/env python3
"""Funniest Autocorrect Fail — make.fun entry.

Writes one line (under 200 characters) that reads as a hilarious
autocorrect fail to /output/entry.txt.

Pure standard library, fully deterministic: the same line every run.
"""

import os

ENTRY = (
    "Sorry boss, I'll be twerking from home today \u2014 "
    "my kid is sick."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 199, f"entry length {len(text)} out of range"
    assert "\n" not in text, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
