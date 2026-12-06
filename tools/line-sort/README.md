# Line Sort

Sort UTF-8 logical lines lexicographically by Unicode code points. Requires Python 3.9+ with no additional packages. Processes local stdin only.

From the repository root:

```sh
printf 'b\na\nb\n' | python3 tools/line-sort/line_sort.py --unique
python3 tools/line-sort/line_sort.py --help
python3 -m unittest discover -s tools/line-sort -v
```

Reads all input into memory. Ordering is case-sensitive and is not locale-aware or numeric. Logical line endings become LF; nonempty output ends with LF. Empty lines are retained unless deduplicated with --unique.

Invalid UTF-8 input exits with status 2 before output.
