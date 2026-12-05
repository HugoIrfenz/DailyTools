import pathlib
import subprocess
import sys
import unittest

SCRIPT = pathlib.Path(__file__).with_name("url_resolve.py")


def run(*args, data=b""):
    return subprocess.run([sys.executable, str(SCRIPT), *args], input=data, capture_output=True)


class ResolveTests(unittest.TestCase):
    def test_paths_and_other_hosts(self):
        result = run("https://example.com/docs/page", "../img/a.png", "/help", "//cdn.example.com/a", "https://other.example/a")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.decode(), "https://example.com/img/a.png\nhttps://example.com/help\nhttps://cdn.example.com/a\nhttps://other.example/a\n")

    def test_stdin_query_fragment_blank_and_unicode(self):
        result = run("https://example.com/a?old=1", data="?new=2\r\n#part\r\n\r\n/café\r\n".encode())
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.decode(), "https://example.com/a?new=2\nhttps://example.com/a?old=1#part\nhttps://example.com/a?old=1\nhttps://example.com/café\n")

    def test_empty_input(self):
        result = run("https://example.com/")
        self.assertEqual((result.returncode, result.stdout), (0, b""))

    def test_bad_base(self):
        for base in ("/relative", "ftp://example.com", "https://", "https://example.com:99999", "https://[bad", "https://exa mple.com"):
            with self.subTest(base=base):
                result = run(base, "a")
                self.assertEqual(result.returncode, 2)
                self.assertEqual(result.stdout, b"")
                self.assertIn(b"error:", result.stderr)

    def test_rejected_references_produce_no_partial_output(self):
        for reference in ("javascript:alert(1)", "mailto:a@example.com", "file:///tmp/a", "a b", "a\tb", "https://other.example:bad/", "http://[bad"):
            with self.subTest(reference=reference):
                result = run("https://example.com/", "valid", reference)
                self.assertEqual(result.returncode, 2)
                self.assertEqual(result.stdout, b"")

    def test_invalid_utf8(self):
        result = run("https://example.com/", data=b"\xff")
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, b"")

    def test_percent_encoding_preserved(self):
        result = run("https://example.com/docs/", "a%20b?q=%2F")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, b"https://example.com/docs/a%20b?q=%2F\n")


if __name__ == "__main__":
    unittest.main()
