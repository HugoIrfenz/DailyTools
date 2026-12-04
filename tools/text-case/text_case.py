"""Change Unicode letter case in UTF-8 text."""
import argparse
import sys
from pathlib import Path

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("upper", "lower", "casefold", "swapcase"))
    parser.add_argument("input", help="UTF-8 file or - for stdin")
    args = parser.parse_args()
    try:
        data = sys.stdin.buffer.read() if args.input == "-" else Path(args.input).read_bytes()
        text = data.decode("utf-8-sig")
        sys.stdout.buffer.write(getattr(text, args.mode)().encode("utf-8"))
    except (OSError, UnicodeError) as error:
        parser.exit(1, f"text-case: {error}\n")

if __name__ == "__main__":
    main()
