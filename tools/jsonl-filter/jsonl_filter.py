#!/usr/bin/env python3
"""Keep JSON Lines records whose top-level field equals a JSON value."""
import argparse
import json
import sys


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("field", help="top-level object key")
    parser.add_argument("value", help="JSON value to compare")
    parser.add_argument("--invert", action="store_true", help="keep nonmatching records")
    args = parser.parse_args()
    try:
        expected = json.loads(args.value, parse_constant=reject_constant)
    except (json.JSONDecodeError, ValueError) as exc:
        parser.error(f"invalid comparison JSON: {exc}")
    output = []
    try:
        for number, raw in enumerate(sys.stdin.buffer, 1):
            line = raw.decode("utf-8")
            if not line.strip():
                raise ValueError(f"line {number}: blank record")
            record = json.loads(line, parse_constant=reject_constant)
            if not isinstance(record, dict):
                raise ValueError(f"line {number}: expected object")
            matches = args.field in record and type(record[args.field]) is type(expected) and record[args.field] == expected
            if matches != args.invert:
                output.append(raw)
    except (UnicodeDecodeError, json.JSONDecodeError, ValueError) as exc:
        parser.exit(2, f"error: {exc}\n")
    for raw in output:
        sys.stdout.buffer.write(raw if raw.endswith(b"\n") else raw + b"\n")


def reject_constant(value):
    raise ValueError(f"nonfinite number: {value}")


if __name__ == "__main__":
    main()
