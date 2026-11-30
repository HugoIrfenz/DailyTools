# CSV Trim

Strip leading and trailing Unicode whitespace from every CSV field, including header fields. Requires Python 3.9+ with no third-party packages.

```bash
printf ' name , city \n Ana , Jakarta \n' | python tools/csv-trim/csv_trim.py -
python tools/csv-trim/csv_trim.py report.csv > trimmed.csv
```

The example prints `name,city` and `Ana,Jakarta`. Input is UTF-8 comma-delimited CSV with an optional BOM. Whitespace inside values is retained. Output uses CSV quoting and CRLF. Row widths and duplicate header names are preserved. A parsing error may leave earlier output.
