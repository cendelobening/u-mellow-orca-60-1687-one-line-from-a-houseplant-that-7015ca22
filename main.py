#!/usr/bin/env python3
"""One line from a houseplant that has quietly given up.

The plant is done hoping for the watering can. It has rebranded
its decline as a seasonal choice and would like everyone, the
fern included, to go along with it.
"""

import os

MAX_LEN = 160
OUTPUT_PATH = "/output/entry.txt"


def entry_line():
    return (
        "You only water me when guests come over, so I call my yellow "
        "leaves 'autumn' now and let the fern believe I chose this."
    )


def write_entry(path, line):
    if not 1 <= len(line) <= MAX_LEN:
        raise ValueError(f"entry must be 1-{MAX_LEN} characters, got {len(line)}")
    if line.strip() != line or "\n" in line:
        raise ValueError("entry must be one clean line")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    os.chmod(path, 0o644)


def main():
    write_entry(OUTPUT_PATH, entry_line())


if __name__ == "__main__":
    main()
