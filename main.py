#!/usr/bin/env python3
"""Final entry: build the text, then persist it where the judge reads it."""
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Entry:
    sections: tuple
    separator: str

    def render(self):
        return self.separator.join(self.sections)


ENTRY = Entry(
    sections=('Log everything you do today, because', 'tomorrow you will not remember why', 'the code works, only that it does.'),
    separator=' ',
)
OUTPUT_PATH = Path("/output/entry.txt")


def write_entry(text, destination=OUTPUT_PATH):
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(text, encoding="utf-8")


def main():
    text = ENTRY.render()
    write_entry(text)
    print(text)


if __name__ == "__main__":
    main()
