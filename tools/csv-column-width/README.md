# CSV Column Width

Reports the maximum character count of data values in each CSV column, excluding headers. Output is CSV.

Requires Python 3.9+ and no third-party packages. From the repository root:

```sh
printf 'name,note\nAna,hello\nBo,ok\n' | python3 tools/csv-column-width/csv_column_width.py
# column,max_length
# name,3
# note,5
python3 tools/csv-column-width/csv_column_width.py data.csv
python3 -m unittest discover -s tools/csv-column-width -v
```

Reads UTF-8 CSV from a file or stdin. Requires a unique header and equal field counts in every record. Length counts Unicode code points, not display cells or bytes; quoted newlines count as characters.
