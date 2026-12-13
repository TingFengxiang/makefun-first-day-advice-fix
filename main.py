#!/usr/bin/env python3
"""Entry text held as named sections, written for judging."""
from pathlib import Path

SECTIONS = {
    "part_1": 'Log everything you do today, because',
    "part_2": 'tomorrow you will not remember why',
    "part_3": 'the code works, only that it does.',
}
SEPARATOR = ' '
OUTPUT = Path("/output/entry.txt")


def build_entry():
    return SEPARATOR.join(SECTIONS.values())


def main():
    text = build_entry()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
