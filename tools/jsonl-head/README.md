# JSONL Head

Print the first N JSON Lines records from UTF-8 stdin. Selected records are validated as JSON and retain their original bytes, with a final newline added when missing. Input after the selected records is not read or validated.

Requires Python 3.9+; no third-party packages. From the repository root:

```bash
printf '%s\n' '{"id":1}' '{"id":2}' '{"id":3}' | python3 tools/jsonl-head/jsonl_head.py 2
```

This prints the first two records. A negative count, blank selected record, invalid UTF-8, or invalid JSON causes an error. The selected records are buffered until validation completes, so memory use grows with N and record size.

Run tests: `python3 -m unittest discover -s tools/jsonl-head -v`.
