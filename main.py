#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict.

Writes a two-sentence one-star review of Earth, filed by a disappointed
alien tourist, to /output/entry.txt.
"""

import os

ENTRY = (
    "The hotel had seven billion guests sharing one lukewarm ocean, no checkout desk, "
    "and locals who kept apologising for the weather as if they had booked it. "
    "One star; the checkout took eighty years and nobody warned me."
)


def main() -> None:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 250:
        raise ValueError(f"entry is {len(text)} characters, must be 1-250")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
