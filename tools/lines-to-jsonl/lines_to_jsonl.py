import json
import sys

try:
    lines = sys.stdin.buffer.read().decode("utf-8").splitlines()
    output = "".join(json.dumps(line, ensure_ascii=False) + "\n" for line in lines)
    sys.stdout.buffer.write(output.encode("utf-8"))
except (UnicodeError, OSError) as exc:
    sys.exit("error: " + str(exc))
