# JSONL to CSV

Convert flat JSON Lines objects to CSV. Columns follow first-seen key order across records, or `--columns` sets an explicit order. Missing fields and JSON null become empty cells; booleans become `true` or `false`.

Requires Python 3.9+; no third-party packages. From the repository root:

```bash
printf '%s\n' '{"name":"Ada","n":2}' '{"n":3}' | python3 tools/jsonl-to-csv/jsonl_to_csv.py
```

Output has header `name,n`, then rows `Ada,2` and `,3`. Nested values, duplicate keys, invalid UTF-8 or JSON, and blank records are rejected. With `--columns`, undeclared fields are rejected. When no records are supplied, `--columns` is required. The tool holds all records in memory to discover columns. JSON null and a missing field are indistinguishable in CSV.

Run tests: `python3 -m unittest discover -s tools/jsonl-to-csv -v`.
