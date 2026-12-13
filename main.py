"""Funniest One-Line Excuse: A 400-Line Config File to Print Hello World.

Writes the entry line to /output/entry.txt, byte-for-byte, with no
trailing newline, so the sealed scorer sees exactly one line of
1-300 characters. The line is 196 characters, well inside the gate.
"""

import os

ENTRY = (
    'It took 400 lines of config to print "Hello World" \u2014 '
    "398 of them were Stack Overflow answers I pasted without "
    "understanding, and one is a comment that just says "
    '"do not touch, it works (somehow)".'
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
