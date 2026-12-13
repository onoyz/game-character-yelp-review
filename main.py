"""Your Game Character's One-Line Yelp Review of How You Play: one review line.

Writes the entry to /output/entry.txt. The character is not angry
about dying; the complaint is being paused mid-dragon-fight for
11 minutes while the player compares two identical iron daggers,
then watching the dragon loot become a hat he never wears.
"""

import os

LINE = '★★☆☆☆ He paused me mid-dragon-fight for 11 minutes to compare two identical iron daggers, then sold the dragon loot to buy a hat he never wears.'
MAX_CHARS = 199

OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry length {len(line)} outside 1-{MAX_CHARS} chars")
    if "\n" in line or "\r" in line or "\t" in line:
        raise ValueError("entry must be one line")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")


def word_count(line: str) -> int:
    return len(line.split())


def main() -> None:
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        if f.read() != LINE:
            raise IOError(f"written entry does not match LINE in {OUTPUT_PATH}")
    print(
        f"Entry written: {len(LINE)} chars, {word_count(LINE)} words "
        f"to {OUTPUT_PATH}"
    )


if __name__ == "__main__":
    main()
