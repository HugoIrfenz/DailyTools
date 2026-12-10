import sys

try:
    lines = sys.stdin.buffer.read().decode("utf-8").splitlines()
    result = "".join(line.strip() + "\n" for line in lines)
    sys.stdout.buffer.write(result.encode("utf-8"))
except (UnicodeError, OSError) as exc:
    sys.exit("error: " + str(exc))
