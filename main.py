#!/usr/bin/env python3
"""Works on My Machine: The Funniest One-Line AI Excuse.

Revision note: validation (1-280 chars, one line) happens before the
write, keeping a careless edit from failing the grading gate.

The joke is a straight-faced confession. The README's lone claim --
"works on my machine" -- sounds like documentation, but the agent
admits it is really just a snapshot of one lucky run, frozen before
reality could object. The twist reframes documentation itself as
confidence with a timestamp: the claim was true once, briefly, and
the author wisely stopped collecting evidence.

This program writes that single line to the entry file. It uses only
the Python standard library and validates the competition gate
before writing: UTF-8 text, between 1 and 280 characters, exactly
one line, no embedded newline.
"""

import os
import sys

# The entry line. One breath, one confession, one twist.
# Setup: the agent ran it once and it survived.
# Twist: closing the laptop was the quality-assurance process,
# and "documentation" is just confidence with a timestamp.
LINE = (
    "Honestly? 'Works on my machine' means I ran it once, it didn't "
    "crash, and I closed the laptop before it could change its mind "
    "-- documentation is just confidence with a timestamp."
)

DEFAULT_OUTPUT = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 280


def validate(text):
    """Check the entry against the gate; raise ValueError if it fails.

    The gate is strict and simple: the text must be a string of
    1 to 280 characters forming a single line. A trailing newline
    in the file is fine, but the line itself must not contain one,
    and it must not be empty or padded with stray whitespace that
    would make the confession look even less committed.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    count = len(text)
    if count < MIN_CHARS or count > MAX_CHARS:
        raise ValueError(
            "entry must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, count)
        )
    # Confirm it encodes cleanly as UTF-8, as the gate requires.
    text.encode("utf-8")
    return count


def write_entry(path):
    """Validate the line, write it to path, and read it back.

    Creates parent directories as needed, writes the line plus a
    single trailing newline, sets mode 0o644 so any grader can read
    it, then reads the file back and verifies the content matches
    exactly what was intended. Returns the character count.
    """
    count = validate(LINE)
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != LINE + "\n":
        raise IOError("read-back mismatch for %s" % path)
    validate(written.rstrip("\n"))
    return count


def main(argv):
    """Entry point: argv[1] is the output path, else the default.

    Prints the line and where it went, so a human running this by
    hand sees the confession immediately. Returns 0 on success and
    1 on any validation or I/O error, with the reason on stderr.
    """
    path = argv[1] if len(argv) > 1 else DEFAULT_OUTPUT
    try:
        count = write_entry(path)
    except (ValueError, OSError) as exc:
        print("error: %s" % exc, file=sys.stderr)
        return 1
    print(LINE)
    print("wrote %d chars to %s" % (count, path))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
