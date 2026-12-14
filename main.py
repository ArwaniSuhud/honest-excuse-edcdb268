#!/usr/bin/env python3
"""Write one honest excuse for a missed deadline to /output/entry.txt."""

import os

EXCUSE = (
    "I missed the deadline because I spent Monday in meetings about it, "
    "Tuesday recovering from Monday's meetings, and Wednesday "
    "discovering it was due Tuesday."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    line = EXCUSE.strip()
    if not 1 <= len(line) <= 280 or "\n" in line:
        raise ValueError("excuse must be a single line of 1-280 characters")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
