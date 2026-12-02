#!/usr/bin/env python3
"""v2 entry for "Apakah semua air sama?" — one-line answer writer.

The answer: rain is fresh, the sea is salty, your tears are salty —
all of it H2O, only what dissolves in it differs. Written to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set),
UTF-8 text with a trailing newline, file mode 0644.
"""

import os
import sys
from pathlib import Path

ANSWER = "Tidak. Hujan tawar, laut asin, air matamu asin \u2014 sama-sama H2O, yang beda hanya apa yang larut di dalamnya."

MAX_CHARS = 140


def resolve_output() -> Path:
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(base) / "entry.txt"


def run() -> int:
    line = ANSWER
    if line != line.strip() or "\n" in line or "\t" in line:
        print("line must be a single non-blank line", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print("line must be at most 140 characters", file=sys.stderr)
        return 1
    out = resolve_output()
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(line + "\n", encoding="utf-8")
    # Only the file this program created gets its mode set; the
    # output directory itself is grader-owned and is never chmodded.
    os.chmod(out, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
