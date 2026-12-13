"""Grandma's scallion pancakes, the chipped-mug way.

Writes the single entry line to /output/entry.txt for the judge.
"""

import os

LINE = (
    "Grandma's scallion pancakes taste like home: pork fat from a chipped "
    "mug, each pressed with her ladle till the edges sizzle lacy and "
    "crisp, and she denies promising anyone the crispiest one."
)


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"entry line is {len(LINE)} characters, limit is 200")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)
    print(len(LINE), "characters")


if __name__ == "__main__":
    main()
