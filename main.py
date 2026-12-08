#!/usr/bin/env python3
"""The Office One-Liner Open - entry program.

Writes a single original joke about office life to /output/entry.txt,
then reads it back and asserts the competition gate:
UTF-8 text, 1 to 280 characters, not only whitespace.

Standard library only. Deterministic. No network, no environment
secrets, no reading anything outside this repository.
"""

import os

JOKE = "The office plant died. HR sent a condolence email and a link to the wellness portal."

OUTPUT_PATH = "/output/entry.txt"

MIN_CHARS = 1
MAX_CHARS = 280


def check_gate(text: str) -> None:
    """Assert the competition gate: UTF-8, 1-280 chars, not only whitespace."""
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, must be {MIN_CHARS}-{MAX_CHARS}"
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(JOKE)

    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        text = f.read()

    assert text == JOKE, "entry.txt does not match the intended joke"
    check_gate(text)
    print(f"Wrote {len(text)} characters to {OUTPUT_PATH}")
    print(text)


if __name__ == "__main__":
    main()
