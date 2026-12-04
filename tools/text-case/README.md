# Text Case

Change Unicode letter case in UTF-8 text. Requires Python 3.9+ with no third-party packages.

```bash
printf 'Straße' | python tools/text-case/text_case.py casefold -
python tools/text-case/text_case.py upper notes.txt > upper.txt
```

The example prints `strasse`. Modes are upper, lower, casefold, and swapcase. Case conversion follows Python's Unicode tables and can change text length. An initial BOM is removed. Other characters and line endings are retained. The full input is held in memory.
