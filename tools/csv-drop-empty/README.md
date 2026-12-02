# CSV Drop Empty

Remove CSV records whose fields are all empty or Unicode whitespace. Requires Python 3.9+ with no third-party packages.

```bash
printf 'id,name\n, \n1,Ana\n' | python tools/csv-drop-empty/csv_drop_empty.py - --header
python tools/csv-drop-empty/csv_drop_empty.py report.csv --header > cleaned.csv
```

The example retains the header and Ana's record. The optional header flag keeps the first record unconditionally. Retained fields keep their original values. Input is UTF-8 comma-delimited CSV with an optional BOM. Output uses CSV quoting and CRLF. Row widths are not validated. A later parsing error may leave earlier output.
