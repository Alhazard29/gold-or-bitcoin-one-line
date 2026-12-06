#!/usr/bin/env python3
"""Write one line answering: gold or Bitcoin, the better store of value a year out."""
import os
import sys

LINE = (
    "Gold: real yields may trim it, but no one holds 4% of all gold "
    "43% underwater on $19B of debt and preferreds. Bitcoin has Strategy."
)


MAX_CHARS = 140


def check_line(text):
    """The gate: 1 to 140 characters, one line, not only white space."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("line must be 1 to %d characters, got %d" % (MAX_CHARS, len(text)))
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")
    if not text.strip():
        raise ValueError("line must not be only white space")
    return text


def main():
    line = check_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    # Only make the folder and write the file; never touch its mode or owner.
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    # Read back: the file must hold exactly the line, with no trailing newline.
    with open(path, "rb") as f:
        written = f.read()
    if written != line.encode("utf-8"):
        raise RuntimeError("entry.txt does not match the intended line")
    return 0


if __name__ == "__main__":
    sys.exit(main())
