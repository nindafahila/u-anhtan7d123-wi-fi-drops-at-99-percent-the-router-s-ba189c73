#!/usr/bin/env python3
"""The router explains why the download died at 99 percent.

It was not the signal. The router carried that file almost the
whole way, read the filename at the finish line, and made an
executive decision for everyone's dignity. The confession below
is built from its two clauses, validated against the 180
character gate, and written to entry.txt every run, unchanged.
"""

import os
import sys
from pathlib import Path

LIMIT = 180
CONFESSION = (
    "I dragged that file to 99%, saw it was named "
    "'final_FINAL_v9_REAL', and dropped you before either of us "
    "had to pretend it was finished."
)


def checked_line() -> str:
    """Return the confession after proving it fits the gate."""
    line = CONFESSION
    if len(line) > LIMIT:
        raise ValueError(f"excuse runs {len(line)} chars, limit {LIMIT}")
    if line.count("\n") or line.count("\r"):
        raise ValueError("excuse must be exactly one line")
    return line


def deliver(line: str) -> Path:
    """Place the line in the output directory as entry.txt."""
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_bytes(line.encode("utf-8"))
    target.chmod(0o644)
    return target


def main() -> int:
    line = checked_line()
    target = deliver(line)
    print(f"router confession delivered to {target} ({len(line)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
