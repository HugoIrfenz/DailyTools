"""Extract a Python-style slice of Unicode code points."""
import argparse
import sys
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="UTF-8 file or - for stdin")
    parser.add_argument("--start", type=int)
    parser.add_argument("--stop", type=int)
    parser.add_argument("--step", type=int, default=1)
    args = parser.parse_args()
    if args.step == 0:
        parser.error("step must be nonzero")
    try:
        data = sys.stdin.buffer.read() if args.input == "-" else Path(args.input).read_bytes()
        text = data.decode("utf-8-sig")
        sys.stdout.buffer.write(text[slice(args.start, args.stop, args.step)].encode("utf-8"))
    except (OSError, UnicodeError) as error:
        parser.exit(1, f"text-slice: {error}\n")


if __name__ == "__main__":
    main()
