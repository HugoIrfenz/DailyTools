import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).with_name("text_slice.py")
class CLITests(unittest.TestCase):
    def run_cli(self, *args, payload=b""):
        return subprocess.run([sys.executable, SCRIPT, *args], input=payload, capture_output=True)

    def test_positive_negative_and_reverse(self):
        self.assertEqual(self.run_cli("-", "--start", "1", "--stop", "5", "--step", "2", payload=b"abcdef").stdout, b"bd")
        self.assertEqual(self.run_cli("-", "--start", "-2", payload=b"abcdef").stdout, b"ef")
        self.assertEqual(self.run_cli("-", "--step", "-1", payload=b"abc").stdout, b"cba")
    def test_file_bom_unicode(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "input.txt"
            path.write_bytes("﻿é😀x".encode())
            result = self.run_cli(str(path), "--start", "1", "--stop", "2")
        self.assertEqual((result.returncode, result.stdout), (0, "😀".encode()))
    def test_invalid_and_empty(self):
        self.assertEqual(self.run_cli("-", payload=b"").stdout, b"")
        self.assertEqual(self.run_cli("-", "--step", "0").returncode, 2)
        result = self.run_cli("-", payload=b"\xff")
        self.assertEqual((result.returncode, result.stdout), (1, b""))

