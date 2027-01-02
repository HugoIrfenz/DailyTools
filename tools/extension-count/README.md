# Extension Count

Counts regular files recursively by their final filename extension. Extensions are lowercased; files without one use `[none]`. Output is JSON Lines.

Requires Python 3.9+ and no third-party packages. From the repository root:

```sh
python3 tools/extension-count/extension_count.py tools
python3 -m unittest discover -s tools/extension-count -v
```

The command takes one directory path. It skips symbolic links and does not inspect file content. A name like `.env` has no extension; `archive.tar.gz` counts as `.gz`. File paths are traversed locally.
