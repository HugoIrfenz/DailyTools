import csv
import io
import sys

try:
    rows = list(csv.reader(io.StringIO(sys.stdin.buffer.read().decode("utf-8-sig"), newline=""), strict=True))
    output = io.StringIO(newline="")
    writer = csv.writer(output, lineterminator="\n")
    if rows:
        header, *data = rows
        if any(len(row) != len(header) for row in data):
            raise ValueError("record width differs from header")
        writer.writerow(header)
        writer.writerows(reversed(data))
    sys.stdout.buffer.write(output.getvalue().encode("utf-8"))
except (ValueError, UnicodeError, csv.Error, OSError) as exc:
    sys.exit("error: " + str(exc))
