# JSONL Project

Select and reorder top-level fields from UTF-8 JSON Lines object records. Nested values in selected fields remain JSON values.

Requires Python 3.9+; no third-party packages. From the repository root:

```bash
printf '%s\n' '{"id":1,"name":"Ada","debug":true}' | python3 tools/jsonl-project/jsonl_project.py name id
```

Output: `{"name":"Ada","id":1}`. Field names are positional arguments and must be unique. Every record must contain every requested field. Blank lines, invalid UTF-8 or JSON, duplicate object keys, and non-object records cause an error. The tool buffers output until all records validate, so input size affects memory use.

Run tests: `python3 -m unittest discover -s tools/jsonl-project -v`.
