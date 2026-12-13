#!/usr/bin/env python3
"""Entry text, assembled from its parts and written for judging."""
import os

PARTS = ('Log everything you do today, because', 'tomorrow you will not remember why', 'the code works, only that it does.')
SEPARATOR = ' '


def main():
    text = SEPARATOR.join(PARTS)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)
    print(text)


if __name__ == "__main__":
    main()
