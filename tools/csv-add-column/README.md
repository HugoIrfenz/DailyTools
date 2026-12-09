# CSV Add Column

Append a named constant-value column to CSV records. Requires Python 3.9+ with no additional packages. Runs locally.

From the repository root:

```sh
printf 'id\n1\n' | python3 tools/csv-add-column/csv_add_column.py source local
python3 tools/csv-add-column/csv_add_column.py --help
python3 -m unittest discover -s tools/csv-add-column -v
```

Treats the first record as a header. The new name must be nonempty and absent from the header. Values are strings; an empty constant is allowed. Accepts UTF-8 BOM input and rewrites quoting and record endings as LF. Does not modify an existing column or evaluate expressions. Holds input and output in memory.

Invalid arguments or input exit with status 2 before results are written.
