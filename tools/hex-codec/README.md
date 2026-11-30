# Hex Codec

Encode binary data as lowercase hexadecimal or decode ASCII hex into binary. Requires Python 3.9+ with no third-party packages.

```bash
printf 'Hi' | python tools/hex-codec/hex_codec.py encode -
printf '48 69' | python tools/hex-codec/hex_codec.py decode -
python tools/hex-codec/hex_codec.py decode dump.hex > restored.bin
```

Encoding prints `4869` with a trailing LF. Decoding accepts ASCII whitespace between byte pairs and adds no bytes to the decoded output. Invalid or odd-length hex is rejected before output. The full input is held in memory.
