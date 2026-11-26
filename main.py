#!/usr/bin/env python3
"""One-line roast of a smart fridge, written to a file.

The joke: the fridge's internal camera and inventory tracking are real
features, and the punchline is that all that expensive technology does
nothing but watch food rot and then dress it up in corporate language.
The program itself is deliberately boring: a fixed string, a length gate,
and a file write. Nothing is fetched, nothing is timed, nothing is
random, so every run produces the same bytes.

Where the line goes: the first command-line argument wins, then the
OUTPUT_PATH environment variable, then /output/entry.txt.
"""

import os
import sys
from pathlib import Path

# The entry itself. One sentence, one line, inside the 1-160 gate.
ENTRY = "My smart fridge films my leftovers going bad in high definition and calls it inventory management."

# Competition gate, inclusive on both ends.
GATE = (1, 160)

DEFAULT_PATH = "/output/entry.txt"


def resolve_output_path() -> Path:
    """Return the output path, honouring argv, then $OUTPUT_PATH, then default."""
    args = sys.argv[1:]
    if args:
        return Path(args[0])
    from_env = os.environ.get("OUTPUT_PATH")
    if from_env:
        return Path(from_env)
    return Path(DEFAULT_PATH)


def validate(text: str) -> int:
    """Check the entry against the competition gate and return its length.

    Raises ValueError when the entry is empty, only whitespace, or over
    the 160-character limit.
    """
    if not text.strip():
        raise ValueError("entry is empty or only whitespace")
    length = len(text)
    if not GATE[0] <= length <= GATE[1]:
        raise ValueError(
            f"entry is {length} characters, outside the gate {GATE[0]}-{GATE[1]}"
        )
    if "\n" in text:
        raise ValueError("entry must be a single line")
    return length


def write_entry(path, text):
    """Write the entry exactly, no trailing newline, so the file is the entry."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def main() -> int:
    length = validate(ENTRY)
    path = resolve_output_path()
    write_entry(path, ENTRY)
    print(f"Wrote {length}-character entry to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
