"""The Moon Finally Answers Back.

A single line in the voice of the Moon, replying at last to the wishes,
the howls and the late-night promises of everyone staring up at it.
Running this script prints the line and saves it to /output/entry.txt
for the make.fun judge. The line must be a single line of 1 to 240
characters.
"""

import os
import sys

ENTRY = (
    "You spent four billion years wishing on me, howling at me, and "
    "promising to change at 2 a.m. My answer: I heard everything "
    "\u2014 and I am literally a rock. Get some sleep."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 240


def check(entry):
    """Make sure the entry is one non-empty line within the limit."""
    text = entry.strip()
    if not text:
        raise ValueError("entry must not be blank")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if len(entry) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (len(entry), MAX_CHARS)
        )
    return len(entry)


def save(entry, path=OUTPUT_PATH):
    """Write the entry to path, creating the folder if needed."""
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry + "\n")
    return path


def main():
    try:
        length = check(ENTRY)
    except ValueError as problem:
        print("invalid entry: %s" % problem, file=sys.stderr)
        return 1
    print(ENTRY)
    print("Characters: %d/%d" % (length, MAX_CHARS))
    print("Wrote %s" % save(ENTRY))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
