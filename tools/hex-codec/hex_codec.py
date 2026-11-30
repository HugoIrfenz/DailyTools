"""Encode binary data as hex, or decode ASCII hex into binary."""
import argparse
import sys
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("encode", "decode"))
    parser.add_argument("input", help="file or - for stdin")
    args = parser.parse_args()
    try:
        data = sys.stdin.buffer.read() if args.input == "-" else Path(args.input).read_bytes()
        if args.mode == "encode":
            output = (data.hex() + "\n").encode("ascii")
        else:
            output = bytes.fromhex(data.decode("ascii"))
        sys.stdout.buffer.write(output)
    except (OSError, ValueError) as error:
        parser.exit(1, f"hex-codec: {error}\n")


if __name__ == "__main__":
    main()
