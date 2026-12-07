#!/usr/bin/env python3
"""The Friday Ship Lie-Off — make.fun entry.

Writes one line (140 characters or fewer) to
$MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt), asserting the
competition gate inside the program itself: the text must be a single
line of 1-140 characters, not only whitespace.
"""

import os
import sys

LINE = (
    "If it breaks over the weekend, the alert goes to the team channel, "
    "and the team channel is fourteen people who aren't me."
)


def main() -> int:
    # The lie, exactly as it would arrive in a release-day chat.
    text = LINE.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, gate is 1-140"
    assert text.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {path}: {len(text)} characters")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
