"""Drama Queen Houseplant entry.

Writes one short line in the voice of a neglected houseplant to
/output/entry.txt, as required by the competition kit.
"""

from pathlib import Path


LINE = "You fed the sourdough, charged your phone, refilled the cat's fountain. 47 days, no water for me. I didn't die — I quit photosynthesis."


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
