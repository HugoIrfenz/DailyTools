import json
import sys


def reject(value):
    raise ValueError("non-finite JSON number: " + value)


try:
    value = json.loads(sys.stdin.buffer.read().decode("utf-8"), parse_constant=reject)
    if not isinstance(value, list):
        raise ValueError("expected a top-level JSON array")
    print(len(value))
except (ValueError, UnicodeError, OSError, RecursionError) as exc:
    sys.exit("error: " + str(exc))
