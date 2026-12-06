"""Quantum One-Liner Sprint entry.

A program that writes exactly one funny line, spoken by a quantum
computer, to /output/entry.txt. The joke is about the one thing
superposition promises and measurement takes away: every answer at
once, until you look at it.
"""

from pathlib import Path

LINE = "I ran one calculation and got every answer at once \u2014 then I measured it and got the one answer I didn't want."

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    """Write the one-liner to /output/entry.txt."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
