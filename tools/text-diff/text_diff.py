"""Compare two UTF-8 text files with a unified line diff."""
import argparse
import difflib
import pathlib
import sys

p = argparse.ArgumentParser(description=__doc__)
p.add_argument('before')
p.add_argument('after')
p.add_argument('--context', type=int, default=3)
a = p.parse_args()
if a.context < 0:
    p.error('context must be nonnegative')
try:
    left = pathlib.Path(a.before).read_bytes().decode('utf-8').splitlines(keepends=True)
    right = pathlib.Path(a.after).read_bytes().decode('utf-8').splitlines(keepends=True)
    chunks = []
    for line in difflib.unified_diff(left, right, fromfile=a.before, tofile=a.after, n=a.context, lineterm='\n'):
        chunks.append(line)
        if not line.endswith('\n'):
            chunks.append('\n\\ No newline at end of file\n')
    sys.stdout.buffer.write(''.join(chunks).encode('utf-8'))
except (OSError, UnicodeError) as exc:
    p.exit(2, 'error: %s\n' % exc)
sys.exit(1 if left != right else 0)
