#!/usr/bin/env python3
"""The Solana One-Liner Open — entry program.

Writes the entry's one line of copy to /output/entry.txt.
No arguments, no network, no randomness: the same bytes every run.
"""

import os
import sys

LINE = (
    "On Solana, sending money works like sending a text: "
    "it lands anywhere on Earth in about a second, for less than a penny."
)

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> int:
    text = LINE.strip()
    if "\n" in text or "\r" in text:
        print("one-liner must be a single line", file=sys.stderr)
        return 1
    if not (1 <= len(text) <= 200):
        print(f"one-liner is {len(text)} characters, must be 1-200", file=sys.stderr)
        return 1
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
