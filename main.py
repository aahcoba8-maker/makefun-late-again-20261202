"""Late Again: Funniest One-Line Excuse.

Writes a single line — the funniest one-line excuse for being late to
work — to entry.txt inside MAKEFUN_OUTPUT_DIR (or next to this script
as a fallback). Deterministic, stdlib-only, no network, no file reads.
"""

import os

ENTRY_LINE = (
    "I was ready on time, but my shoes filed for overtime and refused "
    "to move until I'd negotiated their terms."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not output_dir:
        output_dir = os.path.dirname(os.path.abspath(__file__))
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # No trailing newline: the line itself is the whole entry (106 chars).
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_LINE)


if __name__ == "__main__":
    main()
