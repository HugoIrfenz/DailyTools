# CSV Number

Append a consecutive row-number column to CSV data records. Requires Python 3.9+, no additional packages. Processes local stdin and writes stdout.

From the repository root:

```sh
printf 'name\nAda\nLin\n' | python3 tools/csv-number/csv_number.py
python3 tools/csv-number/csv_number.py --help
python3 -m unittest discover -s tools/csv-number -v
```

The first record is a header; numbering applies to data records, not physical lines. Default column is row_number and start is 1; signed integer starts are allowed. New name must be nonempty and absent. Accepts UTF-8 BOM input, rewrites CSV quoting and record endings as LF, and holds input/output in memory.

Invalid input or arguments exit with status 2 before results are written.
