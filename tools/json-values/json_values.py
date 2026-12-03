"""Print each top-level JSON object value as one JSON line."""
import argparse
import json
import sys
from pathlib import Path


def pairs(items):
    result = {}
    for key, value in items:
        if key in result:
            raise ValueError(f"duplicate key: {key!r}")
        result[key] = value
    return result


def reject(value):
    raise ValueError(f"nonfinite constant: {value}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="UTF-8 JSON file or - for stdin")
    args = parser.parse_args()
    try:
        data = sys.stdin.buffer.read() if args.input == "-" else Path(args.input).read_bytes()
        value = json.loads(data.decode("utf-8-sig"), object_pairs_hook=pairs, parse_constant=reject)
        if not isinstance(value, dict):
            raise ValueError("expected a top-level object")
        output = [json.dumps(item, ensure_ascii=True, allow_nan=False) for item in value.values()]
        print("\n".join(output), end="\n" if output else "")
    except (OSError, ValueError, RecursionError) as error:
        parser.exit(1, f"json-values: {error}\n")


if __name__ == "__main__":
    main()
