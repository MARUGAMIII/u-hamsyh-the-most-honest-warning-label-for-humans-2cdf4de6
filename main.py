#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans.

Writes the entry - one single-line safety warning label for a human
being, printed on the box of a human being - to /output/entry.txt.
Standard library only, fully deterministic: the same line is written
on every run.

The label: a WARNING in the voice of a real printed safety label, about
the most universal human habit there is - lying about your ETA while
still in bed, then blaming the traffic. One plain sentence, 17 words,
96 characters, pure ASCII, no trailing newline.
"""

import os

ENTRY = (
    "WARNING: This human will say 'I'm five minutes away' while still "
    "in bed, then blame the traffic."
)


def main() -> None:
    # Self-check gate: the bounty requires one line of plain text, 1 to
    # 180 characters, at most 25 words, a single line, pure ASCII.
    words = ENTRY.split()
    assert 1 <= len(ENTRY) <= 180, f"entry has {len(ENTRY)} chars, need 1-180"
    assert len(words) <= 25, f"entry has {len(words)} words, over the 25-word limit"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert ENTRY.isascii(), "entry must be pure ASCII"
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(out_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
