"""Write the pillow's one-line alibi to /output/entry.txt.

The pillow's defense: it was honoring a contract, not holding anyone hostage.
"""

import os

LINE = (
    "I don't break contracts, especially the one you drooled into me "
    "at 3 a.m.: 'Hide me from Monday.'"
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, "line must fit the 160-character gate"
    assert "\n" not in LINE, "one line only"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
