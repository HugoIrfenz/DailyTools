import json
import sys

try:
    counts = [0] * 256
    while True:
        chunk = sys.stdin.buffer.read(1024 * 1024)
        if not chunk:
            break
        for value in chunk:
            counts[value] += 1
    for value, count in enumerate(counts):
        if count:
            print(json.dumps({"hex": "%02x" % value, "count": count}))
except OSError as exc:
    sys.exit("error: " + str(exc))
