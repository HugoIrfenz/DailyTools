# JSONL Field Values

Extract a required top-level field from each UTF-8 JSON Lines object. Each output line is the field's JSON value, so strings stay quoted and arrays or objects remain structured.

Requires Python 3.9+; no third-party packages. From the repository root:

```bash
printf '%s\n' '{"value":"Ada","id":1}' '{"value":"Budi","id":2}' | python3 tools/jsonl-field-values/jsonl_field_values.py value
```

Output is `"Ada"` and `"Budi"` on separate lines. Blank lines, invalid UTF-8 or JSON, duplicate object keys, non-object records, and missing fields are errors. The tool buffers output until all records validate, so memory use grows with input size.

Run tests: `python3 -m unittest discover -s tools/jsonl-field-values -v`.
