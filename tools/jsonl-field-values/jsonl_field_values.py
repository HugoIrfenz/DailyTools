#!/usr/bin/env python3
"""Extract one top-level JSON Lines field as JSON Lines values."""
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
    parser.add_argument("field", help="required top-level key")
    args = parser.parse_args()
    output = []
    try:
        for number, raw in enumerate(sys.stdin.buffer, 1):
            line = raw.decode("utf-8")
            if not line.strip():
                raise ValueError(f"line {number}: blank record")
            record = json.loads(line, parse_constant=reject_constant, object_pairs_hook=unique_object)
            if not isinstance(record, dict) or args.field not in record:
                raise ValueError(f"line {number}: non-object or missing field")
            output.append(json.dumps(record[args.field], ensure_ascii=False, allow_nan=False, separators=(",", ":")) + "\n")
    except (UnicodeDecodeError, json.JSONDecodeError, ValueError) as exc:
        parser.exit(2, f"error: {exc}\n")
    sys.stdout.buffer.write("".join(output).encode("utf-8"))


if __name__ == "__main__":
    main()
