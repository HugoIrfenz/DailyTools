# Line Strip

Remove surrounding Unicode whitespace from each UTF-8 logical line. Requires Python 3.9+, no additional packages. Processes local stdin and writes stdout.

From the repository root:

```sh
printf '  hello  \n' | python3 tools/line-strip/line_strip.py
python3 -m unittest discover -s tools/line-strip -v
```

Uses Python str.strip on each logical line. Retains blank lines and internal whitespace; does not remove duplicate lines. Logical line endings become LF, and nonempty output ends with LF. Reads all input into memory.

Invalid input exits with status 1 before results are written.
