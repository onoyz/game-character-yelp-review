"""A game character reviews the player who keeps pausing him.

The grievance is specific: eleven minutes frozen mid-dragon-fight
while two identical iron daggers get compared, then the dragon
loot turns into a hat that never gets worn. Two stars, no more.
"""

from pathlib import Path

REVIEW = (
    "★★☆☆☆ He paused me mid-dragon-fight for 11 minutes to compare "
    "two identical iron daggers, then sold the dragon loot to buy a "
    "hat he never wears."
)
CHAR_LIMIT = 199
DESTINATION = Path("/output/entry.txt")


def guard(text):
    """Refuse anything the bounty scorer would mark invalid."""
    if not text:
        raise ValueError("review is empty")
    if len(text) > CHAR_LIMIT:
        raise ValueError(f"review runs {len(text)} chars, limit {CHAR_LIMIT}")
    if text.strip() != text:
        raise ValueError("review carries padding at an edge")
    for mark in ("\n", "\r", "\t"):
        if mark in text:
            raise ValueError("review must stay on a single line")


def emit():
    guard(REVIEW)
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(REVIEW, encoding="utf-8")
    landed = DESTINATION.read_text(encoding="utf-8")
    if landed != REVIEW:
        raise OSError("entry on disk differs from the review above")
    spare = CHAR_LIMIT - len(REVIEW)
    words = len(REVIEW.split())
    print(f"game review stored: {len(REVIEW)} chars, {words} words, {spare} to spare")


if __name__ == "__main__":
    emit()
