# File Hash

Calculate a SHA-256 digest of one file or binary stdin. Requires Python 3.9+, no additional packages.

From the repository root:

```sh
printf abc | python3 tools/file-hash/file_hash.py
# ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad
python3 tools/file-hash/file_hash.py archive.zip
python3 -m unittest discover -s tools/file-hash -v
```

Omit the path or use `-` for stdin. Output is one lowercase hexadecimal digest followed by LF. Reads binary data in 1 MiB chunks without rewriting the input. File read errors exit with status 2 before printing a digest.

Hashes one stream per invocation, follows file symlinks, and does not generate or verify manifests. A file modified during reading may yield a digest of changing data. SHA-256 here is an unkeyed checksum, not a signature or password hashing function.
