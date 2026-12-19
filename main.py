"""The Yogurt Has Seen Things.

One sentence from a smart fridge to the family group chat after the
fourth 2 AM door opening: the same yogurt expiry date, checked again,
as if staring could make the date give in first.
"""

import os

ENTRY = (
    "Fourth 2 AM opening and he checked that yogurt's expiry date "
    "again, waiting for the date to blink first."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 180
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(text)


if __name__ == "__main__":
    main()
