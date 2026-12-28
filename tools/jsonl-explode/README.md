# JSONL Explode

Expand a top-level array field of each UTF-8 JSON Lines object. Each array element produces one object with the field replaced by that element; other fields are repeated. An empty array produces no output record.

Requires Python 3.9+; no third-party packages. From the repository root:

```bash
printf '%s\n' '{"id":1,"items":["a","b"]}' | python3 tools/jsonl-explode/jsonl_explode.py items
```

This prints two objects, one for each `items` value. Blank lines, invalid UTF-8 or JSON, duplicate object keys, non-object records, and missing or non-array fields are errors. Output is buffered until all records validate and can be much larger than input.

Run tests: `python3 -m unittest discover -s tools/jsonl-explode -v`.
