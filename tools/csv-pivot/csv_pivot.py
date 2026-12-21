#!/usr/bin/env python3
"""Pivot a three-column CSV by key and category."""
import argparse
import csv
import io
import sys


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("key", help="row identifier column")
    parser.add_argument("category", help="output column name source")
    parser.add_argument("value", help="output cell value source")
    args = parser.parse_args()
    if len({args.key, args.category, args.value}) != 3:
        parser.error("key, category, and value columns must differ")
    try:
        text = sys.stdin.buffer.read().decode("utf-8-sig")
        reader = csv.reader(io.StringIO(text, newline=""), strict=True)
        header = next(reader, None)
        if header is None or not header or any(not name for name in header) or len(set(header)) != len(header):
            raise ValueError("CSV needs a nonempty, unique header")
        for name in (args.key, args.category, args.value):
            if name not in header:
                raise ValueError(f"missing column: {name}")
        ki, ci, vi = (header.index(name) for name in (args.key, args.category, args.value))
        groups = {}
        categories = []
        for number, row in enumerate(reader, 2):
            if len(row) != len(header):
                raise ValueError(f"record {number}: expected {len(header)} fields, got {len(row)}")
            key, category, value = row[ki], row[ci], row[vi]
            if not category or category == args.key:
                raise ValueError(f"record {number}: empty or conflicting category")
            if category not in categories:
                categories.append(category)
            cells = groups.setdefault(key, {})
            if category in cells:
                raise ValueError(f"record {number}: duplicate key/category pair")
            cells[category] = value
        out = io.StringIO(newline="")
        writer = csv.writer(out, lineterminator="\n")
        writer.writerow([args.key, *categories])
        for key, cells in groups.items():
            writer.writerow([key, *(cells.get(category, "") for category in categories)])
    except (UnicodeDecodeError, csv.Error, ValueError) as exc:
        parser.exit(2, f"error: {exc}\n")
    sys.stdout.buffer.write(out.getvalue().encode("utf-8"))


if __name__ == "__main__":
    main()
