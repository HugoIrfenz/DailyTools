# CSV Row Count

Count parsed CSV records, optionally excluding the first record as a header. Requires Python 3.9+ with no third-party packages.

```bash
printf 'id,name\n1,"Ana\nBudi"\n' | python tools/csv-row-count/csv_row_count.py - --header
python tools/csv-row-count/csv_row_count.py report.csv --header
```

The example prints `1`. Quoted multiline fields count as one record. Blank records are counted. Input is UTF-8 comma-delimited CSV with an optional BOM. All records are parsed before printing the total. Row widths are not validated.
