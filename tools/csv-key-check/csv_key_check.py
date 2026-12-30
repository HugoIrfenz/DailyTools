#!/usr/bin/env python3
"""Report repeated CSV keys by physical record number."""

import argparse
import csv
import sys


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("columns", nargs="+", help="header names that form the key")
    parser.add_argument("--file", default="-", help="CSV file (default: stdin)")
    args = parser.parse_args(argv)
    if len(set(args.columns)) != len(args.columns):
        parser.error("key columns must be distinct")
    try:
        source = sys.stdin if args.file == "-" else open(args.file, newline="", encoding="utf-8")
    except OSError as exc:
        print(f"csv-key-check: {exc}", file=sys.stderr)
        return 2
    try:
        reader = csv.reader(source)
        header = next(reader, None)
        if header is None:
            raise ValueError("CSV has no header")
        if len(set(header)) != len(header):
            raise ValueError("CSV header contains duplicate names")
        missing = [name for name in args.columns if name not in header]
        if missing:
            raise ValueError("missing column: " + ", ".join(missing))
        positions = [header.index(name) for name in args.columns]
        seen = {}
        duplicate = False
        for record, row in enumerate(reader, 2):
            if len(row) != len(header):
                raise ValueError(f"record {record}: expected {len(header)} fields, got {len(row)}")
            key = tuple(row[i] for i in positions)
            if key in seen:
                print(f"record {record}: duplicate of record {seen[key]}")
                duplicate = True
            else:
                seen[key] = record
        return 1 if duplicate else 0
    except (OSError, UnicodeError, csv.Error, ValueError) as exc:
        print(f"csv-key-check: {exc}", file=sys.stderr)
        return 2
    finally:
        if source is not sys.stdin:
            source.close()


if __name__ == "__main__":
    sys.exit(main())
