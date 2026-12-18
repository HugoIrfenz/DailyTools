import csv
import io
import json
import sys

try:
    reader = csv.reader(io.StringIO(sys.stdin.buffer.read().decode("utf-8-sig"), newline=""), strict=True)
    header = next(reader, [])
    result = "".join(json.dumps(name, ensure_ascii=False) + "\n" for name in header)
    sys.stdout.buffer.write(result.encode("utf-8"))
except (ValueError, UnicodeError, csv.Error, OSError) as exc:
    sys.exit("error: " + str(exc))
