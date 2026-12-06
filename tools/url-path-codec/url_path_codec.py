import argparse
import re
import sys
from urllib.parse import quote, unquote_to_bytes

p = argparse.ArgumentParser(description="Percent-encode or decode a UTF-8 URL path component.")
p.add_argument("mode", choices=("encode", "decode"))
a = p.parse_args()
try:
    text = sys.stdin.buffer.read().decode("utf-8")
    if a.mode == "encode":
        result = quote(text, safe="")
    else:
        if re.search(r"%(?![0-9a-fA-F]{2})", text):
            raise ValueError("invalid percent escape")
        result = unquote_to_bytes(text).decode("utf-8")
    sys.stdout.buffer.write(result.encode("utf-8"))
except (ValueError, UnicodeError, OSError) as exc:
    p.exit(2, "error: %s\n" % exc)
