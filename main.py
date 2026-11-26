#!/usr/bin/env python3
"""One-Liner Laughs entry for make.fun competition
u-coral-404-one-liner-laughs-aa872d41.

Writes a single original one-line joke to <OUTPUT_DIR>/entry.txt
(default /output/entry.txt). Deterministic: the exact same bytes on
every run. Standard library only, no network.
"""

import os
from pathlib import Path

JOKE = "I started a band called 404 \u2014 we never show up, but everyone keeps searching for us."


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    # Create the output directory; never delete or remove it.
    output_dir.mkdir(parents=True, exist_ok=True)
    # One single line, no trailing newline: exactly the joke, nothing else.
    (output_dir / "entry.txt").write_text(JOKE, encoding="utf-8")


if __name__ == "__main__":
    main()
