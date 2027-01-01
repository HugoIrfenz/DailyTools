# CSV Empty Count

Counts exactly empty cells in each CSV column and reports the number of data records. Output is CSV.

Requires Python 3.9+ and no third-party packages. From the repository root:

```sh
printf 'name,note\nAna,\n,ok\n' | python3 tools/csv-empty-count/csv_empty_count.py
# column,empty,rows
# name,1,2
# note,1,2
python3 tools/csv-empty-count/csv_empty_count.py data.csv
python3 -m unittest discover -s tools/csv-empty-count -v
```

Reads UTF-8 CSV from a file or stdin. Whitespace-only values are not empty. Input needs a unique header and equal field counts in every record; blank records are rejected. Counts are kept in memory per column.
