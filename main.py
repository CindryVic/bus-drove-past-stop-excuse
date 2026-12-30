#!/usr/bin/env python3
"""Write the bus's one-sentence excuse for driving past the stop.

Usage:
    python3 main.py [output_path]

Without an argument, the excuse is written to /output/entry.txt,
falling back to ./entry.txt if that location cannot be written.
The excuse is also printed to stdout.
"""

import sys
from pathlib import Path


EXCUSE = (
    "I saw you in the rain, travel pass raised like a tiny white flag, but my "
    "brakes panicked, my timetable cheered them on, and I accepted your "
    "surrender by driving past."
)


def validate(excuse: str) -> None:
    """Enforce the bounty limits: one line, one sentence, 1-200 characters."""
    assert 1 <= len(excuse) <= 200, "excuse must be 1-200 characters"
    assert "\n" not in excuse and "\r" not in excuse, "excuse must be one line"
    assert excuse.endswith("."), "excuse must end with a period"
    terminators = sum(excuse.count(mark) for mark in ".!?")
    assert terminators == 1, "excuse must be exactly one sentence"
    assert excuse == excuse.strip(), "excuse must not have surrounding whitespace"


def write_excuse() -> Path:
    """Write the validated excuse and return the path that was used."""
    validate(EXCUSE)
    text = EXCUSE + "\n"

    if len(sys.argv) > 1:
        target = Path(sys.argv[1])
        target.write_text(text, encoding="utf-8")
        return target

    try:
        target = Path("/output/entry.txt")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
        return target
    except OSError:
        fallback = Path("./entry.txt")
        fallback.write_text(text, encoding="utf-8")
        return fallback


def main() -> None:
    write_excuse()
    print(EXCUSE)


if __name__ == "__main__":
    main()
