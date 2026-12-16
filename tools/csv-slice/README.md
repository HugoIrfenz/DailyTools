# CSV Slice

Select a Python-style slice of CSV data records while retaining the header. Requires Python 3.9+, no additional packages. Reads local stdin and writes stdout.

From the repository root:

```sh
python3 tools/csv-slice/csv_slice.py --start 10 --stop 20 < data.csv
python3 -m unittest discover -s tools/csv-slice -v
```

Indices are zero-based data-record positions; stop is exclusive. Negative indices and steps follow Python slicing. Empty input produces no output. Validates widths of all records, including excluded ones. Accepts UTF-8 BOM; rewrites quoting and record endings as LF. Holds all records and output in memory.
