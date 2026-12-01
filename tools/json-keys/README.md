# JSON Keys

List top-level JSON object keys as one JSON string per line. Requires Python 3.9+ with no third-party packages.

```bash
printf '{"b":1,"a":2}' | python tools/json-keys/json_keys.py - --sort
python tools/json-keys/json_keys.py config.json
```

The example prints `"a"` then `"b"`. Default order follows the input. Duplicate keys anywhere in the document, nonfinite constants, and non-object roots are rejected. The full UTF-8 document is held in memory.
