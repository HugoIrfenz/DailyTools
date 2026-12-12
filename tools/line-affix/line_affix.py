import argparse
import sys

p = argparse.ArgumentParser(description="Add a prefix and suffix to each UTF-8 logical line.")
p.add_argument("--prefix", default="")
p.add_argument("--suffix", default="")
a = p.parse_args()
try:
    if any(c in a.prefix + a.suffix for c in "\r\n"):
        raise ValueError("prefix and suffix must not contain CR or LF")
    lines = sys.stdin.buffer.read().decode("utf-8").splitlines()
    result = "".join(a.prefix + line + a.suffix + "\n" for line in lines)
    sys.stdout.buffer.write(result.encode("utf-8"))
except (ValueError, UnicodeError, OSError) as exc:
    p.exit(2, "error: %s\n" % exc)
