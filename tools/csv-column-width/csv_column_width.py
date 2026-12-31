import argparse
import csv
import sys

def main():
    p = argparse.ArgumentParser(description="Report maximum character length in each CSV column")
    p.add_argument("file", nargs="?", default="-")
    a = p.parse_args()
    try:
        with (sys.stdin if a.file == "-" else open(a.file, encoding="utf-8", newline="")) as source:
            rows = csv.reader(source, strict=True)
            header = next(rows, None)
            if header is None or len(set(header)) != len(header):
                raise ValueError("missing or duplicate header")
            widths = [0] * len(header)
            for number, row in enumerate(rows, 2):
                if len(row) != len(header):
                    raise ValueError(f"record {number}: expected {len(header)} fields, got {len(row)}")
                widths = [max(width, len(value)) for width, value in zip(widths, row)]
            out = csv.writer(sys.stdout)
            out.writerow(["column", "max_length"])
            out.writerows(zip(header, widths))
        return 0
    except (OSError, UnicodeError, csv.Error, ValueError) as exc:
        print(f"csv-column-width: {exc}", file=sys.stderr)
        return 2

if __name__ == "__main__":
    sys.exit(main())
