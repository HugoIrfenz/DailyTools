# Line Join

Join UTF-8 logical lines using a literal separator. Requires Python 3.9+, no additional packages. Processes local stdin and writes stdout.

From the repository root:

```sh
printf 'alpha\nbeta\n' | python3 tools/line-join/line_join.py --separator ', '
python3 tools/line-join/line_join.py --help
python3 -m unittest discover -s tools/line-join -v
```

Uses Python logical line splitting, including CRLF. Preserves blank lines as empty items; a terminal line ending does not create an extra item. Adds no final newline. Separator is literal and output is not CSV or shell escaping. Holds input and output in memory.

Invalid input or arguments exit with status 2 before results are written.
