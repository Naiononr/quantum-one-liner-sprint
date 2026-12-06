#!/usr/bin/env python3
"""Quantum One-Liner Sprint — make.fun entry.

Writes exactly one funny line, spoken by a quantum computer, to
/output/entry.txt. Deterministic, standard library only, no network,
no input files: the line is baked into the program.
"""

import os

LINE = (
    "I solved your problem in three seconds, but when you asked how, "
    "measuring the answer erased it \u2014 so all I have left is confidence."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
