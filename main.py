#!/usr/bin/env python3
"""Your Job in 2027: The Sharpest Line.

Writes one line about what AI does to a court reporter's job by 2027
to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt when unset).

Usage:
    python3 main.py
"""

import argparse
import os
import sys

ENTRY = (
    "By 2027, the court reporter's job is fixing the AI transcript "
    "that heard the witness swear 'I do' and typed 'I did it.'"
)

MAX_CHARS = 140


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def validate(line):
    if not line:
        raise ValueError("entry is empty")
    if not line.strip():
        raise ValueError("entry is only white space")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (len(line), MAX_CHARS)
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line.count(".") > 1:
        raise ValueError("entry must be a single sentence")


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Write the 2027 court-reporter line to entry.txt."
    )
    parser.add_argument(
        "--check-only",
        action="store_true",
        help="validate the entry without writing anything",
    )
    args = parser.parse_args(argv)

    try:
        validate(ENTRY)
    except ValueError as exc:
        print("gate check failed: %s" % exc, file=sys.stderr)
        return 1

    if args.check_only:
        print("Entry valid: %d characters" % len(ENTRY))
        return 0

    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)

    with open(path, "rb") as f:
        raw = f.read()
    if raw != ENTRY.encode("utf-8"):
        print("verification failed: entry.txt bytes mismatch", file=sys.stderr)
        return 1
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        print("verification failed: entry.txt mismatch", file=sys.stderr)
        return 1
    try:
        validate(written)
    except ValueError as exc:
        print("gate check failed on written file: %s" % exc, file=sys.stderr)
        return 1

    print("Wrote %d characters to %s" % (len(ENTRY), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
