#!/usr/bin/env python3
"""The Cat's One-Line Resignation Letter - round 2 entry.

Writes one line (at most 25 words, 1-200 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt: a house cat formally resigning from
living with its human, deadpan and dignified, like a note left on
the kitchen counter by a wronged senior employee.

Candidates drafted fresh for this round, and why two were cut:

1. "Effective immediately, I resign: nine years of 6 a.m. wake-up
   calls, and you still introduced the vacuum as 'a surprise.'"
   Cut: the vacuum-as-betrayal joke is well worn, and "a surprise"
   is a soft final word compared with a concrete place.

2. "I resign effective Friday: you moved my bowl six inches, called
   it 'the same spot,' and expected gratitude."
   Cut: the moved-bowl grievance is true to cats and the deadpan is
   right, but the stakes stay small; there is no escalation, so the
   laugh is a nod rather than a sting.

3. CHOSEN (below): eleven years of service sets the seniority, the
   locked bathroom door is the one concrete betrayal, and the
   formal HR euphemism "relocated" delivers the verdict in the
   last two words - the 3 a.m. meeting now happens on the pillow.
   Specific time, specific place, no stock nap/box/table joke.
"""

import os
import sys

ENTRY = (
    "After eleven years, I resign: you locked the bathroom door, "
    "so the 3 a.m. meeting has been relocated to your pillow."
)

MAX_WORDS = 25
MAX_CHARS = 200


def validate(text):
    """Check the line against the gate before writing it."""
    if not text or not text.strip():
        raise ValueError("entry is empty")
    if "\n" in text.strip():
        raise ValueError("entry must be a single line")
    words = text.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry has {len(words)} words, limit {MAX_WORDS}")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry has {len(text)} chars, limit {MAX_CHARS}")
    if text != text.strip():
        raise ValueError("entry must not carry surrounding whitespace")
    # The resignation must read as one: formal verb, stated tenure.
    if "resign" not in text:
        raise ValueError("entry never actually resigns")
    return text


def output_path():
    """Where the grader expects the entry text."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main():
    text = validate(ENTRY)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
