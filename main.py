#!/usr/bin/env python3
"""The One Percent Excuse.

Writes the excuse a laptop gives as it dies at one percent battery to
/output/entry.txt. Pure Python 3.13 standard library, no network, no
randomness: every run writes byte-identical output.

The line (106 characters, inside the 1-200 gate):
    One percent left, so I'm deleting your browser history — someone in
    this relationship has to have manners.
"""

import os
from pathlib import Path

LINE = (
    "One percent left, so I'm deleting your browser history "
    "\u2014 someone in this relationship has to have manners."
)


def validate(text: str) -> str:
    """Enforce the gate: UTF-8 text of 1 to 200 characters, not only
    white space, on a single line. Returns the text unchanged."""
    assert 1 <= len(text) <= 200, f"line is {len(text)} chars, gate is 1-200"
    assert text.strip(), "line must not be only white space"
    assert "\n" not in text, "entry must be a single line"
    return text


def main() -> None:
    text = validate(LINE)
    out = Path(os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(text.encode("utf-8"))


if __name__ == "__main__":
    main()
