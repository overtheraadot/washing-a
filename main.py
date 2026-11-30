#!/usr/bin/env python3
"""The Funniest Thing Your Washing Machine Would Say.

Writes one short line in the washing machine's voice to /output/entry.txt
and self-verifies the gate (UTF-8 text, 1-280 characters, not only
whitespace) before writing. Deterministic, standard library only, no
network, no secrets.
"""

import os

ENTRY = (
    "I take one sock from every pair as a tip. "
    "Spinning your underwear all day is a job, not a favour."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY.strip()
    # Gate self-check: 1-280 characters, not only whitespace (Python len,
    # same counting the sealed scorer uses).
    if not text:
        raise SystemExit("entry is empty")
    if not text.strip():
        raise SystemExit("entry is only whitespace")
    if len(text) > 280:
        raise SystemExit(f"entry is {len(text)} chars, over the 280 limit")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
