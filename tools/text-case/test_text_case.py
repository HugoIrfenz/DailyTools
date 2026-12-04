import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
SCRIPT = Path(__file__).with_name("text_case.py")
class CLITests(unittest.TestCase):
    def run_cli(self, *args, payload=b""):
        return subprocess.run([sys.executable, SCRIPT, *args], input=payload, capture_output=True)

    def test_unicode_casefold_and_upper(self):
        self.assertEqual(self.run_cli("casefold", "-", payload="Straße".encode()).stdout, b"strasse")
        self.assertEqual(self.run_cli("upper", "-", payload="é".encode()).stdout, "É".encode())
    def test_file_bom_and_crlf(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "input.txt"
            path.write_bytes(b"\xef\xbb\xbfAbC\r\n")
            result = self.run_cli("swapcase", str(path))
        self.assertEqual((result.returncode,result.stdout),(0,b"aBc\r\n"))
    def test_invalid_utf8(self):
        result = self.run_cli("lower","-",payload=b"\xff")
        self.assertEqual((result.returncode,result.stdout),(1,b""))

