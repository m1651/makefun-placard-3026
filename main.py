#!/usr/bin/env python3
"""Writes the 3026 museum placard for a 2026 electric kettle to /output/entry.txt.

Standard library only; no network.
"""

import os

PLACARD = (
    "Electric kettle, 2026: a countertop jug that brought water to a rolling boil "
    "in ninety seconds, clicked itself off, and was promptly reboiled by owners "
    "who had already forgotten the tea they meant to make."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PLACARD)


if __name__ == "__main__":
    main()
