#!/usr/bin/env python3
"""Write one deadpan status update to /output/entry.txt."""

import os
from pathlib import Path

LINE = (
    "Status: my five-minute task is now old enough to have opinions, and "
    "its first opinion is that I should stop calling it a five-minute task."
)


def main() -> None:
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
