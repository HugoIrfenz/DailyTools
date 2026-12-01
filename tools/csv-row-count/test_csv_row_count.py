import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).with_name("csv_row_count.py")
class CLITests(unittest.TestCase):
    def run_cli(self, *args, payload=b""):
        return subprocess.run([sys.executable, SCRIPT, *args], input=payload, capture_output=True)

    def test_multiline_blank_and_header(self):
        result = self.run_cli("-", "--header", payload=b'id,name\n1,"Ana\nBudi"\n\n')
        self.assertEqual((result.returncode, result.stdout), (0, b"2\n"))
    def test_file_bom_and_empty(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "input.csv"
            path.write_bytes(b"\xef\xbb\xbfa,b\r\n1,2\r\n")
            result = self.run_cli(str(path))
        self.assertEqual((result.returncode, result.stdout), (0, b"2\n"))
        self.assertEqual(self.run_cli("-", "--header", payload=b"").stdout, b"0\n")
    def test_invalid_csv_no_count(self):
        result = self.run_cli("-", payload=b'a\n"unfinished')
        self.assertEqual((result.returncode, result.stdout), (1, b""))

