"""Count parsed CSV records, optionally excluding a header."""
import argparse
import csv
import sys
from contextlib import nullcontext


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="UTF-8 CSV file or - for stdin")
    parser.add_argument("--header", action="store_true", help="exclude the first record")
    args = parser.parse_args()
    try:
        if args.input == "-":
            sys.stdin.reconfigure(encoding="utf-8-sig", newline="")
            source = nullcontext(sys.stdin)
        else:
            source = open(args.input, encoding="utf-8-sig", newline="")
        with source as stream:
            records = sum(1 for _ in csv.reader(stream, strict=True))
        print(max(0, records - int(args.header)))
    except (OSError, ValueError, csv.Error) as error:
        parser.exit(1, f"csv-row-count: {error}\n")


if __name__ == "__main__":
    main()
