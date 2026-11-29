import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).with_name("csv_tail.py")


class TailTests(unittest.TestCase):
    def run_cli(self, data, path="-", rows="1"):
        return subprocess.run([sys.executable, SCRIPT, str(path), "--rows", rows],
                              input=data, capture_output=True)

    def test_multiline_tail(self):
        result = self.run_cli(b'id,name\n1,Ana\n2,"Budi\nCitra"\n')
        self.assertEqual((result.returncode, result.stdout),
                         (0, b'id,name\r\n2,"Budi\nCitra"\r\n'))

    def test_file_bom_and_count_larger_than_input(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "input.csv"
            path.write_bytes(b"\xef\xbb\xbfa,b\n1,2\n")
            result = self.run_cli(b"", path, "10")
        self.assertEqual((result.returncode, result.stdout), (0, b"a,b\r\n1,2\r\n"))

    def test_zero_empty_and_header_only(self):
        self.assertEqual(self.run_cli(b"a\n1\n", rows="0").stdout, b"a\r\n")
        self.assertEqual(self.run_cli(b"").stdout, b"")
        self.assertEqual(self.run_cli(b"a\n").stdout, b"a\r\n")

    def test_errors_without_partial_output(self):
        for rows, data, code in (("-1", b"", 2), ("1", b'a\n1\n"unfinished', 1),
                                 ("0", b'a\n"unfinished', 1), ("1", b"\xff", 1)):
            result = self.run_cli(data, rows=rows)
            self.assertEqual((result.returncode, result.stdout), (code, b""))
