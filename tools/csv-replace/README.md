# CSV Replace

Replace exact field values in one named CSV column. Requires Python 3.9+, no additional packages. Processes local stdin and writes stdout.

From the repository root:

```sh
printf 'status\npending\n' | python3 tools/csv-replace/csv_replace.py status pending ready
python3 -m unittest discover -s tools/csv-replace -v
```

Matches whole field strings exactly in one uniquely named column; no substring replacement, regex, trimming, or type conversion. Accepts a UTF-8 BOM. Rewrites quoting and record endings as LF and holds input/output in memory.

Invalid input exits with status 2 before results are written.
