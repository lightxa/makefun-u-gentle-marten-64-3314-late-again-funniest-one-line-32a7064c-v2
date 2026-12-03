#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse (variant 2).

Writes a single deadpan excuse for being late to work to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Pure standard library, deterministic, no network.

The joke: the narrator's parrot learned to imitate its owner's voice
and phoned the office to resign on the narrator's behalf, so the
morning was spent proving to HR that the narrator still works there.
One concrete incident, straight face, landing line at the end.
"""

import os

# One beat only: the parrot quits the narrator's job for them.
# The laugh lands in the final words, where the narrator has to prove
# to HR that they still work there.
EXCUSE = (
    "Sorry I'm late, my parrot learned to imitate my voice and phoned "
    "in to say I'd quit, so I spent the morning proving to HR that I "
    "still work here."
)


def write_entry(path, text):
    """Write one line of text to path, UTF-8, with a trailing newline."""
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")


def validate(text):
    """Enforce the kit gate: 1 to 159 chars, one line, not blank."""
    if not 1 <= len(text) <= 159:
        raise ValueError("entry must be 1 to 159 characters, got %d" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be blank")


def main():
    validate(EXCUSE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    write_entry(os.path.join(out_dir, "entry.txt"), EXCUSE)


if __name__ == "__main__":
    main()
