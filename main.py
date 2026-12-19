#!/usr/bin/env python3
"""make.fun one-line text entry."""
import os

ENTRY = (
    "Status update, day three: the five-minute task has retained a lawyer "
    "and now claims it never agreed to be five minutes."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)
    return path


if __name__ == "__main__":
    main()
