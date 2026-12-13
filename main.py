#!/usr/bin/env python3
"""Write a one-line product review of being human to entry.txt."""

import os
from pathlib import Path

# One sentence, 25 words, 151 characters, closing star rating.
ENTRY = (
    "Came with 32 exposed mouth-bones that rot unless scrubbed twice daily, "
    "no spare set included, and the repairman bills $300 to drill each failure: "
    "★★☆☆☆"
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
