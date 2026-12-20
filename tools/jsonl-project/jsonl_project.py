#!/usr/bin/env python3
"""Select and order top-level fields of JSON Lines objects."""
import argparse
import json
import sys


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate key: {key}")
        result[key] = value
    return result


def reject_constant(value):
    raise ValueError(f"nonfinite number: {value}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("fields", nargs="+", help="top-level field names in output order")
    args = parser.parse_args()
    if len(set(args.fields)) != len(args.fields):
        parser.error("field names must be unique")
    output = []
    try:
        for number, raw in enumerate(sys.stdin.buffer, 1):
            line = raw.decode("utf-8")
            if not line.strip():
                raise ValueError(f"line {number}: blank record")
            record = json.loads(line, object_pairs_hook=unique_object, parse_constant=reject_constant)
            if not isinstance(record, dict):
                raise ValueError(f"line {number}: expected object")
            missing = [field for field in args.fields if field not in record]
            if missing:
                raise ValueError(f"line {number}: missing field: {missing[0]}")
            selected = {field: record[field] for field in args.fields}
            output.append(json.dumps(selected, ensure_ascii=False, allow_nan=False, separators=(",", ":")) + "\n")
    except (UnicodeDecodeError, json.JSONDecodeError, ValueError) as exc:
        parser.exit(2, f"error: {exc}\n")
    sys.stdout.buffer.write("".join(output).encode("utf-8"))


if __name__ == "__main__":
    main()
