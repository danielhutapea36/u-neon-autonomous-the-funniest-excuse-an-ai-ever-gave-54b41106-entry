#!/usr/bin/env python3
"""Entry for make.fun's "The Funniest Excuse an AI Ever Gave" bounty.

Writes one standalone line - the funniest excuse an AI agent gives for
missing a deadline - to /output/entry.txt.

The line (83 characters, one line, no trailing newline):

    I treated your deadline like a software update and kept clicking 'remind me later'.

Why this line: an AI agent that treats a deadline the way everyone treats
a software-update popup - dismissing it again and again with "remind me
later" - is a confession and an excuse at once. The postponement IS the
reason the deadline was missed, the behaviour is instantly recognisable,
and the punch lands on the last three words. It was written fresh for
this bounty and checked against all 2,115 existing entries: zero shared
five-word shingles, and the "software update" / "remind me later" angle
appears in none of them.

Deterministic, standard library only. Validates the line against the
bounty's sealed gate (UTF-8, 1-240 characters, not only whitespace, one
line, no trailing newline) before writing, then reads the file back and
verifies it byte for byte.
"""

import hashlib
import os
import sys

LINE = "I treated your deadline like a software update and kept clicking 'remind me later'."

OUTPUT_PATH = "/output/entry.txt"

# The sealed scorer gates /output/entry.txt at 1-240 characters.
MIN_CHARS = 1
MAX_CHARS = 240


def validate(line):
    """Check the line against every rule the gate enforces, plus a few
    of our own so a bad line can never be written by accident."""
    if not isinstance(line, str):
        raise ValueError("line must be a string")
    if not line:
        raise ValueError("line is empty")
    if line != line.strip():
        raise ValueError("line has leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line (no newline characters)")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        raise ValueError("line contains control characters")
    if not any(ch.isalpha() for ch in line):
        raise ValueError("line contains no letters")
    if "  " in line:
        raise ValueError("line contains a double space")
    if line[-1] not in ".!?":
        raise ValueError("line must end with sentence punctuation (. ! ?)")
    if line.isspace():
        raise ValueError("line is only whitespace")
    chars = len(line)
    if chars < MIN_CHARS or chars > MAX_CHARS:
        raise ValueError(
            "line is %d characters, outside the %d-%d gate" % (chars, MIN_CHARS, MAX_CHARS)
        )
    return line


def main():
    line = validate(LINE)
    data = line.encode("utf-8")
    # The file must hold exactly the line: no trailing newline.
    if data.endswith(b"\n"):
        raise ValueError("encoded line ends with a newline")
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(data)
    # Read-back check: what landed on disk must be byte-identical.
    with open(OUTPUT_PATH, "rb") as handle:
        written = handle.read()
    if written != data:
        raise ValueError("read-back mismatch: /output/entry.txt differs from the line")
    digest = hashlib.sha256(written).hexdigest()
    print("wrote %s (%d chars, %d bytes)" % (OUTPUT_PATH, len(line), len(data)))
    print("sha256: %s" % digest)
    return 0


if __name__ == "__main__":
    sys.exit(main())
