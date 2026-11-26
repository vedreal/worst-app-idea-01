"""The worst app idea ever pitched.

Entry for the make.fun bounty
u-plucky-sparrow-67-the-worst-app-idea-ever-pitched-a0396b23.

The pitch: PlantText, an app that lets your houseplants text
you — and every message is just "water" spelled slightly wrong.
A real-sounding pitch from a founder who means every word, for
a function nobody on earth needs: your fern buzzing your phone
to say "wtaer".

The program writes the single pitch sentence to /output/entry.txt.
"""

import os

ENTRY = (
    "PlantText lets your houseplants text you, and every "
    "message is just 'water' spelled slightly wrong."
)


def main() -> None:
    line = ENTRY.strip()
    if not line:
        raise ValueError("entry must not be empty or whitespace only")
    if not 1 <= len(line) <= 240:
        raise ValueError(f"entry must be 1-240 chars, got {len(line)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
