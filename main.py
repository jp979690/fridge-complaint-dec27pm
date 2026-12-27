#!/usr/bin/env python3
"""Writes the entry line to entry.txt in the output directory."""
import os

LINE = 'You open me at 2 a.m., stare like I owe you rent, then close me and order noodles — I am a fridge, not a disappointment museum.'


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()

# Revision 2026-12-27: re-ran locally, output verified.
