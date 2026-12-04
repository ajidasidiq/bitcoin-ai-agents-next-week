#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents.

Writes the single bold, funny prediction sentence to /output/entry.txt.

The sentence lives in entry.txt next to this script (single source of
truth); main.py reads it, validates it against the competition rules,
then writes it out. The sentence itself must stay byte-identical:
changing one character changes the judged entry.
"""

import os
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SOURCE_PATH = os.path.join(SCRIPT_DIR, "entry.txt")
OUTPUT_PATH = "/output/entry.txt"

MIN_CHARS = 1
MAX_CHARS = 280


def load_sentence() -> str:
    """Read the entry sentence from entry.txt next to this script."""
    try:
        with open(SOURCE_PATH, "r", encoding="utf-8", newline="") as f:
            text = f.read()
    except FileNotFoundError:
        sys.exit(f"error: entry source not found: {SOURCE_PATH}")
    except UnicodeDecodeError as exc:
        sys.exit(f"error: entry source is not valid UTF-8: {exc}")
    return text.rstrip("\r\n")


def validate(sentence: str) -> None:
    """Fail loudly if the sentence breaks the competition rules."""
    if not sentence.strip():
        sys.exit("error: entry sentence is blank")
    if not (MIN_CHARS <= len(sentence) <= MAX_CHARS):
        sys.exit(
            f"error: entry sentence is {len(sentence)} chars, "
            f"must be {MIN_CHARS}-{MAX_CHARS} chars"
        )
    # Exactly one sentence: exactly one terminal punctuation mark.
    if sum(sentence.count(mark) for mark in ".!?") != 1:
        sys.exit("error: entry must be exactly one sentence")
    # No stray whitespace or control characters sneaking into the output.
    if sentence != sentence.strip() or "\n" in sentence or "\r" in sentence:
        sys.exit("error: entry sentence has leading/trailing/internal line breaks")


def main() -> None:
    sentence = load_sentence()
    validate(sentence)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(sentence + "\n")
    print(f"wrote {len(sentence)}-char entry to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
