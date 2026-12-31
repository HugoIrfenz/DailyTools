# File Signature

Reads a file's first 16 bytes and reports a recognized format as JSON. Recognizes PNG, JPEG, GIF, PDF, ZIP, GZIP, ELF, and SQLite; otherwise reports `unknown`.

Requires Python 3.9+ and no third-party packages. From the repository root:

```sh
python3 tools/file-signature/file_signature.py image.png
# {"format": "PNG"}
python3 -m unittest discover -s tools/file-signature -v
```

A filename is required. Identification uses only leading bytes, so it does not validate the rest of a file. Other formats and ZIP-based subformats are reported as `unknown` or `ZIP` respectively.
