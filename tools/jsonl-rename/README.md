# JSONL Rename

Rename one top-level key in each UTF-8 JSON Lines object. The key stays in its original position; selected values, including nested JSON values, remain unchanged.

Requires Python 3.9+; no third-party packages. From the repository root:

```bash
printf '%s\n' '{"old":1,"note":"a"}' | python3 tools/jsonl-rename/jsonl_rename.py old new
```

Output: `{"new":1,"note":"a"}`. Every record must be an object with the old key and without the new key. Blank records, duplicate object keys, invalid UTF-8 or JSON, and identical old/new names are errors. The tool buffers output until all records validate, so memory use grows with input size.

Run tests: `python3 -m unittest discover -s tools/jsonl-rename -v`.
