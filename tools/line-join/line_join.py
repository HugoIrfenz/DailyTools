import argparse
import sys

p = argparse.ArgumentParser(description="Join UTF-8 logical lines with a literal separator.")
p.add_argument("--separator", default=",")
a = p.parse_args()
try:
    lines = sys.stdin.buffer.read().decode("utf-8").splitlines()
    sys.stdout.buffer.write(a.separator.join(lines).encode("utf-8"))
except (UnicodeError, OSError) as exc:
    p.exit(2, "error: %s\n" % exc)
