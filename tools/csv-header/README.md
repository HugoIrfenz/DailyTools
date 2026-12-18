# CSV Header

Emit CSV header names as ordered JSON strings. Requires Python 3.9+, no additional packages. Reads local stdin and writes stdout.

From the repository root:

```sh
printf 'id,name\n1,Ada\n' | python3 tools/csv-header/csv_header.py
python3 -m unittest discover -s tools/csv-header -v
```

Reads only the first CSV record as header; preserves order, duplicate names, and empty names. Emits JSON strings to represent commas and newlines unambiguously. Accepts a UTF-8 BOM. Reads the entire input into memory, but does not validate data-record widths or quoting after the header.

Input errors exit with status 1.
