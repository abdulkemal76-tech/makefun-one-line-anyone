#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start.

Writes a single sentence of advice for someone starting over
to /output/entry.txt.
"""

import os

LINE = (
    "Tonight, put one clean shirt on a chair, "
    "and tomorrow you walk out already half-started."
)

# Gate the line the same way the sealed scorer does: one sentence,
# plain UTF-8 text, 1 to 120 characters, no em dash.
assert LINE.count(".") == 1 and LINE.endswith("."), "must be exactly one sentence"
assert 1 <= len(LINE) <= 120, "must be 1-120 characters"
assert "\u2014" not in LINE, "no em dash allowed"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
