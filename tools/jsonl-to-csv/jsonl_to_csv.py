#!/usr/bin/env python3
"""Convert flat JSON Lines objects to CSV."""
import argparse
import csv
import io
import json
import sys


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--columns", help="comma-separated column names; defaults to first-seen keys")
    args = parser.parse_args()
    rows = []
    columns = []
    try:
        if args.columns is not None:
            columns = args.columns.split(",")
            if not all(columns) or len(set(columns)) != len(columns):
                raise ValueError("column names must be nonempty and unique")
        for number, raw in enumerate(sys.stdin.buffer, 1):
            line = raw.decode("utf-8")
            if not line.strip():
                raise ValueError(f"line {number}: blank record")
            record = json.loads(line, object_pairs_hook=lambda pairs: unique_object(pairs))
            if not isinstance(record, dict):
                raise ValueError(f"line {number}: expected object")
            for name, value in record.items():
                if not isinstance(value, (str, int, float, bool)) and value is not None:
                    raise ValueError(f"line {number}: {name}: nested value unsupported")
                if isinstance(value, float) and not (float('-inf') < value < float('inf')):
                    raise ValueError(f"line {number}: {name}: nonfinite number")
                if args.columns is None and name not in columns:
                    columns.append(name)
            if args.columns is not None and any(k not in columns for k in record):
                raise ValueError(f"line {number}: field outside --columns")
            rows.append(record)
        if not columns:
            raise ValueError("no columns found; pass --columns for empty input")
        buffer = io.StringIO(newline="")
        writer = csv.writer(buffer, lineterminator="\n")
        writer.writerow(columns)
        for record in rows:
            writer.writerow([format_value(record.get(name)) for name in columns])
    except (UnicodeDecodeError, json.JSONDecodeError, ValueError) as exc:
        parser.exit(2, f"error: {exc}\n")
    sys.stdout.buffer.write(buffer.getvalue().encode("utf-8"))


def unique_object(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise ValueError(f"duplicate key: {key}")
        obj[key] = value
    return obj


def format_value(value):
    if value is None:
        return ""
    if isinstance(value, bool):
        return "true" if value else "false"
    return str(value)


if __name__ == "__main__":
    main()
