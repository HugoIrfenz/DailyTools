"""Remove CSV records whose fields are all empty or whitespace."""
import argparse
import csv
import sys
from contextlib import nullcontext


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="UTF-8 CSV file or - for stdin")
    parser.add_argument("--header", action="store_true", help="retain the first record unconditionally")
    args = parser.parse_args()
    try:
        if args.input == "-":
            sys.stdin.reconfigure(encoding="utf-8-sig", newline="")
            source = nullcontext(sys.stdin)
        else:
            source = open(args.input, encoding="utf-8-sig", newline="")
        sys.stdout.reconfigure(encoding="utf-8", newline="")
        with source as stream:
            reader = csv.reader(stream, strict=True)
            writer = csv.writer(sys.stdout)
            for index, row in enumerate(reader):
                if (args.header and index == 0) or any(field.strip() for field in row):
                    writer.writerow(row)
    except (OSError, ValueError, csv.Error) as error:
        parser.exit(1, f"csv-drop-empty: {error}\n")


if __name__ == "__main__":
    main()
