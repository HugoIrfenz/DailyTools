"""Print the signed calendar-day difference between two ISO dates."""
import argparse
from datetime import date


def iso_date(raw):
    try:
        value = date.fromisoformat(raw)
        if value.isoformat() == raw:
            return value
    except ValueError:
        pass
    raise argparse.ArgumentTypeError("expected YYYY-MM-DD")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("start", type=iso_date)
    parser.add_argument("end", type=iso_date)
    args = parser.parse_args()
    print((args.end - args.start).days)


if __name__ == "__main__":
    main()
