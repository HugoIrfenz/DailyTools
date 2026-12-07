import json
import sys
from collections import Counter

try:
    counts = Counter(sys.stdin.buffer.read().decode("utf-8").splitlines())
    result = "".join(json.dumps({"line": line, "count": count}, ensure_ascii=False) + "\n" for line, count in counts.items())
    sys.stdout.buffer.write(result.encode("utf-8"))
except (UnicodeError, OSError) as exc:
    sys.exit("error: " + str(exc))
