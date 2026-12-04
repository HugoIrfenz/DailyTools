"""Report Unicode code-point lengths of text lines as JSON Lines."""
import argparse
import json
import sys
from pathlib import Path

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="UTF-8 file or - for stdin")
    parser.add_argument("--over", type=int, default=-1, help="report only lengths greater than this value")
    args = parser.parse_args()
    if args.over < -1:
        parser.error("over must be at least -1")
    try:
        data = sys.stdin.buffer.read() if args.input == "-" else Path(args.input).read_bytes()
        for number, line in enumerate(data.decode("utf-8-sig").splitlines(), 1):
            if len(line) > args.over:
                print(json.dumps({"line": number, "length": len(line)}))
    except (OSError, UnicodeError) as error:
        parser.exit(1, f"line-lengths: {error}\n")

if __name__ == "__main__":
    main()
