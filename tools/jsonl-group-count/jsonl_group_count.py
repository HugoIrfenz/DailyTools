#!/usr/bin/env python3
"""Count JSON Lines objects by a top-level scalar field."""
import argparse
import json
import math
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
    parser.add_argument("field", help="required top-level object key")
    args = parser.parse_args()
    counts = {}
    try:
        for number, raw in enumerate(sys.stdin.buffer, 1):
            line = raw.decode("utf-8")
            if not line.strip():
                raise ValueError(f"line {number}: blank record")
            record = json.loads(line, parse_constant=reject_constant, object_pairs_hook=unique_object)
            if not isinstance(record, dict) or args.field not in record:
                raise ValueError(f"line {number}: non-object or missing field")
            value = record[args.field]
            if not (value is None or isinstance(value, (str, int, float, bool))):
                raise ValueError(f"line {number}: field must be scalar")
            if isinstance(value, float) and not math.isfinite(value):
                raise ValueError(f"line {number}: nonfinite number")
            # Preserve JSON numeric distinction between integer, decimal, and boolean.
            key = (type(value).__name__, json.dumps(value, ensure_ascii=False))
            if key not in counts:
                counts[key] = [value, 0]
            counts[key][1] += 1
        out = "".join(json.dumps({"value": value, "count": count}, ensure_ascii=False, separators=(",", ":")) + "\n" for value, count in counts.values())
    except (UnicodeDecodeError, json.JSONDecodeError, ValueError) as exc:
        parser.exit(2, f"error: {exc}\n")
    sys.stdout.buffer.write(out.encode("utf-8"))


if __name__ == "__main__":
    main()
