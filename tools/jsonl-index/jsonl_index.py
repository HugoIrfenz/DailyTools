#!/usr/bin/env python3
"""Attach source line numbers to JSON Lines objects."""

import argparse
import json
import sys


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--field", default="_line", help="new top-level key (default: _line)")
    parser.add_argument("file", nargs="?", default="-", help="JSONL file (default: stdin)")
    args = parser.parse_args(argv)
    if not args.field:
        parser.error("field must not be empty")
    try:
        source = sys.stdin if args.file == "-" else open(args.file, encoding="utf-8")
    except OSError as exc:
        print(f"jsonl-index: {exc}", file=sys.stderr)
        return 2
    try:
        for line_no, line in enumerate(source, 1):
            try:
                item = json.loads(line)
            except json.JSONDecodeError as exc:
                raise ValueError(f"line {line_no}: invalid JSON: {exc.msg}") from exc
            if not isinstance(item, dict):
                raise ValueError(f"line {line_no}: expected object")
            if args.field in item:
                raise ValueError(f"line {line_no}: field already exists: {args.field}")
            item[args.field] = line_no
            print(json.dumps(item, ensure_ascii=False, allow_nan=False, separators=(",", ":")))
        return 0
    except (OSError, UnicodeError, ValueError) as exc:
        print(f"jsonl-index: {exc}", file=sys.stderr)
        return 2
    finally:
        if source is not sys.stdin:
            source.close()


if __name__ == "__main__":
    sys.exit(main())
