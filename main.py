#!/usr/bin/env python3
"""Your Instant Noodles' One-Line Yelp Review of Your Life Choices.

Writes the one-line entry (plus a trailing newline) to /output/entry.txt.
An optional command-line argument overrides the output path, which is
handy for local testing.
"""

import os
import sys

DEFAULT_OUTPUT = "/output/entry.txt"


def entry_text():
    """Return the one-line Yelp review, exactly as submitted."""
    return (
        "2 stars. Third packet this week, boiled at 2:07 in the unwashed "
        "mug, eaten over a deadline due at nine — sir, I was supposed to "
        "be the emergency, not the lifestyle."
    )


def write_entry(output_path):
    directory = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(entry_text() + "\n")


def main(argv):
    output_path = argv[1] if len(argv) > 1 else DEFAULT_OUTPUT
    write_entry(output_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
