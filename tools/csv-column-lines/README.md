# CSV Column Lines

Extract one named column from a UTF-8 CSV into plain text, one data cell per output line. CSV quotes are decoded; a UTF-8 BOM is accepted.

Requires Python 3.9+; no third-party packages. From the repository root:

```bash
printf '%s\n' 'name,age' 'Ada,2' 'Budi,3' | python3 tools/csv-column-lines/csv_column_lines.py name
```

Output has `Ada` and `Budi` on separate lines. Empty cells produce empty lines. Input needs a unique header and consistent row widths. A selected cell containing a newline is rejected because it cannot be represented as one output line. The tool buffers output until all rows validate.

Run tests: `python3 -m unittest discover -s tools/csv-column-lines -v`.
