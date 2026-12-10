import argparse
import csv
import io
import sys

p = argparse.ArgumentParser(description="Replace exact field values in one CSV column.")
p.add_argument("column")
p.add_argument("old")
p.add_argument("new")
a = p.parse_args()
try:
    rows = csv.reader(io.StringIO(sys.stdin.buffer.read().decode("utf-8-sig"), newline=""), strict=True)
    header = next(rows, None)
    if header is None or header.count(a.column) != 1:
        raise ValueError("column must occur exactly once in the header")
    index = header.index(a.column)
    output = io.StringIO(newline="")
    writer = csv.writer(output, lineterminator="\n")
    writer.writerow(header)
    for row in rows:
        if len(row) != len(header):
            raise ValueError("record width differs from header")
        if row[index] == a.old:
            row[index] = a.new
        writer.writerow(row)
    sys.stdout.buffer.write(output.getvalue().encode("utf-8"))
except (ValueError, UnicodeError, csv.Error, OSError) as exc:
    p.exit(2, "error: %s\n" % exc)
