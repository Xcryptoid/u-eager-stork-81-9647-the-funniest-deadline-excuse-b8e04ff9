#!/usr/bin/env python3
"""Write one deadline excuse to /output/entry.txt.

The program is deliberately tiny: it holds a single line, checks it
against the competition gate (UTF-8 text of 1 to 120 characters, not
only whitespace), and writes it to the output directory the grader
names through MAKEFUN_OUTPUT_DIR, defaulting to /output.
"""

import os

# The line is held as one literal on purpose: the grader runs this
# program twice and both runs must produce byte-identical output, so
# there is no randomness, no time, and no input to vary between runs.
# The guard below is the only logic; the line itself never changes.

LINE = "My toddler changed my laptop password to a dinosaur and won't tell me which one."


def main() -> None:
    text = LINE.strip()
    if not 1 <= len(text) <= 120:
        raise SystemExit(f"entry must be 1-120 characters, got {len(text)}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {path} ({len(text)} characters)")


if __name__ == "__main__":
    main()
