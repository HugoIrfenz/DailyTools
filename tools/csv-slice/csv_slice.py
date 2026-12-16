import argparse
import csv
import io
import sys

p = argparse.ArgumentParser(description="Slice CSV data records, retaining the header.")
p.add_argument("--start", type=int)
p.add_argument("--stop", type=int)
p.add_argument("--step", type=int, default=1)
a = p.parse_args()
if a.step == 0:
    p.error("step must not be zero")
try:
    rows = list(csv.reader(io.StringIO(sys.stdin.buffer.read().decode("utf-8-sig"), newline=""), strict=True))
    out = io.StringIO(newline="")
    writer = csv.writer(out, lineterminator="\n")
    if rows:
        header, *data = rows
        if any(len(row) != len(header) for row in data):
            raise ValueError("record width differs from header")
        writer.writerow(header)
        writer.writerows(data[slice(a.start, a.stop, a.step)])
    sys.stdout.buffer.write(out.getvalue().encode("utf-8"))
except (ValueError, UnicodeError, csv.Error, OSError) as exc:
    p.exit(2, "error: %s\n" % exc)
