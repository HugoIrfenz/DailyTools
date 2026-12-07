# CSV Dedupe

Remove duplicate complete CSV records while retaining first occurrence. Requires Python 3.9+, no additional packages. Reads stdin and writes stdout locally.

From the repository root:

```sh
printf 'a,b\n1,2\n1,2\n' | python3 tools/csv-dedupe/csv_dedupe.py
python3 -m unittest discover -s tools/csv-dedupe -v
```

Treats the first record as a header, including duplicate column names. Compares complete decoded field strings exactly; does not trim, case-fold, or compare selected keys. Rewrites CSV quoting and record endings as LF. UTF-8 BOM is accepted. Holds input, output, and distinct records in memory.

Invalid input exits with status 1 before producing results.
