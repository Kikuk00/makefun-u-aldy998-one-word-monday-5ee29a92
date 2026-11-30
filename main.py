#!/usr/bin/env python3
"""One Word Monday: the Monday feeling in a single word.

The word is "Snooze": the alarm goes off, the week starts again, and
the hand reaches for the snooze button before the eyes open. It is
spelled out letter by letter at runtime, checked against the gate
(1-16 characters, UTF-8, not blank), and written with no trailing
newline to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Python 3.13, standard library only. Deterministic: the same word on
every run, no input, no randomness, no network.
"""

import os
import sys

# The letters of the entry word, in order.
LETTERS = ["S", "n", "o", "o", "z", "e"]

LOW = 1
HIGH = 16


def spell(letters):
    """Assemble the word from its letters."""
    word = ""
    for letter in letters:
        word += letter
    return word


def acceptable(candidate):
    """True when the candidate passes the competition gate."""
    if not isinstance(candidate, str):
        return False
    if len(candidate) < LOW or len(candidate) > HIGH:
        return False
    if candidate.strip() == "":
        return False
    try:
        candidate.encode("utf-8")
    except UnicodeEncodeError:
        return False
    return True


def main():
    word = spell(LETTERS)
    if not acceptable(word):
        print(
            "gate failed: %r is not %d-%d non-blank characters"
            % (word, LOW, HIGH),
            file=sys.stderr,
        )
        return 1
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(word)
    print("wrote %r (%d characters) to %s" % (word, len(word), target))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
