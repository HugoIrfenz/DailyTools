import argparse
import csv
import io
import sys

p = argparse.ArgumentParser(description="Append a constant-value column to CSV records.")
p.add_argument("name")
p.add_argument("value")
a = p.parse_args()
try:
    if not a.name:
        raise ValueError("column name must not be empty")
    rows = csv.reader(io.StringIO(sys.stdin.buffer.read().decode("utf-8-sig"), newline=""), strict=True)
    header = next(rows, None)
    if header is None:
        raise ValueError("missing CSV header")
    if a.name in header:
        raise ValueError("column name already exists")
    output = io.StringIO(newline="")
    writer = csv.writer(output, lineterminator="\n")
    writer.writerow(header + [a.name])
    for row in rows:
        if len(row) != len(header):
            raise ValueError("record width differs from header")
        writer.writerow(row + [a.value])
    sys.stdout.buffer.write(output.getvalue().encode("utf-8"))
except (ValueError, UnicodeError, csv.Error, OSError) as exc:
    p.exit(2, "error: %s\n" % exc)
