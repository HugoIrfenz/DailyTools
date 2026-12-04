import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
SCRIPT = Path(__file__).with_name("date_shift.py")
class CLITests(unittest.TestCase):
    def run_cli(self, *args, payload=b""):
        return subprocess.run([sys.executable, SCRIPT, *args], input=payload, capture_output=True)

    def test_leap_year_and_negative(self):
        self.assertEqual(self.run_cli("2024-02-28","2").stdout,b"2024-03-01\n")
        self.assertEqual(self.run_cli("2026-12-01","-1").stdout,b"2026-11-30\n")
    def test_zero_and_year_boundary(self):
        self.assertEqual(self.run_cli("2026-12-31","1").stdout,b"2027-01-01\n")
        self.assertEqual(self.run_cli("0001-01-01","0").stdout,b"0001-01-01\n")
    def test_invalid_and_overflow(self):
        self.assertEqual(self.run_cli("20260228","1").returncode,2)
        result = self.run_cli("9999-12-31","1")
        self.assertEqual((result.returncode,result.stdout),(1,b""))

