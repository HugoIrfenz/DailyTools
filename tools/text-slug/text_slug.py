#!/usr/bin/env python3
"""Turn UTF-8 input lines into lowercase ASCII slugs."""
import argparse
import re
import sys
import unicodedata


def slug(value):
    normalized = unicodedata.normalize("NFKD", value)
    ascii_text = normalized.encode("ascii", "ignore").decode("ascii").lower()
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", ascii_text)).strip("-")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--allow-empty", action="store_true", help="emit empty lines when no ASCII letters or digits remain")
    args = parser.parse_args()
    output = []
    try:
        for number, raw in enumerate(sys.stdin.buffer, 1):
            line = raw.decode("utf-8").rstrip("\r\n")
            converted = slug(line)
            if not converted and not args.allow_empty:
                raise ValueError(f"line {number}: empty slug")
            output.append(converted + "\n")
    except (UnicodeDecodeError, ValueError) as exc:
        parser.exit(2, f"error: {exc}\n")
    sys.stdout.write("".join(output))


if __name__ == "__main__":
    main()
