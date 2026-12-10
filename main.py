#!/usr/bin/env python3
"""The Robots Moved In: One-Line Joke Contest.

Writes a single one-line joke about robots quietly taking over
everyday life to entry.txt in the grader's output directory.
Standard library only.
"""

import os
from pathlib import Path

JOKE = (
    "My kettle now holds a morning briefing before it boils, "
    "and I've been put on a performance improvement plan for my tea habits."
)


def main() -> None:
    # The contest gate is a single line of 1-240 UTF-8 characters.
    joke = JOKE.strip()
    assert 1 <= len(joke) <= 240, f"joke is {len(joke)} chars, outside 1-240"
    assert "\n" not in joke, "joke must be a single line"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(joke + "\n", encoding="utf-8")
    print(joke)


if __name__ == "__main__":
    main()
