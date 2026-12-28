# JSONL Drop Field

Remove one required top-level key from each UTF-8 JSON Lines object. Remaining fields keep their order and JSON values, including nested values.

Requires Python 3.9+; no third-party packages. From the repository root:

```bash
printf '%s\n' '{"id":1,"debug":true}' | python3 tools/jsonl-drop-field/jsonl_drop_field.py debug
```

Output: `{"id":1}`. Every input object must contain the named field. Blank lines, invalid UTF-8 or JSON, duplicate object keys, and non-object records cause an error. Output is buffered until all records validate, so memory use grows with input size.

Run tests: `python3 -m unittest discover -s tools/jsonl-drop-field -v`.
