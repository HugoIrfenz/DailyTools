# Lines to JSONL

Encode each UTF-8 logical text line as a JSON string record. Requires Python 3.9+, no additional packages. Reads local stdin and writes stdout.

From the repository root:

```sh
printf 'hello\nworld\n' | python3 tools/lines-to-jsonl/lines_to_jsonl.py
python3 -m unittest discover -s tools/lines-to-jsonl -v
```

Uses Python logical line splitting, including CRLF. Preserves blank lines as empty JSON strings; empty input produces no records. Quotes, tabs and backslashes are JSON-escaped. Does not parse input lines as JSON or infer types. Logical line terminators are removed and output records end with LF. Holds input/output in memory.

Invalid input exits with status 1 before results are written.
