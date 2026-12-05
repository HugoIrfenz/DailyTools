# URL Resolve

Resolve relative URL references against an absolute HTTP(S) base using Python's `urllib.parse.urljoin`. Requires Python 3.9+; no additional packages or network requests.

From the repository root:

```sh
python3 tools/url-resolve/url_resolve.py https://example.com/docs/page ../image.png '?page=2'
# https://example.com/image.png
# https://example.com/docs/page?page=2
printf '../help\n/assets/app.js\n' | python3 tools/url-resolve/url_resolve.py https://example.com/docs/
python3 -m unittest discover -s tools/url-resolve -v
```

Pass references as arguments or supply UTF-8 stdin with one reference per line. A blank line resolves to the base; empty stdin produces no output. Output is UTF-8, one URL per line. Invalid inputs exit with status 2 before writing results.

Only HTTP(S) bases and results are accepted. Whitespace and control characters are rejected; percent escapes and Unicode are preserved without encoding or normalization. Resolution follows Python URL parsing, not full browser URL parsing. Absolute and `//host/path` references can change the destination host. This does not check reachability, validate every URL component, or restrict destinations. Input and results are held in memory.
