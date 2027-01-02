import argparse
import json
import sys
from collections import Counter

def main():
    p = argparse.ArgumentParser(description="Count null values for top-level JSON Lines keys")
    p.add_argument("file", nargs="?", default="-", help="JSONL file (default: stdin)")
    args = p.parse_args()
    present, nulls = Counter(), Counter()
    try:
        source = sys.stdin if args.file == "-" else open(args.file, encoding="utf-8")
        try:
            for number, line in enumerate(source, 1):
                try:
                    item = json.loads(line)
                except json.JSONDecodeError as exc:
                    raise ValueError(f"line {number}: invalid JSON: {exc.msg}") from exc
                if not isinstance(item, dict):
                    raise ValueError(f"line {number}: expected object")
                for key, value in item.items():
                    present[key] += 1
                    nulls[key] += value is None
        finally:
            if source is not sys.stdin:
                source.close()
        for key in sorted(present):
            print(json.dumps({"key": key, "present": present[key], "null": nulls[key]}, ensure_ascii=False))
        return 0
    except (OSError, UnicodeError, ValueError) as exc:
        print(f"jsonl-null-count: {exc}", file=sys.stderr)
        return 2

if __name__ == "__main__":
    sys.exit(main())
