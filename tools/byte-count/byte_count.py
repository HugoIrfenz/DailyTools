import sys

try:
    count = 0
    while True:
        chunk = sys.stdin.buffer.read(1024 * 1024)
        if not chunk:
            break
        count += len(chunk)
    print(count)
except OSError as exc:
    sys.exit("error: " + str(exc))
