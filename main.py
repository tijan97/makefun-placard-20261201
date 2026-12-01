#!/usr/bin/env python3
"""Placard from 3026: one museum wall-card sentence for a 2026 robot vacuum.

Writes the placard text to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR /
$OUTPUT_DIR), UTF-8, one sentence, 1-280 characters.
"""

import os

PLACARD = (
    "Domestic robot vacuum, 2026 \u2014 a low, round machine that mapped its "
    "owner's home, ate dust, pet hair and the occasional charging cable, "
    "and, when trapped beneath the sofa, called out in a small polite voice "
    "until a human came to carry it home."
)


def main() -> None:
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    text = PLACARD.strip()
    if not (1 <= len(text) <= 280):
        raise SystemExit(f"placard is {len(text)} chars, must be 1-280")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
