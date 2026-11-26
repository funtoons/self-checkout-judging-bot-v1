#!/usr/bin/env python3
"""Self-checkout judging machine.

Writes one funny line, in the voice of a smug self-checkout machine,
to /output/entry.txt. The line is addressed to a shopper who bought
twelve yoghurts and nothing else.

Deterministic and offline: standard library only, no randomness,
no network, no clock, no file paths in the output.
"""

import os

ENTRY = (
    "Twelve yoghurts scanned. You now own more live cultures than "
    "friends. Please collect your dignity at the bagging area."
)


def main():
    # The gate accepts 1 to 200 characters of UTF-8 text, not only
    # whitespace. Refuse to write anything that would fail it.
    if not 1 <= len(ENTRY) <= 200 or not ENTRY.strip():
        raise ValueError("entry fails the 1-200 character gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
