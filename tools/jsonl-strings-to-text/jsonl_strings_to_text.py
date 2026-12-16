import json
import sys

try:
    parts = []
    for index, line in enumerate(sys.stdin.buffer.read().decode("utf-8").splitlines(), 1):
        value = json.loads(line)
        if not isinstance(value, str):
            raise ValueError("record %d must be a JSON string" % index)
        parts.append(value + "\n")
    sys.stdout.buffer.write("".join(parts).encode("utf-8"))
except (ValueError, UnicodeError, OSError) as exc:
    sys.exit("error: " + str(exc))
