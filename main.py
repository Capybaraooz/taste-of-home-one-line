#!/usr/bin/env python3
"""Taste of Home: One Line, One Trick.

Writes one home recipe line to /output/entry.txt: a named dish and
the single trick that makes it taste like home.
"""
import os

LINE = (
    "Grandma's tomato-egg noodles: fry tomatoes in the egg pan's oil "
    "with a spoon of sugar till jammy, toss noodles through till red "
    "and steaming; washing that pan in between throws Sunday away."
)


def main():
    path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    # Outputs must stay readable by the collector, a different user.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
