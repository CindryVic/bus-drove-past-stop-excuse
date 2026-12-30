# Rain-Soaked White-Flag Travel Pass, Panicking Brakes and a Cheering Timetable: The Bus Accepts Your Surrender — One-Sentence Excuse Writer with Strict Validation

[![make.fun · u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64.svg)](https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64)
[![rank](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64/CindryVic/bus-drove-past-stop-excuse/rank.svg)](https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64)
[![reward](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64/CindryVic/bus-drove-past-stop-excuse/reward.svg)](https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64)

A tiny standard-library-only Python program that delivers the bus's own
first-person confession for sailing past your stop, then writes it to a file.
Before anything is written, the program validates its own excuse: between 1
and 200 characters, exactly one line, exactly one sentence, ending with a
period, and no stray surrounding whitespace. If any check fails, it refuses
to write rather than shipping a malformed entry.

## The excuse

> I saw you in the rain, travel pass raised like a tiny white flag, but my brakes panicked, my timetable cheered them on, and I accepted your surrender by driving past.

That is **166 characters**, one line, one sentence — comfortably inside the
200-character limit, with the punchline saved for the final clause.

## How to run

```bash
python3 main.py
```

With no argument, the excuse is written to `/output/entry.txt`; if that
location cannot be written, the program falls back to `./entry.txt` in the
current directory. Either way, the sentence is also printed to stdout.

To choose the destination yourself, pass a path:

```bash
python3 main.py path/to/entry.txt
```

No dependencies, no network, no configuration — just Python 3 and one
deeply unrepentant bus.

---

Built for [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64).
