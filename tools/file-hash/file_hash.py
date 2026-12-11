"""Calculate a SHA-256 digest of a file or binary stdin."""
import argparse
import hashlib
import sys

p = argparse.ArgumentParser(description=__doc__)
p.add_argument('path', nargs='?', default='-', help='file path, or - for stdin (default)')
a = p.parse_args()
try:
    digest = hashlib.sha256()
    stream = sys.stdin.buffer if a.path == '-' else open(a.path, 'rb')
    try:
        while True:
            chunk = stream.read(1024 * 1024)
            if not chunk:
                break
            digest.update(chunk)
    finally:
        if stream is not sys.stdin.buffer:
            stream.close()
    print(digest.hexdigest())
except OSError as exc:
    p.exit(2, 'error: %s\n' % exc)
