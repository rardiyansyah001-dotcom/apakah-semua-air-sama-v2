#!/usr/bin/env python3
"""Apakah semua air sama? — one-line answer writer (v2).

Writes the single-line Indonesian answer to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when that is set), as UTF-8 text
with a trailing newline, mode 0644.
"""

import os
from pathlib import Path

LINE = "Tidak. Hujan tawar, laut asin, air matamu asin \u2014 sama-sama H2O, yang beda hanya apa yang larut di dalamnya."


def output_dir() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    if "\n" in LINE or "\t" in LINE or not LINE.strip():
        raise SystemExit("line must be a single non-blank line")
    if len(LINE) > 140:
        raise SystemExit("line must be at most 140 characters")
    target = output_dir() / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
