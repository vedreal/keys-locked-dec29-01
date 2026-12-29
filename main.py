#!/usr/bin/env python3
"""Write the one-sentence excuse to /output/entry.txt."""

import os

SENTENCE = (
    "We locked ourselves inside because watching you put the groceries "
    "down and pat every pocket twice was the closest we've felt to being "
    "wanted all week."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
