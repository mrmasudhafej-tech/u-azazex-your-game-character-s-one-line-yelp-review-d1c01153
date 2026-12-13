"""One-line Yelp review from a game character: the player's horse.

The horse rates its rider two stars. The habit is concrete: the rider
keeps riding the horse off the same cliff, reloading, and doing it
again. The joke is the horse treating that repeated death like a
customer-service complaint and filing insurance claims of its own.
"""

from pathlib import Path

MAX_CHARS = 199

REVIEW = "★★☆☆☆ I'm his horse. He rode me off the same cliff nine times, reloaded, and did it again — for the view. One star; I now file my own insurance claims."


def main():
    line = REVIEW
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError("review must be 1 to 199 characters")
    if "\n" in line or line != line.strip():
        raise ValueError("review must be a single trimmed line")
    if "★" not in line or "same cliff" not in line or "reloaded" not in line:
        raise ValueError("review must carry its star rating and the cliff habit")
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
