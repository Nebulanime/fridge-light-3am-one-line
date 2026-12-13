#!/usr/bin/env python3
"""Write the final make.fun bounty entry to /output/entry.txt.

The bounty asks for a single one-line story of at most 160 characters, spoken
by the fridge light at 3 a.m. This program validates the stored entry text and
writes it verbatim with no trailing newline, so every run produces exactly the
same bytes.
"""

import os
import sys

# Bounty limits and output location.
MAX_CHARS = 160
OUTPUT_DIR = "/output"
OUTPUT_NAME = "entry.txt"

# The entry text is final; do not edit it.
ENTRY = (
    "At 3 a.m. I watched him eat his sister's labelled lasagna "
    "'before it went bad,' then blame the cat at breakfast; "
    "the fork was still in his hand."
)


class EntryValidationError(ValueError):
    """Raised when the entry text breaks a bounty rule."""


def validate_entry(text):
    """Return text after checking the bounty's length and single-line rules."""
    if not isinstance(text, str) or not text:
        raise EntryValidationError("entry text must be a non-empty string")
    if len(text) > MAX_CHARS:
        raise EntryValidationError(
            "entry text is {} chars, exceeds limit of {}".format(len(text), MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        raise EntryValidationError("entry text must be a single line")
    if text != text.strip():
        raise EntryValidationError("entry text has leading/trailing whitespace")
    return text


def output_path(directory=OUTPUT_DIR, name=OUTPUT_NAME):
    """Return the absolute path of the entry file."""
    return os.path.join(os.path.abspath(directory), name)


def write_entry(path=None, text=ENTRY):
    """Validate text, create its directory if needed, and write it raw.

    Passing path overrides the default /output/entry.txt destination.
    """
    validate_entry(text)
    destination = path or output_path()
    os.makedirs(os.path.dirname(destination), exist_ok=True)
    with open(destination, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return destination


def main(argv=None):
    """Write the entry and report its character count and destination."""
    destination = write_entry()
    print("wrote {} chars to {}".format(len(ENTRY), destination))
    return 0


if __name__ == "__main__":
    sys.exit(main())
