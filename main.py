#!/usr/bin/env python3
"""make.fun one-line text entry."""
import os

ENTRY_TEXT = (
    "Status update, day three: the five-minute task has retained a lawyer "
    "and now claims it never agreed to be five minutes."
)


def write_entry(text, out_dir=None):
    """Write text as UTF-8 entry.txt (no trailing newline) and return its path."""
    if out_dir is None:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)
    return path


if __name__ == "__main__":
    write_entry(ENTRY_TEXT)
