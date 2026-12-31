import argparse
import json
import sys

SIGNATURES = ((b'\x89PNG\r\n\x1a\n', 'PNG'), (b'\xff\xd8\xff', 'JPEG'), (b'GIF87a', 'GIF'), (b'GIF89a', 'GIF'), (b'%PDF-', 'PDF'), (b'PK\x03\x04', 'ZIP'), (b'\x1f\x8b', 'GZIP'), (b'\x7fELF', 'ELF'), (b'SQLite format 3\x00', 'SQLite'))

def main():
    p = argparse.ArgumentParser(description="Identify selected file formats from leading bytes")
    p.add_argument('file')
    a = p.parse_args()
    try:
        with open(a.file, 'rb') as source:
            head = source.read(16)
    except OSError as exc:
        print(f'file-signature: {exc}', file=sys.stderr)
        return 2
    matches = [name for magic, name in SIGNATURES if head.startswith(magic)]
    print(json.dumps({'format': matches[0] if matches else 'unknown'}))
    return 0

if __name__ == '__main__':
    sys.exit(main())
