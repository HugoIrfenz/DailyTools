#!/usr/bin/env python3
"""Print the last N validated JSON Lines records."""
import argparse
import collections
import json
import sys


def count_arg(value):
    try:
        n = int(value)
    except ValueError:
        raise argparse.ArgumentTypeError("count must be an integer")
    if n < 0:
        raise argparse.ArgumentTypeError("count must be nonnegative")
    return n


def reject_constant(value):
    raise ValueError(f"nonfinite number: {value}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("count", type=count_arg)
    args = parser.parse_args()
    recent = collections.deque(maxlen=args.count or 1)
    try:
        for number, raw in enumerate(sys.stdin.buffer, 1):
            line = raw.decode("utf-8")
            if not line.strip():
                raise ValueError(f"line {number}: blank record")
            json.loads(line, parse_constant=reject_constant)
            if args.count:
                recent.append(raw if raw.endswith(b"\n") else raw + b"\n")
    except (UnicodeDecodeError, json.JSONDecodeError, ValueError) as exc:
        parser.exit(2, f"error: {exc}\n")
    sys.stdout.buffer.write(b"".join(recent) if args.count else b"")


if __name__ == "__main__":
    main()
