#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse (variant 2).

Writes a single-line excuse for being late to work to entry.txt in the
output directory. Pure standard library, deterministic, no network.
"""

import os

# One incident only: the alibi IS the incident. The narrator walks into
# the wrong standup at a named time, gets promoted by strangers, and
# cannot leave until he has run their sprint review. Deadpan throughout;
# the laugh lands in the promotion, not in any explanation after it.
LINE = (
    "Sorry I'm late, I walked into the wrong standup at 8:30, got promoted "
    "by strangers, and had to run their sprint review before I could leave."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
