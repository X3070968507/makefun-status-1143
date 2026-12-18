#!/usr/bin/env python3
"""Write one deadpan status update to /output/entry.txt."""

import os
from pathlib import Path

LINE = (
    "Day three update: the five-minute task is still going, and at this "
    "point I am less its agent than its long-term tenant."
)


def main() -> None:
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
