#!/usr/bin/env python3
"""Convert a rectangular CSV table to a Markdown pipe table."""
import csv
import io
import sys


def cell(value):
    if "\r" in value or "\n" in value:
        raise ValueError("multiline fields are not supported")
    return value.replace("\\", "\\\\").replace("|", "\\|")


def main():
    try:
        data = sys.stdin.buffer.read().decode("utf-8-sig")
        reader = csv.reader(io.StringIO(data, newline=""), strict=True)
        header = next(reader, None)
        if not header or any(not name for name in header):
            raise ValueError("CSV needs a nonempty header")
        lines = ["| " + " | ".join(cell(x) for x in header) + " |", "| " + " | ".join("---" for _ in header) + " |"]
        for number, row in enumerate(reader, 1):
            if len(row) != len(header):
                raise ValueError(f"row {number}: expected {len(header)} fields, got {len(row)}")
            lines.append("| " + " | ".join(cell(x) for x in row) + " |")
    except (UnicodeDecodeError, csv.Error, ValueError) as exc:
        sys.exit(f"error: {exc}")
    sys.stdout.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
