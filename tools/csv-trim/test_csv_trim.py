import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).with_name("csv_trim.py")
class CLITests(unittest.TestCase):
    def run_cli(self, *args, payload=b""):
        return subprocess.run([sys.executable, SCRIPT, *args], input=payload, capture_output=True)

    def test_trims_fields_and_retains_internal_whitespace(self):
        result = self.run_cli("-", payload=b' name ,value\n" Ana Budi "," x\ny " incl\n')
        self.assertEqual(result.returncode, 1)
        result = self.run_cli("-", payload=b' name ,value\n" Ana Budi "," x\ny " \n'.replace(b'" \n', b'"\n'))
        self.assertEqual((result.returncode, result.stdout), (0, b'name,value\r\nAna Budi,"x\ny"\r\n'))
    def test_file_bom_unicode_whitespace(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "input.csv"
            path.write_bytes("﻿a,b\n x , y ".encode())
            result = self.run_cli(str(path))
        self.assertEqual((result.returncode, result.stdout), (0, b"a,b\r\nx,y\r\n"))
    def test_empty_and_bad_csv(self):
        self.assertEqual(self.run_cli("-", payload=b"").stdout, b"")
        result = self.run_cli("-", payload=b'a\n"unfinished')
        self.assertEqual((result.returncode, result.stdout), (1, b"a\r\n"))

