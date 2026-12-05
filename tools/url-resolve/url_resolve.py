"""Resolve URL references against an HTTP(S) base without network requests."""
import argparse
import sys
from urllib.parse import urljoin, urlsplit


def http_url(value):
    parts = urlsplit(value)
    if parts.scheme.lower() not in ("http", "https") or not parts.hostname:
        raise ValueError("expected an absolute HTTP(S) URL")
    # Accessing port also validates malformed and out-of-range ports.
    parts.port
    if any(c.isspace() or ord(c) < 32 or ord(c) == 127 for c in value):
        raise ValueError("URLs must not contain whitespace or control characters")
    return value


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("base", help="absolute HTTP(S) base URL")
    parser.add_argument("references", nargs="*", help="references; otherwise read one per stdin line")
    args = parser.parse_args()
    try:
        base = http_url(args.base)
        if args.references:
            references = args.references
        else:
            references = sys.stdin.buffer.read().decode("utf-8").splitlines()
        resolved = []
        for index, reference in enumerate(references, 1):
            if any(c.isspace() or ord(c) < 32 or ord(c) == 127 for c in reference):
                raise ValueError("reference %d contains whitespace or control characters" % index)
            try:
                resolved.append(http_url(urljoin(base, reference)))
            except ValueError as exc:
                raise ValueError("reference %d: %s" % (index, exc)) from exc
        sys.stdout.buffer.write("".join(url + "\n" for url in resolved).encode("utf-8"))
    except (ValueError, UnicodeError, OSError) as exc:
        parser.exit(2, "error: %s\n" % exc)


if __name__ == "__main__":
    main()
