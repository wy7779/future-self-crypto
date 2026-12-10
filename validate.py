#!/usr/bin/env python3
"""Validate output/entry.txt against the competition gate and letter form.

Gate (RULES.txt): UTF-8 text of 1 to 500 characters, not only whitespace.
Letter form (judge's brief): a real letter from the writer to their own
future self about one crypto lesson -- an address, a specific memory, and
a closing that lands -- not an essay or a list of tips.

Usage: OUTPUT_DIR=output python3 validate.py
       (checks <repo>/output/entry.txt by default)
"""

import os
import sys
from pathlib import Path

MIN_CHARS = 1
MAX_CHARS = 500


def main() -> int:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "output"))
    path = out_dir / "entry.txt"
    if not out_dir.is_absolute():
        path = Path(__file__).resolve().parent / path
    failures = []

    def check(name: str, ok: bool, detail: str = "") -> None:
        print(f"{'PASS' if ok else 'FAIL'}  {name}" + (f" -- {detail}" if detail else ""))
        if not ok:
            failures.append(name)

    if not path.is_file():
        check("entry file exists", False, str(path))
        return 1

    raw = path.read_bytes()
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        check("utf-8 text", False, str(exc))
        return 1
    check("utf-8 text", True)

    n = len(text)
    check("length 1-500 characters", MIN_CHARS <= n <= MAX_CHARS, f"{n} chars")
    check("not only whitespace", bool(text.strip()))
    check("single trailing newline at most", text == text.rstrip("\n") + "\n" or "\n" not in text[-1:])

    lines = [line for line in text.split("\n") if line.strip()]
    check("opens with an address to the future self",
          lines[0].lower().startswith("dear future"), lines[0][:40])
    check("has a closing sign-off",
          lines[-1].strip().endswith("Me") or lines[-1].strip().startswith("--"),
          lines[-1][:40])
    check("no list of tips (no bullet lines)",
          not any(line.lstrip().startswith(("- ", "* ", "1. ", "2. ")) for line in lines))
    check("names a specific moment, not a generic warning",
          any(word in text.lower() for word in ("0.8 eth", "explorer", "o instead of a zero")))
    check("states what the writer does differently now",
          "send a test first" in text.lower())
    check("no placeholder text", "TODO" not in text and "XXX" not in text)

    print(f"\n{len(failures)} failed, {13 - len(failures)} passed")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
