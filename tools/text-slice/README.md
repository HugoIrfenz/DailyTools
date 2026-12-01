# Text Slice

Extract a slice of Unicode code points from UTF-8 text. Requires Python 3.9+ with no third-party packages.

```bash
printf 'abcdef' | python tools/text-slice/text_slice.py - --start 1 --stop 5 --step 2
python tools/text-slice/text_slice.py notes.txt --start -10
```

The example prints `bd`. Start is inclusive and stop exclusive. Negative indexes and negative steps follow Python slicing rules. Output adds no newline. An initial BOM is removed. Slices can separate combining marks from their base characters. The full input is held in memory.
