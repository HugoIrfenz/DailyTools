# JSONL Group Count

Count UTF-8 JSON Lines object records by a required top-level scalar field. Output is JSON Lines with `value` and `count` keys in first-seen value order. Booleans, integers, and decimal numbers count separately.

Requires Python 3.9+; no third-party packages. From the repository root:

```bash
printf '%s\n' '{"kind":"a"}' '{"kind":"b"}' '{"kind":"a"}' | python3 tools/jsonl-group-count/jsonl_group_count.py kind
```

The output reports `a` with count 2, then `b` with count 1. Blank lines, invalid UTF-8 or JSON, duplicate object keys, missing fields, and array or object field values cause an error. The tool stores one count per distinct value and writes only after all records validate.

Run tests: `python3 -m unittest discover -s tools/jsonl-group-count -v`.
