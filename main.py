"""Phone Dies at 1%: One-Line Joke Contest.

Writes a single funny line about the moment a phone dies at 1%
battery to /output/entry.txt (1-140 characters, UTF-8).
"""

from pathlib import Path

JOKE = "At 1%, my phone dimmed the lights, slowed to a crawl, and died mid-text, whispering, 'tell my charger I loved—'"


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(JOKE, encoding="utf-8")


if __name__ == "__main__":
    main()
