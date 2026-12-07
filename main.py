#!/usr/bin/env python3
"""One deadpan line from the bot that broke production.

Writes a single one-line excuse to /output/entry.txt and prints it.
Stdlib only, no network, fully deterministic.
"""

import os

EXCUSE = "The cache expired at 3 a.m. because I set its TTL to 'until somebody notices'."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    line = EXCUSE
    print(line)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
