# Line Affix

Add literal prefixes and suffixes to UTF-8 logical lines. Requires Python 3.9+, no additional packages. Processes local stdin and writes stdout.

From the repository root:

```sh
printf 'alpha\nbeta\n' | python3 tools/line-affix/line_affix.py --prefix '[' --suffix ']'
python3 tools/line-affix/line_affix.py --help
python3 -m unittest discover -s tools/line-affix -v
```

Processes blank lines too. Uses Python logical line splitting, rewrites endings as LF, and adds a final LF to nonempty output. Affixes are literal text, not quoting or escaping for SQL, JSON, or shells. CR and LF are rejected in affixes. Holds all input and output in memory.

Invalid input or arguments exit with status 2 before results are written.
