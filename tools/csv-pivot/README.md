# CSV Pivot

Turn values in one CSV category column into output columns, grouped by a key column. Each key/category pair contributes one cell; absent pairs become empty cells. Key and category order follow first appearance.

Requires Python 3.9+; no third-party packages. From the repository root:

```bash
printf '%s\n' 'id,metric,value' 'a,height,10' 'a,width,20' | python3 tools/csv-pivot/csv_pivot.py id metric value
```

Output has header `id,height,width` and row `a,10,20`. The three positional arguments name existing, distinct CSV columns. Input needs a unique header and consistent record widths. Duplicate key/category pairs, empty categories, and categories equal to the key header are errors. Other input columns are ignored. The tool reads the full CSV and buffers output before writing.

Run tests: `python3 -m unittest discover -s tools/csv-pivot -v`.
