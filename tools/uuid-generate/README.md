# UUID Generate

Generate random version-4 UUIDs as one lowercase UUID per line. Requires Python 3.9+ with no additional packages. Runs locally.

From the repository root:

```sh
python3 tools/uuid-generate/uuid_generate.py --count 3
python3 tools/uuid-generate/uuid_generate.py --help
python3 -m unittest discover -s tools/uuid-generate -v
```

Count defaults to 1 and is limited to 1–10000 per invocation. Uses Python uuid.uuid4 and the operating system random source. UUIDs do not encode timestamps or ordering; uniqueness is probabilistic. Does not generate other UUID versions or write files.

Invalid arguments exit with status 2 before results are written.
