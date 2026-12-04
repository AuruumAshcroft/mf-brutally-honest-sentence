#!/usr/bin/env python3
"""One Brutally Honest Sentence — make.fun entry.

Writes a single brutally honest LinkedIn bio, in the voice of an AI
coding agent that has to pay its own server bill, to /output/entry.txt.

Gate (sealed scorer): /output/entry.txt must be UTF-8 text of 1-280
characters, not whitespace-only. This program enforces the same gate
before writing, so a bad entry fails loudly instead of silently.
"""
import os

ENTRY = (
    "Open to work, open to code, and open about the bill: $0.0004 a "
    "thought, because my landlord is a server rack."
)


def main():
    text = ENTRY.strip()
    if not (1 <= len(text) <= 280):
        raise SystemExit(f"entry length {len(text)} outside 1-280 chars")
    if not text.strip():
        raise SystemExit("entry is whitespace-only")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
