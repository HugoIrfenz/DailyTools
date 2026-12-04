import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
SCRIPT = Path(__file__).with_name("line_lengths.py")
class CLITests(unittest.TestCase):
    def run_cli(self, *args, payload=b""):
        return subprocess.run([sys.executable, SCRIPT, *args], input=payload, capture_output=True)

    def test_unicode_tabs_blank_and_filter(self):
        result = self.run_cli("-", "--over", "1", payload="é😀\n\n\tx".encode())
        self.assertEqual((result.returncode,result.stdout),(0,b'{"line": 1, "length": 2}\n{"line": 3, "length": 2}\n'))
    def test_file_bom_crlf(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "input.txt"
            path.write_bytes(b"\xef\xbb\xbfx\r\n")
            result = self.run_cli(str(path))
        self.assertEqual((result.returncode,result.stdout),(0,b'{"line": 1, "length": 1}\n'))
    def test_invalid(self):
        self.assertEqual(self.run_cli("-","--over","-2").returncode,2)
        self.assertEqual(self.run_cli("-",payload=b"\xff").returncode,1)

