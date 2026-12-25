# JSONL Add Field

Append a new top-level key with a constant JSON value to every UTF-8 JSON Lines object. The value can be a scalar, array, or object.

Requires Python 3.9+; no third-party packages. From the repository root:

```bash
printf '%s\n' '{"id":1}' | python3 tools/jsonl-add-field/jsonl_add_field.py source '"local"'
```

Output: `{"id":1,"source":"local"}`. The value argument must be valid JSON, so strings need JSON quotes. Existing target keys, blank lines, invalid UTF-8 or JSON, duplicate object keys, and non-object records cause an error. The tool buffers output until all records validate, so memory use grows with input size.

Run tests: `python3 -m unittest discover -s tools/jsonl-add-field -v`.
