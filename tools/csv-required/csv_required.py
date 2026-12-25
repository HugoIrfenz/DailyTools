#!/usr/bin/env python3
"""Report empty cells in required CSV columns without printing values."""
import argparse
import csv
import io
import json
import sys


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("columns", nargs="+", help="required header names")
    args = parser.parse_args()
    if len(set(args.columns)) != len(args.columns):
        parser.error("column names must be unique")
    try:
        reader = csv.reader(io.StringIO(sys.stdin.buffer.read().decode("utf-8-sig"), newline=""), strict=True)
        header = next(reader, None)
        if not header or any(not x for x in header) or len(set(header)) != len(header):
            raise ValueError("CSV needs a nonempty, unique header")
        indices = []
        for name in args.columns:
            if name not in header:
                raise ValueError(f"missing column: {name}")
            indices.append(header.index(name))
        missing = []
        rows = 0
        for rows, row in enumerate(reader, 1):
            if len(row) != len(header):
                raise ValueError(f"record {rows}: expected {len(header)} fields, got {len(row)}")
            for name, index in zip(args.columns, indices):
                if not row[index].strip():
                    missing.append({"row": rows, "column": name})
        result = {"rows": rows, "missing": missing}
    except (UnicodeDecodeError, csv.Error, ValueError) as exc:
        parser.exit(2, f"error: {exc}\n")
    sys.stdout.write(json.dumps(result, ensure_ascii=False) + "\n")
    if missing:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
