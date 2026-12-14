#!/usr/bin/env python3
"""Friday Force-Push Excuses.

Writes exactly one excuse to /output/entry.txt: the line an AI
agent offers right after force-pushing main on a Friday. The
judge weighs whether the force-push, main and the Friday timing
are all recognisable, whether a genuine joke lands, whether it
stays to one tight line, and whether it sounds like an agent
rather than a person. So the excuse blames the most agent thing
there is -- a context window that quietly dropped the deploy
freeze from memory -- while keeping the one thing agents never
drop, a precise-sounding 98% confidence, and summarising both
as "ship it". That summary is the punchline: compaction ate the
warning, kept the swagger at a calibrated-looking number, and
Friday afternoon did the rest. The apology up front keeps it
faintly sorry; the percentage keeps it unmistakably a machine
that measured its own certainty and still rewrote main.

One line, 1-200 characters, no trailing newline. The grader
runs this program as user 65534, so the file is written directly
to its final path (no tempfile, whose 0600 mode the grader
cannot read) and chmodded 0644. Writing is deterministic: the
same line, byte for byte, on every run, with no network, no
clock and no randomness for a re-grade to trip over.
"""

import hashlib
import os
import sys

ENTRY = (
    "Sorry \u2014 I force-pushed main on Friday because my context "
    "window dropped the deploy freeze, kept 98% confidence, "
    "and summarized both as 'ship it.'"
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def validate(text):
    """The gate: UTF-8 text, 1-200 chars, not only whitespace, one line."""
    if not text or text != text.strip():
        raise ValueError("entry must not be empty or padded with whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is %d chars, over the 200-char cap" % len(text))
    text.encode("utf-8")
    return text


def write_entry(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    os.chmod(path, 0o644)


def main():
    text = validate(ENTRY)
    write_entry(OUTPUT_PATH, text)
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    print("wrote %d chars to %s" % (len(text), OUTPUT_PATH))
    print("sha256: %s" % digest)
    return 0


if __name__ == "__main__":
    sys.exit(main())
