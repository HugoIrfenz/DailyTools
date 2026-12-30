# JSONL Index

Adds the source line number to each top-level JSON object in a JSON Lines stream. The default new key is `_line`; `--field` changes it. Existing keys are not overwritten.

Requires Python 3.9+; uses only the standard library. From the repository root:

```sh
printf '{"name":"A"}\n{"name":"B"}\n' | python3 tools/jsonl-index/jsonl_index.py
# {"name":"A","_line":1}
# {"name":"B","_line":2}
python3 tools/jsonl-index/jsonl_index.py --field source_line data.jsonl
python3 -m unittest discover -s tools/jsonl-index -v
```

The final argument may be a UTF-8 file path; otherwise input is read from stdin. Every line must contain one JSON object; blank lines and arrays cause an error. Processing stops at the first error, so earlier output may already have been written.
