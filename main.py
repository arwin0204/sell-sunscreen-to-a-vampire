#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — make.fun bounty entry.

Writes a single-line sales pitch for sunscreen, aimed at a vampire,
to ``$MAKEFUN_OUTPUT_DIR/entry.txt`` (fallback ``/output``).
Deterministic: the entry is hardcoded, so every run produces the
exact same bytes. No network, no randomness, no input.

The entry:

    SPF 100: the only way a vampire gets a tan without also getting
    a funeral — one coat, and the sun finally takes no for an answer.

Why it works: instead of the usual "vampires fear the sun" setup,
it flips the vampire's desire — he *wants* a tan, the one thing his
condition forbids. The sunscreen is sold as the thing that makes
that forbidden want safe: a tan without the funeral that normally
comes with it. "The sun finally takes no for an answer" personifies
the sun as a pushy salesman being turned away, which is the sales
pitch itself — the product says no to the sun so the vampire can
say yes to daylight.
"""

from __future__ import annotations

import os
import sys

# The entry: one line, 129 characters, inside the 1-199 gate.
ENTRY = (
    "SPF 100: the only way a vampire gets a tan without also getting "
    "a funeral \u2014 one coat, and the sun finally takes no for an answer."
)

MAX_CHARS = 199


def main() -> int:
    """Validate the entry line and write it to the output path."""
    text = ENTRY.strip()
    if not text:
        print("error: entry line is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            f"error: entry is {len(text)} characters, over the {MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1
    if "\n" in text or "\r" in text:
        print("error: entry must be a single line", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    output_path = os.path.join(output_dir, "entry.txt")
    os.makedirs(output_dir, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
