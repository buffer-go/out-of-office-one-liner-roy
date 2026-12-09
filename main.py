#!/usr/bin/env python3
"""Out-of-Office One-Liner Showdown entry.

Writes one short out-of-office line to /output/entry.txt.
The line: a warm, human auto-reply with a dry laugh and a specific
voice -- a holiday of excellent cake and no meetings, with the
reader's email promised a slice too.
"""

import os

LINE = "I'm away until Monday, somewhere with excellent cake and no meetings \u2014 your email gets a slice too."


def main():
    # The gate needs 1-120 UTF-8 characters, one line, not only whitespace.
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 120, f"entry is {len(LINE)} chars, must be 1-120"
    assert LINE.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    # Write bytes with no trailing newline so the file is exactly the line.
    with open("/output/entry.txt", "wb") as f:
        f.write(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
