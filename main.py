#!/usr/bin/env python3
"""Letter to Your Future Self: One Crypto Lesson.

Writes one short letter (1-500 characters) to /output/entry.txt.

The grader runs this program in a sandbox where /output is the output
directory. Locally, set OUTPUT_DIR to write somewhere else, e.g.
OUTPUT_DIR=output python3 main.py
"""

import os
from pathlib import Path

LETTER = """Dear future me,

Remember the night you sent 0.8 ETH to an address copied from a chat message, and the last character was an O instead of a zero? It never arrived. You refreshed the explorer for an hour, staring at zero confirmations, and learned that in crypto there is no undo button, no support desk, no sorry.

Now you send a test first. A few cents, a deep breath, a confirmation -- then the rest.

Keep that habit. It is the cheapest insurance you will ever buy.

-- Me"""

MIN_CHARS = 1
MAX_CHARS = 500


def output_path() -> Path:
    """Resolve where entry.txt goes: $OUTPUT_DIR, else /output, else ./output."""
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    if out_dir.is_dir():
        return out_dir / "entry.txt"
    return Path(__file__).resolve().parent / "output" / "entry.txt"


def main() -> None:
    text = LETTER
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(f"letter is {len(text)} characters, must be 1-500")
    if not text.strip():
        raise SystemExit("letter is only whitespace")
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} characters to {path}")


if __name__ == "__main__":
    main()
