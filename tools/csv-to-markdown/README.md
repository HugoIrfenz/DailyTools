# CSV to Markdown

Convert a rectangular UTF-8 CSV with a header into a Markdown pipe table. Literal pipes and backslashes in cells are escaped. A UTF-8 BOM is accepted.

Requires Python 3.9+; no third-party packages. From the repository root:

```bash
printf '%s\n' 'name,age' 'Ada,2' | python3 tools/csv-to-markdown/csv_to_markdown.py
```

This prints a two-column Markdown table. Empty header cells, inconsistent row widths, invalid UTF-8, and multiline fields cause an error. Markdown or HTML syntax inside cells is otherwise passed through. The tool reads and buffers the whole table before writing.

Run tests: `python3 -m unittest discover -s tools/csv-to-markdown -v`.
