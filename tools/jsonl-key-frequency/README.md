# JSONL Key Frequency

Counts how many JSON Lines objects contain each top-level key. Prints one JSON object per key, ordered by key.

Requires Python 3.9+ and no third-party packages. From the repository root:

```sh
printf '{"a":1,"b":2}\n{"b":3}\n' | python3 tools/jsonl-key-frequency/jsonl_key_frequency.py
# {"key": "a", "count": 1}
# {"key": "b", "count": 2}
python3 tools/jsonl-key-frequency/jsonl_key_frequency.py data.jsonl
python3 -m unittest discover -s tools/jsonl-key-frequency -v
```

Reads UTF-8 from a file or stdin. Every line must be a JSON object; blank lines are errors. Nested keys are not counted. Counts are held in memory until all input is read.
