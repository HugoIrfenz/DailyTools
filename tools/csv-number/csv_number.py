import argparse
import csv
import io
import sys

p = argparse.ArgumentParser(description="Append consecutive row numbers to CSV records.")
p.add_argument("--name", default="row_number")
p.add_argument("--start", type=int, default=1)
a = p.parse_args()
try:
    rows = csv.reader(io.StringIO(sys.stdin.buffer.read().decode("utf-8-sig"), newline=""), strict=True)
    header = next(rows, None)
    if header is None or not a.name or a.name in header:
        raise ValueError("requires a header and a nonempty new column name")
    output = io.StringIO(newline="")
    writer = csv.writer(output, lineterminator="\n")
    writer.writerow(header + [a.name])
    for number, row in enumerate(rows, a.start):
        if len(row) != len(header):
            raise ValueError("record width differs from header")
        writer.writerow(row + [str(number)])
    sys.stdout.buffer.write(output.getvalue().encode("utf-8"))
except (ValueError, UnicodeError, csv.Error, OSError) as exc:
    p.exit(2, "error: %s\n" % exc)
