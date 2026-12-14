"""Split UTF-8 text by a literal separator and emit JSON strings."""
import argparse
import json
import sys

p = argparse.ArgumentParser(description=__doc__)
p.add_argument('separator', help='nonempty literal separator')
p.add_argument('--maxsplit', type=int, default=-1, help='maximum splits; -1 means unlimited')
a = p.parse_args()
if not a.separator:
    p.error('separator must not be empty')
if a.maxsplit < -1:
    p.error('maxsplit must be -1 or nonnegative')
try:
    text = sys.stdin.buffer.read().decode('utf-8')
    result = ''.join(json.dumps(part, ensure_ascii=False) + '\n' for part in text.split(a.separator, a.maxsplit))
    sys.stdout.buffer.write(result.encode('utf-8'))
except (UnicodeError, OSError) as exc:
    p.exit(2, 'error: %s\n' % exc)
