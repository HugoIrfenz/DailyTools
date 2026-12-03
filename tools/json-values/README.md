# JSON Values

Print each top-level JSON object value as one JSON line, following input key order. Requires Python 3.9+ with no third-party packages.

```bash
printf '{"first":1,"second":{"x":true}}' | python tools/json-values/json_values.py -
python tools/json-values/json_values.py config.json
```

The example prints `1` then `{"x": true}`. Input is UTF-8 with an optional BOM. Duplicate keys and nonfinite numbers are rejected. The full document is held in memory. Fractional numbers use Python float precision.
