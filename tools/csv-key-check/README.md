# CSV Key Check

Checks whether one or more named CSV columns uniquely identify each data record. Prints only duplicate record numbers, referring to the first matching record. Exit status is 0 for unique keys, 1 for duplicates, and 2 for invalid input.

Requires Python 3.9+; uses only the standard library. From the repository root:

```sh
printf 'id,region\n1,east\n1,west\n1,east\n' | python3 tools/csv-key-check/csv_key_check.py id region
# record 4: duplicate of record 2
python3 tools/csv-key-check/csv_key_check.py id region --file data.csv
python3 -m unittest discover -s tools/csv-key-check -v
```

Use `--file` for a file path; otherwise input is read from stdin. Keys are compared as exact text, including case and whitespace; empty fields are valid key parts. Record numbers count CSV records, so a quoted newline does not add a record. Input must be UTF-8 with a unique header and rectangular rows. The command keeps previously seen keys in memory.
