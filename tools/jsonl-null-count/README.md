# JSONL Null Count

Counts presence and explicit `null` values for each top-level key in JSON Lines objects. A missing key does not count as null.

Requires Python 3.9+ and no third-party packages. From the repository root:

```sh
printf '{"a":null}\n{"a":0}\n{}\n' | python3 tools/jsonl-null-count/jsonl_null_count.py
# {"key": "a", "present": 2, "null": 1}
python3 tools/jsonl-null-count/jsonl_null_count.py data.jsonl
python3 -m unittest discover -s tools/jsonl-null-count -v
```

Reads UTF-8 from a file or stdin. Every line must be a JSON object; blank lines and arrays are errors. Nested keys are not counted. Key counters remain in memory until input ends.
