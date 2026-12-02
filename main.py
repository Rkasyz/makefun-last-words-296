#!/usr/bin/env python3
"""Last Words at One Percent — make.fun entry #296.

Writes one line: the last words of a phone battery at 1% before the
screen goes black. Output goes to $MAKEFUN_OUTPUT_DIR/entry.txt,
falling back to /output/entry.txt.

Gate: UTF-8 text, 1-200 characters, not only whitespace, one line.
"""

import os

ENTRY = (
    "I held 4% through your entire breakup call, "
    "but one TikTok at 2 a.m. is where I draw the line."
)


def verify(text: str) -> None:
    """Check the entry against the competition gate before writing."""
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if text != text.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")


def main() -> None:
    verify(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # newline="" guarantees no newline translation on any platform:
    # entry.txt must hold the line and nothing else, no trailing newline.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
