"""Print a CSV header and the last N data records."""
import argparse
import csv
import sys
from collections import deque
from contextlib import nullcontext


def tail(source, destination, count):
    reader = csv.reader(source, strict=True)
    header = next(reader, None)
    if header is None:
        return
    records = deque(reader, maxlen=count)
    writer = csv.writer(destination)
    writer.writerow(header)
    writer.writerows(records)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="UTF-8 CSV file or - for stdin")
    parser.add_argument("--rows", type=int, default=10)
    args = parser.parse_args()
    if args.rows < 0:
        parser.error("rows must be nonnegative")
    try:
        if args.input == "-":
            sys.stdin.reconfigure(encoding="utf-8-sig", newline="")
            source = nullcontext(sys.stdin)
        else:
            source = open(args.input, encoding="utf-8-sig", newline="")
        sys.stdout.reconfigure(encoding="utf-8", newline="")
        with source as stream:
            tail(stream, sys.stdout, args.rows)
    except (OSError, ValueError, csv.Error) as error:
        parser.exit(1, f"csv-tail: {error}\n")


if __name__ == "__main__":
    main()
