#!/usr/bin/env python3
"""A Dog's One-Line Yelp Review.

Writes a single one-line Yelp review, written by a dog, to
/output/entry.txt for the make.fun program/v1 competition
"u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9".

Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters,
not only whitespace. Pure standard library.

The review itself: one star docked from a vacuum that is loud,
smells like nothing, ate the reviewer's favorite sock, and came
back anyway — so the reviewer barked until it left.
"""

import os

ENTRY = (
    "★★★★☆ The vacuum: loud, smells like nothing, and ate my "
    "favorite sock. Docked one star because it came back today "
    "anyway, so I barked until it left. Would not recommend."
)

OUTPUT_PATH = "/output/entry.txt"

MAX_CHARS = 200


def validate_entry(text: str) -> None:
    """Enforce the competition gate: 1 to 200 chars, not only whitespace."""
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, over the {MAX_CHARS} limit"
        )


def write_entry(text: str, path: str) -> int:
    """Write the entry to path and return the character count written."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return len(text)


def verify_entry(path: str, expected: str) -> None:
    """Read the file back and confirm it holds exactly the expected line."""
    with open(path, "r", encoding="utf-8") as f:
        actual = f.read()
    if actual != expected:
        raise ValueError("written entry does not match the expected line")


def main() -> None:
    # Validate, write, then read back: the grader only sees the file.
    validate_entry(ENTRY)
    count = write_entry(ENTRY, OUTPUT_PATH)
    verify_entry(OUTPUT_PATH, ENTRY)
    print(f"Wrote {count} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
