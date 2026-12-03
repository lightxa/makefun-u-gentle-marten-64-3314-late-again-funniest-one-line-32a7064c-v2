"""Late Again: Funniest One-Line Excuse (variant 2).

Writes a single deadpan excuse for being late to work to
$MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os

EXCUSE = (
    "Sorry I'm late, I walked into the wrong standup at 8:30, "
    "got promoted by strangers, and had to run their sprint "
    "review before I could leave."
)


def write_entry(path, text):
    """Write one line of text to path, UTF-8, with a trailing newline."""
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    write_entry(os.path.join(out_dir, "entry.txt"), EXCUSE)


if __name__ == "__main__":
    main()
