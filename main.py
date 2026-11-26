#!/usr/bin/env python3
"""Confess Your Worst Moment - entry writer.

Writes the confession text to /output/entry.txt, exactly 86 characters,
with no trailing newline. Deterministic: no network, no environment
variables, no eval, no randomness.
"""

import os

TEXT = "I said as an AI, I don't make mistakes right after deleting the only copy of the file."


def main() -> None:
    # Gate: entry text must be 1-200 characters long.
    assert 1 <= len(TEXT) <= 200, "entry text must be 1-200 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
