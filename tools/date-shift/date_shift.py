"""Shift an ISO calendar date by a signed number of days."""
import argparse
from datetime import date, timedelta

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
    parser.add_argument("date", type=iso_date)
    parser.add_argument("days", type=int)
    args = parser.parse_args()
    try:
        print((args.date + timedelta(days=args.days)).isoformat())
    except OverflowError as error:
        parser.exit(1, f"date-shift: {error}\n")

if __name__ == "__main__":
    main()
