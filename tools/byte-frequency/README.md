# Byte Frequency

Count occurrences of each byte value in binary stdin. Requires Python 3.9+, no additional packages. Reads local stdin and writes stdout.

From the repository root:

```sh
python3 tools/byte-frequency/byte_frequency.py < archive.zip
python3 -m unittest discover -s tools/byte-frequency -v
```

Reads binary stdin in 1 MiB chunks and emits nonzero counts as JSON Lines ordered by byte value. Hex values use two lowercase digits. Counts bytes, not Unicode characters. Waits for EOF before output; runtime grows with input size. Does not infer file type or encoding.

Input errors exit with status 1.
