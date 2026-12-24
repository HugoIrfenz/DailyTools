# JSONL Tail

Print the last N UTF-8 JSON Lines records. Every input record is validated as JSON, including records before the retained tail. Output keeps original record bytes and adds a final newline when missing.

Requires Python 3.9+; no third-party packages. From the repository root:

```bash
printf '%s\n' '{"id":1}' '{"id":2}' '{"id":3}' | python3 tools/jsonl-tail/jsonl_tail.py 2
```

This prints records 2 and 3. Blank lines, invalid UTF-8 or JSON, and negative counts cause an error. The tool holds up to N records in memory and writes only after all input validates.

Run tests: `python3 -m unittest discover -s tools/jsonl-tail -v`.
