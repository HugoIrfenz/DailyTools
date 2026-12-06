# URL Path Codec

Percent-encode or strictly decode a UTF-8 URL path component. Requires Python 3.9+ with no additional packages. Processes local stdin only.

From the repository root:

```sh
printf 'a/b +' | python3 tools/url-path-codec/url_path_codec.py encode
python3 tools/url-path-codec/url_path_codec.py --help
python3 -m unittest discover -s tools/url-path-codec -v
```

Processes the entire stdin as one UTF-8 component, including newlines; output has no added newline. Encodes slash and reserved characters. Decode preserves literal plus signs and rejects malformed escapes or invalid UTF-8. Does not parse full URLs, normalize Unicode, or verify destinations. Input is held in memory.

Invalid UTF-8 input exits with status 2 before output.
