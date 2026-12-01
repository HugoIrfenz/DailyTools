"""List top-level JSON object keys as JSON strings."""
import argparse
import json
import sys
from pathlib import Path


def object_pairs(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate object key: {key!r}")
        result[key] = value
    return result


def reject_constant(value):
    raise ValueError(f"invalid JSON constant: {value}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="UTF-8 JSON file or - for stdin")
    parser.add_argument("--sort", action="store_true")
    args = parser.parse_args()
    try:
        data = sys.stdin.buffer.read() if args.input == "-" else Path(args.input).read_bytes()
        value = json.loads(data.decode("utf-8-sig"), object_pairs_hook=object_pairs,
                           parse_int=str, parse_float=str, parse_constant=reject_constant)
        if not isinstance(value, dict):
            raise ValueError("expected a top-level object")
        keys = sorted(value) if args.sort else value
        for key in keys:
            print(json.dumps(key))
    except (OSError, ValueError, RecursionError) as error:
        parser.exit(1, f"json-keys: {error}\n")


if __name__ == "__main__":
    main()
