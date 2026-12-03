#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse.

Writes a single line (under 160 characters) to /output/entry.txt:
a deadpan, straight-faced excuse for being late to work, built on a
premise the rest of the field is unlikely to use.

Stdlib only. Deterministic: the same line on every run.
"""

import os

LINE = "Sorry, my shoelaces unionised this morning and staged a sit-in on the stairs."

# The sealed scorer's gate: /output/entry.txt must be UTF-8 text of
# 1 to 159 characters, not only white space. Check it here first so a
# bad line fails loudly instead of silently producing an invalid entry.
assert 1 <= len(LINE) <= 159, f"line is {len(LINE)} characters"
assert LINE.strip(), "line is only white space"


def main() -> None:
    for base in ("/output", os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")):
        try:
            os.makedirs(base, exist_ok=True)
            with open(os.path.join(base, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(LINE)
            print(LINE)
            return
        except OSError:
            continue
    raise SystemExit("no writable output directory")


if __name__ == "__main__":
    main()
