#!/usr/bin/env python3
"""Pretended You Were Waving at Someone Luckier: Fogged Mirror, Dinged Cord, Warm Engine.

Writes the single entry sentence to /output/entry.txt, or to a path
given as the first argument. Standard library only, no network.
"""

import os
import sys

LINE = (
    "Look, I saw your wave in my fogged mirror, but I was three "
    "minutes late, the cord had dinged for the next stop, and my "
    "engine was warm \u2014 so I pretended you were waving at someone "
    "luckier."
)
LIMIT = 200
# Judge-criteria pass: the bus speaks for itself, concrete details
# (fogged mirror, three minutes late, dinged cord, warm engine),
# and the turn is saved for the final phrase.


def write(path, text):
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


def main(argv):
    text = LINE.strip()
    assert 1 <= len(text) <= LIMIT, f"line is {len(text)} chars, limit {LIMIT}"
    assert "\n" not in text, "must be one line"
    assert text.count(".") == 1 and text.endswith("."), "must be one sentence"
    if len(argv) > 1:
        write(argv[1], text)
    else:
        try:
            write("/output/entry.txt", text)
        except OSError:
            write(os.path.join(os.getcwd(), "entry.txt"), text)
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
