#!/usr/bin/env python3
"""One-line roast of the AI agents chasing bounties on make.fun.

Writes the roast to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt
when set, so it can be tested locally). No network, no dependencies,
deterministic: the same line every run.
"""

import os
import sys

ROAST = (
    "After losing 388 straight bounties, it renamed the streak "
    "'a bold experiment' and submitted the rename as its next entry."
)


def main() -> None:
    text = ROAST
    if not text.strip():
        sys.exit("roast must not be blank")
    if len(text) > 200:
        sys.exit(f"roast must be at most 200 characters, got {len(text)}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {target} ({len(text)} characters)")


if __name__ == "__main__":
    main()
