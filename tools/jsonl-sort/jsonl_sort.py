#!/usr/bin/env python3
"""Sort JSON Lines objects by one top-level scalar field."""
import argparse
import json
import sys


def key_for(value):
    if value is None:
        return (0, "")
    if isinstance(value, bool):
        return (1, value)
    if isinstance(value, (int, float)):
        return (2, value)
    if isinstance(value, str):
        return (3, value)
    raise ValueError("sort field must be null, boolean, number, or string")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("field", help="required top-level object key")
    parser.add_argument("--reverse", action="store_true")
    args = parser.parse_args()
    rows = []
    try:
        for number, raw in enumerate(sys.stdin.buffer, 1):
            line = raw.decode("utf-8")
            if not line.strip():
                raise ValueError(f"line {number}: blank record")
            record = json.loads(line, parse_constant=lambda x: (_ for _ in ()).throw(ValueError(f"nonfinite number: {x}")))
            if not isinstance(record, dict) or args.field not in record:
                raise ValueError(f"line {number}: missing field or non-object record")
            rows.append((key_for(record[args.field]), raw))
        rows.sort(key=lambda row: row[0], reverse=args.reverse)
    except (UnicodeDecodeError, json.JSONDecodeError, ValueError) as exc:
        parser.exit(2, f"error: {exc}\n")
    for _, raw in rows:
        sys.stdout.buffer.write(raw if raw.endswith(b"\n") else raw + b"\n")


if __name__ == "__main__":
    main()
