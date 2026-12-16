# JSONL Strings to Text

Decode JSON Lines string records into concatenated text lines. Requires Python 3.9+, no additional packages. Reads local stdin and writes stdout.

From the repository root:

```sh
printf '"hello"\n"world"\n' | python3 tools/jsonl-strings-to-text/jsonl_strings_to_text.py
python3 -m unittest discover -s tools/jsonl-strings-to-text -v
```

Requires one JSON string per logical input line; blank records and other types are rejected. Appends LF after every decoded string. Embedded escaped newlines are decoded, so one record can produce multiple text lines. Reads all input and output in memory. Does not normalize Unicode.
