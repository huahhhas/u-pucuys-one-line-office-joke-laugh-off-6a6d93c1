#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off entry.

Writes a single original office joke line to /output/entry.txt.
Python standard library only.
"""

import os

JOKE = "The office plants are thriving, which is suspicious \u2014 they\u2019re the only ones here getting regular feedback and sunlight."

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
