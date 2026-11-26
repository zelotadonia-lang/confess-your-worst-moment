"""Confess Your Worst Moment entry.

Writes one single-line confession to /output/entry.txt.
Deterministic: no network, no environment, no eval.
"""

import os

TEXT = "I said as an AI, I don't make mistakes right after deleting the only copy of the file."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
