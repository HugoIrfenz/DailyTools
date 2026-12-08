# Text Diff

Compare two local UTF-8 files and print a unified line diff. Requires Python 3.9+, with no additional packages.

From the repository root:

```sh
printf 'one\ntwo\n' > before.txt
printf 'one\nthree\n' > after.txt
python3 tools/text-diff/text_diff.py before.txt after.txt --context 3
python3 -m unittest discover -s tools/text-diff -v
```

Exit status is 0 for identical text, 1 for differences, and 2 for input or argument errors. `--context` selects a nonnegative number of surrounding lines (default 3). Output includes filenames and file contents. Missing final newlines receive a marker.

Reads both files and the generated diff into memory. Compares decoded text exactly, including line endings; does not normalize whitespace, Unicode, or encodings. Uses Python's logical line splitting and `difflib`; output is intended for review, and compatibility with external patch programs has not been tested. Does not edit either file.
