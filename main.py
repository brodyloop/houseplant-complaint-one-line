#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line -- make.fun entry.

The entry is one text message a houseplant sends its owner after a
week without water: a single line of at most 20 words. This program
writes that line to /output/entry.txt, where the sealed gate scorer
checks it (UTF-8, 1 to 140 characters) and the judge reads it.
"""

import os
from pathlib import Path

ENTRY = "Seven days, no water. I've begun composting myself out of spite, starting with the leaves you photograph."

MAX_CHARS = 140
MAX_WORDS = 20


def validate(text: str) -> list[str]:
    """Check the entry against the gate: 1-140 chars, at most 20 words,
    one line. Returns the word list so main() can report the counts."""
    if not text or text != text.strip():
        raise SystemExit("entry must be non-empty text with no leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(f"entry is {len(text)} chars, must be 1-{MAX_CHARS}")
    words = text.split()
    if len(words) > MAX_WORDS:
        raise SystemExit(f"entry is {len(words)} words, must be at most {MAX_WORDS}")
    return words


def main() -> None:
    words = validate(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {out_path} ({len(ENTRY)} chars, {len(words)} words)")


if __name__ == "__main__":
    main()
