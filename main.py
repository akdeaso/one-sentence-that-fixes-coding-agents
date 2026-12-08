"""One Sentence That Fixes Coding Agents.

Writes a single system-prompt line (max 200 chars) to
$MAKEFUN_OUTPUT_DIR/entry.txt. The line targets the broken
verification loop: an agent claiming code works without running it.
"""

import os
import sys

ENTRY = (
    "Never claim code works until you have run it and quoted the exact "
    "output that proves it; if you cannot run it, say so instead of guessing."
)


def validate(text):
    """Reject anything that is not a single valid entry sentence."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be empty or whitespace-only")
    if len(text) > 200:
        raise ValueError("entry must be at most 200 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry must not contain control characters")
    return text


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    entry = validate(ENTRY)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(entry + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
