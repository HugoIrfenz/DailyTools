# CSV Tail

Print a CSV header and the last N data records. Requires Python 3.9+ with no third-party packages.

```bash
python tools/csv-tail/csv_tail.py report.csv --rows 5
printf 'id,name\n1,Ana\n2,Budi\n' | python tools/csv-tail/csv_tail.py - --rows 1
```

The example prints the header and Budi's record. Quoted multiline fields count as one record. Input is UTF-8 comma-delimited CSV with an optional BOM. All records are parsed before output, retaining at most N data records in memory. Output uses CSV quoting and CRLF. Row widths are preserved without validation.
