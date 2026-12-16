# Byte Count

Count binary stdin bytes incrementally. Requires Python 3.9+, no additional packages. Reads local stdin and writes stdout.

From the repository root:

```sh
python3 tools/byte-count/byte_count.py < archive.zip
python3 -m unittest discover -s tools/byte-count -v
```

Reads binary stdin in 1 MiB chunks and prints a decimal byte count followed by LF. Counts bytes, including line endings, without decoding text. Waits for EOF; it does not report a live progress indicator. Does not inspect file metadata.
