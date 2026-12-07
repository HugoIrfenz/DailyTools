# Line Frequency

Count exact UTF-8 logical lines and emit counts as JSON Lines. Requires Python 3.9+, no additional packages. Reads stdin and writes stdout locally.

From the repository root:

```sh
printf 'a\nb\na\n' | python3 tools/line-frequency/line_frequency.py
python3 -m unittest discover -s tools/line-frequency -v
```

Counts exact strings in first-seen order, including blank lines and whitespace. Uses Python logical line splitting; line ending types are not distinguished. No case folding or normalization. Holds input and counts in memory.

Invalid input exits with status 1 before producing results.
