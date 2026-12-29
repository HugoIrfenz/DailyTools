#!/usr/bin/env python3
"""Extract one CSV column as plain UTF-8 lines."""
import argparse
import csv
import io
import sys


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("column", help="header name to extract")
    args = parser.parse_args()
    output = []
    try:
        data = sys.stdin.buffer.read().decode("utf-8-sig")
        reader = csv.reader(io.StringIO(data, newline=""), strict=True)
        header = next(reader, None)
        if not header or any(not name for name in header) or len(set(header)) != len(header):
            raise ValueError("CSV needs a nonempty, unique header")
        if args.column not in header:
            raise ValueError(f"missing column: {args.column}")
        index = header.index(args.column)
        for number, row in enumerate(reader, 1):
            if len(row) != len(header):
                raise ValueError(f"row {number}: expected {len(header)} fields, got {len(row)}")
            value = row[index]
            if "\r" in value or "\n" in value:
                raise ValueError(f"row {number}: multiline value cannot be emitted as one line")
            output.append(value + "\n")
    except (UnicodeDecodeError, csv.Error, ValueError) as exc:
        parser.exit(2, f"error: {exc}\n")
    sys.stdout.write("".join(output))


if __name__ == "__main__":
    main()
