import argparse
import csv
import sys

def main():
    parser = argparse.ArgumentParser(description="Count empty cells in each CSV column")
    parser.add_argument("file", nargs="?", default="-", help="CSV file (default: stdin)")
    args = parser.parse_args()
    try:
        source = sys.stdin if args.file == "-" else open(args.file, encoding="utf-8", newline="")
        try:
            reader = csv.reader(source, strict=True)
            header = next(reader, None)
            if not header or len(set(header)) != len(header):
                raise ValueError("missing or duplicate header")
            counts = [0] * len(header)
            total = 0
            for record, row in enumerate(reader, 2):
                if len(row) != len(header):
                    raise ValueError(f"record {record}: expected {len(header)} fields, got {len(row)}")
                total += 1
                for index, value in enumerate(row):
                    counts[index] += value == ""
            writer = csv.writer(sys.stdout, lineterminator="\n")
            writer.writerow(("column", "empty", "rows"))
            writer.writerows((name, count, total) for name, count in zip(header, counts))
        finally:
            if source is not sys.stdin:
                source.close()
        return 0
    except (OSError, UnicodeError, csv.Error, ValueError) as exc:
        print(f"csv-empty-count: {exc}", file=sys.stderr)
        return 2

if __name__ == "__main__":
    sys.exit(main())
