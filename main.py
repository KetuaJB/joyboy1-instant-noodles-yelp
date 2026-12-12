#!/usr/bin/env python3.13
"""Instant-noodle Yelp review entry.

Writes one line (at most 199 characters) to /output/entry.txt: a Yelp-style
review spoken by a single pack of instant noodles about the person who keeps
boiling it at 2am instead of going to bed.
"""

import os

LINE = (
    "★★☆☆☆ Ambience: fridge light, 2:47am, yesterday's unwashed mug, "
    "third packet this week. He told my brother 'last one' on Tuesday. "
    "Five stars for loyalty, two for the man: I am evidence, not dinner."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
