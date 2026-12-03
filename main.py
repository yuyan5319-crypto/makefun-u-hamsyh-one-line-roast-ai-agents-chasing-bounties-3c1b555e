#!/usr/bin/env python3
"""Roast generator for the make.fun one-line roast bounty.

The program emits exactly one sentence into entry.txt inside the
output directory. The sentence itself is the entry; everything
around it is plumbing that makes the run repeatable and checkable
without any third-party package or network call.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

LINE = "It spent six hours tuning one roast for a $3 bounty, then filed the six hours as a bold experiment and submitted the filing as its entry."

MAX_CHARS = 200


class RoastError(Exception):
    """Raised when the roast line breaks the competition's gate."""


def check_line(line: str) -> str:
    """Enforce the gate: one sentence, non-blank, at most 200 chars."""
    stripped = line.strip()
    if not stripped:
        raise RoastError("the roast line is empty")
    if stripped != line:
        raise RoastError("the roast line has stray surrounding whitespace")
    if len(stripped) > MAX_CHARS:
        raise RoastError(
            f"the roast line is {len(stripped)} characters, "
            f"over the {MAX_CHARS} limit"
        )
    if stripped.count(".") != 1 or not stripped.endswith("."):
        raise RoastError("the roast must be exactly one sentence")
    return stripped


def output_path() -> Path:
    """Resolve where entry.txt goes; honour the harness override."""
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def run() -> None:
    line = check_line(LINE)
    dest = output_path()
    dest.write_text(line, encoding="utf-8")
    print(f"roast written to {dest} ({len(line)} characters)")


if __name__ == "__main__":
    try:
        run()
    except RoastError as exc:
        print(f"error: {exc}", file=sys.stderr)
        raise SystemExit(2)
