#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans.

Writes one warning label for the box of a human being to
/output/entry.txt: a single line of plain text, at most 25 words,
funny and painfully accurate. The label is a fixed, deterministic
string: every run produces byte-identical output.

Why this label: it reads exactly like a printed warning label
("WARNING: Contents will ..."), and it names not one but three
universal human truths in a single breath — ignoring advice,
repeating the same mistake, then blaming the instructions instead
of ourselves. Everyone recognises all three in themselves. The
laugh lands on the last beat: the human never blames the human.
"""

import os

# The gate: 1-180 characters, one line, at most 25 words.
CHAR_LIMIT = 180
WORD_LIMIT = 25

ENTRY = (
    "WARNING: Contents will ignore all advice, repeat the same "
    "mistake, and blame the instructions."
)


def main() -> None:
    # The gate requires 1-180 characters of non-whitespace UTF-8 text.
    assert 1 <= len(ENTRY) <= CHAR_LIMIT and ENTRY.strip(), "entry violates the gate"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert len(ENTRY.split()) <= WORD_LIMIT, "entry exceeds 25 words"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Round-trip check: what was written is exactly the entry.
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == ENTRY, "round-trip mismatch"


if __name__ == "__main__":
    main()
