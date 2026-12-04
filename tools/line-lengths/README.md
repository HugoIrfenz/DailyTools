# Line Lengths

Report line numbers and Unicode code-point lengths as JSON Lines. Requires Python 3.9+ with no third-party packages.

```bash
printf 'short\nlonger line\n' | python tools/line-lengths/line_lengths.py - --over 5
python tools/line-lengths/line_lengths.py source.txt --over 80
```

The example reports line 2 with length 11. Without a filter, every line is reported. Line endings are excluded using str.splitlines() rules. Tabs count as one code point. Input is UTF-8 with an optional BOM. The full input is held in memory.
