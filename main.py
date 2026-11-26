#!/usr/bin/env python3
"""Fortune Cookie Funnies for Engineers — entry program.

Writes one fortune-cookie line for a software engineer to
/output/entry.txt. The line is fixed and deterministic: every run
produces byte-for-byte the same output, so the entry is stable across
the grader's two runs.

The fortune (71 characters, one line):

    The bug you have hunted for three days is a typo. It was always a typo.

Why this line: it reads like a real fortune cookie (short, declarative,
a prediction about the reader's near future), its twist comes straight
from the engineer's world (a multi-day bug hunt), and the punchline
lands on the last word — the anticlimax that the monster was a typo
all along. No stale mug joke, no wordplay that needs a second read.
"""

import os
import stat

# The chosen fortune. Kept as a single constant so the program's
# output is exactly this line, every run, with no randomness.
FORTUNE = "The bug you have hunted for three days is a typo. It was always a typo."

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    """Write the fortune to /output/entry.txt (UTF-8, mode 0644)."""
    # Enforce the competition gate inside the program itself: one line,
    # non-blank, at most 120 characters. If this ever trips, the entry
    # fails loudly here instead of silently shipping an invalid file.
    assert "\n" not in FORTUNE and FORTUNE.strip(), "fortune must be one non-blank line"
    assert len(FORTUNE) <= 120, "fortune exceeds 120 characters"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(FORTUNE + "\n")
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
