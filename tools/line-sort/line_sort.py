import argparse
import sys

p = argparse.ArgumentParser(description="Sort UTF-8 logical lines by Unicode code points.")
p.add_argument("--reverse", action="store_true")
p.add_argument("--unique", action="store_true")
a = p.parse_args()
try:
    lines = sys.stdin.buffer.read().decode("utf-8").splitlines()
    if a.unique:
        lines = set(lines)
    result = sorted(lines, reverse=a.reverse)
    sys.stdout.buffer.write("".join(line + "\n" for line in result).encode("utf-8"))
except (UnicodeError, OSError) as exc:
    p.exit(2, "error: %s\n" % exc)
