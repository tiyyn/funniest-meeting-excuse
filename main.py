#!/usr/bin/env python3
"""The Funniest Excuse for Skipping a Meeting, make.fun entry.

One deadpan excuse, written as if the person really sent it to the
meeting organiser. The joke is the specificity: a smart fridge
surfacing a dentist appointment from 2019 is absurd, but the
delivery is flat and plausible, which is what the deadpan judge
rewards. The program checks the line against the gate (UTF-8 text,
1 to 140 characters, not only whitespace, a single line) and writes
it to entry.txt in the output folder.

Usage: python3 main.py [--output out]
With no arguments it writes to MAKEFUN_OUTPUT_DIR, or /output when
that is unset, which is how the grader runs it: python3 -P -s main.py
"""

import argparse
import os
from pathlib import Path

EXCUSE = (
    "Can't make it \u2014 my smart fridge just reminded me of a "
    "dentist appointment I booked in 2019 and never cancelled."
)

LOWER_LIMIT = 1
UPPER_LIMIT = 140


def tidy(text):
    """Strip surrounding space and reject anything the gate would refuse."""
    cleaned = text.strip()
    if not cleaned:
        raise SystemExit("excuse must not be only whitespace")
    if not LOWER_LIMIT <= len(cleaned) <= UPPER_LIMIT:
        raise SystemExit(
            "excuse is %d characters, the gate needs %d-%d"
            % (len(cleaned), LOWER_LIMIT, UPPER_LIMIT)
        )
    if "\n" in cleaned or "\r" in cleaned:
        raise SystemExit("excuse must land in a single line")
    return cleaned


def looks_like_an_excuse(text):
    """A meeting excuse needs a refusal up front and a reason after it.

    The judge's first criterion is that the entry is an excuse for
    skipping a meeting at all, so refuse to submit a line that is
    only a joke with no refusal and no reason attached.
    """
    openings = ("can't make it", "can't come", "won't make it", "sorry,")
    reasons = ("because", "so ", "just reminded", "my ")
    low = text.lower()
    if not any(low.startswith(opening) for opening in openings):
        raise SystemExit("excuse should open with a refusal")
    if not any(word in low for word in reasons):
        raise SystemExit("excuse should name a reason for missing it")
    return text


def emit(folder):
    """Write the checked excuse to entry.txt inside folder."""
    line = looks_like_an_excuse(tidy(EXCUSE))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(line + "\n", encoding="utf-8")
    reread = target.read_text(encoding="utf-8").rstrip("\n")
    if reread != line:
        raise SystemExit("entry.txt did not round-trip cleanly")
    print("wrote %s (%d characters)" % (target, len(line)))
    return target


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output", default=None, help="folder to write entry.txt into; without it, MAKEFUN_OUTPUT_DIR, else /output"
    )
    args = parser.parse_args()
    emit(Path(args.output or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"))


if __name__ == "__main__":
    main()
