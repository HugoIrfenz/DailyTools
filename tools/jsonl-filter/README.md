# JSONL Filter

Keep JSON Lines object records whose top-level field equals a supplied JSON value. `--invert` keeps the others, including objects without that field. Matching distinguishes booleans from numbers.

Requires Python 3.9+; no third-party packages. From the repository root:

```bash
printf '%s\n' '{"kind":"a","n":1}' '{"kind":"b","n":2}' | python3 tools/jsonl-filter/jsonl_filter.py kind '"a"'
```

Output: `{"kind":"a","n":1}`. The comparison argument must be JSON, so strings need JSON quotes. The tool reads all input before writing and rejects blank lines, invalid UTF-8 or JSON, and non-object records. It compares only a top-level key.

Run tests: `python3 -m unittest discover -s tools/jsonl-filter -v`.
