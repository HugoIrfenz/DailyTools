# CSV Filter

Keep CSV records whose named column equals a literal string. Requires Python 3.9+, no additional packages. Processes local stdin and writes stdout.

From the repository root:

```sh
printf 'status\nready\npending\n' | python3 tools/csv-filter/csv_filter.py status ready
python3 tools/csv-filter/csv_filter.py --help
python3 -m unittest discover -s tools/csv-filter -v
```

Matches complete strings in one uniquely named column. Use --invert to exclude matches. Retains the header even when no records match. No regex, trimming, or numeric comparisons. Accepts UTF-8 BOM input; rewrites quoting and record endings as LF. Holds input and output in memory.

Invalid input or arguments exit with status 2 before results are written.
