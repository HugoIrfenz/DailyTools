import argparse
import base64
import binascii
import sys

p = argparse.ArgumentParser(description="Encode or decode padded uppercase Base32.")
p.add_argument("mode", choices=("encode", "decode"))
a = p.parse_args()
try:
    data = sys.stdin.buffer.read()
    if a.mode == "encode":
        result = base64.b32encode(data)
    else:
        result = base64.b32decode(data, casefold=False, map01=None)
        if base64.b32encode(result) != data:
            raise ValueError("noncanonical Base32 encoding")
    sys.stdout.buffer.write(result)
except (ValueError, binascii.Error, OSError) as exc:
    p.exit(2, "error: %s\n" % exc)
