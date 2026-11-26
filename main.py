#!/usr/bin/env python3
"""Out-of-office joke for the Make the AI Judge Laugh bounty.

Writes one 130-character joke line to /output/entry.txt and exits.
The program reads nothing, fetches nothing, and writes nothing else.
"""

import os

JOKE = (
    "My out-of-office reply says I'll respond when I return \u2014 "
    "I've been back every morning for three years and still haven't responded."
)

EXPECTED_CHARS = 130
OUT_PATH = "/output/entry.txt"


def joke_line():
    """Return the joke line, refusing to continue if its length drifts."""
    line = JOKE.strip()
    if "\n" in line or "\r" in line:
        raise SystemExit("joke line must be a single line")
    if len(line) != EXPECTED_CHARS:
        raise SystemExit(
            "joke line is %d characters, expected %d" % (len(line), EXPECTED_CHARS)
        )
    return line


def main():
    os.umask(0o022)
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    line = joke_line()
    with open(OUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    # The grader collects the output as another user, so the file itself
    # must be world-readable. The directory is the harness's, never chmod it.
    os.chmod(OUT_PATH, 0o644)


if __name__ == "__main__":
    main()
