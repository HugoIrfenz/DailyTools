# Base32 Codec

Encode binary stdin as padded Base32 or strictly decode Base32 text. Requires Python 3.9+, no additional packages. Processes local stdin and writes stdout.

From the repository root:

```sh
printf foo | python3 tools/base32-codec/base32_codec.py encode
python3 tools/base32-codec/base32_codec.py --help
python3 -m unittest discover -s tools/base32-codec -v
```

Encode produces uppercase RFC 4648-style Base32 with padding and no added newline. Decode requires canonical uppercase padded input with no whitespace; lowercase, ambiguous digits, missing padding and nonzero unused bits are rejected. Empty input is accepted. Reads all input into memory. Base32 is an encoding, not encryption.

Invalid input or arguments exit with status 2 before results are written.
