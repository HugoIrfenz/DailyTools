# CSV Required

Check named CSV columns for empty or whitespace-only cells. Output JSON lists the data-row number and column name of each missing value without printing cell contents. Exit status is 0 when complete, 1 when cells are missing, and 2 for invalid input.

Requires Python 3.9+; no third-party packages. From the repository root:

```bash
printf '%s\n' 'name,age' 'Ada,2' ',3' | python3 tools/csv-required/csv_required.py name
```

This reports row 2 as missing `name`. Input needs a unique header and consistent record widths. The tool reads all input and retains missing-cell locations in memory; it only checks emptiness, not data types or ranges.

Run tests: `python3 -m unittest discover -s tools/csv-required -v`.
