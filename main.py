#!/usr/bin/env python3
"""Entry program: One Line, One Laugh.

Writes one funny line to /output/entry.txt.

The line (165 characters):
  I meal-prepped twelve identical chicken-and-rice boxes on Sunday, ate four by Monday lunch, gave two to the dog, and spent the rest of the week calling toast dinner.

Deterministic: identical bytes on every run. No network access, no
dependencies, no environment reads, no files outside this repository.
The 200-character gate is checked inside the program before writing.
"""

import os

LINE = "I meal-prepped twelve identical chicken-and-rice boxes on Sunday, ate four by Monday lunch, gave two to the dog, and spent the rest of the week calling toast dinner."

OUTPUT_PATH = "/output/entry.txt"


def main():
    if not 1 <= len(LINE) <= 200:
        raise SystemExit("line is %d characters, outside the 1-200 gate" % len(LINE))
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(LINE.encode("utf-8"))
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
