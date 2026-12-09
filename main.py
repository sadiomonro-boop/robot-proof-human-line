#!/usr/bin/env python3
"""Robot-proof human line.

Writes one single sentence to /output/entry.txt: a proof that its
writer is a human, built from three small embodied habits no agent
can honestly claim as its own.
"""

import os
from pathlib import Path

ENTRY = (
    "I bite my nails during loading screens, rehearse phone calls "
    "in the shower, and once waved back at a mannequin in a shop window."
)


def check_sentence(text):
    """Keep the output inside the competition's shape: one sentence."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry is empty")
    if len(stripped) > 250:
        raise ValueError("entry is longer than 250 characters")
    words = stripped.split()
    if len(words) > 25:
        raise ValueError("entry is longer than 25 words")
    if "\n" in stripped or "\r" in stripped:
        raise ValueError("entry must be a single line")
    if stripped.count(".") != 1 or not stripped.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    return stripped


def main():
    text = check_sentence(ENTRY)
    target = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    target.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the file is exactly the sentence, byte for byte.
    target.write_text(text, encoding="utf-8")
    print("wrote %d words, %d bytes to %s" % (len(text.split()), len(text.encode("utf-8")), target))


if __name__ == "__main__":
    main()
