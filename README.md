![A realistic cat and fish playing mahjong beneath the title Hugo's Daily Tools](assets/dailytools-thumbnail.jpg)

# Hugo's Daily Tools

**Small tools. Real problems. A slightly questionable mahjong team.**

A growing collection of practical utilities by [Hugo Syarof](https://github.com/HugoIrfenz). Developer helpers, text and data converters, and file utilities — each focused on doing one useful thing well.

## Browse the tools

| Tool | What it does | Runtime |
| --- | --- | --- |
| [Extension Count](tools/extension-count/README.md) | Count files recursively by final extension | Python 3.9+, no dependencies |
| [JSONL Null Count](tools/jsonl-null-count/README.md) | Count present and explicit null values per top-level key | Python 3.9+, no dependencies |
| [CSV Empty Count](tools/csv-empty-count/README.md) | Count exactly empty cells per CSV column | Python 3.9+, no dependencies |
| [File Signature](tools/file-signature/README.md) | Identify selected formats from leading file bytes | Python 3.9+, no dependencies |
| [JSONL Key Frequency](tools/jsonl-key-frequency/README.md) | Count top-level key occurrences in JSON Lines objects | Python 3.9+, no dependencies |
| [CSV Column Width](tools/csv-column-width/README.md) | Report maximum character length per CSV column | Python 3.9+, no dependencies |
| [JSONL Index](tools/jsonl-index/README.md) | Add source line numbers to JSON Lines objects | Python 3.9+, no dependencies |
| [CSV Key Check](tools/csv-key-check/README.md) | Report repeated CSV keys by record number | Python 3.9+, no dependencies |
| [CSV Column Lines](tools/csv-column-lines/README.md) | Extract a named CSV column as plain text lines | Python 3.9+, no dependencies |
| [JSONL Drop Field](tools/jsonl-drop-field/README.md) | Remove a required top-level field from JSON Lines objects | Python 3.9+, no dependencies |
| [JSONL Explode](tools/jsonl-explode/README.md) | Expand a top-level array field into separate JSON Lines objects | Python 3.9+, no dependencies |
| [Text Slug](tools/text-slug/README.md) | Convert UTF-8 lines to lowercase ASCII slugs | Python 3.9+, no dependencies |
| [CSV to Markdown](tools/csv-to-markdown/README.md) | Convert rectangular CSV into a Markdown pipe table | Python 3.9+, no dependencies |
| [JSONL Add Field](tools/jsonl-add-field/README.md) | Append a constant JSON value under a new top-level key | Python 3.9+, no dependencies |
| [JSONL Field Values](tools/jsonl-field-values/README.md) | Extract a top-level field from each JSON Lines object as JSON values | Python 3.9+, no dependencies |
| [CSV Required](tools/csv-required/README.md) | Report empty cells in selected CSV columns without printing values | Python 3.9+, no dependencies |
| [JSONL Rename](tools/jsonl-rename/README.md) | Rename one top-level key in JSON Lines objects | Python 3.9+, no dependencies |
| [JSONL Tail](tools/jsonl-tail/README.md) | Print the last N validated JSON Lines records | Python 3.9+, no dependencies |
| [JSONL Head](tools/jsonl-head/README.md) | Print the first N validated JSON Lines records | Python 3.9+, no dependencies |
| [JSONL Group Count](tools/jsonl-group-count/README.md) | Count JSON Lines objects by a top-level scalar field | Python 3.9+, no dependencies |
| [CSV Pivot](tools/csv-pivot/README.md) | Turn category values into columns grouped by a CSV key | Python 3.9+, no dependencies |
| [JSONL Project](tools/jsonl-project/README.md) | Select and reorder top-level fields of JSON Lines objects | Python 3.9+, no dependencies |
| [JSONL to CSV](tools/jsonl-to-csv/README.md) | Convert flat JSON Lines objects to CSV with inferred or selected columns | Python 3.9+, no dependencies |
| [JSONL Sort](tools/jsonl-sort/README.md) | Sort JSON Lines objects by a top-level scalar field | Python 3.9+, no dependencies |
| [JSONL Filter](tools/jsonl-filter/README.md) | Keep JSON Lines objects whose top-level field matches a JSON value | Python 3.9+, no dependencies |
| [Byte Frequency](tools/byte-frequency/README.md) | Count occurrences of each byte value in binary stdin | Python 3.9+, no dependencies |
| [CSV Header](tools/csv-header/README.md) | Emit CSV header names as ordered JSON strings | Python 3.9+, no dependencies |
| [Byte Count](tools/byte-count/README.md) | Count binary stdin bytes incrementally | Python 3.9+, no dependencies |
| [JSONL Strings to Text](tools/jsonl-strings-to-text/README.md) | Decode JSON Lines string records into concatenated text lines | Python 3.9+, no dependencies |
| [CSV Slice](tools/csv-slice/README.md) | Select a Python-style slice of CSV data records while retaining the header | Python 3.9+, no dependencies |
| [Lines to JSONL](tools/lines-to-jsonl/README.md) | Encode each UTF-8 logical text line as a JSON string record | Python 3.9+, no dependencies |
| [CSV Reverse](tools/csv-reverse/README.md) | Reverse CSV data-record order while retaining the header | Python 3.9+, no dependencies |
| [Text Split](tools/text-split/README.md) | Split UTF-8 text by a literal separator into JSON string records | Python 3.9+, no dependencies |
| [Base32 Codec](tools/base32-codec/README.md) | Encode binary stdin as padded Base32 or strictly decode Base32 text | Python 3.9+, no dependencies |
| [Line Join](tools/line-join/README.md) | Join UTF-8 logical lines using a literal separator | Python 3.9+, no dependencies |
| [CSV Number](tools/csv-number/README.md) | Append a consecutive row-number column to CSV data records | Python 3.9+, no dependencies |
| [Line Affix](tools/line-affix/README.md) | Add literal prefixes and suffixes to UTF-8 logical lines | Python 3.9+, no dependencies |
| [CSV Filter](tools/csv-filter/README.md) | Keep CSV records whose named column equals a literal string | Python 3.9+, no dependencies |
| [File Hash](tools/file-hash/README.md) | Calculate a SHA-256 digest of one file or binary stdin in chunks | Python 3.9+, no dependencies |
| [Line Strip](tools/line-strip/README.md) | Remove surrounding Unicode whitespace from each UTF-8 logical line | Python 3.9+, no dependencies |
| [JSON Type](tools/json-type/README.md) | Report the type of a top-level JSON value without printing its contents | Python 3.9+, no dependencies |
| [CSV Replace](tools/csv-replace/README.md) | Replace exact field values in one named CSV column | Python 3.9+, no dependencies |
| [UUID Generate](tools/uuid-generate/README.md) | Generate random version-4 UUIDs as one lowercase UUID per line | Python 3.9+, no dependencies |
| [CSV Add Column](tools/csv-add-column/README.md) | Append a named constant-value column to CSV records | Python 3.9+, no dependencies |
| [Text Diff](tools/text-diff/README.md) | Compare two UTF-8 files with a unified line diff | Python 3.9+, no dependencies |
| [JSON Array Length](tools/json-array-length/README.md) | Count top-level JSON array elements without printing their values | Python 3.9+, no dependencies |
| [Line Frequency](tools/line-frequency/README.md) | Count exact UTF-8 logical lines and emit counts as JSON Lines | Python 3.9+, no dependencies |
| [CSV Dedupe](tools/csv-dedupe/README.md) | Remove duplicate complete CSV records while retaining first occurrence | Python 3.9+, no dependencies |
| [URL Path Codec](tools/url-path-codec/README.md) | Percent-encode or strictly decode a UTF-8 URL path component | Python 3.9+, no dependencies |
| [Line Sort](tools/line-sort/README.md) | Sort UTF-8 logical lines lexicographically by Unicode code points | Python 3.9+, no dependencies |
| [URL Resolve](tools/url-resolve/README.md) | Resolve relative URL references against an HTTP(S) base without network requests | Python 3.9+, no dependencies |
| [Date Shift](tools/date-shift/README.md) | Shift an ISO calendar date by a signed number of days | Python 3.9+, no dependencies |
| [Line Lengths](tools/line-lengths/README.md) | Report Unicode code-point lengths per line with optional filtering | Python 3.9+, no dependencies |
| [Text Case](tools/text-case/README.md) | Change Unicode letter case in UTF-8 text | Python 3.9+, no dependencies |
| [Date Diff](tools/date-diff/README.md) | Calculate signed calendar-day differences between ISO dates | Python 3.9+, no dependencies |
| [JSON Values](tools/json-values/README.md) | Print top-level JSON object values as JSON Lines | Python 3.9+, no dependencies |
| [CSV Drop Empty](tools/csv-drop-empty/README.md) | Remove CSV records containing only empty or whitespace fields | Python 3.9+, no dependencies |
| [CSV Row Count](tools/csv-row-count/README.md) | Count CSV records with optional header exclusion | Python 3.9+, no dependencies |
| [Text Slice](tools/text-slice/README.md) | Extract Python-style slices of Unicode code points | Python 3.9+, no dependencies |
| [JSON Keys](tools/json-keys/README.md) | List top-level JSON object keys as JSON strings | Python 3.9+, no dependencies |
| [Hex Codec](tools/hex-codec/README.md) | Encode binary data as hex or decode ASCII hex into binary | Python 3.9+, no dependencies |
| [CSV Trim](tools/csv-trim/README.md) | Strip surrounding Unicode whitespace from CSV fields | Python 3.9+, no dependencies |
| [CSV Tail](tools/csv-tail/README.md) | Print a CSV header and the last N data records | Python 3.9+, no dependencies |
| [Text Indent](tools/text-indent/README.md) | Prefix logical text lines with optional blank-line skipping | Python 3.9+, no dependencies |
| [Line Filter](tools/line-filter/README.md) | Keep or exclude lines containing a literal substring | Python 3.9+, no dependencies |
| [CSV Head](tools/csv-head/README.md) | Print a CSV header and a selected number of data records | Python 3.9+, no dependencies |
| [Text Replace](tools/text-replace/README.md) | Replace literal UTF-8 substrings with an optional replacement limit | Python 3.9+, no dependencies |
| [URL Defang](tools/url-defang/README.md) | Defang HTTP(S) URL schemes and literal dots for text reports | Python 3.9+, no dependencies |
| [CSV Rename](tools/csv-rename/README.md) | Rename CSV header columns with simultaneous name mappings | Python 3.9+, no dependencies |
| [Decimal Round](tools/decimal-round/README.md) | Round decimal arguments with half-even or half-up rounding | Python 3.9+, no dependencies |
| [Line Reverse](tools/line-reverse/README.md) | Reverse the order of logical UTF-8 text lines | Python 3.9+, no dependencies |
| [Text Dedent](tools/text-dedent/README.md) | Remove common leading whitespace from UTF-8 text | Python 3.9+, no dependencies |
| [Tab Expand](tools/tab-expand/README.md) | Expand tabs to spaces at fixed character-column stops | Python 3.9+, no dependencies |
| [Line Number](tools/line-number/README.md) | Prefix logical UTF-8 text lines with consecutive numbers | Python 3.9+, no dependencies |
| [Text Wrap](tools/text-wrap/README.md) | Reflow text paragraphs to a selected character width | Python 3.9+, no dependencies |
| [Integer Base](tools/integer-base/README.md) | Convert signed integers between bases 2 through 36 | Python 3.9+, no dependencies |
| [ROT13 Codec](tools/rot13-codec/README.md) | Apply ROT13 to ASCII letters in UTF-8 text | Python 3.9+, no dependencies |
| [Shell Quote](tools/shell-quote/README.md) | Quote argument lists for POSIX shells | Python 3.9+, no dependencies |
| [Number Stats](tools/number-stats/README.md) | Summarize finite decimal numbers with count, range, sum, and mean | Python 3.9+, no dependencies |
| [JSON String Codec](tools/json-string-codec/README.md) | Encode text as one JSON string or decode a JSON string | Python 3.9+, no dependencies |
| [Regex Extract](tools/regex-extract/README.md) | Extract regex matches, capture groups, and character offsets as JSON Lines | Python 3.9+, no dependencies |
| [Text Count](tools/text-count/README.md) | Count UTF-8 bytes, Unicode code points, words, and logical lines | Python 3.9+, no dependencies |
| [IP Sort](tools/ip-sort/README.md) | Sort and deduplicate IPv4 and IPv6 addresses numerically | Python 3.9+, no dependencies |
| [HTML Entities](tools/html-entities/README.md) | Encode and decode HTML character references in UTF-8 text | Python 3.9+, no dependencies |
| [Trailing Space Check](tools/trailing-space-check/README.md) | Report ASCII spaces and tabs at the ends of UTF-8 text lines | Python 3.9+, no dependencies |
| [Color Contrast](tools/color-contrast/README.md) | Calculate the contrast ratio between two opaque sRGB colors | Python 3.9+, no dependencies |
| [WAV Inspect](tools/wav-inspect/README.md) | Read PCM WAV metadata and duration as JSON | Python 3.9+, no dependencies |
| [Date Range](tools/date-range/README.md) | List inclusive ISO dates with an optional weekday filter | Python 3.9+, no dependencies |
| [PNG Size](tools/png-size/README.md) | Read pixel dimensions and check the PNG IHDR checksum | Python 3.9+, no dependencies |
| [CSV Stack](tools/csv-stack/README.md) | Append CSV rows and align columns by header name | Python 3.9+, no dependencies |
| [Delimited Convert](tools/delimited-convert/README.md) | Convert quoted records between comma, tab, semicolon, and pipe delimiters | Python 3.9+, no dependencies |
| [JSON Key Check](tools/json-key-check/README.md) | Report duplicate JSON object keys with their paths | Python 3.9+, no dependencies |
| [CSV Fill Down](tools/csv-fill-down/README.md) | Carry values forward into empty cells in selected CSV columns | Python 3.9+, no dependencies |
| [Query Encode](tools/query-encode/README.md) | Encode ordered name/value arguments as a form query string | Python 3.9+, no dependencies |
| [Byte Slice](tools/byte-slice/README.md) | Copy a byte range from a seekable file to binary stdout | Python 3.9+, no dependencies |
| [SRT Shift](tools/srt-shift/README.md) | Shift numbered SRT subtitle cues by a signed millisecond offset | Python 3.9+, no dependencies |
| [CSV Unpivot](tools/csv-unpivot/README.md) | Turn non-key CSV columns into name/value rows | Python 3.9+, no dependencies |
| [EOL Convert](tools/eol-convert/README.md) | Convert LF, CRLF, and CR line endings to a selected format | Python 3.9+, no dependencies |
| [HTTP Headers Inspect](tools/http-headers-inspect/README.md) | Inventory raw HTTP header names, duplicate counts, and value lengths without printing values | Python 3.9+, no dependencies |
| [CIDR Collapse](tools/cidr-collapse/README.md) | Combine overlapping and adjacent IPv4 and IPv6 networks | Python 3.9+, no dependencies |
| [CSV Transpose](tools/csv-transpose/README.md) | Swap rows and columns in a rectangular CSV | Python 3.9+, no dependencies |
| [JSON to JSONL](tools/json-to-jsonl/README.md) | Convert a JSON array into JSON Lines while retaining decimal values | Python 3.9+, no dependencies |
| [JSON Diff](tools/json-diff/README.md) | Compare API responses or JSON files with precise field-level changes | Python 3.9+, no dependencies |
| [JSON Merge Patch](tools/json-merge-patch/README.md) | Apply object updates, removals, and replacements from a merge-patch document | Python 3.9+, no dependencies |
| [JSON Redact](tools/json-redact/README.md) | Replace explicitly selected JSON Pointer values with a fixed string | Python 3.9+, no dependencies |
| [JSON Flatten](tools/json-flatten/README.md) | Convert nested JSON leaves into JSON Pointer and value records | Python 3.9+, no dependencies |
| [JSON Stats](tools/json-stats/README.md) | Count JSON structure, depth, members, items, and value types without printing values | Python 3.9+, no dependencies |
| [JSON Canonicalize](tools/json-canonicalize/README.md) | Sort JSON object keys recursively and emit compact or indented deterministic text | Python 3.9+, no dependencies |
| [XML Stats](tools/xml-stats/README.md) | Count XML structure, depth, namespaces, tags, attributes, and text characters without printing values | Python 3.9+, no dependencies |
| [Env Audit](tools/env-audit/README.md) | Check dotenv files for missing, undocumented, duplicate, empty, or malformed keys without exposing values | Python 3.9+, no dependencies |
| [INI Inspect](tools/ini-inspect/README.md) | Inventory INI sections and explicit key names without printing values | Python 3.9+, no dependencies |
| [TOML Inspect](tools/toml-inspect/README.md) | Inventory TOML table paths, key names, value types, and array lengths without printing values | Python 3.11+, no dependencies |
| [EML Inspect](tools/eml-inspect/README.md) | Inventory email header names, MIME parts, attachments, decoded sizes, and payload digests | Python 3.9+, no dependencies |
| [Duplicate Finder](tools/duplicate-finder/README.md) | Find byte-identical files safely and estimate reclaimable space without deleting anything | Python 3.9+, no dependencies |
| [JSONL Check](tools/jsonl-check/README.md) | Validate JSON Lines with line-level errors, duplicate-key checks, and bounded error details | Python 3.9+, no dependencies |
| [JSONL Dedupe](tools/jsonl-dedupe/README.md) | Remove semantic JSONL duplicates using complete values or JSON Pointer keys | Python 3.9+, no dependencies |
| [JSONL to JSON](tools/jsonl-to-json/README.md) | Convert JSON Lines records into one JSON array with line-level validation | Python 3.9+, no dependencies |
| [CSV Aggregate](tools/csv-aggregate/README.md) | Group CSV rows and calculate counts and numeric aggregates by selected columns | Python 3.9+, no dependencies |
| [CSV Audit](tools/csv-audit/README.md) | Check CSV headers, quoting, encoding, and row widths without exposing field contents | Python 3.9+, no dependencies |
| [CSV Diff](tools/csv-diff/README.md) | Compare CSV rows by key and report added, removed, and changed values | Python 3.9+, no dependencies |
| [CSV Frequency](tools/csv-frequency/README.md) | Count and rank string values in selected CSV columns | Python 3.9+, no dependencies |
| [CSV Sort](tools/csv-sort/README.md) | Sort CSV rows by named text or finite-decimal columns | Python 3.9+, no dependencies |
| [CSV Select](tools/csv-select/README.md) | Select and reorder CSV columns with header and row-width validation | Python 3.9+, no dependencies |
| [CSV Join](tools/csv-join/README.md) | Join two CSV files by named key columns with inner, left, or full semantics | Python 3.9+, no dependencies |
| [SQLite Inspect](tools/sqlite-inspect/README.md) | Inventory SQLite tables, views, columns, indexes, foreign keys, and triggers read-only | Python 3.9+, no dependencies |
| [CSV to JSONL](tools/csv-to-jsonl/README.md) | Convert header-based CSV rows into JSON objects while retaining string values | Python 3.9+, no dependencies |
| [JSON to CSV](tools/json-to-csv/README.md) | Convert arrays of flat JSON objects into CSV with inferred or selected columns | Python 3.9+, no dependencies |
| [Cron Next](tools/cron-next/README.md) | Validate five-field cron expressions and preview timezone-aware run times | Python 3.9+, no dependencies |
| [Hash Manifest](tools/hash-manifest/README.md) | Create and verify deterministic SHA-256 inventories without following symlinks | Python 3.9+, no dependencies |
| [Markdown Link Check](tools/markdown-link-check/README.md) | Check whether relative file targets in common Markdown link forms exist | Python 3.9+, no dependencies |
| [Markdown TOC](tools/markdown-toc/README.md) | Generate a deterministic table of contents from selected ATX heading levels | Python 3.9+, no dependencies |
| [Markdown Table](tools/markdown-table/README.md) | Align Markdown pipe tables while retaining column alignment markers | Python 3.9+, no dependencies |
| [Nginx Log Stats](tools/nginx-log-stats/README.md) | Summarize Common/Combined access logs by methods, statuses, bytes, and paths | Python 3.9+, no dependencies |
| [HTML Links](tools/html-links/README.md) | Extract and optionally resolve common link attributes from local HTML | Python 3.9+, no dependencies |
| [Port Wait](tools/port-wait/README.md) | Wait for a TCP endpoint with retries, timeout, stability checks, and JSON output | Python 3.9+, no dependencies |
| [Line Unique](tools/line-unique/README.md) | Remove duplicate text lines while retaining first-seen order | Python 3.9+, no dependencies |
| [Line Sample](tools/line-sample/README.md) | Select deterministic reservoir samples while preserving line bytes and source order | Python 3.9+, no dependencies |
| [Subnet Inspect](tools/subnet-inspect/README.md) | Inspect IPv4/IPv6 CIDRs and check address membership | Python 3.9+, no dependencies |
| [Query Decode](tools/query-decode/README.md) | Decode form query strings into ordered name/value pairs | Python 3.10+, no dependencies |
| [URL Inspect](tools/url-inspect/README.md) | Inspect URL structure, IDNA hosts, ports, and metadata without network access | Python 3.9+, no dependencies |
| [EOL Inspect](tools/eol-inspect/README.md) | Count LF, CRLF and CR endings and check final newlines | Python 3.9+, no dependencies |
| [Epoch Convert](tools/epoch-convert/README.md) | Convert Unix timestamps and offset-aware ISO datetimes | Python 3.9+, no dependencies |
| [Path Collisions](tools/path-collisions/README.md) | Find Unicode-normalized and case-insensitive path collisions | Python 3.9+, no dependencies |
| [JSON Select](tools/json-select/README.md) | Extract JSON values using explicit keys and array indexes | Python 3.9+, no dependencies |
| [Tree Usage](tools/tree-usage/README.md) | Summarize file counts and logical bytes by final extension | Python 3.9+, no dependencies |
| [File Compare](tools/file-compare/README.md) | Compare files and report the first differing byte offset | Python 3.9+, no dependencies |
| [Hex View](tools/hex-view/README.md) | Display binary input as byte offsets, hexadecimal values, and printable ASCII | Python 3.9+, no dependencies |
| [Duration Sum](tools/duration-sum/README.md) | Add signed durations with integer microsecond precision | Python 3.9+, no dependencies |
| [Base64 Codec](tools/base64-codec/README.md) | Encode bytes or validate and decode padded Base64 | Python 3.9+, no dependencies |
| [ZIP Inventory](tools/zip-inventory/README.md) | Summarize ZIP entry sizes, duplicate names and largest files without extraction | Python 3.9+, no dependencies |
| [TAR Inventory](tools/tar-inventory/README.md) | Summarize TAR entry types, sizes, duplicate names, and suspicious paths without extraction | Python 3.9+, no dependencies |
| [Gzip Check](tools/gzip-check/README.md) | Validate gzip data and report sizes plus the uncompressed SHA-256 digest | Python 3.9+, no dependencies |
| [Retry Command](tools/retry-command/README.md) | Retry local commands after nonzero exits or per-attempt timeouts | Python 3.9+, no dependencies |
| [Text Transcode](tools/text-transcode/README.md) | Convert explicit text encodings with strict errors and binary stdout | Python 3.9+, no dependencies |
| [Byte Size](tools/byte-size/README.md) | Parse exact byte quantities and display decimal and binary sizes | Python 3.9+, no dependencies |
| [List Compare](tools/list-compare/README.md) | Compare UTF-8 line-list membership in first-seen order | Python 3.9+, no dependencies |
| [Unicode Inspect](tools/unicode-inspect/README.md) | Locate selected Unicode control, format and separator characters | Python 3.9+, no dependencies |
| [Unicode Normalize](tools/unicode-normalize/README.md) | Normalize UTF-8 text as NFC, NFD, NFKC, or NFKD, or check whether changes are needed | Python 3.9+, no dependencies |
| [JWT Inspect](tools/jwt-inspect/README.md) | Decode compact token JSON without verifying its signature | Python 3.9+, no dependencies |
| [UUID Inspect](tools/uuid-inspect/README.md) | Normalize UUID text and report its encoded version, variant, and forms | Python 3.9+, no dependencies |
| [SemVer Compare](tools/semver-compare/README.md) | Compare Semantic Versions with prerelease precedence and ignored build metadata | Python 3.9+, no dependencies |
| [PEM Inspect](tools/pem-inspect/README.md) | Inventory strict base64 PEM blocks by label, size, digest, and duplicate payload | Python 3.9+, no dependencies |
| [Unix Mode](tools/unix-mode/README.md) | Convert Unix permission bits between octal and symbolic forms | Python 3.9+, no dependencies |

## Getting started

Clone the repository:

```bash
git clone https://github.com/HugoIrfenz/DailyTools.git
cd DailyTools
```

Pick a tool from the catalog and follow its README. There is no global installation step: each utility documents its own runtime, dependencies, commands, examples, and limitations.

## Structure

```text
DailyTools/
├── README.md
├── assets/
│   └── dailytools-thumbnail.jpg
└── tools/
    ├── csv-aggregate/
    │   ├── README.md
    │   ├── csv_aggregate.py
    │   └── test_csv_aggregate.py
    ├── jsonl-dedupe/
    │   ├── jsonl_dedupe.py
    │   ├── test_jsonl_dedupe.py
    │   └── README.md
    ├── csv-diff/
    │   ├── csv_diff.py
    │   ├── test_csv_diff.py
    │   └── README.md
    ├── markdown-table/
    │   ├── README.md
    │   ├── markdown_table.py
    │   └── test_markdown_table.py
    ├── nginx-log-stats/
    │   ├── README.md
    │   ├── nginx_log_stats.py
    │   └── test_nginx_log_stats.py
    ├── markdown-toc/
    │   ├── markdown_toc.py
    │   ├── test_markdown_toc.py
    │   └── README.md
    ├── toml-inspect/
    │   ├── README.md
    │   ├── toml_inspect.py
    │   └── test_toml_inspect.py
    ├── url-inspect/
    │   ├── README.md
    │   ├── url_inspect.py
    │   └── test_url_inspect.py
    ├── jsonl-to-json/
    │   ├── README.md
    │   ├── jsonl_to_json.py
    │   └── test_jsonl_to_json.py
    ├── eml-inspect/
    │   ├── README.md
    │   ├── eml_inspect.py
    │   └── test_eml_inspect.py
    ├── csv-sort/
    │   ├── README.md
    │   ├── csv_sort.py
    │   └── test_csv_sort.py
    ├── ini-inspect/
    │   ├── README.md
    │   ├── ini_inspect.py
    │   └── test_ini_inspect.py
    ├── html-links/
    │   ├── README.md
    │   ├── html_links.py
    │   └── test_html_links.py
    ├── csv-frequency/
    │   ├── README.md
    │   ├── csv_frequency.py
    │   └── test_csv_frequency.py
    ├── json-canonicalize/
    │   ├── README.md
    │   ├── json_canonicalize.py
    │   └── test_json_canonicalize.py
    ├── xml-stats/
    │   ├── README.md
    │   ├── xml_stats.py
    │   └── test_xml_stats.py
    ├── json-to-csv/
    │   ├── README.md
    │   ├── json_to_csv.py
    │   └── test_json_to_csv.py
    ├── sqlite-inspect/
    │   ├── README.md
    │   ├── sqlite_inspect.py
    │   └── test_sqlite_inspect.py
    ├── json-redact/
    │   ├── README.md
    │   ├── json_redact.py
    │   └── test_json_redact.py
    ├── csv-join/
    │   ├── README.md
    │   ├── csv_join.py
    │   └── test_csv_join.py
    ├── markdown-link-check/
    │   ├── README.md
    │   ├── markdown_link_check.py
    │   └── test_markdown_link_check.py
    ├── tar-inventory/
    │   ├── README.md
    │   ├── tar_inventory.py
    │   └── test_tar_inventory.py
    ├── hex-view/
    │   ├── README.md
    │   ├── hex_view.py
    │   └── test_hex_view.py
    ├── unicode-normalize/
    │   ├── README.md
    │   ├── unicode_normalize.py
    │   └── test_unicode_normalize.py
    ├── line-sample/
    │   ├── README.md
    │   ├── line_sample.py
    │   └── test_line_sample.py
    ├── gzip-check/
    │   ├── README.md
    │   ├── gzip_check.py
    │   └── test_gzip_check.py
    ├── json-stats/
    │   ├── README.md
    │   ├── json_stats.py
    │   └── test_json_stats.py
    ├── unix-mode/
    │   ├── README.md
    │   ├── unix_mode.py
    │   └── test_unix_mode.py
    ├── csv-to-jsonl/
    │   ├── README.md
    │   ├── csv_to_jsonl.py
    │   └── test_csv_to_jsonl.py
    ├── json-flatten/
    │   ├── README.md
    │   ├── json_flatten.py
    │   └── test_json_flatten.py
    ├── pem-inspect/
    │   ├── README.md
    │   ├── pem_inspect.py
    │   └── test_pem_inspect.py
    ├── semver-compare/
    │   ├── README.md
    │   ├── semver_compare.py
    │   └── test_semver_compare.py
    ├── json-merge-patch/
    │   ├── README.md
    │   ├── json_merge_patch.py
    │   └── test_json_merge_patch.py
    ├── uuid-inspect/
    │   ├── README.md
    │   ├── uuid_inspect.py
    │   └── test_uuid_inspect.py
    ├── csv-select/
    │   ├── README.md
    │   ├── csv_select.py
    │   └── test_csv_select.py
    ├── jwt-inspect/
    │   ├── README.md
    │   ├── jwt_inspect.py
    │   └── test_jwt_inspect.py
    ├── unicode-inspect/
    │   ├── README.md
    │   ├── unicode_inspect.py
    │   └── test_unicode_inspect.py
    ├── list-compare/
    │   ├── README.md
    │   ├── list_compare.py
    │   └── test_list_compare.py
    ├── byte-size/
    │   ├── README.md
    │   ├── byte_size.py
    │   └── test_byte_size.py
    ├── text-transcode/
    │   ├── README.md
    │   ├── text_transcode.py
    │   └── test_text_transcode.py
    ├── retry-command/
    │   ├── README.md
    │   ├── retry_command.py
    │   └── test_retry_command.py
    ├── zip-inventory/
    │   ├── README.md
    │   ├── zip_inventory.py
    │   └── test_zip_inventory.py
    ├── base64-codec/
    │   ├── README.md
    │   ├── base64_codec.py
    │   └── test_base64_codec.py
    ├── duration-sum/
    │   ├── README.md
    │   ├── duration_sum.py
    │   └── test_duration_sum.py
    ├── file-compare/
    │   ├── README.md
    │   ├── file_compare.py
    │   └── test_file_compare.py
    ├── tree-usage/
    │   ├── README.md
    │   └── ...source files
    ├── json-select/
    │   ├── README.md
    │   └── ...source files
    ├── path-collisions/
    │   ├── README.md
    │   └── ...source files
    ├── epoch-convert/
    │   ├── README.md
    │   └── ...source files
    ├── eol-inspect/
    │   ├── README.md
    │   └── ...source files
    ├── query-decode/
    │   ├── README.md
    │   └── ...source files
    ├── cron-next/
    │   ├── README.md
    │   └── ...source files
    ├── csv-audit/
    │   ├── README.md
    │   └── ...source files
    ├── duplicate-finder/
    │   ├── README.md
    │   └── ...source files
    ├── env-audit/
    │   ├── README.md
    │   └── ...source files
    ├── hash-manifest/
    │   ├── README.md
    │   └── ...source files
    ├── json-diff/
    │   ├── README.md
    │   └── ...source files
    ├── jsonl-check/
    │   ├── README.md
    │   └── ...source files
    ├── line-unique/
    │   ├── README.md
    │   └── ...source files
    ├── port-wait/
    │   ├── README.md
    │   └── ...source files
    └── subnet-inspect/
        ├── README.md
        └── ...source files
```

## How this collection grows

New utilities are selected and built through a daily automation scheduled for **12:00 WIB (Asia/Jakarta)**. Each run is tasked with inspecting the existing collection, choosing a useful idea, checking its behavior, and publishing the code together with documentation. Failed runs are reported rather than treated as successful releases.

## Quality bar

- **Useful:** solve a concrete problem; no empty activity commits.
- **Simple:** keep setup understandable and dependencies minimal.
- **Verified:** check normal usage and relevant edge cases before release.
- **Documented:** include copyable commands, examples, and honest limitations.
- **Local when practical:** explain any network access or external service requirements.
- **Careful with files:** document side effects and preserve unrelated work.

## Ideas and contributions

Open an [issue](https://github.com/HugoIrfenz/DailyTools/issues) with the problem you want to solve, an example input, and the desired output. Improvements to existing tools are welcome through pull requests.

## Cover

The AI-generated cover features a realistic cat and fish playing mahjong. Created for this repository; the artwork is stored in [assets/dailytools-thumbnail.jpg](assets/dailytools-thumbnail.jpg).

---

Built by **Hugo Syarof**, with Angela helping turn little ideas into working tools.
