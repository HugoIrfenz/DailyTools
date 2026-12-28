# Text Slug

Convert each UTF-8 input line into a lowercase ASCII slug. Unicode compatibility decomposition is applied, accents that decompose are removed, and runs of other characters become `-`.

Requires Python 3.9+; no third-party packages. From the repository root:

```bash
printf '%s\n' 'Crème brûlée' | python3 tools/text-slug/text_slug.py
```

Output: `creme-brulee`. Characters without an ASCII decomposition are dropped. Lines producing an empty slug cause an error unless `--allow-empty` is set. Different input lines can produce the same slug; uniqueness is not checked. Output is buffered until all lines validate.

Run tests: `python3 -m unittest discover -s tools/text-slug -v`.
