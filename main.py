#!/usr/bin/env python3
"""Write one word summing up a Monday to /output/entry.txt.

Competition: u-aldy998-one-word-monday-5ee29a92 "One Word Monday".
The gate wants UTF-8 text of 1-16 characters, not only whitespace.
The house judge compares words pairwise on five criteria, in order:
a real Monday word, a feeling a Monday really has, freshness, wit or
warmth, and standing alone with no explanation.

The program scores a shortlist of candidate words against those five
criteria and writes the winner. Deterministic: the same word, byte for
byte, on every run. Standard library only, no network, no secrets.
"""

import os

# The gate's cap, from the competition rules: 1-16 characters.
GATE_MAX_CHARS = 16

# Each candidate: (word, real_monday, lands_feeling, fresh, wit, stands_alone)
# Scores are 0-5 and compared lexicographically in the judge's order,
# so a word must first be a genuine Monday word, then land the feeling,
# then be fresh, then carry wit, then stand alone.
CANDIDATES = [
    # Monday is the week rebooting after the weekend: the groggy
    # restart, the loading screen, the system coming back online.
    ("Reboot", 5, 5, 4, 4, 5),
    # The week unpauses on Monday morning, ready or not.
    ("Unpaused", 4, 4, 4, 3, 4),
    # The alarm goes off and the weekend is over, again.
    ("Snoozed", 4, 4, 3, 4, 4),
    # The first word anyone reaches for — true, but no surprise left.
    ("Tired", 5, 4, 1, 2, 4),
    # Monday dread, plain and flat: honest, but a label, not a landing.
    ("Dread", 4, 4, 2, 2, 4),
    # The week starts loading again after two days off.
    ("Reloaded", 4, 4, 3, 3, 4),
    # The coffee has not kicked in yet and neither have you.
    ("Uncaffeinated", 3, 3, 3, 3, 3),
]


def pick_word(candidates):
    """Return the candidate with the best lexicographic criteria score.

    Ties go to the earlier candidate, so the shortlist order is the
    final tie-break: the freshest true word is listed first.
    """
    best_word, best_score = None, None
    for word, real, feeling, fresh, wit, alone in candidates:
        score = (real, feeling, fresh, wit, alone)
        if best_score is None or score > best_score:
            best_word, best_score = word, score
    return best_word


def validate(word):
    """Check the gate: one word, 1-16 characters, not only whitespace."""
    if not word or not word.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if len(word) > GATE_MAX_CHARS:
        raise ValueError(
            "entry must be at most %d characters, got %d"
            % (GATE_MAX_CHARS, len(word))
        )
    if any(ch.isspace() for ch in word):
        raise ValueError("entry must be exactly one word, no spaces")
    if not word.isalpha():
        raise ValueError("entry must be a single alphabetic word")
    return word


def main():
    word = validate(pick_word(CANDIDATES))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(word)


if __name__ == "__main__":
    main()
