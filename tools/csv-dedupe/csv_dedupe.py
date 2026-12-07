import csv
import io
import sys

try:
    text = sys.stdin.buffer.read().decode("utf-8-sig")
    rows = csv.reader(io.StringIO(text, newline=""), strict=True)
    output = io.StringIO(newline="")
    writer = csv.writer(output, lineterminator="\n")
    header = next(rows, None)
    if header is not None:
        writer.writerow(header)
        seen = set()
        for row in rows:
            if len(row) != len(header):
                raise ValueError("record width differs from header")
            key = tuple(row)
            if key not in seen:
                writer.writerow(row)
                seen.add(key)
    sys.stdout.buffer.write(output.getvalue().encode("utf-8"))
except (ValueError, UnicodeError, csv.Error, OSError) as exc:
    sys.exit("error: " + str(exc))
