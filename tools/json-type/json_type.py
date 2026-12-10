import json
import sys


def reject(value):
    raise ValueError("non-finite JSON constant: " + value)


try:
    value = json.loads(sys.stdin.buffer.read().decode("utf-8"), parse_constant=reject)
    kind = {dict: "object", list: "array", str: "string", int: "number", float: "number", bool: "boolean", type(None): "null"}[type(value)]
    print(kind)
except (ValueError, UnicodeError, OSError, RecursionError) as exc:
    sys.exit("error: " + str(exc))
