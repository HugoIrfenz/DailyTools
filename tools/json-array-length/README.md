# JSON Array Length

Count top-level JSON array elements without printing their values. Requires Python 3.9+, no additional packages. Reads stdin and writes stdout locally.

From the repository root:

```sh
printf '[1,2,null]' | python3 tools/json-array-length/json_array_length.py
python3 -m unittest discover -s tools/json-array-length -v
```

Counts only the top-level array, not nested elements. Reads the entire UTF-8 JSON document into memory. Rejects non-finite numeric constants and non-array roots. Uses Python JSON number parsing; not a streaming validator.

Invalid input exits with status 1 before producing results.
