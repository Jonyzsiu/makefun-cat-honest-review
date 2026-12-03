#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You (make.fun).

Writes a single review line to /output/entry.txt (1-120 characters).
Deterministic: fixed text, no randomness, no network, no input.
"""

import os

LINE = "Food's on time, but he locks doors, steals my laptop, and sleeps through my 3am zoomies. Two stars, would nap again."


def main():
    # Gate: /output/entry.txt must hold 1-120 UTF-8 characters.
    assert 1 <= len(LINE) <= 120, f"line is {len(LINE)} chars"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
