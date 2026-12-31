import argparse
import json
import sys
from collections import Counter

def main():
    p = argparse.ArgumentParser(description="Count top-level key occurrences in JSON Lines objects")
    p.add_argument("file", nargs="?", default="-")
    a = p.parse_args()
    counts = Counter()
    try:
        with (sys.stdin if a.file == "-" else open(a.file, encoding="utf-8")) as source:
            for number, line in enumerate(source, 1):
                try:
                    obj = json.loads(line)
                except json.JSONDecodeError as exc:
                    raise ValueError(f"line {number}: invalid JSON: {exc.msg}") from exc
                if not isinstance(obj, dict):
                    raise ValueError(f"line {number}: expected object")
                counts.update(obj.keys())
        for key in sorted(counts):
            print(json.dumps({"key": key, "count": counts[key]}, ensure_ascii=False))
        return 0
    except (OSError, UnicodeError, ValueError) as exc:
        print(f"jsonl-key-frequency: {exc}", file=sys.stderr)
        return 2

if __name__ == "__main__":
    sys.exit(main())
