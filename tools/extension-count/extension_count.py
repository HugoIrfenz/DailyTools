import argparse
import json
import pathlib
import sys
from collections import Counter

def main():
    p = argparse.ArgumentParser(description="Count regular files by final extension")
    p.add_argument('directory', type=pathlib.Path)
    args = p.parse_args()
    root = args.directory
    if not root.is_dir():
        p.error('directory does not exist')
    counts = Counter()
    try:
        for path in root.rglob('*'):
            if path.is_file() and not path.is_symlink():
                counts[path.suffix.lower() or '[none]'] += 1
    except OSError as exc:
        print(f'extension-count: {exc}', file=sys.stderr)
        return 2
    for ext in sorted(counts):
        print(json.dumps({'extension': ext, 'files': counts[ext]}))
    return 0

if __name__ == '__main__':
    sys.exit(main())
