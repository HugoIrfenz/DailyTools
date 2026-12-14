# Text Split

Split UTF-8 stdin by a literal separator and emit each part as a JSON string on its own line. Requires Python 3.9+, no additional packages.

From the repository root:

```sh
printf 'a::b::' | python3 tools/text-split/text_split.py '::'
# "a"
# "b"
# ""
printf 'a,b,c' | python3 tools/text-split/text_split.py ',' --maxsplit 1
python3 -m unittest discover -s tools/text-split -v
```

The separator must be nonempty. `--maxsplit` defaults to -1 (unlimited); 0 leaves input unsplit. Retains leading, consecutive, and trailing empty parts. Empty stdin produces one empty JSON string. Newlines and quotes inside parts are JSON-escaped. Invalid UTF-8 or arguments exit with status 2 before output.

Processes the entire input, including any final newline. No regex, CSV parsing, whitespace trimming, or Unicode normalization. Reads input and generated output into memory.
