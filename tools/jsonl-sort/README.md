# JSONL Sort

Sort JSON Lines object records by a required top-level field. Null, boolean, number, then string is the ascending type order; values within each type sort naturally. Equal keys retain input order. `--reverse` reverses the sort order.

Requires Python 3.9+; no third-party packages. From the repository root:

```bash
printf '%s\n' '{"n":2}' '{"n":1}' | python3 tools/jsonl-sort/jsonl_sort.py n
```

The output is the two original records with `n:1` first. Input must be UTF-8 JSON Lines with an object and the selected scalar field on every nonblank line. Blank lines, missing fields, arrays or objects as sort keys, and nonfinite numbers are rejected. All records are held in memory before output.

Run tests: `python3 -m unittest discover -s tools/jsonl-sort -v`.
