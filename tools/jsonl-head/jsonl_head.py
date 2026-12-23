#!/usr/bin/env python3
"""Copy the first N validated JSON Lines records."""
import argparse
import json
import sys


def nonnegative(value):
    number = int(value)
    if number < 0:
        raise argparse.ArgumentTypeError("count must be nonnegative")
    return number


def reject_constant(value):
    raise ValueError(f"nonfinite number: {value}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("count", type=nonnegative, help="number of records to emit")
    args = parser.parse_args()
    output = []
    try:
        for number in range(1, args.count + 1):
            raw = sys.stdin.buffer.readline()
            if not raw:
                break
            line = raw.decode("utf-8")
            if not line.strip():
                raise ValueError(f"line {number}: blank record")
            json.loads(line, parse_constant=reject_constant)
            output.append(raw if raw.endswith(b"\n") else raw + b"\n")
    except (UnicodeDecodeError, json.JSONDecodeError, ValueError) as exc:
        parser.exit(2, f"error: {exc}\n")
    sys.stdout.buffer.write(b"".join(output))


if __name__ == "__main__":
    main()
