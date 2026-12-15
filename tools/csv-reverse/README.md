# CSV Reverse

Reverse CSV data-record order while retaining the header. Requires Python 3.9+, no additional packages. Reads local stdin and writes stdout.

From the repository root:

```sh
printf 'id\n1\n2\n' | python3 tools/csv-reverse/csv_reverse.py
python3 -m unittest discover -s tools/csv-reverse -v
```

The first record is retained as the header. Reverses complete records, including quoted multiline fields, rather than physical lines. Accepts UTF-8 BOM input; rewrites quoting and record endings as LF. Does not sort by values. Holds all input, records, and output in memory.

Invalid input exits with status 1 before results are written.
