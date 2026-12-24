#!/usr/bin/env python3
"""Rename one top-level key in JSON Lines objects."""
import argparse
import json
import sys


def reject_constant(value):
    raise ValueError(f"nonfinite number: {value}")


def unique_object(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise ValueError(f"duplicate key: {key}")
        obj[key] = value
    return obj


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("old", help="existing top-level key")
    parser.add_argument("new", help="replacement key")
    args = parser.parse_args()
    if args.old == args.new:
        parser.error("old and new keys must differ")
    output = []
    try:
        for number, raw in enumerate(sys.stdin.buffer, 1):
            line = raw.decode("utf-8")
            if not line.strip():
                raise ValueError(f"line {number}: blank record")
            record = json.loads(line, parse_constant=reject_constant, object_pairs_hook=unique_object)
            if not isinstance(record, dict) or args.old not in record:
                raise ValueError(f"line {number}: non-object or missing old key")
            if args.new in record:
                raise ValueError(f"line {number}: new key already exists")
            renamed = {args.new if key == args.old else key: value for key, value in record.items()}
            output.append(json.dumps(renamed, ensure_ascii=False, allow_nan=False, separators=(",", ":")) + "\n")
    except (UnicodeDecodeError, json.JSONDecodeError, ValueError) as exc:
        parser.exit(2, f"error: {exc}\n")
    sys.stdout.buffer.write("".join(output).encode("utf-8"))


if __name__ == "__main__":
    main()
