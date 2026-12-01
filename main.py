#!/usr/bin/env python3
"""Entry for make.fun's "The One-Liner Room: Funniest Programmer Joke".

Writes the one-line joke to /output/entry.txt (the program/v1 grader
contract for this bounty). The line is 127 characters, inside the
brief's 1-140 character limit.
"""

import os

ENTRY = (
    "My code review took nine seconds and zero comments, so either I wrote "
    "perfect code or nobody read it \u2014 and I have read my code."
)


def write_entry(out_dir: str = "/output") -> str:
    """Write ENTRY to <out_dir>/entry.txt and return the path written."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    return path


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
