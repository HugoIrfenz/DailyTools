# JSON Type

Report the type of a top-level JSON value without printing its contents. Requires Python 3.9+, no additional packages. Processes local stdin and writes stdout.

From the repository root:

```sh
printf '[1,2]' | python3 tools/json-type/json_type.py
python3 -m unittest discover -s tools/json-type -v
```

Reports only the root type: object, array, string, number, boolean, or null. Rejects NaN/Infinity constants and malformed JSON. Reads the whole UTF-8 document into memory and uses Python JSON number parsing. Does not inspect nested types or enforce a schema.

Invalid input exits with status 1 before results are written.
