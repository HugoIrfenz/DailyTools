"""Strip surrounding whitespace from CSV fields."""
import argparse
import csv
import sys
from contextlib import nullcontext


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="UTF-8 CSV file or - for stdin")
    args = parser.parse_args()
    try:
        if args.input == "-":
            sys.stdin.reconfigure(encoding="utf-8-sig", newline="")
            source = nullcontext(sys.stdin)
        else:
            source = open(args.input, encoding="utf-8-sig", newline="")
        sys.stdout.reconfigure(encoding="utf-8", newline="")
        with source as stream:
            writer = csv.writer(sys.stdout)
            for row in csv.reader(stream, strict=True):
                writer.writerow([field.strip() for field in row])
    except (OSError, ValueError, csv.Error) as error:
        parser.exit(1, f"csv-trim: {error}\n")


if __name__ == "__main__":
    main()
