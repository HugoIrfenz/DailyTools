import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).with_name("csv_drop_empty.py")


class DropTests(unittest.TestCase):
    def run_cli(self, data, path="-", *options):
        return subprocess.run([sys.executable, SCRIPT, str(path), *options],
                              input=data, capture_output=True)

    def test_empty_whitespace_and_zero(self):
        data = 'id,name\n, \n\n" ",\n0,\n'.encode()
        result = self.run_cli(data)
        self.assertEqual((result.returncode, result.stdout), (0, b"id,name\r\n0,\r\n"))

    def test_preserves_multiline_and_values(self):
        result = self.run_cli(b'a,b\n" x\ny ", \n"\n",\n')
        self.assertEqual((result.returncode, result.stdout), (0, b'a,b\r\n" x\ny ", \r\n'))

    def test_file_bom_and_blank_header(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "input.csv"
            path.write_bytes(b"\xef\xbb\xbf,\n,\n1,2\n")
            result = self.run_cli(b"", path, "--header")
        self.assertEqual((result.returncode, result.stdout), (0, b",\r\n1,2\r\n"))

    def test_empty_and_malformed(self):
        self.assertEqual(self.run_cli(b"").stdout, b"")
        result = self.run_cli(b'a\n"unfinished')
        self.assertEqual((result.returncode, result.stdout), (1, b"a\r\n"))
